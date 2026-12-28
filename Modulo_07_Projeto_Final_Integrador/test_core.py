"""Independent core tests, executable with the Python standard test runner."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import banco
from simulador_iot import gerar_lote
from inteligencia_artificial import analisar, modelo_info


class CoreTests(unittest.TestCase):
    def test_simulation(self):
        eventos = gerar_lote()
        self.assertEqual(len(eventos), 7)
        self.assertEqual(eventos[0], eventos[5])
        self.assertEqual(eventos[6]["temperatura_c"], "INVALIDO")

    def test_idempotence(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(banco, "BANCO", str(Path(folder) / "test.db")):
                banco.inicializar_banco()
                evento = gerar_lote()[0]
                self.assertTrue(banco.salvar_evento(evento))
                self.assertFalse(banco.salvar_evento(evento))
                self.assertEqual(banco.contar_eventos(), 1)

    def test_model(self):
        result = analisar([{"temperatura_c": 27, "umidade_pct": 60},
                           {"temperatura_c": 80, "umidade_pct": 99}])
        self.assertFalse(result[0]["anomalia"])
        self.assertTrue(result[1]["anomalia"])
        self.assertEqual(modelo_info()["amostras_treino"], 256)
        self.assertEqual(analisar([]), [])
