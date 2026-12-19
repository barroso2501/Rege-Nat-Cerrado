# results/f1/por_ponto — CHAVE e tabelas por ponto com estrato

Ficaram **fora do repositório** até o fim da interpretação e da reinterpretação da P1, para preservar o cegamento. Entraram em 2026-12-19, por decisão de Mario, como previa o PROTOCOLO (§8) e o `results/f1/README.md`.

| Arquivo | Conteúdo | Gerado por |
|---|---|---|
| `amostra_p1_CHAVE.csv` | Código → estrato (E/N/P), região e marcação de reinterpretação. SHA-256 `eecc54b8…98d9`, igual ao registrado em `amostra_p1_registro.json` antes da interpretação | `src/python/f1_11_selecionar_amostra_p1.py` |
| `reinterp_mapa_R_P.csv` | Código R da reinterpretação → código P. SHA-256 `5acf50b3…8bb9`, igual ao de `reinterpretacao/reinterp_registro.json` | `src/python/f1_14_preparar_reinterpretacao.py` |
| `p1_pontos_com_estrato.csv` | Interpretação da P1 unida à CHAVE | `src/python/f1_15_calcular_criterio_p1.py` |
| `p1_pontos_distancia_biomas.csv` | Distância aos biomas vizinhos por ponto | `src/python/f1_17_vies_espacial_biomas.py` |
| `p1_pontos_sistemas_terra.csv` | Paisagem (sistemas de terras) por ponto | `src/python/f1_18_vies_sistemas_terra.py` |
| `p1_reinterp_comparacao.csv` | 1ª × 2ª rodada, por ponto | `src/python/f1_21_consistencia_reinterpretacao.py` |
| `etapa2_com_estrato.csv` | Reclassificação da Etapa 2 com estrato | `src/python/f2_21_validar_etapa2.py` |

Os scripts que antes recebiam a "pasta privada" agora usam `results/f1/por_ponto`. O script GEE que gerou os candidatos de pixel (`src/gee/10d_f1_pixel_por_celula.js`) também entrou. Os CSVs de candidatos (`data/f1_candidatos/`, ~43 MB) continuam fora do git pela regra de `data/`; os hashes estão em `results/f1/amostra_p1_registro.json`.
