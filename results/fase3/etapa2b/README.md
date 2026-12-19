# Etapa 2b — Reclassificação dos negativos dos eventos (D16)

**O quê:** os 162 eventos (estrato E) que **não** receberam categoria 1 na P1. A Etapa 2 revisou só os positivos.

**Ferramenta:** `src/gee/27_ferramenta_etapa2b.js`. É a mesma da Etapa 2, com a matriz em **uma regra por linha**.
**Planilha:** `etapa2b_reclassificacao.csv`. Mesmas colunas da Etapa 2; os valores permitidos estão em `results/fase2_rotulo/etapa2/README.md`.

**Na categoria, use direto os subtipos:**
- `1a_adens`: lenhosas aumentam + pastoreio reduzido;
- `1a_herb`: lenhosas estáveis + pastoreio reduzido, com perda do caráter graminoso na alta resolução;
- `1c`: lenhosas aumentam + pastoreio ativo;
- `2`: sem árvores, ou pasto sujo estável; `3`: outra mudança (incluindo reconversão até t+3);
- `1?`: sem alta resolução para classificar; `4`: incerto.

**Cuidados:**
- Abra **sempre** o histórico do Google Earth.
- Registre a evidência que decidiu e a assinatura da curva.
- Não consulte a categoria nem o comentário da P1.
- **[L]** Você sabe que estes pontos foram "não regeneração" na P1 (sem cegamento). É dado de projeto, não validação.
