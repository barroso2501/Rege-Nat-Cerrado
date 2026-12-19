# Etapa 3 — Comparação dos detectores

Gerado por `src/python/f2_23_comparar_detectores.py`, com as regras de `docs/plano_etapa3_detector.md`.
Validação cruzada espacial (blocos de 1°, 5 grupos, 20 repetições). Precisão no limiar com sensibilidade ≥ 50%.

## principal (E) — n = 484, prevalência (nulo) = 60.7%

| Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|
| A | 70.5% (68.4%–72.1%) | 0.687 | 43.1% |
| B | 66.7% (64.5%–69.7%) | 0.675 | 45.6% |
| C | 74.0% (72.4%–76.2%) | 0.732 | 41.0% |

## sens: só 1a_adens (E) — n = 484, prevalência (nulo) = 42.6%

| Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|
| A | 55.4% (54.2%–56.3%) | 0.536 | 38.5% |
| B | 49.4% (46.2%–52.0%) | 0.499 | 43.2% |
| C | 59.8% (56.9%–62.0%) | 0.593 | 35.6% |

## sens: E + P — n = 583, prevalência (nulo) = 57.6%

| Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|
| A | 66.5% (65.3%–67.8%) | 0.665 | 43.3% |
| B | 64.9% (63.4%–66.9%) | 0.639 | 44.4% |
| C | 71.7% (70.2%–73.0%) | 0.695 | 40.2% |

## sens: sem os pontos sem alta resolução (E) — n = 465, prevalência (nulo) = 59.4%

| Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|
| A | 68.1% (64.4%–70.4%) | 0.672 | 43.6% |
| B | 65.9% (64.4%–68.0%) | 0.663 | 45.0% |
| C | 72.3% (71.5%–73.4%) | 0.717 | 41.0% |

**Escolhido pela regra:** C (maior precisão: C).
**Teste de viabilidade (precisão ≥ 80%):** **não passa** (74.0%).

## Leitura (2026-12-18)

- **[D]** O melhor candidato (C, mapa + imagem) chega a **74,0%** de precisão na validação cruzada, contra 60,7% do nulo (aceitar todos os eventos), aceitando ~41% dos eventos. **Não passa** no teste de viabilidade (≥ 80%). Pela regra aprovada, a Etapa 4 **não** é feita com este detector.
- **[D]** A imagem sozinha (B) é o candidato mais fraco (66,7%), mesmo com a vantagem esperada da circularidade do NDVI. O mapa sozinho (A) chega a 70,5%.
- **[E]** No modelo C, o maior coeficiente é a **idade da pastagem em t−1** (positivo): eventos em pastagens mais antigas tendem mais a ser regeneração 1a. É observação exploratória, não teste.
- **[C]** O resultado é otimista, por três motivos: mesmo intérprete, rótulo apoiado no NDVI e escolha entre três candidatos. Uma precisão real abaixo de 74% é mais provável do que acima.
- **Sensibilidades:** a ordem C > A > B se mantém em todas. Com y = 1a_adens, a precisão cai para ~60% (prevalência de 43%).

