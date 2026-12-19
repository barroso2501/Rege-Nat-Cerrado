"""
f3_26_comparar_tentativa2.py — Rege-Nat-Cerrado, Fase 3, tentativa 2 (candidatos D e G)

O QUE FAZ (D15; regras de docs/plano_etapa3_detector.md, as mesmas da tentativa 1)
    1. Rótulo de projeto e variáveis de A: iguais à tentativa 1 (reusa
       calcular_variaveis de f2_23_comparar_detectores.py).
    2. Variáveis de D: D1, D2_t3, D3 (results/fase3/tentativa2/variaveis_embeddings.csv).
       Faltantes (protótipo insuficiente) → mediana + indicador de faltante.
    3. Candidatos: D = [D1, D2_t3, D3]; G = D + A.
    4. Mesma validação cruzada espacial (blocos de 1°, 5 grupos, 20 repetições, mesma
       semente), mesma métrica (precisão no limiar com sensibilidade ≥ 50%), mesmas
       sensibilidades.
    5. Escolha: maior precisão; fica D se G não superar D em ≥ 3 p.p. Teste de viabilidade
       (≥ 80%) só para o escolhido da tentativa 2.
    6. Relatório lado a lado com A, B e C da tentativa 1
       (results/fase2_rotulo/etapa3/detector_comparacao.json).

COMO RODAR (da raiz do repositório)
    python src/python/f3_26_comparar_tentativa2.py results/f1/por_ponto

O QUE PODE QUEBRAR E COMO PERCEBER
    - Rode antes o f3_25 (gera variaveis_embeddings.csv).
    - Requer numpy, pandas e scikit-learn.
"""

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.preprocessing import StandardScaler

spec = importlib.util.spec_from_file_location("t1", "src/python/f2_23_comparar_detectores.py")
t1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t1)

EMB = Path("results/fase3/tentativa2/variaveis_embeddings.csv")
T1_JSON = Path("results/fase2_rotulo/etapa3/detector_comparacao.json")
SAIDA = Path("results/fase3/tentativa2")
VARS_D = ["D1", "D2_t3", "D3"]
CANDIDATOS = {"D": VARS_D, "G": VARS_D + t1.VARS_A}
COM_INDICADOR = {"idade_t1", "vigor_pre", "biomassa_pre", "D2_t3", "D3"}


def matriz(df, variaveis, medianas=None):
    X = df[variaveis].copy()
    med = medianas if medianas is not None else X.median()
    for v in variaveis:
        if v in COM_INDICADOR:
            X[v + "_falta"] = X[v].isna().astype(float)
        X[v] = X[v].fillna(med[v])
    return X, med


t1.matriz = matriz          # a validação cruzada da tentativa 1 passa a usar este tratamento de faltantes


def main(pasta):
    priv = Path(pasta)
    p1 = pd.read_csv(priv / "p1_pontos_com_estrato.csv", dtype={"categoria": str})
    e2 = pd.read_csv(t1.ETAPA2, dtype=str)[["codigo", "categoria_final", "alta_res_janela"]]
    base = p1[["codigo", "lon", "lat", "ano_referencia_t", "estrato", "categoria"]].merge(e2, on="codigo", how="left")
    base["ano_referencia_t"] = base["ano_referencia_t"].astype(int)
    base = base.merge(t1.calcular_variaveis(base), on="codigo").merge(
        pd.read_csv(EMB)[["codigo"] + VARS_D], on="codigo")

    def rotulo(r, so_adens=False):
        if r["categoria"] != "1":
            return 0
        cf = r["categoria_final"]
        if cf == "indet" or pd.isna(cf):
            return np.nan
        return 1 if cf in (("1a_adens",) if so_adens else ("1a_adens", "1a_herb")) else 0

    base["y"] = base.apply(rotulo, axis=1)
    base["y_adens"] = base.apply(lambda r: rotulo(r, True), axis=1)
    cenarios = {
        "principal (E)": base[(base.estrato == "E") & base.y.notna()],
        "sens: só 1a_adens (E)": base[(base.estrato == "E") & base.y_adens.notna()].assign(y=lambda d: d.y_adens),
        "sens: E + P": base[base.estrato.isin(["E", "P"]) & base.y.notna()],
        "sens: sem os pontos sem alta resolução (E)": base[(base.estrato == "E") & base.y.notna() & (base.alta_res_janela != "não")],
    }
    res = {}
    for nome, df in cenarios.items():
        df = df.copy()
        df["y"] = df["y"].astype(int)
        res[nome] = {c: t1.cv(df, v, t1.SEMENTE) for c, v in CANDIDATOS.items()}

    p = res["principal (E)"]
    escolhido = "G" if p["G"]["precisao_media"] - p["D"]["precisao_media"] >= t1.MARGEM_SIMPLES else "D"
    viavel = p[escolhido]["precisao_media"] >= t1.LIMIAR_VIAB
    ant = json.loads(T1_JSON.read_text(encoding="utf-8"))["resultados"]

    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "tentativa2_comparacao.json").write_text(json.dumps({"resultados": res, "escolhido": escolhido,
                                                                 "viavel": bool(viavel)}, indent=2, ensure_ascii=False), encoding="utf-8")
    f = lambda x: f"{100*x:.1f}%"
    L = ["# Fase 3 — Tentativa 2 (embeddings): comparação", "",
         "Gerado por `src/python/f3_26_comparar_tentativa2.py`. Mesmas regras da tentativa 1. A, B e C vêm da tentativa 1.", ""]
    for nome in res:
        n, prev = res[nome]["D"]["n"], res[nome]["D"]["prevalencia"]
        L += [f"## {nome} — n = {n}, prevalência (nulo) = {f(prev)}", "",
              "| Tentativa | Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |", "|---|---|---|---|---|"]
        for c in "ABC":
            v = ant[nome][c]
            L.append(f"| 1 | {c} | {f(v['precisao_media'])} ({f(v['precisao_p05_p95'][0])}–{f(v['precisao_p05_p95'][1])}) | {v['auc_pr_media']:.3f} | {f(v['aceitos_media'])} |")
        for c in "DG":
            v = res[nome][c]
            L.append(f"| 2 | **{c}** | {f(v['precisao_media'])} ({f(v['precisao_p05_p95'][0])}–{f(v['precisao_p05_p95'][1])}) | {v['auc_pr_media']:.3f} | {f(v['aceitos_media'])} |")
        L.append("")
    L += [f"**Escolhido na tentativa 2:** {escolhido}.",
          f"**Teste de viabilidade (≥ 80%):** {'passa' if viavel else '**não passa**'} ({f(p[escolhido]['precisao_media'])}).",
          "", "Tentativas até aqui: 2. Candidatos comparados nos mesmos 484 eventos: 5 (A, B, C, D, G)."]
    (SAIDA / "tentativa2_comparacao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
