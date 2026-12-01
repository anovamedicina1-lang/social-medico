# Social Médico

Skill para o Claude que funciona como o **diretor de marketing pessoal do médico**: cria roteiros de Reels, carrosséis, stories, anúncios, calendários e análises de métricas para atrair pacientes particulares, com ética médica (CFM) e na voz do próprio médico.

Na primeira vez, o Claude conduz uma **Entrevista de Ativação** (15 perguntas em 3 blocos) e gera a sua **Ficha de Posicionamento**. Todo conteúdo depois disso sai calibrado para a sua especialidade e o seu paciente ideal.

Inclui o modo **MAPEAR CONTEXTOS**: notícias dos últimos 7–10 dias e repertório cultural transformados em ganchos verificados na web.

---

## Instalação

### Opção 1 — Claude Code ou Claude Desktop (aba Code / Cowork)

Cole isto no Claude:

> Instale a skill do repositório https://github.com/anovamedicina1-lang/social-medico

Ou, se preferir os comandos:

```
/plugin marketplace add anovamedicina1-lang/social-medico
/plugin install social-medico@social-medico
```

### Opção 2 — claude.ai (navegador ou app)

1. Baixe o arquivo [`dist/social-medico.zip`](dist/social-medico.zip).
2. No claude.ai, vá em **Configurações → Capacidades → Skills** e faça upload do .zip.
3. Para o modo MAPEAR CONTEXTOS, ligue a **busca na web**.

---

## Como começar

Abra uma conversa nova e escreva:

> Vamos ativar o Social Médico. Conduza a Entrevista de Ativação.

Responda com calma — a qualidade de todo o conteúdo depende dessas respostas.

- **No Claude Code / Claude Desktop / Cowork**, a Ficha é salva em `~/social-medico/ficha-de-posicionamento.md` (pasta `social-medico` na sua pasta pessoal). Assim a skill acha a Ficha em **qualquer conversa**, sem precisar refazer a entrevista.
- **No claude.ai**, o Claude não guarda arquivos entre conversas: crie um Projeto, salve a Ficha no conhecimento do projeto e use o Social Médico dentro dele (ou cole a Ficha no começo da conversa).

## No dia a dia

- "Crie 5 roteiros de Reels para esta semana seguindo o calendário base."
- "Monte a sequência de stories de hoje com uma enquete."
- "Escreva o roteiro de triagem para minha secretária usar no WhatsApp."
- "Crie um carrossel de mitos e verdades sobre [tema do seu subnicho]."
- "Analise estas métricas do mês e me diga o que ajustar." (cole os números)
- "MAPEAR CONTEXTOS" (com a busca na web ligada)

**Regra de ouro:** quando um texto não soar como você, corrija e devolva. A skill extrai o padrão da correção e atualiza a seção Estilo Pessoal da sua Ficha.

## Aviso

A skill não dá orientação clínica e não substitui a avaliação ética do próprio médico, que responde pela publicação. Na dúvida sobre uma norma, consulte a resolução vigente do CFM e o seu Conselho Regional.
