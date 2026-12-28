import json
import os
import pika

from mensageria import (
    conectar,
    configurar_filas,
    FILA_TELEMETRIA
)

ARQUIVO = os.environ.get("EVENTS_FILE", "evidencias_2978/simulacao_2978.txt")


def publicar_eventos():
    conexao = conectar()
    total = 0

    try:
        canal = conexao.channel()
        configurar_filas(canal)
        canal.confirm_delivery()

        print("Aluno: 2978")
        print("Inicio da publicacao")

        with open(ARQUIVO, encoding="utf-8") as arquivo:
            for linha in arquivo:
                evento = json.loads(linha)

                canal.basic_publish(
                    exchange="",
                    routing_key=FILA_TELEMETRIA,
                    body=linha.strip().encode("utf-8"),
                    mandatory=True,
                    properties=pika.BasicProperties(
                        delivery_mode=2,
                        content_type="application/json",
                        message_id=evento["event_id"]
                    )
                )

                total += 1

                print(
                    f"PUBLICADO | evento={total} | "
                    f"event_id={evento['event_id']} | "
                    f"device_id={evento['device_id']}"
                )

        print("Total de mensagens publicadas:", total)
        print("Publicacao concluida")

    finally:
        conexao.close()


if __name__ == "__main__":
    publicar_eventos()
