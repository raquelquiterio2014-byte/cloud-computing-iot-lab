# Final Integrative Cloud Project — 2978

IoT telemetry, idempotent messaging, anomaly detection and REST availability.

## Architecture and scope

The local/CI end-to-end path is simulator → RabbitMQ durable queue →
consumer (validation and SQLite transaction before ACK) → SQLite → Flask/Gunicorn REST.
Invalid events are rejected without requeue and routed to the dead-letter queue.
The named volume preserves data during the lifetime of the stack. The demonstration
script isolates each execution in a separate Compose project, exports its database and
logs, and removes only its own demonstration containers and volumes afterwards.

The public Render deployment is a **read-only snapshot API** built with the actual
processed SQLite database in the image. The repository database is the verified final-run snapshot exported by GitHub Actions
run 52338635804 (commit 85c84dc64cbd6b7d2e115e4e7cf4770871006448), with five
unique simulated events. The original Lab 4.6 database remains unchanged in its own
module. Redeploy and compare the public JSON to the integration-run summary. The free Render instance is not a persistent broker or a
continuous cloud ingestion service. This distinction must be stated in the report.

The API is stateless: no client-session state; shared data comes from SQLite. POST
/validacao validates a payload without modifying the database or broker. This makes
the HTTP 200/400 contract available even in the snapshot deployment.

## Batch and streaming

- Streaming-style message processing: consume queued individual events (the lab
  worker drains a finite queue, not a long-running production stream).
- Batch: synthetic baseline training (256 observations, seeded Isolation Forest,
  assumed typical temperature around 27°C and humidity around 60%), persisted-data
  summary and anomaly inference. The model is deterministically trained lazily in the
  API worker and reused in memory; it is not calibrated for a real plant.
- SQLite is suitable for the isolated single-writer lab and read-only snapshot.
  Production would require an externally durable database and broker; no claim of
  production-grade availability. Threshold alert >38°C is separate from ML anomaly.

## Local execution
Run from this folder in Cloud Shell or another Docker-enabled environment:

```bash
bash executar_lab.sh
```

The script creates a random temporary broker password in memory (not in source or
evidence), builds image iot-final-2978:1.0.0, starts Compose with a localhost-bound
API, simulates seven events, publishes, consumes, checks queue sizes, tests HTTP
200/400, non-root execution, and exports a snapshot plus raw execution outputs to
evidencias_2978/execucao-*/. Port 8298 must be free. No credentials should be shared.
Inspect logs; archive the folder, excluding any secrets. Each run starts from zero.

## Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v test_pipeline.py test_core.py
```

CI preserves the previous API job and adds final project tests and the Docker Compose
integration. Download the artifact from the successful GitHub Actions run.

## Endpoints

| Method | Path | Response |
|---|---|---|
| GET | /health | 200 if SQLite is readable, 503 otherwise |
| GET | /resumo | 200, aggregate of unique valid events |
| GET | /eventos | 200, valid stored events |
| POST | /validacao | 200 with valid event, 400 for invalid JSON or schema |
| GET | /anomalias | 200, Isolation Forest inference from stored events |

All responses carry X-Student-ID: 2978.

## Public deployment

Render Web Service, Docker runtime, branch main, root directory
Modulo_07_Projeto_Final_Integrador, Dockerfile ./Dockerfile, /health health check.
Select the free instance if available. The application binds PORT on 0.0.0.0
with an unprivileged user. The bundled dataset is the verified final integration snapshot from run 52338635804. Keep the Lab 4.6 service separate unless
explicitly choosing to reuse it. Do not send broker credentials to Render.
For assessment, save the unmodified public response with curl and record the real URL.
Free-tier inactivity and usage limits apply; verify current provider terms before
deployment. Local Docker requires no additional cloud service; free-tier hosting
is a target rather than a guaranteed zero bill. No managed database is provisioned.

## CI negative control

Use a separate branch to make one expected HTTP assertion deliberately incorrect.
Record the actual failed run, revert the assertion, record green, and do not merge
the broken commit into main. This is a controlled test, not an actual production failure.
