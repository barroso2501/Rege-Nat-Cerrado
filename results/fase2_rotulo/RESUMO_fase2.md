# Fase 2 — Resumo e diagnóstico (encerrada em 2026-12-19, D14)

## Pergunta

Dá para construir um rótulo de regeneração savânica, a partir dos eventos de pastagem → savana do MapBiomas C11, que acerte ≥ 75%?

## O que foi feito

| Etapa | Resultado | Onde |
|---|---|---|
| 1 — Definição operacional | Matriz v3 (D13): trajetória das lenhosas e pastoreio; componente arbóreo obrigatório; subtipos 1a_adens e 1a_herb | `docs/plano_fase2_rotulo.md`, D13 e adendo |
| 2 — Reclassificação dos 412 "1" da P1 | 237 1a_adens, 118 1a_herb, 9 1c, 28 categoria 2, 1 categoria 3, 19 indeterminados | `results/fase2_rotulo/etapa2/` |
| 3 — Escolha do detector | Melhor candidato (C, mapa + imagem): **74,0%** de precisão na validação cruzada (nulo: 60,7%); não passa no teste de viabilidade (≥ 80%) | `results/fase2_rotulo/etapa3/` |
| 4 — Validação em amostra nova | **Não feita** (regra de viabilidade) | — |

## Diagnóstico

1. **[D]** O evento 15→4 é regeneração real em **67,6%** dos casos pela pergunta da P1 (IC 63,4–71,5%). Pela definição v3, é regeneração 1a em **~55%** (só 38% com adensamento lenhoso). Esta última é estimativa de projeto, não validação.
2. **[E]** O erro está espalhado pelo bioma. Nem a distância aos biomas vizinhos, nem os sistemas de terras, nem a matriz de vegetação o explicam.
3. **[D]** Com os produtos de pastagem do MapBiomas (idade, vigor, biomassa), o fogo MODIS e os índices sazonais Landsat (NDVI e NDTI), o melhor filtro de eventos chega a 74% de precisão, descartando ~60% dos eventos. A trajetória espectral sozinha é o candidato mais fraco.
4. **[C]** Com as ferramentas testadas, identificar regeneração savânica exige **alta resolução e interpretação especializada**. O sinal espectral anual do Landsat e os produtos de pastagem não bastam.
5. **[E]** A idade da pastagem é a variável de maior peso no melhor modelo: eventos em pastagens mais antigas tendem mais a ser regeneração.

## Limitações

- **[L]** Intérprete único. κ intra-intérprete de 0,48 (IC 0,26–0,67), com a 2ª rodada feita sem o histórico de alta resolução.
- **[L]** A referência depende do histórico de alta resolução. Sem ele, a interpretação tende a confirmar o mapa.
- **[L]** O critério do intérprete mudou durante a P1. A sensibilidade por fase fica entre 62% e 75%.
- **[L]** Os resultados da Etapa 3 são otimistas: mesmo intérprete, rótulo apoiado no NDVI, escolha entre três candidatos.
- **[L]** Escopo: transição 15→4, Cerrado, 2017–2021.

## O que não pode ser afirmado

- Que a regeneração é indetectável por sensoriamento remoto (só os candidatos testados falharam).
- Um mapa de "potencial de regeneração" (PROTOCOLO §5, P5: exige P1, P2 e P3 aprovadas).
