# Fase 3 — Continuação exploratória do detector (rascunho para aprovação)

**Situação:** tentativa 2 **registrada e aprovada** por Mario em 2026-12-19 (D15), antes de qualquer cálculo. Sem segundo intérprete, por decisão de Mario.

## Objetivo

Testar se outras fontes de informação filtram os eventos de regeneração com precisão ≥ 80% (o mesmo teste de viabilidade da Fase 2). Só então validar numa amostra nova e cega.

## Regras herdadas (não mudam)

- Rótulo de projeto: `categoria_final` da Etapa 2 (1a = 1a_adens + 1a_herb).
- Os detectores filtram os **eventos do mapa** (estrato E). A omissão é reportada à parte.
- Validação cruzada espacial por blocos de 1°, com precisão no limiar de sensibilidade ≥ 50%.
- Teste de viabilidade: ≥ 80%. Critério final na amostra nova: ≥ 75%, com limite inferior do IC ≥ 70%.
- Holdout trancado para a P3.

## Regra nova: contagem de tentativas

- A Fase 2 foi a **tentativa 1** (3 candidatos). Cada rodada da Fase 3 é uma nova tentativa, numerada e registrada **antes** de ser calculada.
- **[C]** Cada tentativa nos mesmos 484 pontos aumenta o otimismo. O relatório final informa quantas tentativas e quantos candidatos foram comparados até a escolha.
- A validação na amostra nova é feita **uma vez**, com o candidato escolhido.

## Candidatos possíveis (a escolher; [H] em todos)

| Candidato | Ideia | Por que pode funcionar | Risco |
|---|---|---|---|
| D. Embeddings de satélite | Vetores anuais (ex.: Google Satellite Embedding no GEE) antes e depois de t, ou a diferença entre eles | Resumem textura e sazonalidade multissensor que o NDVI não capta | Caixa-preta; muitas dimensões para poucos pontos (exige redução prévia, fixada antes) |
| E. Textura Sentinel-2 | GLCM e variância local, 10 m, a partir de 2017 | Adensamento de copas e perda do caráter graminoso mudam a textura | Só cobre t ≥ 2017 no pré-evento parcial; sem série longa |
| F. Série intra-anual densa | Harmônicos ou CCDC do Landsat/Sentinel-2 (amplitude e fase sazonal) | A macega e as lenhosas alteram a fenologia | Mais processamento; o NDVI de novo (circularidade) |
| G. Idade da pastagem + D ou E | Combinar a variável mais forte da Fase 2 com uma fonte nova | Aproveita o sinal já visto | Usa informação vista na tentativa 1 |

## Tentativa 2 — registrada em 2026-12-19, antes de qualquer cálculo (D15)

**Dados:** `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` (2017–2024; 64 dimensões; 10 m; norma 1).
- **Restrição:** o período antes de t (t−3..t−1) não é coberto para quase todos os pontos.
- O embedding mede só o estado e a mudança **dentro da janela** t..t+3.

**Variáveis do candidato D** (fixadas agora; nada é ajustado aos rótulos):

| Variável | Cálculo |
|---|---|
| D1 — mudança na janela | 1 − cos(e_t, e_t+3) |
| D2_t3 — semelhança com savana no fim | cos(e_t+3, savana local) − cos(e_t+3, pastagem local) |
| D3 — deslocamento rumo à savana | D2(t+3) − D2(t) |

- **e_ano:** média dos pixels de 10 m dentro do pixel de 30 m do ponto.
- **Protótipos locais:** mediana banda a banda dos pixels de savana estável (classe 4 em todos os anos de 2017 a 2024) e de pastagem estável (classe 15), num anel de 60 m a 2 km do ponto, a 30 m.
- **Mínimo:** 20 pixels de cada classe; abaixo disso, D2 e D3 ficam vazios.
- **Faltantes no modelo:** mediana + indicador de faltante, como no candidato A.
- **Scripts:** `src/python/f3_24_gerar_embeddings.py` → `src/gee/24_embeddings_p1.js` (exporta os vetores crus) → `src/python/f3_25_variaveis_embeddings.py` (calcula D1–D3).

**Candidatos da tentativa 2:**
- **D:** D1, D2_t3, D3;
- **G:** D + as variáveis do candidato A da Fase 2 (idade da pastagem em t−1, vigor e biomassa antes de t, fogo na janela).

**Regras de comparação:** as mesmas da Fase 2 (`docs/plano_etapa3_detector.md`):
- só eventos (estrato E);
- regressão logística padronizada, sem seleção de variáveis;
- validação cruzada por blocos de 1° (5 grupos, 20 repetições, mesma semente);
- precisão no limiar de sensibilidade ≥ 50%;
- fica o mais simples se a diferença for < 3 p.p. (D < G);
- teste de viabilidade ≥ 80%;
- mesmas sensibilidades.

**Comparação com a tentativa 1:** o relatório mostra lado a lado os 5 candidatos (A, B, C, D, G). O teste de viabilidade só é aplicado ao escolhido da tentativa 2.

**Riscos declarados:**
- **[L]** Os protótipos usam classes do MapBiomas, embora de áreas estáveis.
- **[L]** O estado anterior à regeneração não é medido pelo embedding. G compensa em parte, com as variáveis do mapa.
- **[L]** Intérprete único (D14), mantido por decisão de Mario.
- **[C]** Tentativa 2: cada comparação nos mesmos 484 pontos aumenta o otimismo da escolha.

## Resultado da tentativa 2 (2026-12-19)

D foi o escolhido (73,3%) e **não passou** no teste de viabilidade; G teve 76,0%. Detalhes e leitura em `results/fase3/tentativa2/tentativa2_comparacao.md`. A próxima decisão é de Mario: nova tentativa de detector ou melhoria da referência.

## Etapa 2b — Revisão dos negativos (registrada em 2026-12-19, antes de qualquer cálculo; D16)

**Por quê [E]:**
- Na reinterpretação, os pontos "não 1" da P1 se repetiram em só 57% dos casos, contra 93% dos "1" com curva ascendente.
- Esses negativos têm escore médio do detector G de 0,55, quase igual ao dos positivos.
- A Etapa 2 revisou só os positivos.

**O quê:**
- Reclassificar com a matriz v3 os **162 eventos (E) com categoria ≠ 1 na P1**.
- Protocolo da Etapa 2: alta resolução obrigatória, evidência e assinatura da curva registradas.
- Ferramenta com a matriz numa regra por linha (`src/python/f3_27_preparar_etapa2b.py` → `src/gee/27_ferramenta_etapa2b.js`).

**Rótulo revisto (fixado agora):**
- y = 1: 1a_adens ou 1a_herb (nos negativos revistos e nos positivos da Etapa 2);
- y = 0: 1c, 2 ou 3;
- fora: 1?, 4 e indet;
- os positivos mantêm a `categoria_final` da Etapa 2.

**Reavaliação (não é tentativa nova de detector):**
- **Decide:** o candidato **D**, já escolhido na tentativa 2, com as mesmas regras de validação cruzada e métrica.
- **Sensibilidades:** G; os eventos sem alta resolução excluídos; só 1a_adens.
- **Descritivo:** A, B e C, só para contexto.
- **Regra de decisão:**
  - se a precisão de D for ≥ 80%, ele segue para a Etapa 4 (validação em amostra nova, cega, fora do holdout);
  - se for < 80%, conclui-se que o teto **não** era só do rótulo, e a Fase 3 é reavaliada por Mario;
  - G nunca substitui D nesta decisão.

**Riscos declarados:**
- **[L]** Sem cegamento: o intérprete sabe que são negativos da P1.
- **[L]** Mesmo intérprete.
- **[C]** Revisar só os negativos pode deslocar o rótulo na direção de "mais regeneração". Os positivos já foram revistos e ficaram mais estritos na Etapa 2. O relatório informa quantos negativos viraram 1a.

