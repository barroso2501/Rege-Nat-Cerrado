"""
f3_24_gerar_embeddings.py — Rege-Nat-Cerrado, Fase 3, tentativa 2 (candidatos D e G)

O QUE FAZ
    Gera src/gee/24_embeddings_p1.js com os 750 pontos da P1 embutidos (código, lon,
    lat, t). O script GEE calcula, para cada ponto, as 3 variáveis do candidato D
    (docs/plano_fase3_rascunho.md, D15):
      D1 = 1 − cos(e_t, e_t+3)                        mudança dentro da janela
      D2(ano) = cos(e_ano, savana_local) − cos(e_ano, pastagem_local)
      D2_t3 = D2(t+3)                                 semelhança com savana no fim
      D3 = D2(t+3) − D2(t)                            deslocamento rumo à savana
    e_ano: média dos pixels de 10 m do embedding anual dentro do pixel de 30 m do ponto.
    Protótipos locais (raio de 2 km): mediana, banda a banda, do embedding dos pixels
    que o MapBiomas C11 mantém como savana (classe 4) ou pastagem (classe 15) em
    TODOS os anos de 2017 a 2024. O ponto fica fora do protótipo: anel de 60 m a 2 km.

    Dados: GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL (2017–2024; 64 bandas A00–A63;
    vetores de norma 1). Como t+3 ≤ 2024 para todos os pontos (t ≤ 2021), D1–D3 existem
    para todos. O período antes de t não é coberto (restrição declarada na D15).

COMO RODAR (da raiz do repositório)
    python src/python/f3_24_gerar_embeddings.py
    No GEE: rode src/gee/24_embeddings_p1.js e inicie a tarefa F3_24_embeddings.

O QUE PODE QUEBRAR E COMO PERCEBER
    - FileNotFoundError: rode da raiz do repositório.
    - Só usa a biblioteca padrão.
"""

import csv
from pathlib import Path

ENTRADA = Path("results/f1/amostra_p1_interpretacao.csv")
SAIDA = Path("src/gee/24_embeddings_p1.js")

MODELO = r"""/**
 * 24_embeddings_p1.js — Rege-Nat-Cerrado, Fase 3, tentativa 2 (candidato D)
 * GERADO por src/python/f3_24_gerar_embeddings.py — não edite a lista à mão.
 * ---------------------------------------------------------------------------
 * O QUE FAZ
 *   Para cada um dos 750 pontos da P1, exporta os vetores do embedding anual do
 *   Google (2017–2024) no ponto (anos t e t+3) e os protótipos locais (raio de 2 km)
 *   de savana estável e pastagem estável do MapBiomas C11 nos mesmos anos:
 *   6 × 64 colunas + n_sav, n_pas. D1–D3 são calculados depois, em Python.
 *
 * COMO USAR
 *   Run → Tasks → F3_24_embeddings → Run. Me envie o CSV.
 *
 * O QUE PODE QUEBRAR E COMO PERCEBER
 *   - Colunas savT_, savT3_, pasT_ e pasT3_ vazias: sem savana ou pastagem estável no raio de 2 km.
 *     É esperado em alguns pontos (regra: n < 20 pixels → sem D2/D3).
 *   - Tarefa muito lenta (> 6 h) ou "computation timed out": me avise para dividir os
 *     pontos em lotes.
 * ---------------------------------------------------------------------------
 */

var EMB = ee.ImageCollection('GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL');
var COB = ee.Image('projects/mapbiomas-public/assets/brazil/lulc/collection11/mapbiomas_brazil_collection11_coverage_v3');
var BANDAS = EMB.first().bandNames();       // A00 … A63
var RAIO = 2000, EXCLUI = 60, MIN_PIX = 20;

// Máscaras de classe estável 2017–2024.
function estavel(classe) {
  var m = ee.Image(1);
  for (var a = 2017; a <= 2024; a++) { m = m.and(COB.select('classification_' + a).eq(classe)); }
  return m.selfMask();
}
var SAV = estavel(4), PAS = estavel(15);

// [codigo, lon, lat, t]
var PONTOS = [
/*__PONTOS__*/
];
var fc = ee.FeatureCollection(PONTOS.map(function (p) {
  return ee.Feature(ee.Geometry.Point([p[1], p[2]]), {codigo: p[0], t: p[3]});
}));

function embAno(ano, geom) {
  ano = ee.Number(ano);
  return EMB.filterBounds(geom).filterDate(ee.Date.fromYMD(ano, 1, 1), ee.Date.fromYMD(ano.add(1), 1, 1)).mosaic();
}
// Exporta os vetores crus (64 valores cada); os cossenos e D1–D3 são calculados em
// Python (src/python/f3_25_variaveis_embeddings.py). Assim, valores ausentes não
// derrubam a tarefa e a conta fica auditável.
var saida = fc.map(function (f) {
  var t = ee.Number(f.get('t'));
  var pix = f.geometry().buffer(15).bounds();
  var anel = f.geometry().buffer(RAIO).difference(f.geometry().buffer(EXCLUI), 1);
  function media(ano, prefixo) {
    return embAno(ano, pix).regexpRename('^', prefixo)
      .reduceRegion({reducer: ee.Reducer.mean(), geometry: pix, scale: 10});
  }
  function prototipo(ano, mascara, prefixo) {
    return embAno(ano, anel).updateMask(mascara).regexpRename('^', prefixo)
      .reduceRegion({reducer: ee.Reducer.median(), geometry: anel, scale: 30, maxPixels: 1e8, tileScale: 4});
  }
  var nSav = SAV.reduceRegion({reducer: ee.Reducer.count(), geometry: anel, scale: 30, maxPixels: 1e8}).values().get(0);
  var nPas = PAS.reduceRegion({reducer: ee.Reducer.count(), geometry: anel, scale: 30, maxPixels: 1e8}).values().get(0);
  var d = ee.Dictionary(media(t, 'eT_'))
    .combine(media(t.add(3), 'eT3_'))
    .combine(prototipo(t, SAV, 'savT_')).combine(prototipo(t, PAS, 'pasT_'))
    .combine(prototipo(t.add(3), SAV, 'savT3_')).combine(prototipo(t.add(3), PAS, 'pasT3_'));
  return ee.Feature(null, d).set({codigo: f.get('codigo'), t: t, n_sav: nSav, n_pas: nPas});
});

Export.table.toDrive({collection: saida, description: 'F3_24_embeddings', folder: 'RegeNat', fileFormat: 'CSV'});
"""

with ENTRADA.open(newline="", encoding="utf-8") as fh:
    linhas = list(csv.DictReader(fh))
pontos = ",\n".join(f"  ['{r['codigo']}', {r['lon']}, {r['lat']}, {int(r['ano_referencia_t'])}]" for r in linhas)
SAIDA.write_text(MODELO.replace("/*__PONTOS__*/", pontos), encoding="utf-8")
print(f"{len(linhas)} pontos → {SAIDA}")
