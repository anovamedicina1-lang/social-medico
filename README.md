# Social Médico

Skill para o Claude que funciona como o **diretor de marketing pessoal do médico**: cria roteiros de Reels, carrosséis, stories, anúncios, calendários e análises de métricas para atrair pacientes particulares, com ética médica (CFM) e na voz do próprio médico.

Na primeira vez, o Claude abre um **formulário** (15 perguntas em 3 etapas) e gera a sua **Ficha de Posicionamento**. Todo conteúdo depois disso sai calibrado para a sua especialidade e o seu paciente ideal.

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

Na primeira vez, o Claude abre um **formulário** para você preencher (uns 15 minutos). É ele que ensina o Claude a escrever a partir da sua realidade: especialidade, paciente ideal e o seu jeito de falar. **Você preenche uma vez só.**

**No Claude Code / Claude Desktop:** depois de instalar, abra uma conversa nova. O Claude percebe que a skill ainda não foi ativada e abre o formulário no seu navegador. Preencha e clique em **Salvar Ficha**: o Claude recebe as respostas na hora, monta o seu diagnóstico e segue. Se ele não abrir sozinho, escreva:

> Vamos ativar o Social Médico.

A Ficha fica salva em `~/social-medico/` (pasta `social-medico` na sua pasta pessoal) e toda conversa nova já usa ela. Você também recebe uma cópia do arquivo.

**No claude.ai (site ou app):** escreva "Vamos ativar o Social Médico". O formulário aparece dentro da conversa. Preencha, clique em **Salvar Ficha**, depois em **Copiar respostas**, e cole no chat. O Claude te entrega o arquivo `ficha-de-posicionamento.md`. Depois:
1. Crie um Projeto no Claude (ex.: "Social Médico").
2. Em **Conhecimento do projeto**, faça upload do arquivo.
3. Converse sempre dentro desse Projeto — a Ficha fica salva ali.

Para receber o arquivo, deixe ligada a **criação de arquivos** nas Configurações do Claude.

### Formulário avulso (para enviar ao médico)

O arquivo [`dist/Ficha-Social-Medico-para-preencher.html`](dist/Ficha-Social-Medico-para-preencher.html) é o mesmo formulário, para abrir com dois cliques no navegador, sem instalar nada. No final, o médico baixa as respostas (`respostas-ficha-social-medico.md`) ou copia o texto. É só colar ou enviar esse texto numa conversa com a skill instalada: o Claude monta a Ficha sem refazer as perguntas.

## Atualizar suas informações

É só pedir, por exemplo:

- "Agora atendo também em Campinas."
- "Meu procedimento principal mudou."
- "Quero atualizar minha Ficha."
- "Me mostra minha Ficha."

O Claude reabre o formulário **já preenchido** com as suas respostas. Você muda o que precisar e clica em **Salvar alterações**. Ele mostra o que mudou, avisa se isso afeta outras partes da estratégia e te entrega o arquivo atualizado (no claude.ai, troque o arquivo antigo do Projeto pelo novo).

As regras de estilo que o Claude aprende com as suas correções ficam guardadas na Ficha e não se perdem quando você usa o formulário.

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
