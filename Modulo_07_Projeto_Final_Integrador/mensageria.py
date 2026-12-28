import os
import pika

FILA_TELEMETRIA = "iot-telemetria-2978"
FILA_DLQ = "iot-dlq-2978"


def conectar():
    return pika.BlockingConnection(
        pika.ConnectionParameters(
            host=os.environ.get("RABBITMQ_HOST", "127.0.0.1"),
            port=5672,
            credentials=pika.PlainCredentials(
                os.environ["RABBITMQ_USER"],
                os.environ["RABBITMQ_PASSWORD"]
            ),
            connection_attempts=15, retry_delay=2, heartbeat=60
        )
    )


def configurar_filas(canal):
    canal.queue_declare(
        queue=FILA_DLQ,
        durable=True
    )

    canal.queue_declare(
        queue=FILA_TELEMETRIA,
        durable=True,
        arguments={
            "x-dead-letter-exchange": "",
            "x-dead-letter-routing-key": FILA_DLQ
        }
    )


if __name__ == "__main__":
    conexao = conectar()
    try:
        canal = conexao.channel()
        configurar_filas(canal)

        print("Aluno: 2978")
        print("Fila de telemetria:", FILA_TELEMETRIA)
        print("Dead-Letter Queue:", FILA_DLQ)
        print("Filas configuradas com sucesso")
    finally:
        conexao.close()
