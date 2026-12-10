# Módulo 2 — API REST no Cloud Shell (Lab 1)

Identificador: aluno-2978.

Execução realizada em 10/12/2026 no Cloud Shell, com Python 3.12.3 e Flask 3.1.3.

## Resultados observados

- GET /health: HTTP 200, identificador aluno-2978.
- PUT /itens/1 com nome: HTTP 200 (status confirmado).
- PUT /itens/1 sem nome: HTTP 400, mensagem de campo obrigatório.

As evidências brutas originais foram gravadas no Cloud Shell em Evidencias_Lab1_2978.txt (1882 bytes), para entrega no Moodle. Não foram reconstruídas neste repositório.

## Observabilidade

HTTP 400 distingue requisições inválidas de operações bem-sucedidas. Isso permite classificar erros nas métricas e nos logs, identificar problemas do cliente e evitar que falhas sejam mascaradas como sucesso.

## Execução local

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

O servidor é de desenvolvimento. O armazenamento em memória não é persistente nem compartilhado entre instâncias.
