import json
import time
import uuid
import random
from datetime import datetime, timezone

DEVICE_ID = "sensor-2978"


def gerar_evento():
    return {
        "event_id": str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": round(random.uniform(18.0, 42.0), 2),
        "umidade_pct": round(random.uniform(30.0, 85.0), 1)
    }


def gerar_lote():
    eventos = [gerar_evento() for _ in range(5)]

    # Evento duplicado
    eventos.append(eventos[0].copy())

    # Evento invalido
    invalido = gerar_evento()
    invalido["temperatura_c"] = "INVALIDO"
    eventos.append(invalido)

    return eventos


if __name__ == "__main__":
    for evento in gerar_lote():
        print(json.dumps(evento), flush=True)
        time.sleep(1)
