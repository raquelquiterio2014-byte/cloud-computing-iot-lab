FROM python:3.12-slim
LABEL aluno_id="2978" version="1.0.0"
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8080
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --uid 10001 --create-home --shell /usr/sbin/nologin appuser \
    && mkdir /data && touch /data/.keep && chown -R appuser:appuser /data
COPY --chown=appuser:appuser app.py banco.py consumidor.py produtor.py mensageria.py simulador_iot.py inteligencia_artificial.py telemetria_2978.db ./
USER appuser
EXPOSE 8080
CMD ["sh", "-c", "exec gunicorn --workers 1 --threads 2 --bind 0.0.0.0:${PORT:-8080} app:app"]
