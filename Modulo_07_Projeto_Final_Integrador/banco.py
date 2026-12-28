import os
import sqlite3

BANCO = os.environ.get("DATABASE_PATH", "telemetria_2978.db")


def conectar_banco():
    return sqlite3.connect(BANCO)


def inicializar_banco():
    with conectar_banco() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS telemetria (
                event_id TEXT PRIMARY KEY,
                device_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                temperatura_c REAL NOT NULL,
                umidade_pct REAL NOT NULL
            )
        """)


def salvar_evento(evento):
    with conectar_banco() as conexao:
        cursor = conexao.execute("""
            INSERT INTO telemetria (
                event_id,
                device_id,
                timestamp,
                temperatura_c,
                umidade_pct
            )
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(event_id) DO NOTHING
        """, (
            evento["event_id"],
            evento["device_id"],
            evento["timestamp"],
            evento["temperatura_c"],
            evento["umidade_pct"]
        ))

        inserido = cursor.rowcount == 1

    return inserido


def contar_eventos():
    with conectar_banco() as conexao:
        return conexao.execute(
            "SELECT COUNT(*) FROM telemetria"
        ).fetchone()[0]


if __name__ == "__main__":
    inicializar_banco()
    print("Aluno: 2978")
    print("Banco de dados inicializado")
    print("Total de registros:", contar_eventos())
