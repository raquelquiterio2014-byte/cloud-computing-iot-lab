FROM python:3.12-slim

LABEL aluno_id="2978"
LABEL description="IoT Messaging and Pipelines - Lab 4.6"

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home appuser

COPY --chown=appuser:appuser app.py banco.py telemetria_2978.db ./

USER appuser

EXPOSE 8080

CMD ["sh", "-c", "exec gunicorn --workers 2 --bind 0.0.0.0:${PORT:-8080} app:app"]
