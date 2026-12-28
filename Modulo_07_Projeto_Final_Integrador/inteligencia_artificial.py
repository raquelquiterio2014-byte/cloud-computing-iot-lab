"""Deterministic unsupervised anomaly detection; only synthetic training data."""
from functools import lru_cache
import random
from sklearn.ensemble import IsolationForest

SEED = 2978
N_TRAIN = 256


def dados_treinamento():
    rng = random.Random(SEED)
    return [[rng.gauss(27, 2), rng.gauss(60, 7)] for _ in range(N_TRAIN)]


@lru_cache(maxsize=1)
def treinar():
    model = IsolationForest(n_estimators=100, contamination=0.05,
                            random_state=SEED, n_jobs=1)
    return model.fit(dados_treinamento())


def modelo_info():
    return {"algoritmo": "IsolationForest", "treino": "simulado",
            "amostras_treino": N_TRAIN, "seed": SEED,
            "contaminacao": 0.05, "features": ["temperatura_c", "umidade_pct"]}


def analisar(eventos):
    if not eventos:
        return []
    X = [[e["temperatura_c"], e["umidade_pct"]] for e in eventos]
    model = treinar()
    preds = model.predict(X)
    scores = model.decision_function(X)
    return [dict(e, anomalia=bool(p == -1), score=round(float(s), 6))
            for e, p, s in zip(eventos, preds, scores)]
