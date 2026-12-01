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

**No Claude Code / Claude Desktop / Cowork**, depois de instalar é só abrir uma conversa nova: o Claude percebe que a skill ainda não foi ativada e começa sozinho a Entrevista de Ativação. Em qualquer outro lugar (ou se ele não começar), escreva:

> Vamos ativar o Social Médico. Conduza a Entrevista de Ativação.

Responda com calma — a qualidade de todo o conteúdo depende dessas respostas. **A entrevista acontece uma vez só.** Depois disso, toda conversa já usa a sua Ficha.

- **No Claude Code / Claude Desktop / Cowork**, a Ficha é salva em `~/social-medico/ficha-de-posicionamento.md` (pasta `social-medico` na sua pasta pessoal). Assim a skill acha a Ficha em **qualquer conversa**, sem precisar refazer a entrevista.
- **No claude.ai**, ao final da entrevista o Claude te entrega o arquivo `ficha-de-posicionamento.md` para baixar. Depois:
  1. Crie um Projeto no Claude (ex.: "Social Médico").
  2. Em **Conhecimento do projeto**, faça upload do arquivo.
  3. Converse sempre dentro desse Projeto — a Ficha fica salva ali.

  Para receber o arquivo, deixe ligada a **criação de arquivos** nas Configurações do Claude.

Em qualquer ambiente, você sempre recebe uma cópia do arquivo da Ficha quando ela é criada ou atualizada.

## Atualizar suas informações

Não precisa refazer a entrevista. É só falar o que mudou, por exemplo:

- "Agora atendo também em Campinas."
- "Meu procedimento principal agora é X."
- "Não quero mais que você use a palavra Y."
- "Me mostra minha Ficha."

O Claude muda só aquela informação, mostra o antes e o depois, registra a data no histórico e te entrega o arquivo atualizado. No claude.ai, apague o arquivo antigo do Projeto e suba o novo.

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
