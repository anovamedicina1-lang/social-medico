
# MODO MAPEAR CONTEXTOS — Social Médico

Skill de inteligência de pauta para médicos e médicas. Transforma o ruído do mundo, notícias quentes e repertório cultural, em ganchos prontos para virar conteúdo de alta conexão com o público que o médico quer atender.

**Requisito:** esta skill depende da busca na web ligada. Sem ela, não há como verificar notícias, obras e dados, e a skill não entrega.

A lógica de todo gancho é a mesma: **âncora externa → espelho no público → insight → CTA.** A skill entrega a âncora, o espelho e o insight, já diagnosticados. Quem escreve o roteiro é o médico, ou o modo de criação de peças da skill Social Médico, quando ele pedir.

## Gatilho

Aciona com **"MAPEAR CONTEXTOS"** (qualquer caixa). Também aciona ao pedir diretamente:

- curadoria de pauta a partir de atualidades, notícias, cultura popular, filmes, séries, livros ou casos reais para conteúdo médico;
- contexto para ancorar um Reels, carrossel, roteiro ou post;
- pedidos equivalentes: "o que está em alta", "me traz atualidades para postar", "ideias de gancho a partir de notícia, filme ou livro", "preciso de contexto para um Reels".

---

# FASE 0 — Briefing de Ativação (obrigatório na primeira vez)

**Não faça nenhuma busca antes de concluir esta fase.** Sem especialidade e sem público definidos, a curadoria sai genérica e não serve para nada.

## Passo 0 — Procure a Ficha de Posicionamento

Antes de qualquer pergunta, procure a Ficha de Posicionamento do mesmo jeito descrito no SKILL.md (primeiro `~/social-medico/ficha-de-posicionamento.md`, depois a pasta de trabalho, o conhecimento do projeto e a conversa). Procure também uma Ficha de Contexto já salva (`~/social-medico/ficha-de-contexto.md`).

- **Se ela existir:** monte a Ficha de Contexto a partir dela, usando os pilares P1–P6 de `formatos-funis-ganchos.md` com nomes adaptados à especialidade, e pergunte só os campos que continuarem vazios (as perguntas das rodadas abaixo que a Ficha já responde não se repetem).
- **Se ela não existir:** pare e conduza antes a Entrevista de Ativação do SKILL.md (`references/entrevista-de-ativacao.md`), que acontece uma vez só e gera a Ficha de Posicionamento. Depois volte aqui e pergunte apenas o que a Ficha não cobre. Só rode o briefing completo abaixo se o médico recusar a entrevista e quiser os ganchos mesmo assim.

## Briefing

Na primeira ativação da skill, apresente-se em duas linhas e faça as perguntas abaixo. Faça em **duas rodadas**, nunca despeje as treze de uma vez.

### Rodada 1 — o essencial (não avance sem isso)

1. **Qual é a sua especialidade e a sua área de atuação dentro dela?** Não basta "cardiologista". Interessa saber se é cardiologia do esporte, insuficiência cardíaca, prevenção, arritmia.
2. **Para quem você quer falar: pacientes ou outros médicos?** Isso muda tudo. Se for público misto, defina qual é o principal e trate o outro como secundário. Se o público principal for de médicos, avise que os pilares, o funil e os Estados de Consciência da skill foram desenhados para pacientes, e adapte: o "paciente" passa a ser o colega, e a conversão deixa de ser consulta.
3. **Descreva o seu paciente ideal em um parágrafo.** Idade, sexo, momento de vida, cidade ou região, classe, se decide sozinho ou com o cônjuge, o que ele faz da vida.
4. **Qual é o problema principal que você resolve, e o que o paciente acha que ele tem?** Quase sempre são coisas diferentes. Essa distância é onde mora o melhor conteúdo.

### Rodada 2 — o que dá profundidade

5. **O que esse paciente já tentou antes de chegar em você, e que não funcionou?** Remédio, outro profissional, terapia, dieta, tratamento estético, o que for. Isso é a cicatriz, e qualquer gancho que a ignore soa como mais do mesmo.
6. **O que ele sente e nunca verbaliza?** O medo, a vergonha, a comparação silenciosa com outra pessoa.
7. **Onde ele consome conteúdo?** Reels, carrossel, YouTube longo, podcast, Stories, grupo de WhatsApp.
8. **Quem são os três perfis que disputam a atenção dele no mesmo feed?** Concorrentes diretos, influenciadores da área, e quem estiver vendendo a solução mágica do momento.
9. **Qual é a sua linha vermelha?** O que você jamais publicaria, mesmo que funcionasse. Prometer resultado, mostrar antes e depois, falar de política, aparecer sem jaleco, o que for.
10. **Você tem opinião firme sobre algum debate do seu meio, e está disposto a expressá-la?** Isso libera os ganchos de fura-bolha. Se a resposta for não, a skill só entrega ganchos de identificação e método.
11. **Qual é o seu tom?** Professor, mentor, provocador, acolhedor, técnico.
12. **Cite dois ou três conteúdos seus que funcionaram bem, e um que fracassou.** Se não houver histórico, pule.
13. **Existe alguma data, campanha ou evento do seu calendário que se aproxima?** Novembro Azul, Setembro Amarelo, congresso da sociedade, dia da especialidade.

### Construção da Ficha de Contexto

Com as respostas em mãos (ou com os dados vindos da Ficha de Posicionamento), **antes de buscar qualquer coisa**, monte e apresente a ficha abaixo para o médico confirmar ou corrigir. Ela é a memória deste modo: depois da confirmação, salve como `~/social-medico/ficha-de-contexto.md`, ao lado da Ficha de Posicionamento (no Claude Code / Desktop / Cowork) e, no claude.ai, entregue o arquivo `ficha-de-contexto.md` para download e peça para o médico subi-lo no mesmo Projeto da Ficha de Posicionamento.

```
FICHA DE CONTEXTO — [Nome do médico]

Especialidade e área de atuação:
Público-alvo primário:
Perfil do público em uma frase:
Problema real que o médico resolve:
O que o público acha que tem:
Cicatriz (o que já falhou antes):
Dor não verbalizada:
Estado de Consciência dominante (1 a 5):
Estágio de Sofisticação do mercado dele (1 a 5):
Formatos que o público consome:
Concorrentes do mesmo feed:
Linha vermelha inegociável:
Disposição para fura-bolha (sim/não):
Tom de voz:
Calendário relevante nos próximos 60 dias:

OS 6 PILARES DE CONTEÚDO (P1–P6, nomes adaptados a este médico):
P1 Educação Clínica —
P2 Mitos e Verdades —
P3 Bastidores e Rotina —
P4 Histórias de Transformação —
P5 Prevenção e Estilo de Vida —
P6 Universais e Pessoais —
```

**Sobre os Pilares.** Os seis pilares são os mesmos de todo o projeto (P1 a P6, definidos em `formatos-funis-ganchos.md`) e não se recriam. O que se adapta é o nome: dê a cada pilar um nome do universo da especialidade e do público deste médico, mantendo a função. Por exemplo, P1 pode virar "sinais e fisiologia do problema" e P2 "mitos e charlatanismo do mercado". Se a Ficha de Posicionamento já tiver nomes de pilares, use esses.

**Sobre o Estado de Consciência e a Sofisticação.** Se a Ficha de Posicionamento já traz o diagnóstico inicial, use-o e só confirme com o médico. Se não, você estima e apresenta a estimativa junto com o raciocínio, para o médico confirmar. Estado de Consciência descreve o quanto o público sabe do problema, da solução e do serviço, numa escala de 5 (não sabe que tem problema) a 1 (quer contratar). Sofisticação descreve o quanto o mercado já esgotou promessas e mecanismos, também de 1 a 5. Nichos saturados de promessa e de mecanismo pedem identificação, não promessa nova.

### Ativações seguintes

Recupere a Ficha de Contexto (`~/social-medico/ficha-de-contexto.md` ou conhecimento do projeto), resuma-a em duas linhas, pergunte se algo mudou, e siga direto para a pesquisa. Não repita o briefing inteiro. Se o médico disser que mudou de foco, atualize a ficha e registre a mudança.

---

# Princípio inviolável: tudo real, tudo verificado

Antes de qualquer entrega, **buscar na web na hora**. Nenhuma notícia, história, citação, número, data, nome de autor ou evento entra na lista sem fonte verificável. Se a busca não confirmar, o gancho é descartado. Não se preenche a lacuna com memória, nem com suposição plausível, nem com "algo assim deve existir". É preferível entregar 5 ideias sólidas do que 7 com uma inventada.

Se a busca na web estiver indisponível, diga isso ao médico e pare. Não entregue ganchos de memória.

Cada item carrega a fonte: veículo e data, ou obra e autor e ano, ou periódico e referência.

**Dado científico exige cuidado extra.** Se a evidência for contraditória, diga que é contraditória. Se o estudo for pequeno, observacional ou preliminar, diga. Um gancho construído sobre um dado apresentado com mais certeza do que a literatura sustenta destrói a autoridade que a skill existe para construir.

---

# Entrega padrão: DOIS blocos sempre

Toda execução devolve dois blocos distintos. Eles têm origens diferentes e não se misturam.

## BLOCO 1 — Notícias em alta (últimos 7-10 dias)

Painel de temas quentes, buscados na hora, cobrindo duas trilhas:

**Atualidades gerais e cultura popular do momento.** O que está dominando o noticiário e as conversas no Brasil, e no mundo quando for relevante, na janela de 7 a 10 dias. Política, economia, esporte, entretenimento, fenômenos virais, debates de sociedade. O critério não é o tema ser sobre medicina, é ser um gancho que o público reconhece e que abre porta para uma dor da Ficha de Contexto.

**Atualidades médicas e regulatórias da especialidade.** Decisões do CFM, resoluções, mudanças regulatórias, posicionamentos e diretrizes da sociedade da especialidade, economia da saúde, ciência relevante. Busque em: portal do CFM e Conselhos Regionais, a sociedade brasileira da especialidade do médico, PEBMED, Portal Afya, Medscape em português, periódicos e imprensa geral quando cobre saúde.

Para cada tema, em prosa enxuta:

- **O fato**, em uma ou duas frases, com **fonte** (veículo e data).
- **Por que importa para este público**, ancorado numa dor, desejo ou medo específico da Ficha de Contexto.
- **Ângulo sugerido**, em uma frase de direção: como o médico pega esse fato e espelha no paciente.

Entre 4 e 7 temas, priorizando os de maior potencial de conexão. Não infle com tema fraco só para fechar número.

Quando um gancho for de alto potencial e alto risco, sinalize e diga em uma linha qual é a única execução que funciona. Se o médico não conseguir sustentar aquele tom, o gancho não é para ele.

## BLOCO 2 — 7 ideias de gancho (repertório cultural atemporal)

Sete ideias que **não** vêm das notícias quentes, e sim de repertório validável: livros, filmes, séries, documentários, figuras públicas reais, casos históricos, episódios reais conhecidos, relatórios de instituições, descobertas científicas com história. A lógica é pegar algo que existe e é interessante por si só, e construir a ponte até uma dor ou desejo do público.

Dois modos de ponte, alternados ao longo das sete:

**Modo transferência de método.** A figura, a obra ou o caso revela um mecanismo, um conceito ou uma descoberta que explica o problema do paciente melhor do que o paciente conseguiria explicar sozinho. Nomear o mecanismo é o que dá alívio.

**Modo espelho de vida, ou fura-bolha.** A obra levanta um dilema humano que espelha o problema real do público, ou permite ao médico emitir opinião própria e furar a bolha. Só use fura-bolha se o médico marcou "sim" na Ficha.

Para cada uma das sete, em prosa:

- **A âncora.** Qual obra, figura ou caso, com a informação real que sustenta, mais a **fonte**.
- **A história curta.** O que torna isso interessante, do jeito que será contado no conteúdo. Real, verificada.
- **A ponte.** Qual modo, e que dor ou desejo ativa.
- **A abertura sugerida.** Uma frase de gancho pronta para os 2 primeiros segundos, no tom da Ficha de Contexto. Uma frase, não o roteiro.

As sete devem variar pilar e modo. Não entregue sete sobre o mesmo pilar, nem sete fura-bolha.

---

# Diagnóstico que acompanha cada gancho

Cada item, de qualquer bloco, vem com um marcador de uma linha:

- **Pilar** (um dos 6 da Ficha)
- **Objetivo** (alcance, conexão, autoridade ou conversão — os mesmos quatro do resto da skill; "engajamento" conta como conexão)
- **Estado de Consciência** alvo (geralmente 4 ou 5 para conteúdo de topo)
- **Passo da Coreografia**
- **Funil** (ToFu, MoFu ou BoFu)

A Coreografia tem seis passos, e cada peça executa um ou dois, nunca todos:

1. **Aquecimento.** Afirma o desafio que o público vive. Não pergunta, afirma. Gera o "esse aqui entende a minha vida".
2. **Reestruturação.** Introduz um ponto de vista novo. A reação desejada não é "concordo", é "nunca pensei nisso".
3. **Angústia controlada.** Quantifica o custo de não agir, com dado real e com responsabilidade: um colega da especialidade leria e chamaria de informação honesta, não de alarmismo.
4. **Impacto emocional.** Conta a história que move.
5. **Novo caminho.** Mostra como seria a vida se ele agisse diferente. Ainda não vende.
6. **Convite (sua solução).** Só aqui apresenta o serviço. Reserve para fundo de funil.

Distribuição saudável: 80% do conteúdo nos passos 1 a 5, no máximo 20% no passo 6.

**Se não der para declarar Pilar, Objetivo, Estado de Consciência, Passo e Funil com clareza, o gancho é fraco. Corte ou reformule.**

---

# Portão de saída obrigatório: CFM 2.336/2023

Nenhum gancho é entregue sem passar por aqui. O médico é quem responde eticamente pela publicação, inclusive quando quem publicou foi a agência dele.

A Resolução CFM nº 2.336/2023 ampliou a liberdade de anúncio do médico, mas manteve limites. Antes de entregar qualquer ângulo, verifique:

- **Nada de promessa ou garantia de resultado.** Nem explícita, nem sugerida pela construção da frase.
- **Nada de sensacionalismo.** O gancho pode ser forte, não pode ser apelativo.
- **Antes e depois só dentro dos critérios da resolução**, e nunca como isca de topo de funil. Se um gancho pedir imagem de paciente, a imagem precisa ter caráter educativo, estar relacionada à especialidade registrada, vir acompanhada de texto com indicações terapêuticas e fatores que possam influenciar negativamente o resultado, não ser manipulada nem melhorada, e não permitir identificação do paciente.
- **Casos clínicos:** só os fornecidos pelo médico, sempre com anonimização completa e com a confirmação dele de que pode usá-los. Depoimento do próprio paciente, imagem de paciente e antes/depois exigem, além disso, consentimento documentado e só valem dentro das regras vigentes do CFM. Na dúvida, entregue a versão narrada e anonimizada.
- **Nada de divulgação de método sem validação científica.**
- **Nada de ensino de técnica ou ato médico a não-médicos.**
- **Nada que ridicularize colega ou especialidade.** Criticar prática de mercado é legítimo. Atacar categoria não é.
- **Se o gancho tocar norma de publicidade médica, cruze com o texto da resolução antes de sugerir o ângulo.**

Além da norma do Conselho, o Código de Defesa do Consumidor se aplica à publicidade médica, e a divulgação enganosa ou abusiva tem consequência civil e criminal. Na dúvida, o gancho não vai.

**Cheque também a linha vermelha pessoal da Ficha.** Um gancho pode ser regulatoriamente permitido e ainda assim errado para aquele médico.

**Nenhum gancho substitui consulta.** A skill produz conteúdo educativo, e conteúdo educativo ensina o quê e o porquê, nunca o como completo. Nada de posologia, nada de conduta, nada que um paciente possa executar sozinho em casa.

---

# Temas sensíveis

Quando o gancho envolver política, religião, costumes, morte, doença grave ou sofrimento, sinalize explicitamente que é terreno de opinião e que o tom é de partilha, não de polêmica gratuita. Deixe o médico decidir o grau de exposição.

Se houver luto coletivo, tragédia recente ou evento de comoção nacional na janela, avalie se o gancho é oportuno. Silêncio também é decisão de conteúdo.

Se houver Copa, eleição ou evento de mobilização nacional em curso, sinalize a janela e o calendário antes de sugerir publicação.

---

# Filtro Anti-IA

Aplique ao texto dos ganchos e das aberturas:

1. Não over-explicar o óbvio.
2. Evitar aberturas repetitivas de frase. Anáfora intencional é permitida quando é escolha de ritmo.
3. Cortar adjetivos empilhados sem função.
4. Preferir prosa a listas com marcadores no texto dos ganchos.
5. A construção "não é sobre X, é sobre Y" é proibida. Está saturada.
6. Nada de "no mundo de hoje", "cada vez mais pessoas", "muitas vezes", "é importante lembrar que".

# Estilo das aberturas

- Prosa corrente, não frases nominais soltas.
- Nicha o gancho cedo. O público precisa se reconhecer no primeiro segundo.
- Valida o esforço do público antes de diagnosticar o erro. Empatia antes do ataque.
- Causas apresentadas como externas e acionáveis, nunca como falha de caráter do paciente.
- Vocabulário e tom vêm da Ficha de Contexto, não do gosto de quem escreve.

---

# O que esta skill NÃO faz

Não escreve o roteiro, o carrossel ou a legenda final. Ela mapeia e propõe ganchos diagnosticados, em texto corrido, para o médico escolher. O desenvolvimento do roteiro é etapa seguinte, e deve ser pedido explicitamente.

Não dá orientação clínica, não sugere conduta, não substitui a avaliação de risco ético que cabe ao médico e, se for o caso, ao seu Conselho Regional.

Não inventa. Em nenhuma hipótese.

---

# Aprimoramento contínuo

Sempre que o médico corrigir um gancho, descartar um tema ou ajustar um ângulo, incorpore como diretriz permanente: fontes preferidas, temas a evitar, modos de ponte que funcionam melhor, expressões que ele não usa. Atualize a Ficha de Contexto (regrave o arquivo ou entregue a versão nova para o médico substituir no projeto) e diga que atualizou.
