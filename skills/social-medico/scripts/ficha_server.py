#!/usr/bin/env python3
"""Social Médico: abre o formulário da Ficha de Posicionamento no navegador e grava as respostas.

Uso (o Claude roda isto, de preferência em segundo plano):
    python3 ficha_server.py                 # abre o formulário (novo ou já preenchido) e espera o "Salvar"
    python3 ficha_server.py --sem-navegador # só imprime o endereço
    python3 ficha_server.py --importar ARQ  # grava a Ficha a partir de um JSON de respostas (sem navegador)

Arquivos (pasta ~/social-medico, ou SOCIAL_MEDICO_DIR):
    ficha.json                  respostas do formulário (é o que preenche o formulário nas atualizações)
    ficha-de-posicionamento.md  a Ficha que a skill lê. Seções 1–4 vêm do formulário; seções 5–9
                                (diagnóstico, estilo pessoal, formatos validados, palavras-chave,
                                histórico) são do Claude e são preservadas a cada salvamento.

Ao terminar, imprime um bloco "RESULTADO" com o caminho dos arquivos e o que mudou.
Só usa a biblioteca padrão do Python. Escuta apenas em 127.0.0.1.
"""
import argparse
import datetime
import http.server
import json
import os
import re
import sys
import threading
import webbrowser
from pathlib import Path

PASTA = Path(os.environ.get("SOCIAL_MEDICO_DIR", str(Path.home() / "social-medico"))).expanduser()
JSON_PATH = PASTA / "ficha.json"
MD_PATH = PASTA / "ficha-de-posicionamento.md"
FORM = Path(__file__).resolve().parent.parent / "assets" / "ficha-form.html"

CAMPOS = [
    # (chave, rótulo, seção)
    ("nome", "Nome completo", 1),
    ("assinatura", "Como assina nas redes", 1),
    ("especialidade", "Especialidade", 1),
    ("subnicho", "Subnicho", 1),
    ("cidade", "Cidade/região", 1),
    ("telemedicina", "Telemedicina", 1),
    ("servicos", "Serviços-âncora", 1),
    ("valor_consulta", "Faixa de valor da consulta (uso interno, nunca exposto)", 1),
    ("valor_procedimento", "Faixa de valor do procedimento principal (uso interno, nunca exposto)", 1),
    ("paciente_perfil", "Perfil (idade, gênero, profissão, estilo de vida)", 2),
    ("dor_desejo", "Dor / desejo principal", 2),
    ("erros_previos", "O que ele tenta antes de procurar o médico (erros prévios)", 2),
    ("objecoes", "Objeções mais comuns", 2),
    ("transformacao", "Transformação real (anonimizada)", 2),
    ("canais", "Canais e frequência atual", 3),
    ("equipe", "Equipe (secretária, quem grava/posta)", 3),
    ("marketing_anterior", "Marketing anterior — o que funcionou e o que frustrou", 3),
    ("tom", "Tom de voz", 4),
    ("proibicoes", "Proibições (termos, abordagens, estilos)", 4),
    ("exemplos", "Exemplos de textos do médico", 4),
    ("historia_origem", "História de origem", 4),
]
OBRIGATORIOS = ["nome", "assinatura", "especialidade", "subnicho", "servicos", "cidade", "paciente_perfil", "dor_desejo"]
TITULOS = {1: "## 1. Identidade", 2: "## 2. Paciente ideal (ICP)", 3: "## 3. Canais e histórico", 4: "## 4. Voz"}

SECOES_DO_CLAUDE = """## 5. Diagnóstico inicial
_Preenchido pelo Claude depois do formulário._
- Estado de Consciência predominante (N1–N5):
- Estágio de Sofisticação do mercado (1–5):
- Camadas de desejo que mais pesam (física, estética, desempenho, relacional, existencial):
- 3 falsas crenças (sobre o tratamento / sobre si / sobre as circunstâncias):
- 3 territórios de conteúdo prioritários:
- Mecanismo proprietário (nome do método, se houver):
- Nomes dos pilares P1–P6 adaptados a este médico:

## 6. Estilo Pessoal (cresce a cada correção)
_Diretrizes numeradas extraídas das correções do médico. Têm precedência sobre qualquer orientação genérica da skill._

## 7. Formatos Validados (cresce com dados)
_Formato · gancho · pilar · números · hipótese do porquê performou._

## 8. Palavras-chave ativas (automação de DM)
_PALAVRA → material entregue → fluxo. Cada palavra é única._

## 9. Histórico de alterações
"""


def hoje():
    return datetime.date.today().isoformat()


def texto_tom(d):
    opcoes = d.get("tom_opcoes") or []
    livre = (d.get("tom") or "").strip()
    partes = ", ".join(opcoes)
    if livre:
        partes = f"{partes} — {livre}" if partes else livre
    return partes


def valor(d, chave):
    return texto_tom(d) if chave == "tom" else (d.get(chave) or "").strip()


def limpar(d):
    """Mantém só os campos conhecidos, como texto."""
    out = {}
    for chave, _, _ in CAMPOS:
        v = d.get(chave, "")
        out[chave] = v.strip() if isinstance(v, str) else ""
    opc = d.get("tom_opcoes") or []
    out["tom_opcoes"] = [str(x) for x in opc] if isinstance(opc, list) else []
    return out


def faltando(d):
    falta = [c for c in OBRIGATORIOS if not d.get(c)]
    if not texto_tom(d):
        falta.append("tom")
    return falta


def bloco(rotulo, v):
    if not v:
        return f"- **{rotulo}:** (não informado)"
    linhas = v.splitlines()
    if len(linhas) == 1:
        return f"- **{rotulo}:** {v}"
    return f"- **{rotulo}:**\n" + "\n".join(f"  {l}" if l.strip() else "" for l in linhas)


def secoes_do_claude_existentes():
    """Devolve o texto das seções 5 em diante da Ficha atual (ou o modelo vazio)."""
    if MD_PATH.exists():
        txt = MD_PATH.read_text(encoding="utf-8")
        m = re.search(r"^## 5\.", txt, flags=re.M)
        if m:
            resto = txt[m.start():].rstrip() + "\n"
            if "## 9." not in resto:
                resto += "\n## 9. Histórico de alterações\n"
            return resto
    return SECOES_DO_CLAUDE


def montar_md(d, linha_historico):
    nome = d.get("assinatura") or d.get("nome") or "Médico(a)"
    partes = [f"# Ficha de Posicionamento — {nome}", "", f"_Última atualização: {hoje()}_", "",
              "<!-- Seções 1 a 4 vêm do formulário (ficha.json). Para mudá-las, reabra o formulário. -->", ""]
    for sec in (1, 2, 3, 4):
        partes.append(TITULOS[sec])
        for chave, rotulo, s in CAMPOS:
            if s == sec:
                partes.append(bloco(rotulo, valor(d, chave)))
        partes.append("")
    resto = secoes_do_claude_existentes().rstrip() + "\n" + f"- {linha_historico}\n"
    return "\n".join(partes).rstrip() + "\n\n" + resto


def diferencas(antigo, novo):
    mud = []
    for chave, rotulo, _ in CAMPOS:
        a, b = valor(antigo, chave), valor(novo, chave)
        if a != b:
            mud.append({"campo": rotulo, "antes": a, "depois": b})
    return mud


def gravar(respostas):
    novo = limpar(respostas)
    falta = faltando(novo)
    if falta:
        raise ValueError("faltam campos obrigatórios: " + ", ".join(falta))
    PASTA.mkdir(parents=True, exist_ok=True)
    antigo = None
    if JSON_PATH.exists():
        try:
            antigo = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            antigo = None
    if antigo is None:
        mud = None
        hist = f"{hoje()} — Ficha criada pelo formulário de ativação"
    else:
        mud = diferencas(antigo, novo)
        nomes = ", ".join(m["campo"] for m in mud) or "nenhum campo mudou"
        hist = f"{hoje()} — formulário — {nomes}"
    if MD_PATH.exists():  # backup simples da versão anterior
        (PASTA / "ficha-de-posicionamento.anterior.md").write_text(MD_PATH.read_text(encoding="utf-8"), encoding="utf-8")
    JSON_PATH.write_text(json.dumps(novo, ensure_ascii=False, indent=2), encoding="utf-8")
    MD_PATH.write_text(montar_md(novo, hist), encoding="utf-8")
    return {"criada": antigo is None, "alteracoes": mud, "ficha": str(MD_PATH), "respostas": str(JSON_PATH)}


def pagina():
    html = FORM.read_text(encoding="utf-8")
    dados = "null"
    if JSON_PATH.exists():
        try:
            dados = json.dumps(json.loads(JSON_PATH.read_text(encoding="utf-8")), ensure_ascii=False)
        except (OSError, ValueError):
            dados = "null"
    dados = dados.replace("</", "<\\/")
    return html.replace("__FICHA_DADOS__", dados).replace("__FICHA_MODO__", "servidor").encode("utf-8")


def imprimir_resultado(res):
    print("RESULTADO")
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.stdout.flush()


def servir(abrir, espera_min):
    pronto = threading.Event()
    resultado = {}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _env(self, code, corpo, tipo):
            self.send_response(code)
            self.send_header("Content-Type", tipo)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)

        def do_GET(self):
            if self.path.split("?")[0] in ("/", "/index.html"):
                self._env(200, pagina(), "text/html; charset=utf-8")
            else:
                self._env(404, b"nao encontrado", "text/plain")

        def do_POST(self):
            if self.path != "/salvar":
                return self._env(404, b"{}", "application/json")
            try:
                n = int(self.headers.get("Content-Length", "0"))
                res = gravar(json.loads(self.rfile.read(n).decode("utf-8")))
            except Exception as e:  # devolve o erro para a página
                return self._env(400, json.dumps({"ok": False, "erro": str(e)}, ensure_ascii=False).encode("utf-8"),
                                 "application/json; charset=utf-8")
            resultado.update(res)
            self._env(200, b'{"ok": true}', "application/json")
            pronto.set()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"FORMULARIO_ABERTO {url}")
    print(f"Ficha: {MD_PATH}")
    sys.stdout.flush()
    if abrir:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    ok = pronto.wait(timeout=espera_min * 60)
    srv.shutdown()
    if not ok:
        print(f"TEMPO_ESGOTADO: o formulário ficou {espera_min} min aberto sem ser salvo. "
              "As respostas digitadas continuam guardadas no navegador; rode de novo para reabrir.")
        return 2
    imprimir_resultado(resultado)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sem-navegador", action="store_true", help="não abre o navegador, só imprime o endereço")
    ap.add_argument("--espera", type=int, default=60, help="minutos esperando o Salvar (padrão 60)")
    ap.add_argument("--importar", metavar="ARQ", help="grava a Ficha a partir de um JSON de respostas")
    a = ap.parse_args()
    if not FORM.exists():
        print(f"ERRO: formulário não encontrado em {FORM}")
        return 1
    if a.importar:
        try:
            imprimir_resultado(gravar(json.loads(Path(a.importar).expanduser().read_text(encoding="utf-8"))))
        except Exception as e:
            print(f"ERRO: {e}")
            return 1
        return 0
    return servir(not a.sem_navegador, a.espera)


if __name__ == "__main__":
    sys.exit(main())
