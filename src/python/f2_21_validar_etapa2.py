"""
f2_21_validar_etapa2.py — Rege-Nat-Cerrado, Fase 2, Etapa 2 (reclassificação pela matriz v3, D13)

O QUE FAZ
    1. Confere a planilha preenchida contra a gerada (f2_19): mesmos 412 códigos,
       coordenadas e anos t, na mesma ordem.
    2. Normaliza a grafia sem mudar o sentido (ex.: "corte razo" → corte_raso;
       "alat_res" → alta_res; ano 2027 nas datas de dezembro → 2026, erro de digitação).
       O arquivo bruto não é editado.
    3. Deriva a categoria pela matriz v3 a partir das respostas de Q4 e da
       disponibilidade de alta resolução, e compara com a categoria marcada:
         - sem alta resolução na janela → 1? (regra da D13);
         - componente arbóreo ausente → 2;
         - arbóreo presente (sim ou ralo): aumenta + reduzido → 1a; aumenta + ativo → 1c;
           estável + reduzido → 1a; estável + ativo → 2; pastoreio incerto → "indet.".
       Nenhuma categoria marcada é corrigida aqui: as divergências são listadas para Mario.
    4. Resume as respostas (sem estrato) e, com a tabela privada, a distribuição de
       1a/1c/2 por estrato e o acerto do evento (estrato E) se o rótulo fosse 1a.
    5. Escreve:
         - results/fase2_rotulo/etapa2/etapa2_validacao.md e .json (agregados);
         - results/fase2_rotulo/etapa2/etapa2_reclassificacao_normalizada.csv (sem estrato);
         - <pasta privada>/etapa2_com_estrato.csv.

COMO RODAR (da raiz do repositório)
    python src/python/f2_21_validar_etapa2.py results/fase2_rotulo/etapa2/etapa2_reclassificacao_bruta_2026-12-18.csv /mnt/user-data/outputs/f1_privado

O QUE PODE QUEBRAR E COMO PERCEBER
    - "Divergência": códigos, coordenadas ou ordem diferentes da planilha gerada.
    - Valor novo não previsto em NORMALIZA: aparece em "valores não reconhecidos".
    - Só usa a biblioteca padrão.
"""

import collections
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

GERADA = Path("results/fase2_rotulo/etapa2/etapa2_reclassificacao.csv")
PASTA = Path("results/fase2_rotulo/etapa2")
AREAS = Path("results/f0_diagnosticos/F0_04_contagem_eventos.csv")
Z = 1.959964

# Só grafia: o sentido não muda.
NORMALIZA = {
    "Q1b_intensidade": {"corte razo": "corte_raso", "parcial": "parcial", "indefinido": "incerta", "": ""},
    "Q4_arboreo_presente": {"sim": "sim", "ralo": "ralo", "não": "ausente", "ausente": "ausente", "": ""},
    "Q4_trajetoria_lenhosas": {"aumenta": "aumenta", "estavel": "estavel", "indefinido": "indeterminada", "": ""},
    "Q4_pastoreio": {"reduzido": "reduzido", "ativo": "ativo", "incerto": "indeterminado",
                     "ausente": "reduzido", "": ""},   # "ausente" = sem pastoreio → reduzido/ausente
    "evidencia_decisiva": {"alta_res": "alta_res", "alat_res": "alta_res", "curva e alta_res": "curva+alta_res",
                           "alta_res e curva": "curva+alta_res", "curva": "curva", "sentinel": "sentinel2",
                           "curva e alta fora do periodo(2022)": "curva+alta_res_fora_janela", "": ""},
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ler(p: Path):
    with p.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def wilson(k, n):
    p = k / n
    c = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
    return p, c - h, c + h


def derivar(r):
    """Categoria pela matriz v3 (D13)."""
    if r["alta_resolucao_na_janela"] != "sim":
        return "1?"
    arb, traj, past = r["Q4_arboreo_presente"], r["Q4_trajetoria_lenhosas"], r["Q4_pastoreio"]
    if arb == "ausente":
        return "2"
    if arb not in ("sim", "ralo"):
        return "indet."
    if past == "indeterminado" or traj == "indeterminada" or not past or not traj:
        return "indet."
    if traj == "aumenta":
        return "1a" if past == "reduzido" else "1c"
    if traj == "estavel":
        return "1a" if past == "reduzido" else "2"
    return "2"


def main(arq: str, pasta_privada: str):
    bruto, priv = Path(arq), Path(pasta_privada)
    linhas, gerada = ler(bruto), ler(GERADA)
    div = [a["codigo"] for a, b in zip(linhas, gerada)
           if a["codigo"] != b["codigo"] or abs(float(a["lon"]) - float(b["lon"])) > 1e-6
           or abs(float(a["lat"]) - float(b["lat"])) > 1e-6 or a["ano_referencia_t"] != b["ano_referencia_t"]]
    if div or len(linhas) != len(gerada):
        sys.exit(f"Divergência: {div[:10]} | n = {len(linhas)} × {len(gerada)}")

    nao_rec = collections.Counter()
    for r in linhas:
        r["categoria_marcada"] = r["categoria_v3"].strip()
        for col, m in NORMALIZA.items():
            v = r[col].strip()
            if v in m:
                r[col] = m[v]
            else:
                nao_rec[(col, v)] += 1
        r["data_interpretacao"] = r["data_interpretacao"].replace("dez/2027", "dez/2026")
        r["categoria_derivada"] = derivar(r)
        r["confere"] = int(r["categoria_derivada"] == r["categoria_marcada"])

    priv_tab = {p["codigo"]: p for p in ler(priv / "p1_pontos_com_estrato.csv")}
    for r in linhas:
        r["estrato"] = priv_tab[r["codigo"]]["estrato"]

    conta = lambda col, sub=None: dict(collections.Counter(r[col] for r in (sub or linhas)).most_common())
    cruz = collections.Counter((r["categoria_marcada"], r["categoria_derivada"]) for r in linhas)
    por_estrato = {e: conta("categoria_marcada", [r for r in linhas if r["estrato"] == e]) for e in "ENP"}
    der_estrato = {e: conta("categoria_derivada", [r for r in linhas if r["estrato"] == e]) for e in "ENP"}

    # Acerto do evento (E) se o rótulo de referência fosse 1a (ou 1a+1c), sobre os 500 E da P1.
    pesos = {r["ano"]: float(r["produto_ha"]) for r in ler(AREAS)}
    W = sum(pesos.values())
    E_ano = collections.Counter(p["ano_referencia_t"] for p in priv_tab.values() if p["estrato"] == "E")

    def acerto(conj, coluna):
        k = collections.Counter(r["ano_referencia_t"] for r in linhas if r["estrato"] == "E" and r[coluna] in conj)
        p = sum(pesos[a] / W * k[a] / E_ano[a] for a in pesos)
        var = sum((pesos[a] / W) ** 2 * (k[a] / E_ano[a]) * (1 - k[a] / E_ano[a]) / E_ano[a] for a in pesos)
        n_ef = p * (1 - p) / var
        _, lo, hi = wilson(p * n_ef, n_ef) if 0 < p < 1 else (p, p, p)
        return {"p": p, "ic95": [lo, hi], "acertos": sum(k.values()), "n_E": sum(E_ano.values())}

    cen = {"marcada_1a": acerto({"1a"}, "categoria_marcada"),
           "marcada_1a_1c": acerto({"1a", "1c", "1a/c", "possivel 1c"}, "categoria_marcada"),
           "derivada_1a": acerto({"1a"}, "categoria_derivada"),
           "derivada_1a_1c": acerto({"1a", "1c"}, "categoria_derivada")}

    res = {"entradas": {bruto.name: sha(bruto), GERADA.name: sha(GERADA)}, "n": len(linhas),
           "valores_nao_reconhecidos": {f"{c}={v}": n for (c, v), n in nao_rec.items()},
           "respostas": {c: conta(c) for c in ["alta_resolucao_na_janela", "Q1_convertida", "Q1b_intensidade",
                                                "Q2_era_savana", "Q3_pastagem_implantada", "Q4_arboreo_presente",
                                                "Q4_trajetoria_lenhosas", "Q4_pastoreio", "categoria_marcada",
                                                "categoria_derivada", "evidencia_decisiva", "assinatura_curva"]},
           "marcada_x_derivada": {f"{a} | {b}": n for (a, b), n in cruz.most_common()},
           "concordancia_marcada_derivada": sum(r["confere"] for r in linhas) / len(linhas),
           "categoria_marcada_por_estrato": por_estrato, "categoria_derivada_por_estrato": der_estrato,
           "acerto_E_se_rotulo_fosse": cen}
    (PASTA / "etapa2_validacao.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

    cols = list(gerada[0].keys()) + ["categoria_marcada", "categoria_derivada", "confere"]
    with (PASTA / "etapa2_reclassificacao_normalizada.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)
    with (priv / "etapa2_com_estrato.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols + ["estrato"], extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)

    f = lambda x: f"{100*x:.1f}%"
    L = ["# Etapa 2 — Validação da reclassificação (matriz v3)", "",
         "Gerado por `src/python/f2_21_validar_etapa2.py`. Nenhuma categoria marcada foi alterada.", "",
         f"Concordância entre a categoria marcada e a derivada da matriz: {f(res['concordancia_marcada_derivada'])}.", "",
         "## Marcada × derivada pela matriz", "", "| Marcada | Derivada | n |", "|---|---|---|"]
    for (a, b), n in cruz.most_common():
        L.append(f"| {a} | {b} | {n} |")
    L += ["", "## Categoria marcada por estrato da P1", "", "| Estrato | Distribuição |", "|---|---|"]
    for e in "ENP":
        L.append(f"| {e} | {por_estrato[e]} |")
    L += ["", "## Acerto do evento (E, n = 500) se o rótulo de referência fosse…", "",
          "| Cenário | Acerto ponderado | IC 95% |", "|---|---|---|"]
    for k, v in cen.items():
        L.append(f"| {k} | {f(v['p'])} | {f(v['ic95'][0])}–{f(v['ic95'][1])} |")
    L += ["", "**[L]** Dado de projeto, não de validação: mesmo intérprete, pontos já vistos duas vezes, e todos sabidamente categoria 1 na P1."]
    (PASTA / "etapa2_validacao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print("não reconhecidos:", dict(nao_rec))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
