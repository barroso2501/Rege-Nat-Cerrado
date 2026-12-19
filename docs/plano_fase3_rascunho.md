# Fase 3 — Continuação exploratória do detector (rascunho para aprovação)

**Situação:** rascunho (2026-12-19, D14). Nada é calculado antes de Mario aprovar as regras.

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

## Decisões que Mario precisa tomar antes de começar

1. Quais candidatos entram na tentativa 2 (recomendado: no máximo 2–3).
2. Como reduzir a dimensão dos embeddings, se D entrar (fixar antes).
3. Se haverá um segundo intérprete numa subamostra da validação.
