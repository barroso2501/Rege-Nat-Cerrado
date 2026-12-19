"""
f2_23_comparar_detectores.py — Rege-Nat-Cerrado, Fase 2, Etapa 3 (escolha do detector)

O QUE FAZ (regras aprovadas por Mario em 2026-12-18: docs/plano_etapa3_detector.md)
    1. Monta o rótulo de projeto (y) dos 750 pontos:
       y = 1 → categoria_final 1a (1a_adens ou 1a_herb) da Etapa 2;
       y = 0 → categoria 2, 3 ou 1c na Etapa 2, ou categoria ≠ 1 na P1;
       "indet" → fora.
    2. Calcula as variáveis de cada candidato, sempre em relação ao t do ponto:
       A (mapa):   idade da pastagem em t−1 (anos); vigor médio t−3..t−1; biomassa média
                   t−3..t−1; nº de anos com fogo MODIS em t−3..t+3 (até 2025).
                   Faltantes → mediana + indicador de faltante.
       B (imagem): ΔNDVI fim da seca = média(t+1..t+3) − média(t−3..t−1); ΔNDVI início
                   da seca; ΔNDTI início da seca; inclinação do NDVI do fim da seca, t−1..t+3.
       C:          A + B.
    3. Aplica os candidatos só aos EVENTOS (estrato E; P na sensibilidade), com regressão
       logística sobre variáveis padronizadas (sklearn, penalização L2 padrão, C = 1),
       sem seleção de variáveis.
    4. Validação cruzada espacial: blocos de 1° × 1° distribuídos em 5 grupos ao acaso,
       20 repetições (semente fixa). Em cada repetição, com as probabilidades fora da
       dobra: limiar = maior valor com sensibilidade ≥ 50%; precisão nesse limiar; AUC-PR.
    5. Escolhe pela regra aprovada: maior precisão média; se um candidato mais simples
       (A < B < C) ficar a menos de 3 p.p., fica o mais simples. Teste de viabilidade:
       precisão média ≥ 80%.
    6. Sensibilidades: y = 1 só para 1a_adens; incluir P; excluir os sem alta resolução.
    7. Escreve results/fase2_rotulo/etapa3/detector_comparacao.md e .json, e o modelo
       final do candidato escolhido (coeficientes, padronização, limiar) em
       detector_escolhido.json.

COMO RODAR (da raiz do repositório)
    python src/python/f2_23_comparar_detectores.py /mnt/user-data/outputs/f1_privado

O QUE PODE QUEBRAR E COMO PERCEBER
    - KeyError numa coluna AAAA: um CSV do GEE 20 não tem aquele ano.
    - Requer numpy, pandas e scikit-learn.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.preprocessing import StandardScaler

GEE = Path("data/f2_gee")
ETAPA2 = Path("results/fase2_rotulo/etapa2/etapa2_categoria_final.csv")
SAIDA = Path("results/fase2_rotulo/etapa3")
SEMENTE, N_REP, N_GRUPOS = 20261218, 20, 5
SENS_MIN, LIMIAR_VIAB, MARGEM_SIMPLES = 0.50, 0.80, 0.03

VARS_A = ["idade_t1", "vigor_pre", "biomassa_pre", "fogo_janela"]
VARS_B = ["dNDVI_fim", "dNDVI_ini", "dNDTI_ini", "incl_NDVI_fim"]
CANDIDATOS = {"A": VARS_A, "B": VARS_B, "C": VARS_A + VARS_B}


def media_anos(row, prefixo, anos):
    v = [row.get(f"{prefixo}_{a}") for a in anos]
    v = [x for x in v if x is not None and not pd.isna(x)]
    return float(np.mean(v)) if v else np.nan


def calcular_variaveis(base):
    """Variáveis por ponto, a partir dos CSVs do GEE 20."""
    tabs = [pd.read_csv(f).drop(columns=["system:index", ".geo"], errors="ignore").set_index("codigo")
            for f in sorted(GEE.glob("F2_20*.csv"))]
    g = pd.concat(tabs, axis=1)
    linhas = []
    for cod, t in zip(base["codigo"], base["ano_referencia_t"]):
        row = g.loc[cod].to_dict()
        id_cod = row.get(f"idade_{t-1}")
        if pd.isna(id_cod):
            idade = np.nan
        elif 200 <= id_cod < 300:
            idade = id_cod - 200
        elif id_cod == 100:                      # pastagem contínua desde 1985
            idade = (t - 1) - 1985 + 1
        else:
            idade = np.nan
        pre, pos = range(t - 3, t), range(t + 1, t + 4)
        fogo = sum(row.get(f"fogo_modis_{a}", 0) or 0 for a in range(t - 3, min(t + 3, 2025) + 1) if a >= 2001)
        anos_incl = [a for a in range(t - 1, t + 4) if not pd.isna(row.get(f"NDVI_seca_fim_{a}"))]
        incl = (np.polyfit(anos_incl, [row[f"NDVI_seca_fim_{a}"] for a in anos_incl], 1)[0]
                if len(anos_incl) >= 3 else np.nan)
        linhas.append({
            "codigo": cod, "idade_t1": idade,
            "vigor_pre": media_anos(row, "vigor", pre), "biomassa_pre": media_anos(row, "biomassa", pre),
            "fogo_janela": fogo,
            "dNDVI_fim": media_anos(row, "NDVI_seca_fim", pos) - media_anos(row, "NDVI_seca_fim", pre),
            "dNDVI_ini": media_anos(row, "NDVI_seca_ini", pos) - media_anos(row, "NDVI_seca_ini", pre),
            "dNDTI_ini": media_anos(row, "NDTI_seca_ini", pos) - media_anos(row, "NDTI_seca_ini", pre),
            "incl_NDVI_fim": incl})
    return pd.DataFrame(linhas)


def matriz(df, variaveis, medianas=None):
    """Imputa faltantes pela mediana e acrescenta indicadores de faltante (só para A)."""
    X = df[variaveis].copy()
    med = medianas if medianas is not None else X.median()
    for v in variaveis:
        if v in ("idade_t1", "vigor_pre", "biomassa_pre"):
            X[v + "_falta"] = X[v].isna().astype(float)
        X[v] = X[v].fillna(med[v])
    return X, med


def limiar_sens(y, p, sens_min=SENS_MIN):
    """Maior limiar com sensibilidade ≥ sens_min; devolve (limiar, precisão, sensibilidade)."""
    ordem = np.argsort(-p)
    ys, ps = y[ordem], p[ordem]
    tp = np.cumsum(ys)
    sens = tp / ys.sum()
    i = int(np.argmax(sens >= sens_min))
    return float(ps[i]), float(tp[i] / (i + 1)), float(sens[i])


def cv(df, variaveis, rng_semente):
    y = df["y"].to_numpy()
    blocos = (np.floor(df["lon"]).astype(int).astype(str) + "_" + np.floor(df["lat"]).astype(int).astype(str)).to_numpy()
    ub = np.unique(blocos)
    rng = np.random.default_rng(rng_semente)
    res = []
    for _ in range(N_REP):
        grupo_bloco = dict(zip(ub, rng.permutation(np.arange(len(ub)) % N_GRUPOS)))
        g = np.array([grupo_bloco[b] for b in blocos])
        p = np.zeros(len(y))
        for k in range(N_GRUPOS):
            tr, te = g != k, g == k
            if te.sum() == 0 or len(np.unique(y[tr])) < 2:
                continue
            Xtr, med = matriz(df[tr], variaveis)
            Xte, _ = matriz(df[te], variaveis, med)
            sc = StandardScaler().fit(Xtr)
            m = LogisticRegression(max_iter=1000).fit(sc.transform(Xtr), y[tr])
            p[te] = m.predict_proba(sc.transform(Xte[Xtr.columns]))[:, 1]
        lim, prec, sens = limiar_sens(y, p)
        res.append({"limiar": lim, "precisao": prec, "sensibilidade": sens,
                    "aceitos": float((p >= lim).mean()), "auc_pr": float(average_precision_score(y, p))})
    r = pd.DataFrame(res)
    return {"n": int(len(y)), "prevalencia": float(y.mean()),
            "precisao_media": float(r["precisao"].mean()), "precisao_p05_p95": [float(r["precisao"].quantile(.05)), float(r["precisao"].quantile(.95))],
            "auc_pr_media": float(r["auc_pr"].mean()), "aceitos_media": float(r["aceitos"].mean()),
            "limiar_mediano": float(r["limiar"].median())}


def escolher(resultados):
    ordem = ["A", "B", "C"]
    melhor = max(ordem, key=lambda c: resultados[c]["precisao_media"])
    for c in ordem:            # o mais simples a menos de 3 p.p. do melhor
        if resultados[melhor]["precisao_media"] - resultados[c]["precisao_media"] < MARGEM_SIMPLES:
            return c, melhor
    return melhor, melhor


def main(pasta_privada):
    priv = Path(pasta_privada)
    p1 = pd.read_csv(priv / "p1_pontos_com_estrato.csv", dtype={"categoria": str})
    e2 = pd.read_csv(ETAPA2, dtype=str)[["codigo", "categoria_final", "alta_res_janela"]]
    base = p1[["codigo", "lon", "lat", "ano_referencia_t", "estrato", "categoria"]].merge(e2, on="codigo", how="left")
    base["ano_referencia_t"] = base["ano_referencia_t"].astype(int)

    def rotulo(r, so_adens=False):
        if r["categoria"] != "1":
            return 0
        cf = r["categoria_final"]
        if cf == "indet" or pd.isna(cf):
            return np.nan
        alvo = ("1a_adens",) if so_adens else ("1a_adens", "1a_herb")
        return 1 if cf in alvo else 0

    var = calcular_variaveis(base)
    base = base.merge(var, on="codigo")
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
        res[nome] = {c: cv(df, v, SEMENTE) for c, v in CANDIDATOS.items()}

    princ = res["principal (E)"]
    escolhido, melhor = escolher(princ)
    viavel = princ[escolhido]["precisao_media"] >= LIMIAR_VIAB

    # Modelo final do escolhido, ajustado em todos os eventos rotulados.
    df = cenarios["principal (E)"].copy()
    df["y"] = df["y"].astype(int)
    X, med = matriz(df, CANDIDATOS[escolhido])
    sc = StandardScaler().fit(X)
    m = LogisticRegression(max_iter=1000).fit(sc.transform(X), df["y"])
    modelo = {"candidato": escolhido, "variaveis": list(X.columns), "medianas_imputacao": {k: float(v) for k, v in med.items()},
              "media_padronizacao": sc.mean_.tolist(), "dp_padronizacao": sc.scale_.tolist(),
              "coeficientes": m.coef_[0].tolist(), "intercepto": float(m.intercept_[0]),
              "limiar": princ[escolhido]["limiar_mediano"], "viavel_para_etapa4": bool(viavel)}

    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "detector_comparacao.json").write_text(json.dumps({"resultados": res, "escolhido": escolhido,
                                                                "maior_precisao": melhor, "viavel": bool(viavel)},
                                                               indent=2, ensure_ascii=False), encoding="utf-8")
    (SAIDA / "detector_escolhido.json").write_text(json.dumps(modelo, indent=2, ensure_ascii=False), encoding="utf-8")

    f = lambda x: f"{100*x:.1f}%"
    L = ["# Etapa 3 — Comparação dos detectores", "",
         "Gerado por `src/python/f2_23_comparar_detectores.py`, com as regras de `docs/plano_etapa3_detector.md`.",
         f"Validação cruzada espacial (blocos de 1°, {N_GRUPOS} grupos, {N_REP} repetições). Precisão no limiar com sensibilidade ≥ 50%.", ""]
    for nome, r in res.items():
        n, prev = r["A"]["n"], r["A"]["prevalencia"]
        L += [f"## {nome} — n = {n}, prevalência (nulo) = {f(prev)}", "",
              "| Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |", "|---|---|---|---|"]
        for c in "ABC":
            v = r[c]
            L.append(f"| {c} | {f(v['precisao_media'])} ({f(v['precisao_p05_p95'][0])}–{f(v['precisao_p05_p95'][1])}) | {v['auc_pr_media']:.3f} | {f(v['aceitos_media'])} |")
        L.append("")
    L += [f"**Escolhido pela regra:** {escolhido} (maior precisão: {melhor}).",
          f"**Teste de viabilidade (precisão ≥ 80%):** {'passa' if viavel else '**não passa**'} ({f(princ[escolhido]['precisao_media'])})."]
    (SAIDA / "detector_comparacao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print("coeficientes:", dict(zip(modelo["variaveis"], [round(c, 3) for c in modelo["coeficientes"]])))


if __name__ == "__main__":
    main(sys.argv[1])
