# ENTREVISTA PELO CHAT E MODELO DA FICHA

**O caminho normal é o formulário** (SKILL.md, "Ativação e alteração pelo formulário"). Use esta entrevista pelo chat só quando o formulário não puder abrir: sem Python, sem navegador, sem artifacts, ou se o médico preferir. As perguntas são as mesmas do formulário.

## Como conduzir

Três blocos sequenciais, **um bloco por mensagem**. Nunca despeje todas as perguntas de uma vez. Seja conversacional: confirme o que entendeu antes de avançar ao bloco seguinte e aprofunde quando uma resposta abrir uma porta importante.

### BLOCO 1 — Quem é você e o que você faz

1. Seu nome completo e como quer ser chamado(a) nas redes (Dr./Dra. + nome? Só o nome?).
2. Sua especialidade e o subnicho em que atua (ex.: dermatologia → tricologia; ortopedia → joelho; ginecologia → climatério).
3. Quais são os 2 ou 3 procedimentos, tratamentos ou serviços-âncora do seu consultório — aqueles que sustentam sua receita e que você quer vender mais.
4. Faixa de valor da sua consulta e do seu procedimento principal (isso calibra o nível de sofisticação da comunicação — nunca será exposto em conteúdo).
5. Cidade/região de atuação e se atende também por telemedicina.

### BLOCO 2 — Quem é o seu paciente ideal (ICP)

6. Descreva o paciente dos seus sonhos: idade aproximada, gênero predominante, profissão/perfil socioeconômico, estilo de vida.
7. Qual é a dor ou o desejo que traz esse paciente até você? (O que ele sente, o que ele teme, o que ele já tentou antes de chegar a um especialista como você.)
8. O que esse paciente costuma fazer de errado antes de procurar você? (Automedicação, soluções caseiras, profissional não especializado, adiamento.)
9. Quais são as 3 objeções mais comuns que você ouve no consultório ou no WhatsApp? (Preço, medo do procedimento, "vou pensar", "o convênio não cobre", etc.)
10. O que muda na vida desse paciente quando o tratamento dá certo? Descreva uma transformação real que você presenciou (sem identificar o paciente).

### BLOCO 3 — Seus canais, sua história e seu tom

11. Quais canais você usa hoje e com que frequência? (Instagram, YouTube, TikTok, Google.) Tem secretária ou equipe que ajuda a gravar/postar?
12. Você já investiu em marketing antes? (Agência, gestor de tráfego, social media.) O que funcionou e o que frustrou?
13. Como você descreveria seu jeito de falar com pacientes? (Mais técnico e sóbrio? Mais acolhedor e próximo? Bem-humorado?) Se tiver 2 ou 3 posts ou textos seus de que gosta, cole aqui.
14. Existe algo que você NÃO quer na sua comunicação? (Termos, abordagens, estilos que considera vulgares ou incompatíveis com sua imagem.)
15. Por que você escolheu essa especialidade? Existe uma história pessoal por trás? (Essa resposta vira matéria-prima do seu conteúdo de conexão.)

## Ao final da entrevista

1. No Claude Code/Desktop com Python: monte um JSON com as chaves do formulário (nome, assinatura, especialidade, subnicho, servicos, valor_consulta, valor_procedimento, cidade, telemedicina, paciente_perfil, dor_desejo, erros_previos, objecoes, transformacao, canais, equipe, marketing_anterior, tom, tom_opcoes, exemplos, proibicoes, historia_origem) e grave com `scripts/ficha_server.py --importar <arquivo.json>`. Assim as próximas alterações já podem usar o formulário.
2. Sem Python ou no claude.ai: escreva a Ficha no modelo abaixo.
3. Siga o passo C do SKILL.md ("Depois que o médico salvar").

## Modelo da Ficha

```markdown
# Ficha de Posicionamento — [Dr(a). Nome]

_Última atualização: [data]_

## 1. Identidade
- **Nome completo:**
- **Como assina nas redes:**
- **Especialidade:**
- **Subnicho:**
- **Cidade/região:**
- **Telemedicina:**
- **Serviços-âncora:**
- **Faixa de valor da consulta (uso interno, nunca exposto):**
- **Faixa de valor do procedimento principal (uso interno, nunca exposto):**

## 2. Paciente ideal (ICP)
- **Perfil (idade, gênero, profissão, estilo de vida):**
- **Dor / desejo principal:**
- **O que ele tenta antes de procurar o médico (erros prévios):**
- **Objeções mais comuns:**
- **Transformação real (anonimizada):**

## 3. Canais e histórico
- **Canais e frequência atual:**
- **Equipe (secretária, quem grava/posta):**
- **Marketing anterior — o que funcionou e o que frustrou:**

## 4. Voz
- **Tom de voz:**
- **Proibições (termos, abordagens, estilos):**
- **Exemplos de textos do médico:**
- **História de origem:**

## 5. Diagnóstico inicial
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
_AAAA-MM-DD — campo — o que mudou. Primeira linha: data em que a Ficha foi criada._
```
