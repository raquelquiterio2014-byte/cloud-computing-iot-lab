import json
import math
import sqlite3
import uuid
from datetime import datetime

from mensageria import (
    conectar,
    configurar_filas,
    FILA_TELEMETRIA
)

from banco import (
    inicializar_banco,
    salvar_evento,
    contar_eventos
)


def validar_evento(evento):
    if not isinstance(evento, dict):
        return False

    campos = [
        "event_id",
        "device_id",
        "timestamp",
        "temperatura_c",
        "umidade_pct"
    ]

    if not all(campo in evento for campo in campos):
        return False

    try:
        uuid.UUID(evento["event_id"])
        data = datetime.fromisoformat(evento["timestamp"])

        if data.tzinfo is None:
            return False

    except (ValueError, TypeError, AttributeError):
        return False

    if evento["device_id"] != "sensor-2978":
        return False

    temperatura = evento["temperatura_c"]
    umidade = evento["umidade_pct"]

    if type(temperatura) not in (int, float):
        return False

    if type(umidade) not in (int, float):
        return False

    if not math.isfinite(temperatura):
        return False

    if not math.isfinite(umidade):
        return False

    if not 0 <= umidade <= 100:
        return False

    return True


def consumir():
    inicializar_banco()

    validos = 0
    duplicados = 0
    invalidos = 0

    conexao = conectar()

    try:
        canal = conexao.channel()
        configurar_filas(canal)

        print("Aluno: 2978")
        print("Inicio do processamento")
        print("Contagem inicial:", contar_eventos())

        while True:
            metodo, propriedades, corpo = canal.basic_get(
                queue=FILA_TELEMETRIA,
                auto_ack=False
            )

            if metodo is None:
                break

            try:
                evento = json.loads(corpo)
            except (ValueError, UnicodeError):
                evento = None

            if not validar_evento(evento):
                canal.basic_nack(
                    delivery_tag=metodo.delivery_tag,
                    requeue=False
                )

                invalidos += 1

                print(
                    "INVALIDO | Rejeitado para DLQ | "
                    f"event_id={propriedades.message_id}"
                )

                continue

            antes = contar_eventos()

            try:
                inserido = salvar_evento(evento)
            except sqlite3.Error:
                canal.basic_nack(
                    delivery_tag=metodo.delivery_tag,
                    requeue=True
                )
                raise

            depois = contar_eventos()

            canal.basic_ack(
                delivery_tag=metodo.delivery_tag
            )

            if inserido:
                validos += 1

                print(
                    f"VALIDO | event_id={evento['event_id']} | "
                    f"contagem_antes={antes} | "
                    f"contagem_depois={depois} | ACK"
                )

            else:
                duplicados += 1

                print(
                    f"DUPLICADO | event_id={evento['event_id']} | "
                    f"contagem_antes={antes} | "
                    f"contagem_depois={depois} | ACK"
                )

        print("===== RESUMO FINAL =====")
        print("Eventos validos inseridos:", validos)
        print("Eventos duplicados:", duplicados)
        print("Eventos invalidos:", invalidos)
        print("Total persistido:", contar_eventos())
        print("Processamento concluido")

    finally:
        conexao.close()


if __name__ == "__main__":
    consumir()
