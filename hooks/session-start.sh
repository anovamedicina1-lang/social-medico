#!/usr/bin/env bash
# Social Médico: ao abrir uma conversa, diz ao Claude se a Ficha de Posicionamento
# do médico já existe. Se não existe, o Claude abre o formulário da Ficha.
FICHA="$HOME/social-medico/ficha-de-posicionamento.md"

if [ -s "$FICHA" ]; then
  MSG="[Social Médico] A skill social-medico está ATIVADA. A Ficha de Posicionamento do médico está em $FICHA. Sempre que o médico pedir qualquer coisa de marketing, conteúdo, redes sociais ou pacientes, use a skill social-medico e leia essa Ficha antes de responder. Se ele pedir para mudar alguma informação dele, reabra o formulário já preenchido, seguindo a seção ATIVAÇÃO E ALTERAÇÃO PELO FORMULÁRIO da skill. Não refaça a ativação."
else
  MSG="[Social Médico] A skill social-medico foi instalada mas ainda NÃO foi ativada: não existe Ficha de Posicionamento em $FICHA. Antes de tudo, confira se existe uma ficha-de-posicionamento.md na pasta de trabalho atual; se existir, copie para $FICHA e use-a, sem entrevista. Se não existir, na sua primeira resposta desta conversa, use a skill social-medico: apresente-se em duas linhas como o diretor de marketing pessoal do médico e abra o formulário da Ficha no navegador, seguindo a seção ATIVAÇÃO E ALTERAÇÃO PELO FORMULÁRIO da skill. Se a primeira mensagem do usuário for sobre um assunto que não tem nada a ver com marketing, responda a ela primeiro e, no final, ofereça abrir o formulário."
fi

python3 - "$MSG" <<'PY' 2>/dev/null || printf '%s\n' "$MSG"
import json, sys
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": sys.argv[1]}}, ensure_ascii=False))
PY
exit 0
