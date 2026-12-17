# Module 4 - Docker and Registries

## Lab 3 - API Containerization

Cloud Computing - IoT Lab.

### Technologies

Python 3.12, Flask, Docker and Google Cloud Shell.

The REST API provides a health endpoint and an in-memory item upsert endpoint. The Dockerfile uses a slim Python base image, dependency layer caching and a non-root user. The Docker ignore file excludes unnecessary files from the build context.

### Build

```bash
docker build -t minha-app-cloud:2978-v1 .
```

### Run

```bash
docker run -d --name api-2978 -p 127.0.0.1:8080:8080 minha-app-cloud:2978-v1
```

### Validation

```bash
docker history --no-trunc minha-app-cloud:2978-v1
docker exec api-2978 curl http://localhost:8080/health
docker exec api-2978 whoami
docker exec api-2978 id
```

### Previously observed lab results

- Docker build: successful (19.6 seconds)
- Image disk usage: 203 MB; content size: 50 MB
- Health response: `{"aluno_id":"aluno-2978","status":"ok"}`
- Container user: `appuser` (UID 999)
- Non-root execution: confirmed

These results refer to the original Google Cloud Shell lab run. The Flask development server is used for educational purposes, not production deployment.
