#!/usr/bin/env bash
# Run a fresh, isolated integration test; preserves earlier labs.
set -euo pipefail
cd "$(dirname "$0")"
export COMPOSE_PROJECT_NAME="iot-final-2978-$(date +%s)-$$"
export RABBITMQ_PASSWORD="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
OUT="evidencias_2978/execucao-$(date -u +%Y%m%dT%H%M%SZ)-$$"
mkdir -p "$OUT"
# This stack owns only its own isolated ephemeral volumes and containers.
cleanup() { docker compose --profile lab down -v >/dev/null 2>&1 || true; }
trap cleanup EXIT
docker compose --profile lab build api 2>&1 | tee "$OUT/build_2978.txt"
docker compose up -d --wait rabbitmq api 2>&1 | tee "$OUT/compose_2978.txt"
docker compose run --rm --no-deps -T pipeline sh -c 'python simulador_iot.py > /data/simulacao_2978.txt'
docker compose run --rm --no-deps -T pipeline cat /data/simulacao_2978.txt | tee "$OUT/simulacao_2978.txt"
docker compose run --rm --no-deps -T pipeline python -u produtor.py 2>&1 | tee "$OUT/ingestao_2978.txt"
docker compose run --rm --no-deps -T pipeline python -u consumidor.py 2>&1 | tee "$OUT/processamento_2978.txt"
docker compose exec -T rabbitmq rabbitmqctl list_queues name messages durable 2>&1 | tee "$OUT/filas_2978.txt"
docker history iot-final-2978:1.0.0 | tee "$OUT/docker_history_2978.txt"
docker compose exec -T api whoami | tee "$OUT/whoami_2978.txt"
docker compose exec -T api id | tee "$OUT/id_2978.txt"
BASE=http://127.0.0.1:8298
curl -fsS -v "$BASE/health" 2>&1 | tee "$OUT/curl_health_2978.txt"
head -n 1 "$OUT/simulacao_2978.txt" > "$OUT/entrada_valida_2978.json"
tail -n 1 "$OUT/simulacao_2978.txt" > "$OUT/entrada_invalida_2978.json"
curl -sS -v -H 'Content-Type: application/json' --data-binary @"$OUT/entrada_valida_2978.json" -w '\nHTTP_STATUS:%{http_code}\n' "$BASE/validacao" 2>&1 | tee "$OUT/curl_200_2978.txt"
curl -sS -v -H 'Content-Type: application/json' --data-binary @"$OUT/entrada_invalida_2978.json" -w '\nHTTP_STATUS:%{http_code}\n' "$BASE/validacao" 2>&1 | tee "$OUT/curl_400_2978.txt"
curl -fsS "$BASE/resumo" | tee "$OUT/resposta_api_local_2978.json"
curl -fsS "$BASE/anomalias" | tee "$OUT/anomalias_2978.json"
docker compose exec -T api python -c 'import sqlite3; s=sqlite3.connect("/data/telemetria_2978.db"); t=sqlite3.connect("/tmp/snapshot_2978.db"); s.backup(t); t.close(); s.close()'
docker compose cp api:/tmp/snapshot_2978.db "$OUT/telemetria_2978.db"
python3 - "$OUT" <<'PY'
import json, pathlib, sqlite3, sys
p = pathlib.Path(sys.argv[1])
read = lambda n: (p/n).read_text()
assert "HTTP_STATUS:200" in read("curl_200_2978.txt")
assert "HTTP_STATUS:400" in read("curl_400_2978.txt")
assert "contagem_antes=5 | contagem_depois=5 | ACK" in read("processamento_2978.txt")
assert "Eventos invalidos: 1" in read("processamento_2978.txt")
filas = {r.split()[0]: r.split()[1] for r in read("filas_2978.txt").splitlines()
         if r.startswith(("iot-telemetria-2978", "iot-dlq-2978"))}
assert filas == {"iot-telemetria-2978": "0", "iot-dlq-2978": "1"}, filas
assert read("whoami_2978.txt").strip() == "appuser"
assert json.loads(read("resposta_api_local_2978.json"))["total_eventos_validos"] == 5
assert json.loads(read("anomalias_2978.json"))["total"] == 5
with sqlite3.connect(p/"telemetria_2978.db") as c:
    assert c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert c.execute("SELECT count(*), count(distinct event_id) FROM telemetria").fetchone() == (5, 5)
print("2978: integração validada — 200/400, 5 eventos, duplicado, DLQ, usuário não-root e IA.")
PY
echo "Evidencias preservadas em $OUT"
