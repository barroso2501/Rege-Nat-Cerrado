"""
f3_25_variaveis_embeddings.py — Rege-Nat-Cerrado, Fase 3, tentativa 2

O QUE FAZ (D15)
    Lê o CSV exportado pelo GEE 24 (vetores de 64 valores: eT_, eT3_, savT_, pasT_,
    savT3_, pasT3_) e calcula, por ponto:
      D1    = 1 − cos(eT, eT3)
      D2_t  = cos(eT,  savT)  − cos(eT,  pasT)
      D2_t3 = cos(eT3, savT3) − cos(eT3, pasT3)
      D3    = D2_t3 − D2_t
    Regra fixada antes: D2 e D3 só quando n_sav ≥ 20 e n_pas ≥ 20 pixels de 30 m no anel
    de 60 m a 2 km e os protótipos não estão vazios; caso contrário, ficam vazios.
    O cosseno é calculado com normalização explícita, porque a média dos pixels de 10 m
    e a mediana banda a banda não têm norma 1.

COMO RODAR (da raiz do repositório)
    python src/python/f3_25_variaveis_embeddings.py data/f3_gee/F3_24_embeddings.csv

O QUE PODE QUEBRAR E COMO PERCEBER
    - KeyError 'eT_A00': o CSV não tem as colunas esperadas (o script GEE mudou).
    - Requer numpy e pandas.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

SAIDA = Path("results/fase3/tentativa2/variaveis_embeddings.csv")
BANDAS = [f"A{i:02d}" for i in range(64)]
MIN_PIX = 20


def vetores(df, prefixo):
    return df[[prefixo + b for b in BANDAS]].to_numpy(dtype=float)


def cos(a, b):
    num = np.sum(a * b, axis=1)
    den = np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return num / den


def main(arq):
    df = pd.read_csv(arq)
    eT, eT3 = vetores(df, "eT_"), vetores(df, "eT3_")
    sT, pT, sT3, pT3 = (vetores(df, p) for p in ("savT_", "pasT_", "savT3_", "pasT3_"))
    ok = (df["n_sav"].fillna(0) >= MIN_PIX) & (df["n_pas"].fillna(0) >= MIN_PIX)
    out = pd.DataFrame({"codigo": df["codigo"], "t": df["t"], "n_sav": df["n_sav"], "n_pas": df["n_pas"]})
    out["D1"] = 1 - cos(eT, eT3)
    out["D2_t"] = np.where(ok, cos(eT, sT) - cos(eT, pT), np.nan)
    out["D2_t3"] = np.where(ok, cos(eT3, sT3) - cos(eT3, pT3), np.nan)
    out["D3"] = out["D2_t3"] - out["D2_t"]
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    out.sort_values("codigo").to_csv(SAIDA, index=False)
    print(out.describe().round(3).to_string())
    print(f"Pontos sem D2/D3 (protótipo insuficiente): {int(out['D2_t3'].isna().sum())} de {len(out)}")
    print("→", SAIDA)


if __name__ == "__main__":
    main(sys.argv[1])
