# Etapa 2 — Validação da reclassificação (matriz v3)

Gerado por `src/python/f2_21_validar_etapa2.py`. Nenhuma categoria marcada foi alterada.

Concordância entre a categoria marcada e a derivada da matriz: 57.5%.

## Marcada × derivada pela matriz

| Marcada | Derivada | n |
|---|---|---|
| 1a | 1a | 225 |
| 1c | 1a | 111 |
| 1a | 1? | 18 |
| 2 | 2 | 9 |
| 1c | 1? | 8 |
| 1a | indet. | 7 |
| 1c | 2 | 6 |
| 1a | 1c | 6 |
| 2 | indet. | 5 |
| 2 | 1a | 5 |
| 1c | indet. | 5 |
| 1c | 1c | 3 |
| possivel 1c | 2 | 2 |
| 1a/c | indet. | 1 |
| 2 | 1? | 1 |

## Categoria marcada por estrato da P1

| Estrato | Distribuição |
|---|---|
| E | {'1a': 222, '1c': 97, '2': 16, 'possivel 1c': 2, '1a/c': 1} |
| N | {'1c': 16, '1a': 8, '2': 1} |
| P | {'1a': 26, '1c': 20, '2': 3} |

## Acerto do evento (E, n = 500) se o rótulo de referência fosse…

| Cenário | Acerto ponderado | IC 95% |
|---|---|---|
| marcada_1a | 44.3% | 40.1%–48.7% |
| marcada_1a_1c | 64.4% | 60.1%–68.4% |
| derivada_1a | 55.7% | 51.4%–60.0% |
| derivada_1a_1c | 57.1% | 52.8%–61.3% |

**[L]** Dado de projeto, não de validação: mesmo intérprete, pontos já vistos duas vezes, e todos sabidamente categoria 1 na P1.

## Leitura (2026-12-18)

1. **A regra praticada difere da matriz da D13.** Na prática, o intérprete usou:
   - **1a** = lenhosas **aumentam** (209 de 256 casos com pastoreio reduzido);
   - **1c** = lenhosas **estáveis** com pastoreio reduzido (113 de 133 casos, muitos com arbóreo "ralo").

   Na matriz da D13, "estável + reduzido" é 1a e 1c é "aumenta + pastoreio ativo". As duas leituras divergem em 111 pontos.
2. **O pastoreio quase não discrimina.** "Reduzido" aparece em 363 dos 412 pontos (88%). **[C]** Na prática, o critério que separa as categorias é a trajetória das lenhosas, não o estrato herbáceo.
3. **A regra da alta resolução não foi aplicada.** 27 pontos sem alta resolução na janela receberam 1a (18), 1c (8) ou 2 (1). Pela D13, seriam "1?".
4. **A assinatura da curva ficou genérica** (ascendente, suave, instável). A regra escrita para "pastoreio reduzido na curva", pendente desde a D13, continua sem base.
5. **Ordem de grandeza** (estrato E, n = 500, ponderado por área):
   - se o rótulo de referência fosse **1a como marcada**, o acerto do evento seria **44,3%** (IC 40,1–48,7%);
   - com **1a + 1c**, seria **64,4%** (IC 60,1–68,4%), perto da P1 (67,6%);
   - só 1a com alta resolução na janela: 205 de 500 eventos (~41%).
6. **[L]** É dado de projeto: mesmo intérprete, pontos vistos pela terceira vez, todos sabidamente 1 na P1, sem cegamento. Não é estimativa de acurácia.

