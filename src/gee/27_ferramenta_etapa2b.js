/**
 * 27_ferramenta_etapa2b.js — Rege-Nat-Cerrado, Fase 3, Etapa 2b (negativos dos eventos pela matriz v3, D16)
 * GERADO por src/python/f3_27_preparar_etapa2b.py a partir de
 * results/fase3/etapa2b/etapa2b_reclassificacao.csv — não edite a lista à mão.
 * ---------------------------------------------------------------------------
 * PARA QUE SERVE
 *   Reclassificar os 162 eventos (estrato E) que NÃO receberam categoria 1 na P1, pela matriz de
 *   decisão v3 (docs/plano_fase2_rotulo.md; D13): Q1 convertida? Q1b intensidade;
 *   Q2 era savana? Q3 pastagem implantada? Q4 a partir de t: componente arbóreo,
 *   trajetória das lenhosas e pastoreio → 1a / 1c / 1? / 2 / 3 / 4.
 *
 * O QUE MOSTRA (só imagens; NENHUMA camada MapBiomas — cegamento)   — VERSÃO 2
 *   - MINIATURAS no painel, uma por ano de t-4 a 2025 (janela de 1,2 km, período
 *     seco mai–set): Sentinel-2 a partir de 2016, Landsat antes. Anos da janela
 *     t-3..t+3 com rótulo em preto. O ponto (pixel de 30 m) em vermelho.
 *   - mapa com a imagem de satélite atual do Google e o ponto;
 *   - gráfico do NDVI do período seco, 1985–2025, no pixel, com t marcado;
 *   - link para o Google Earth Web (imagens históricas de alta resolução).
 *
 * COMO USAR
 *   1. Run. Escolha o código (P…; ordem embaralhada) no menu ou use "Próximo".
 *   2. Leia as miniaturas e o NDVI; use o Google Earth Web (link) para a alta
 *      resolução histórica quando as miniaturas não bastarem.
 *   3. Registre na planilha etapa2b_reclassificacao.csv todas as colunas (ver o
 *      cabeçalho), inclusive a evidência que decidiu e se houve alta resolução.
 *   Interprete na ordem dos códigos. Não volte para alterar respostas antigas
 *   depois de ver outros pontos (se precisar, registre no comentário).
 *
 * O QUE PODE QUEBRAR E COMO PERCEBER
 *   - Gráfico demora ou dá timeout: espere ou clique no ponto de novo.
 *   - Composição vazia (cinza) num ano: poucas imagens sem nuvem; use os anos vizinhos.
 * ---------------------------------------------------------------------------
 */


// [codigo, lon, lat, t]
var PONTOS = [
  ['P076', -46.881413, -20.208456, 2020],
  ['P438', -52.30014, -16.774825, 2020],
  ['P294', -48.619922, -13.200788, 2019],
  ['P571', -50.559205, -16.676999, 2020],
  ['P198', -43.117651, -6.88087, 2020],
  ['P717', -46.37099, -17.960601, 2020],
  ['P510', -46.622159, -6.619461, 2019],
  ['P047', -47.136894, -6.218722, 2020],
  ['P004', -46.05649, -15.893039, 2019],
  ['P424', -56.091121, -15.420884, 2021],
  ['P417', -46.548317, -20.05673, 2021],
  ['P740', -53.691541, -17.465809, 2019],
  ['P555', -48.650645, -10.966678, 2018],
  ['P594', -47.184055, -19.457374, 2018],
  ['P650', -52.293673, -15.830247, 2018],
  ['P044', -46.878179, -14.563892, 2020],
  ['P425', -47.748916, -15.343809, 2017],
  ['P739', -45.535826, -7.412314, 2021],
  ['P285', -55.457808, -14.647704, 2017],
  ['P542', -47.114795, -13.419079, 2019],
  ['P352', -48.081472, -18.075137, 2018],
  ['P615', -46.582004, -17.304652, 2020],
  ['P202', -48.268771, -7.338203, 2018],
  ['P461', -46.327332, -20.181776, 2020],
  ['P053', -48.442325, -15.385311, 2020],
  ['P393', -42.577045, -17.147536, 2019],
  ['P225', -47.390219, -10.878014, 2018],
  ['P108', -49.668256, -8.382494, 2017],
  ['P487', -50.593162, -14.289277, 2019],
  ['P457', -45.646858, -17.330523, 2019],
  ['P679', -45.934409, -20.580358, 2019],
  ['P330', -43.855528, -18.599843, 2017],
  ['P640', -45.72582, -17.270426, 2021],
  ['P474', -48.768414, -13.436596, 2021],
  ['P732', -48.217836, -18.788219, 2021],
  ['P032', -45.593498, -17.654725, 2021],
  ['P328', -42.764075, -13.824937, 2019],
  ['P700', -55.519253, -15.538384, 2018],
  ['P295', -46.044093, -15.874444, 2020],
  ['P695', -54.34776, -17.036774, 2017],
  ['P564', -42.387591, -5.547681, 2021],
  ['P095', -43.965481, -6.142186, 2020],
  ['P453', -44.173801, -6.471778, 2019],
  ['P656', -47.939988, -18.953958, 2018],
  ['P296', -47.970979, -7.207498, 2020],
  ['P156', -56.577019, -15.272123, 2020],
  ['P671', -52.051936, -15.826474, 2018],
  ['P368', -52.143295, -15.192353, 2019],
  ['P446', -48.489756, -16.22856, 2021],
  ['P477', -52.880901, -16.896367, 2017],
  ['P228', -51.441531, -15.757214, 2018],
  ['P114', -42.749522, -13.425277, 2020],
  ['P535', -56.572708, -15.300151, 2020],
  ['P528', -43.970063, -8.783502, 2019],
  ['P233', -42.430171, -16.868879, 2017],
  ['P315', -47.054698, -11.727731, 2021],
  ['P415', -44.050103, -18.828374, 2019],
  ['P071', -51.275522, -16.781293, 2021],
  ['P272', -43.633464, -6.627007, 2018],
  ['P117', -46.896504, -17.408137, 2019],
  ['P549', -47.052542, -14.801316, 2019],
  ['P268', -42.668673, -15.7114, 2020],
  ['P038', -43.194188, -16.380016, 2020],
  ['P220', -48.139144, -15.082938, 2017],
  ['P636', -48.390313, -13.312359, 2020],
  ['P574', -49.593876, -9.814858, 2018],
  ['P545', -42.605073, -14.032448, 2020],
  ['P529', -49.114714, -15.814347, 2017],
  ['P589', -46.116318, -16.52689, 2019],
  ['P381', -47.500172, -17.96114, 2017],
  ['P262', -56.31561, -15.099647, 2021],
  ['P015', -47.180821, -8.985623, 2021],
  ['P581', -47.192679, -11.69593, 2017],
  ['P653', -53.532809, -17.577919, 2019],
  ['P421', -47.513378, -9.746676, 2019],
  ['P572', -47.761582, -12.28801, 2018],
  ['P747', -45.142364, -12.83697, 2021],
  ['P384', -54.905884, -15.032004, 2017],
  ['P436', -48.300032, -10.431192, 2019],
  ['P088', -44.219615, -19.058792, 2018],
  ['P704', -46.756367, -12.322505, 2018],
  ['P062', -44.94213, -15.831055, 2017],
  ['P451', -46.869286, -6.606256, 2020],
  ['P087', -44.085137, -18.737554, 2018],
  ['P363', -52.850718, -17.659037, 2019],
  ['P277', -47.673996, -6.627546, 2018],
  ['P729', -42.484878, -16.564889, 2019],
  ['P356', -46.586047, -19.576221, 2020],
  ['P688', -47.773709, -7.047149, 2019],
  ['P312', -47.91708, -8.370098, 2021],
  ['P127', -54.178787, -18.952072, 2017],
  ['P710', -44.724648, -17.964374, 2019],
  ['P480', -45.924707, -16.880467, 2021],
  ['P492', -56.627684, -15.648607, 2019],
  ['P165', -46.826975, -14.498404, 2017],
  ['P548', -49.367231, -8.964333, 2018],
  ['P748', -54.978108, -14.994813, 2020],
  ['P517', -47.432799, -5.692669, 2017],
  ['P203', -47.717924, -11.656584, 2018],
  ['P070', -47.18675, -17.674937, 2017],
  ['P056', -47.277839, -12.444586, 2018],
  ['P533', -46.362366, -15.48179, 2021],
  ['P738', -55.53138, -14.368239, 2018],
  ['P129', -49.679306, -7.717921, 2018],
  ['P466', -55.202328, -15.03416, 2019],
  ['P731', -44.260308, -19.288401, 2019],
  ['P541', -42.996918, -3.375554, 2019],
  ['P374', -44.417154, -18.637302, 2019],
  ['P012', -44.654849, -15.645912, 2019],
  ['P507', -55.404179, -14.829074, 2021],
  ['P652', -47.089193, -20.222739, 2021],
  ['P082', -43.66203, -7.653781, 2019],
  ['P705', -47.879621, -15.420076, 2019],
  ['P618', -45.551996, -9.396063, 2019],
  ['P647', -42.048836, -4.334686, 2017],
  ['P266', -47.018855, -12.53298, 2019],
  ['P562', -49.675533, -8.016251, 2019],
  ['P026', -48.035928, -12.655331, 2021],
  ['P486', -42.469517, -5.490817, 2019],
  ['P142', -56.376516, -15.545391, 2021],
  ['P560', -48.206518, -13.105926, 2020],
  ['P635', -49.90622, -7.854554, 2017],
  ['P454', -44.77127, -17.857115, 2021],
  ['P580', -56.478654, -14.403542, 2017],
  ['P439', -55.817045, -15.117164, 2019],
  ['P644', -44.196169, -18.758036, 2019],
  ['P105', -48.587853, -11.252073, 2018],
  ['P077', -47.362461, -14.578714, 2018],
  ['P621', -45.502409, -17.310311, 2019],
  ['P348', -49.812975, -8.847372, 2017],
  ['P050', -43.979765, -6.520556, 2018],
  ['P702', -46.622428, -18.519533, 2019],
  ['P150', -50.314774, -15.043592, 2019],
  ['P749', -42.904212, -17.499766, 2017],
  ['P321', -55.645646, -15.896812, 2018],
  ['P140', -48.056679, -15.277783, 2020],
  ['P335', -53.100809, -17.889994, 2020],
  ['P080', -47.340093, -7.786372, 2017],
  ['P608', -49.178046, -10.371634, 2018],
  ['P231', -46.295801, -19.51855, 2017],
  ['P319', -43.848521, -18.613048, 2018],
  ['P351', -43.145409, -5.4256, 2021],
  ['P678', -52.763132, -14.740141, 2018],
  ['P582', -47.020472, -11.815586, 2019],
  ['P244', -48.429659, -13.513941, 2019],
  ['P325', -52.710581, -17.898348, 2019],
  ['P419', -44.976086, -18.767199, 2020],
  ['P036', -54.465799, -17.237817, 2018],
  ['P669', -47.963973, -6.246211, 2020],
  ['P227', -47.873961, -7.405307, 2020],
  ['P020', -45.927671, -16.032098, 2018],
  ['P460', -47.931364, -12.599276, 2017],
  ['P689', -58.326848, -15.005324, 2019],
  ['P317', -55.765571, -15.959065, 2020],
  ['P412', -43.245661, -18.104242, 2017],
  ['P682', -55.286679, -15.993021, 2017],
  ['P499', -49.458859, -8.606175, 2021],
  ['P400', -53.669173, -15.859083, 2020],
  ['P103', -47.786915, -8.325092, 2020],
  ['P660', -48.243169, -15.634324, 2017],
  ['P089', -42.474637, -17.037582, 2021],
  ['P736', -47.006189, -20.073169, 2021]
];

// ---------- Landsat Coleção 2 nível 2: harmonização, máscara de nuvem, escala ----------
function prepLandsat(img, azul, verde, verm, nir, swir1, swir2) {
  var qa = img.select('QA_PIXEL');
  var limpo = qa.bitwiseAnd(1 << 3).eq(0).and(qa.bitwiseAnd(1 << 4).eq(0));   // nuvem e sombra
  return img.select([azul, verde, verm, nir, swir1, swir2], ['azul', 'verde', 'verm', 'nir', 'swir1', 'swir2'])
    .multiply(0.0000275).add(-0.2).updateMask(limpo)
    .copyProperties(img, ['system:time_start']);
}
var L5 = ee.ImageCollection('LANDSAT/LT05/C02/T1_L2').map(function (i) { return prepLandsat(i, 'SR_B1', 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B7'); });
var L7 = ee.ImageCollection('LANDSAT/LE07/C02/T1_L2').map(function (i) { return prepLandsat(i, 'SR_B1', 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B7'); });
var L8 = ee.ImageCollection('LANDSAT/LC08/C02/T1_L2').map(function (i) { return prepLandsat(i, 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'); });
var L9 = ee.ImageCollection('LANDSAT/LC09/C02/T1_L2').map(function (i) { return prepLandsat(i, 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'); });
var LANDSAT = L5.merge(L7).merge(L8).merge(L9);

// Composição mediana do período seco (maio a setembro) de um ano, recortada perto do ponto.
function secaLandsat(ano, regiao) {
  return LANDSAT.filterBounds(regiao)
    .filterDate(ee.Date.fromYMD(ano, 5, 1), ee.Date.fromYMD(ano, 10, 1))
    .median().clip(regiao);
}
function secaS2(ano, regiao) {
  return ee.ImageCollection('COPERNICUS/S2_HARMONIZED').filterBounds(regiao)
    .filterDate(ee.Date.fromYMD(ano, 5, 1), ee.Date.fromYMD(ano, 10, 1))
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 20))
    .median().divide(10000).clip(regiao);
}

var VIS_NAT = {bands: ['verm', 'verde', 'azul'], min: 0.0, max: 0.15, gamma: 1.3};
var VIS_FALSA = {bands: ['swir1', 'nir', 'verm'], min: 0.0, max: 0.4};
var VIS_S2 = {bands: ['B4', 'B3', 'B2'], min: 0.0, max: 0.15, gamma: 1.3};

// ---------- Interface ----------
Map.setOptions('SATELLITE');
var painel = ui.Panel({style: {width: '560px'}});
ui.root.insert(0, painel);

var codigos = PONTOS.map(function (p) { return p[0]; });
var seletor = ui.Select({items: codigos, placeholder: 'Escolha o ponto'});
var info = ui.Label('');
var linkGE = ui.Label('', {color: '1a73e8'});
var areaGrafico = ui.Panel();
var areaMini = ui.Panel({layout: ui.Panel.Layout.flow('horizontal', true)});
var botaoAnt = ui.Button('◀ Anterior');
var botaoProx = ui.Button('Próximo ▶');

painel.add(ui.Label('Etapa 2b — negativos dos eventos (matriz v3) — Rege-Nat-Cerrado', {fontWeight: 'bold', fontSize: '16px'}));
painel.add(ui.Label('MATRIZ (uma regra por linha):', {fontWeight: 'bold'}));
painel.add(ui.Label('• Sem componente arbóreo  →  2 (ou 3 se outra mudança)'));
painel.add(ui.Label('• Lenhosas AUMENTAM + pastoreio REDUZIDO  →  1a_adens'));
painel.add(ui.Label('• Lenhosas ESTÁVEIS + pastoreio REDUZIDO (perda do caráter graminoso na alta resolução)  →  1a_herb'));
painel.add(ui.Label('• Lenhosas AUMENTAM + pastoreio ATIVO  →  1c'));
painel.add(ui.Label('• Lenhosas ESTÁVEIS + pastoreio ATIVO  →  2 (pasto sujo estável)'));
painel.add(ui.Label('• Sem alta resolução na janela  →  1? ou 4'));
painel.add(ui.Label('Q1 convertida? (inclui conversão parcial: correntão, raleamento, queima) · Q1b intensidade · Q2 era savana? · Q3 pastagem implantada?', {fontSize: '12px'}));
painel.add(ui.Label('Pastoreio reduzido: macega seca no início/meio da seca (sem pastejo intenso na época úmida). Gráfico 2: NDTI alto na seca = material seco [H]', {fontSize: '12px'}));
painel.add(ui.Label('Registre a evidência que decidiu (alta resolução / Sentinel-2 / curva) e se houve alta resolução na janela.', {fontSize: '12px', color: '666666'}));
painel.add(seletor);
painel.add(ui.Panel([botaoAnt, botaoProx], ui.Panel.Layout.flow('horizontal')));
painel.add(info);
painel.add(linkGE);
painel.add(areaMini);
painel.add(areaGrafico);

function mostrar(codigo) {
  var p = PONTOS.filter(function (x) { return x[0] === codigo; })[0];
  var lon = p[1], lat = p[2], t = p[3];
  var ponto = ee.Geometry.Point([lon, lat]);
  var regiao = ponto.buffer(1500).bounds();

  Map.layers().reset();
  Map.centerObject(ponto, 16);   // fundo: imagem de satélite atual do Google

  // Contorno do pixel de 30 m, para o mapa e para as miniaturas.
  var contorno = ee.Image().paint(ee.FeatureCollection([ee.Feature(ponto.buffer(15).bounds())]), 1, 2)
    .visualize({palette: ['ff0000']});
  Map.addLayer(contorno, {}, 'Ponto (30 m)');

  // MINIATURAS (v2): uma por ano, de t-4 a 2025, todas na mesma janela de 1,2 km.
  // Sentinel-2 (10 m) a partir de 2016; Landsat (30 m) antes disso.
  // Carregam em paralelo e são bem mais rápidas que camadas no mapa.
  var caixa = ponto.buffer(600).bounds();
  areaMini.clear();
  for (var ano = t - 4; ano <= 2025; ano++) {
    var usaS2 = ano >= 2016;
    var base = usaS2 ? secaS2(ano, caixa).visualize(VIS_S2) : secaLandsat(ano, caixa).visualize(VIS_NAT);
    var rot = ano + (ano === t ? ' (t)' : '') + (usaS2 ? ' S2' : ' L');
    var corRot = (ano >= t - 3 && ano <= t + 3) ? '000000' : '999999';   // janela em preto
    areaMini.add(ui.Panel([
      ui.Label(rot, {fontSize: '11px', margin: '0', color: corRot}),
      ui.Thumbnail({image: base.blend(contorno), params: {region: caixa, dimensions: 120, format: 'png'},
                    style: {margin: '0'}})
    ], ui.Panel.Layout.flow('vertical'), {margin: '2px'}));
  }

  info.setValue(codigo + '  ·  centro da janela t = ' + t + '  ·  lon ' + lon.toFixed(5) + ', lat ' + lat.toFixed(5) +
                '  ·  janela de interpretação: ' + (t - 3) + '–' + (t + 3));
  linkGE.setValue('Abrir no Google Earth Web (alta resolução, histórico)');
  linkGE.setUrl('https://earth.google.com/web/@' + lat + ',' + lon + ',600a,800d,35y,0h,0t,0r');

  // NDVI do período seco, 1985–2025, no ponto.
  var anos = ee.List.sequence(1985, 2025);
  var serie = ee.ImageCollection(anos.map(function (ano) {
    ano = ee.Number(ano);
    var img = LANDSAT.filterBounds(ponto)
      .filterDate(ee.Date.fromYMD(ano, 5, 1), ee.Date.fromYMD(ano, 10, 1)).median();
    var ndvi = ee.Algorithms.If(img.bandNames().size().gt(0),
      img.normalizedDifference(['nir', 'verm']).rename('NDVI'),
      ee.Image().rename('NDVI'));
    return ee.Image(ndvi).set('system:time_start', ee.Date.fromYMD(ano, 7, 1).millis());
  }));
  var grafico = ui.Chart.image.series({imageCollection: serie, region: ponto.buffer(15), reducer: ee.Reducer.mean(), scale: 30})
    .setOptions({title: 'NDVI período seco (mai–set) — t = ' + t + '; janela ' + (t - 3) + '–' + (t + 3),
                 hAxis: {title: 'Ano'}, vAxis: {title: 'NDVI', viewWindow: {min: 0, max: 0.9}},
                 lineWidth: 1, pointSize: 3, legend: {position: 'none'}});
  areaGrafico.clear();
  areaGrafico.add(grafico);

  // GRÁFICO 2 (Etapa 2): cada observação Landsat sem nuvem de t-4 a t+4 no pixel,
  // com NDVI e NDTI = (SWIR1 - SWIR2)/(SWIR1 + SWIR2). O NDTI responde a material
  // seco (palha, macega) [H]: mostra o ciclo dentro do ano, que o gráfico anual esconde.
  var obs = LANDSAT.filterBounds(ponto)
    .filterDate(ee.Date.fromYMD(t - 4, 1, 1), ee.Date.fromYMD(Math.min(t + 4, 2025), 12, 31))
    .map(function (img) {
      return img.normalizedDifference(['nir', 'verm']).rename('NDVI')
        .addBands(img.normalizedDifference(['swir1', 'swir2']).rename('NDTI'))
        .copyProperties(img, ['system:time_start']);
    });
  var grafico2 = ui.Chart.image.series({imageCollection: obs, region: ponto.buffer(15), reducer: ee.Reducer.mean(), scale: 30})
    .setOptions({title: 'Observações Landsat t-4..t+4 — NDVI e NDTI (material seco) — t = ' + t,
                 hAxis: {title: 'Data'}, vAxis: {title: 'Índice'}, lineWidth: 0, pointSize: 3});
  areaGrafico.add(grafico2);
}

seletor.onChange(mostrar);
function passo(delta) {
  var i = codigos.indexOf(seletor.getValue());
  var j = Math.min(codigos.length - 1, Math.max(0, (i < 0 ? 0 : i + delta)));
  seletor.setValue(codigos[j]);   // dispara mostrar()
}
botaoProx.onClick(function () { passo(1); });
botaoAnt.onClick(function () { passo(-1); });
seletor.setValue(codigos[0]);
