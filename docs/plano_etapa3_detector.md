# Etapa 3 — Regras para escolher o detector (proposta para aprovação)

**Situação:** proposta de 2026-12-18. **Nada é calculado antes da aprovação de Mario.** Depois de aprovada, mudanças só por `docs/desvios.md`.
**Base:** `docs/plano_fase2_rotulo.md` (Etapa 3), D12, D13 e o adendo à D13.

## 1. Dados

- **Preditores:** `data/f2_gee/F2_20A…D` (750 pontos; manifesto com hashes).
  - Os vazios em idade, vigor e biomassa (~40–48%) são esperados: esses produtos só têm valor onde o mapa diz pastagem.
  - Os vazios no NDVI/NDTI da estação úmida (~11%) vêm de nuvem.
- **Rótulo de projeto (y):**
  - y = 1: `categoria_final` 1a (1a_adens ou 1a_herb), da Etapa 2;
  - y = 0: categoria 2, 3 ou 1c na Etapa 2, **ou** categoria 2, 3 ou 4 na P1. Esses pontos não foram regeneração nem pelo critério mais frouxo da P1;
  - os 19 "indet" ficam de fora.

## 2. O problema da prevalência (o que define o desenho)

**[C]** A precisão de um detector depende da proporção de regeneração no conjunto em que ele é aplicado. Entre os eventos 15→4 do mapa, cerca de 55% são 1a (Etapa 2). Entre **todas** as pastagens, a regeneração por ano é uma fração pequena da área: mesmo com 95% de especificidade, um detector aplicado a todas as pastagens produziria sobretudo falsos positivos. Esta é a razão da proposta abaixo.

**Proposta:** o detector **filtra os eventos do mapa**. O candidato é o evento 515/15→4, e o detector decide quais eventos são regeneração 1a. A omissão (regeneração fora dos eventos) fica fora do detector e é reportada à parte, com o estrato N.

## 3. Candidatos (fixados agora)

Todos são aplicados só aos eventos: estrato E (n ≈ 484 rotulados). Os eventos < 1 ha (P) entram como sensibilidade.

| Candidato | Variáveis (todas calculadas em relação ao t de cada ponto) |
|---|---|
| **A. Mapa** | idade da pastagem em t−1; vigor médio em t−3..t−1; biomassa média em t−3..t−1; fogo MODIS em t−3..t+3 |
| **B. Imagem** | ΔNDVI do fim da seca = média(t+1..t+3) − média(t−3..t−1); idem no início da seca; ΔNDTI do início da seca (macega [H]); inclinação do NDVI do fim da seca de t−1 a t+3 |
| **C. A + B** | as 8 variáveis |

- **Modelo:** regressão logística, com as variáveis padronizadas. Nada de seleção automática de variáveis. Valores faltantes de A recebem a mediana mais um indicador de faltante.
- **Nulo de referência:** todos os eventos são 1a (precisão = prevalência, ~55%).

## 4. Como comparar e escolher (uma vez)

1. **Validação cruzada espacial** por blocos de 1° × 1°, com 5 grupos de blocos sorteados com semente fixa e 20 repetições.
2. **Métrica principal: precisão** (a fração dos eventos aceitos que é 1a), no limiar em que a sensibilidade fica em **≥ 50%** dos 1a. A precisão corresponde ao critério da Etapa 4 (≥ 75%, limite inferior do IC ≥ 70%).
3. **Métricas secundárias:** AUC-PR e a fração de eventos aceitos.
4. **Regra de escolha:**
   - o candidato com maior precisão média na validação cruzada;
   - se a diferença para um candidato mais simples for menor que 3 pontos percentuais, fica o mais simples (A < B < C);
   - **o limiar é fixado aqui e não muda na Etapa 4.**
5. **Teste de viabilidade antes da Etapa 4:** se nenhum candidato tiver precisão na validação cruzada ≥ 80% (margem sobre os 75% exigidos), a Etapa 4 **não** é feita com esse detector. Reporta-se o resultado, e Mario decide se reformula o detector ou encerra a Fase 2 com o diagnóstico.

## 5. Sensibilidades obrigatórias

- y = 1 só para 1a_adens;
- incluir os eventos < 1 ha (P);
- excluir os pontos sem alta resolução na janela.

## 6. Riscos declarados

- **[L] Circularidade do NDVI.** O rótulo de projeto foi decidido em boa parte com a curva de NDVI, e o candidato B usa NDVI. A precisão de B no projeto tende a ser otimista. Se B ou C for escolhido, a Etapa 4 aplica a regra de independência do plano: acerto principal só nos pontos com alta resolução na janela.
- **[L] Mesmo intérprete** no projeto e na validação.
- **[L] Omissão fora do escopo.** O detector não encontra regeneração fora dos eventos do mapa.
