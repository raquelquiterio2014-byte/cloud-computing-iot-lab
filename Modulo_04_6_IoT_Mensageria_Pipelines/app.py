import os
import sqlite3
from flask import Flask, jsonify

from banco import BANCO

app = Flask(__name__)


@app.get("/")
def inicio():
    return jsonify({
        "projeto": "IoT Messaging and Pipelines",
        "aluno_id": "2978",
        "modulo": "4.6",
        "endpoints": [
            "/health",
            "/resumo",
            "/eventos"
        ]
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "aluno_id": "2978"
    })


@app.get("/resumo")
def resumo():
    with sqlite3.connect(BANCO) as conexao:
        resultado = conexao.execute("""
            SELECT
                COUNT(*),
                AVG(temperatura_c),
                MIN(temperatura_c),
                MAX(temperatura_c),
                AVG(umidade_pct),
                COALESCE(SUM(
                    CASE WHEN temperatura_c > 38
                    THEN 1 ELSE 0 END
                ), 0)
            FROM telemetria
        """).fetchone()

    total, media, minima, maxima, umidade, alertas = resultado

    return jsonify({
        "aluno_id": "2978",
        "device_id": "sensor-2978",
        "total_eventos_validos": total,
        "temperatura_media_c": round(media, 2) if total else None,
        "temperatura_minima_c": minima,
        "temperatura_maxima_c": maxima,
        "umidade_media_pct": round(umidade, 2) if total else None,
        "alertas_temperatura": alertas,
        "limite_alerta_c": 38,
        "origem_dados": "simulados"
    })


@app.get("/eventos")
def eventos():
    with sqlite3.connect(BANCO) as conexao:
        conexao.row_factory = sqlite3.Row

        registros = conexao.execute("""
            SELECT *
            FROM telemetria
            ORDER BY timestamp
        """).fetchall()

    return jsonify({
        "aluno_id": "2978",
        "total": len(registros),
        "eventos": [dict(registro) for registro in registros]
    })


@app.after_request
def adicionar_identificacao(resposta):
    resposta.headers["X-Student-ID"] = "2978"
    return resposta


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", 8080)),
        debug=False
    )
