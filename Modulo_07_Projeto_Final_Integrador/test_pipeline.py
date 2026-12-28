import pytest
import uuid
from datetime import datetime, timezone

import banco
import app as api

from consumidor import validar_evento


@pytest.fixture
def evento():
    return {
        "event_id": str(uuid.uuid4()),
        "device_id": "sensor-2978",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": 40.0,
        "umidade_pct": 60.0
    }


@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    caminho = str(tmp_path / "teste_2978.db")

    monkeypatch.setattr(banco, "BANCO", caminho)
    monkeypatch.setattr(api, "BANCO", caminho)

    banco.inicializar_banco()

    return caminho


def test_evento_valido(evento):
    assert validar_evento(evento) is True


def test_temperatura_invalida(evento):
    evento["temperatura_c"] = "INVALIDO"
    assert validar_evento(evento) is False


def test_umidade_invalida(evento):
    evento["umidade_pct"] = 150
    assert validar_evento(evento) is False


def test_campo_ausente(evento):
    del evento["event_id"]
    assert validar_evento(evento) is False


def test_persistencia(banco_teste, evento):
    assert banco.salvar_evento(evento) is True
    assert banco.contar_eventos() == 1


def test_idempotencia(banco_teste, evento):
    assert banco.salvar_evento(evento) is True
    assert banco.salvar_evento(evento) is False
    assert banco.contar_eventos() == 1


def test_api_health(banco_teste):
    cliente = api.app.test_client()
    resposta = cliente.get("/health")

    assert resposta.status_code == 200
    assert resposta.get_json()["status"] == "ok"
    assert resposta.headers["X-Student-ID"] == "2978"


def test_api_resumo(banco_teste, evento):
    banco.salvar_evento(evento)

    cliente = api.app.test_client()
    resposta = cliente.get("/resumo")
    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert dados["total_eventos_validos"] == 1
    assert dados["temperatura_media_c"] == 40.0
    assert dados["umidade_media_pct"] == 60.0
    assert dados["alertas_temperatura"] == 1


def test_api_eventos(banco_teste, evento):
    banco.salvar_evento(evento)

    cliente = api.app.test_client()
    resposta = cliente.get("/eventos")
    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert dados["total"] == 1
    assert dados["eventos"][0]["event_id"] == evento["event_id"]


def test_api_banco_vazio(banco_teste):
    cliente = api.app.test_client()
    resposta = cliente.get("/resumo")
    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert dados["total_eventos_validos"] == 0
    assert dados["temperatura_media_c"] is None


def test_validacao_http_200(evento):
    r = api.app.test_client().post("/validacao", json=evento)
    assert r.status_code == 200
    assert r.get_json()["event_id"] == evento["event_id"]


def test_validacao_http_400(evento):
    evento["temperatura_c"] = "INVALIDO"
    r = api.app.test_client().post("/validacao", json=evento)
    assert r.status_code == 400
    assert r.headers["X-Student-ID"] == "2978"


def test_anomalias(banco_teste, evento):
    banco.salvar_evento(evento)
    r = api.app.test_client().get("/anomalias")
    assert r.status_code == 200
    assert r.get_json()["modelo"]["algoritmo"] == "IsolationForest"
    assert r.get_json()["total"] == 1


def test_health_database_indisponivel(tmp_path, monkeypatch):
    monkeypatch.setattr(api, "BANCO", str(tmp_path / "missing.db"))
    assert api.app.test_client().get("/health").status_code == 503
