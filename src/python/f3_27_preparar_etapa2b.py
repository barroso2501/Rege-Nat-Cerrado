"""
f3_27_preparar_etapa2b.py — Rege-Nat-Cerrado, Fase 3, Etapa 2b (D16)

O QUE FAZ
    1. Seleciona os eventos (estrato E) com categoria ≠ 1 na análise principal da P1
       (results/f1/por_ponto/p1_pontos_com_estrato.csv): os negativos que a Etapa 2 não revisou.
    2. Embaralha a ordem (semente fixa). Mantém os códigos P.
    3. Escreve:
       - results/fase3/etapa2b/etapa2b_reclassificacao.csv (mesmas colunas da Etapa 2);
       - src/gee/27_ferramenta_etapa2b.js (ferramenta da Etapa 2, com a matriz numa regra
         por linha: correção do rótulo ambíguo que causou a confusão de 1c na Etapa 2);
       - results/fase3/etapa2b/etapa2b_registro.json (semente, hashes, n).
    Valores permitidos: ver results/fase2_rotulo/etapa2/README.md. Na categoria, use já os
    subtipos 1a_adens / 1a_herb / 1c / 1? / 2 / 3 / 4.

COMO RODAR (da raiz do repositório)
    python src/python/f3_27_preparar_etapa2b.py

O QUE PODE QUEBRAR E COMO PERCEBER
    - "Esperava 162": a tabela por ponto mudou.
    - Só usa a biblioteca padrão.
"""

import csv
import hashlib
import json
import random
from pathlib import Path

SEMENTE = 20261220
ENTRADA = Path("results/f1/por_ponto/p1_pontos_com_estrato.csv")
MODELO = Path("src/gee/27_modelo_ferramenta_etapa2b.js.txt")
SAIDA_GEE = Path("src/gee/27_ferramenta_etapa2b.js")
PASTA = Path("results/fase3/etapa2b")
COLUNAS = ["codigo", "lon", "lat", "ano_referencia_t", "alta_resolucao_na_janela", "n_datas_alta_resolucao",
           "Q1_convertida", "Q1_ano_aprox", "Q1b_intensidade", "Q2_era_savana", "Q3_pastagem_implantada",
           "Q4_arboreo_presente", "Q4_trajetoria_lenhosas", "Q4_pastoreio", "categoria_v3",
           "evidencia_decisiva", "assinatura_curva", "comentario", "data_interpretacao"]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    with ENTRADA.open(newline="", encoding="utf-8") as fh:
        pontos = [r for r in csv.DictReader(fh) if r["estrato"] == "E" and r["categoria"] != "1"]
    if len(pontos) != 162:
        raise SystemExit(f"Esperava 162 negativos em E, encontrei {len(pontos)}")
    pontos.sort(key=lambda r: r["codigo"])
    random.Random(SEMENTE).shuffle(pontos)
    PASTA.mkdir(parents=True, exist_ok=True)
    planilha = PASTA / "etapa2b_reclassificacao.csv"
    with planilha.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(COLUNAS)
        for r in pontos:
            w.writerow([r["codigo"], r["lon"], r["lat"], r["ano_referencia_t"]] + [""] * (len(COLUNAS) - 4))
    lista = ",\n".join(f"  ['{r['codigo']}', {r['lon']}, {r['lat']}, {int(r['ano_referencia_t'])}]" for r in pontos)
    SAIDA_GEE.write_text(MODELO.read_text(encoding="utf-8").replace("/*__PONTOS__*/", lista), encoding="utf-8")
    reg = {"semente": SEMENTE, "n": len(pontos),
           "entradas": {ENTRADA.name: sha(ENTRADA), MODELO.name: sha(MODELO)},
           "saidas": {planilha.name: sha(planilha), SAIDA_GEE.name: sha(SAIDA_GEE)}}
    (PASTA / "etapa2b_registro.json").write_text(json.dumps(reg, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(pontos)} pontos → {planilha} | ferramenta → {SAIDA_GEE}")


if __name__ == "__main__":
    main()
