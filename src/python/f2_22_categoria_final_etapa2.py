"""
f2_22_categoria_final_etapa2.py — Rege-Nat-Cerrado, Fase 2, Etapa 2

O QUE FAZ
    Converte a categoria marcada na Etapa 2 em `categoria_final`, pelas regras
    documentadas em docs/desvios.md (2026-12-18). Origem: o rótulo do painel da
    ferramenta 19 era ambíguo. Mario leu "1c · lenhosas estáveis + pastoreio reduzido"
    como uma só regra. Por isso usou 1c para a célula que a D13 chama de 1a
    (lenhosas estáveis + pastoreio reduzido, com mudança herbácea vista em alta resolução).

    Regras, aplicadas na ordem:
      R0  marcada 2                                              → 2
      R1  arbóreo ausente                                        → 2
      R2  reconversão dentro da janela (t..t+3) no comentário    → 3   (nota N1; lista fixa)
      R3  lenhosas aumentam + pastoreio reduzido                 → 1a_adens
      R4  lenhosas estáveis + pastoreio reduzido                 → 1a_herb
      R5  lenhosas aumentam + pastoreio ativo                    → 1c
      R6  lenhosas estáveis + pastoreio ativo                    → 2   (pasto sujo estável)
      R7  pastoreio ou trajetória indeterminados                 → indet
    Subtipos: 1a_adens = regeneração com adensamento lenhoso; 1a_herb = redução do
    pastoreio com perda do caráter graminoso (alta resolução), arbóreo estável.

    Alta resolução: `alta_res_janela` (sim/não). Mario informou (2026-12-18) que os
    pontos 1a sem alta resolução na janela tinham alta resolução logo depois dela,
    mostrando o adensamento: recebem `evidencia_classe = pos_janela`.

    Cenários do acerto do evento 15→4 (estrato E, n = 500, ponderado por área):
      principal  — 1a (adens + herb), só com alta resolução na janela;
      sens_pos   — 1a, aceitando alta resolução logo depois da janela;
      sens_adens — só 1a_adens, com alta resolução na janela;
      sens_indet — principal + "indet" contado como 1a.

COMO RODAR (da raiz do repositório)
    python src/python/f2_22_categoria_final_etapa2.py /mnt/user-data/outputs/f1_privado

O QUE PODE QUEBRAR E COMO PERCEBER
    - Rode antes o f2_21 (gera etapa2_reclassificacao_normalizada.csv e a tabela privada).
    - Só usa a biblioteca padrão.
"""

import collections
import csv
import json
import math
import sys
from pathlib import Path

PASTA = Path("results/fase2_rotulo/etapa2")
AREAS = Path("results/f0_diagnosticos/F0_04_contagem_eventos.csv")
RECONV_NA_JANELA = {"P234"}   # t = 2017, "reconvertido 2020" (= t+3): N1 → 3
Z = 1.959964


def ler(p):
    with Path(p).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def final(r):
    m, arb = r["categoria_marcada"], r["Q4_arboreo_presente"]
    t, p = r["Q4_trajetoria_lenhosas"], r["Q4_pastoreio"]
    if m == "2":
        return "2", "R0"
    if arb == "ausente":
        return "2", "R1"
    if r["codigo"] in RECONV_NA_JANELA:
        return "3", "R2"
    if p == "indeterminado" or t == "indeterminada":
        return "indet", "R7"
    if t == "aumenta":
        return ("1a_adens", "R3") if p == "reduzido" else ("1c", "R5")
    if t == "estavel":
        return ("1a_herb", "R4") if p == "reduzido" else ("2", "R6")
    return "indet", "R7"


def wilson(k, n):
    p = k / n
    c = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
    return c - h, c + h


def main(pasta_privada):
    priv = Path(pasta_privada)
    linhas = ler(priv / "etapa2_com_estrato.csv")
    for r in linhas:
        r["categoria_final"], r["regra"] = final(r)
        r["alta_res_janela"] = r["alta_resolucao_na_janela"]
        r["evidencia_classe"] = ("janela" if r["alta_res_janela"] == "sim"
                                 else ("pos_janela" if r["categoria_final"].startswith("1a") else "sem_alta_res"))
        r["muda_rotulo"] = int(r["categoria_final"].split("_")[0] != r["categoria_marcada"])

    pesos = {r["ano"]: float(r["produto_ha"]) for r in ler(AREAS)}
    W = sum(pesos.values())
    E_ano = collections.Counter(p["ano_referencia_t"] for p in ler(priv / "p1_pontos_com_estrato.csv") if p["estrato"] == "E")

    def acerto(f):
        k = collections.Counter(r["ano_referencia_t"] for r in linhas if r["estrato"] == "E" and f(r))
        pa = {a: k[a] / E_ano[a] for a in pesos}
        p = sum(pesos[a] / W * pa[a] for a in pesos)
        var = sum((pesos[a] / W) ** 2 * pa[a] * (1 - pa[a]) / E_ano[a] for a in pesos)
        n_ef = p * (1 - p) / var
        lo, hi = wilson(p * n_ef, n_ef)
        return {"p": p, "ic95": [lo, hi], "acertos_E": sum(k.values())}

    eh1a = lambda r: r["categoria_final"] in ("1a_adens", "1a_herb")
    cen = {"principal": acerto(lambda r: eh1a(r) and r["evidencia_classe"] == "janela"),
           "sens_pos": acerto(lambda r: eh1a(r) and r["evidencia_classe"] in ("janela", "pos_janela")),
           "sens_adens": acerto(lambda r: r["categoria_final"] == "1a_adens" and r["evidencia_classe"] == "janela"),
           "sens_indet": acerto(lambda r: (eh1a(r) or r["categoria_final"] == "indet") and r["evidencia_classe"] != "sem_alta_res")}
    dist = {e: dict(collections.Counter(r["categoria_final"] for r in linhas if r["estrato"] == e).most_common()) for e in "ENP"}
    regras = dict(collections.Counter(r["regra"] for r in linhas).most_common())
    # Casos em que a regra muda o sentido da marcação (1c marcado como R4 é só a troca de rótulo
    # explicada por Mario e não entra aqui).
    sentido = {"1a_adens": "1a", "1a_herb": "1c_mario", "1c": "1c", "2": "2", "3": "3", "indet": "indet"}
    marcada_norm = lambda m: {"1a": "1a", "1c": "1c_mario", "2": "2"}.get(m, "outro")
    mudam = [{k: r[k] for k in ("codigo", "categoria_marcada", "categoria_final", "regra")}
             for r in linhas if not (marcada_norm(r["categoria_marcada"]) == "1a" and r["categoria_final"] == "1a_adens")
             and not (marcada_norm(r["categoria_marcada"]) == "1c_mario" and r["categoria_final"] == "1a_herb")
             and not (r["categoria_marcada"] == "2" and r["categoria_final"] == "2")]

    res = {"regras": regras, "distribuicao_final_total": dict(collections.Counter(r["categoria_final"] for r in linhas).most_common()),
           "distribuicao_final_por_estrato": dist, "evidencia_classe": dict(collections.Counter(r["evidencia_classe"] for r in linhas)),
           "acerto_E": cen, "casos_fora_do_padrao": mudam}
    (PASTA / "etapa2_categoria_final.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    cols = ["codigo", "lon", "lat", "ano_referencia_t", "categoria_marcada", "categoria_final", "regra",
            "alta_res_janela", "evidencia_classe", "Q1b_intensidade", "Q4_arboreo_presente",
            "Q4_trajetoria_lenhosas", "Q4_pastoreio", "evidencia_decisiva", "assinatura_curva", "comentario"]
    with (PASTA / "etapa2_categoria_final.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)

    f = lambda x: f"{100*x:.1f}%"
    L = ["# Etapa 2 — Categoria final (regras de 2026-12-18)", "",
         "Gerado por `src/python/f2_22_categoria_final_etapa2.py`. Regras no cabeçalho do script e em `docs/desvios.md`.", "",
         f"Regras aplicadas: {regras}", "", f"Distribuição final: {res['distribuicao_final_total']}", "",
         "| Estrato da P1 | Distribuição final |", "|---|---|"]
    for e in "ENP":
        L.append(f"| {e} | {dist[e]} |")
    L += ["", "## Acerto do evento 15→4 (E, n = 500) se o rótulo de referência fosse 1a", "",
          "| Cenário | Acerto ponderado | IC 95% |", "|---|---|---|"]
    for k, v in cen.items():
        L.append(f"| {k} | {f(v['p'])} | {f(v['ic95'][0])}–{f(v['ic95'][1])} |")
    L += ["", "## Casos fora do padrão (para veto de Mario)", "", "| Código | Marcada | Final | Regra |", "|---|---|---|---|"]
    for m in mudam:
        L.append(f"| {m['codigo']} | {m['categoria_marcada']} | {m['categoria_final']} | {m['regra']} |")
    L += ["", "**[L]** Dado de projeto (mesmo intérprete, sem cegamento, pontos já vistos). Não é estimativa de acurácia."]
    (PASTA / "etapa2_categoria_final.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
