# Fase 3 — Tentativa 2 (embeddings): comparação

Gerado por `src/python/f3_26_comparar_tentativa2.py`. Mesmas regras da tentativa 1. A, B e C vêm da tentativa 1.

## principal (E) — n = 484, prevalência (nulo) = 60.7%

| Tentativa | Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|---|
| 1 | A | 70.5% (68.4%–72.1%) | 0.687 | 43.1% |
| 1 | B | 66.7% (64.5%–69.7%) | 0.675 | 45.6% |
| 1 | C | 74.0% (72.4%–76.2%) | 0.732 | 41.0% |
| 2 | **D** | 73.3% (71.0%–74.7%) | 0.711 | 41.5% |
| 2 | **G** | 76.0% (73.9%–78.2%) | 0.743 | 40.0% |

## sens: só 1a_adens (E) — n = 484, prevalência (nulo) = 42.6%

| Tentativa | Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|---|
| 1 | A | 55.4% (54.2%–56.3%) | 0.536 | 38.5% |
| 1 | B | 49.4% (46.2%–52.0%) | 0.499 | 43.2% |
| 1 | C | 59.8% (56.9%–62.0%) | 0.593 | 35.6% |
| 2 | **D** | 59.8% (58.1%–60.7%) | 0.582 | 35.6% |
| 2 | **G** | 62.8% (60.2%–64.8%) | 0.636 | 33.9% |

## sens: E + P — n = 583, prevalência (nulo) = 57.6%

| Tentativa | Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|---|
| 1 | A | 66.5% (65.3%–67.8%) | 0.665 | 43.3% |
| 1 | B | 64.9% (63.4%–66.9%) | 0.639 | 44.4% |
| 1 | C | 71.7% (70.2%–73.0%) | 0.695 | 40.2% |
| 2 | **D** | 70.1% (68.8%–71.2%) | 0.686 | 41.1% |
| 2 | **G** | 73.1% (70.9%–74.7%) | 0.721 | 39.5% |

## sens: sem os pontos sem alta resolução (E) — n = 465, prevalência (nulo) = 59.4%

| Tentativa | Candidato | Precisão média (p5–p95) | AUC-PR | Eventos aceitos |
|---|---|---|---|---|
| 1 | A | 68.1% (64.4%–70.4%) | 0.672 | 43.6% |
| 1 | B | 65.9% (64.4%–68.0%) | 0.663 | 45.0% |
| 1 | C | 72.3% (71.5%–73.4%) | 0.717 | 41.0% |
| 2 | **D** | 72.5% (69.7%–74.2%) | 0.701 | 40.9% |
| 2 | **G** | 75.3% (73.4%–77.1%) | 0.733 | 39.4% |

**Escolhido na tentativa 2:** D.
**Teste de viabilidade (≥ 80%):** **não passa** (73.3%).

Tentativas até aqui: 2. Candidatos comparados nos mesmos 484 eventos: 5 (A, B, C, D, G).

## Leitura (2026-12-19)

- **[D]** Pela regra, fica **D** (G supera D em 2,7 p.p., menos que os 3 p.p. exigidos). D tem 73,3% de precisão e **não passa** no teste de viabilidade. Mesmo G (76,0%) não passaria.
- **[D]** As 3 variáveis do embedding (D) igualam, sozinhas, as 8 variáveis de mapa + Landsat da tentativa 1 (C: 74,0%). O embedding concentra a informação de forma mais eficiente, mas não abre um patamar novo.
- **[C]** Os cinco candidatos, de fontes bem diferentes, convergem para **70–76%**. É um sinal de **teto**, e o teto provável é a **confiabilidade do próprio rótulo**. A concordância intra-intérprete foi de 76% (κ = 0,48). Um detector medido contra um rótulo que o próprio intérprete reproduz em ~3/4 dos casos dificilmente mostra precisão muito acima disso, ainda que fosse perfeito.
- **[H]** Para passar dos 80%, é mais promissor melhorar a referência (rótulos só com alta resolução, consenso entre dois intérpretes ou reinterpretação dos casos discordantes) do que testar novos detectores.
- **[L]** São 2 tentativas e 5 candidatos nos mesmos 484 eventos. Os números da tentativa 2 têm o otimismo acumulado da escolha.

