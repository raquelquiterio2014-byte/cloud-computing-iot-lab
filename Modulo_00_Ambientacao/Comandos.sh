#!/usr/bin/env bash
# Comandos de verificação; não altera a configuração.
pwd
ls -la
python3 --version
docker --version
git --version
git config --global user.name
# Verificação do e-mail sem exibi-lo
if git config --global user.email >/dev/null; then echo 'E-mail configurado'; fi
