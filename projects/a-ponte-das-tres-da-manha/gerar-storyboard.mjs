// Storyboard de "A Ponte das Três da Manhã", alinhado aos tempos REAIS da narração (palavras.json).
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit.
// A ponte é a `ponte_viga` (variante baixa: tabuleiro a 3 m); as margens são dois platôs (forma) na altura do tabuleiro,
// para os carros e as pessoas entrarem na ponte no mesmo nível. Os carros "somem" com `some` + clarão de luz + raios.
// Loop: a cena do gancho (carro sumindo) e o fim (o homem sumindo, depois um novo carro chegando) usam o mesmo enquadramento.
// Também escreve sons.json para mixar-sons.mjs. Obs.: "anim.pos" do motor tem defeito; não é usado.
// Rode: node projects/<nome>/gerar-storyboard.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/a-ponte-das-tres-da-manha');
const palavras = JSON.parse(fs.readFileSync(path.join(pasta, 'palavras.json'), 'utf8'));
const voz = JSON.parse(fs.readFileSync(path.join(pasta, 'voz.json'), 'utf8'));
const DUR = +(voz.duracao + 0.5).toFixed(2);

const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
const tok = palavras.map((p) => norm(p.palavra));
let cursor = 0;
function T(frase) {
  const seq = frase.split(/\s+/).map(norm).filter(Boolean);
  for (let i = cursor; i <= tok.length - seq.length; i++) {
    if (seq.every((t, k) => tok[i + k] === t)) { cursor = i + 1; return +palavras[i].inicio.toFixed(2); }
  }
  throw new Error(`Não achei na narração: "${frase}" (depois da palavra ${cursor}).`);
}
const r2 = (x) => +x.toFixed(2);

const M = [
  0,
  T('E nunca chegou'),
  T('E ele não foi'),
  T('Caio era vigia'),
  T('Todo dia'),
  T('E no meio do caminho'),
  T('Sem barulho'),
  T('Sem nenhum pedaço'),
  T('Em um mês'),
  T('Sete carros que'),
  T('Ninguém acreditava'),
  T('Então numa noite'),
  T('Às três em ponto'),
  T('No meio do caminho a chuva'),
  T('a chuva parou'),
  T('E tudo ficou'),
  T('Do outro lado'),
  T('Só que lá'),
  T('E os motoristas'),
  T('Um velhinho'),
  T('Caio se virou'),
  T('Mas a ponte'),
  T('Na noite seguinte'),
  T('E às três da manhã ele viu'),
  T('E nunca chegar'),
  T('E você'),
  DUR,
];
cursor = 0;
const W = {};
W.sumia = T('sumia');
W.batida = T('Sem batida');
W.parados = T('Parados');
W.farois = T('Com os faróis');
W.demorou = T('você demorou');
W.naoExistia = T('não existia');

const S = [];
const SONS = [];
const SILENCIO = [];
const som = (s, t, ganho, extra = {}) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}), ...extra });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco ----------
const mk = (id, preset, base = {}) => (pos, giro, o = {}) => ({ id, preset, pos, giro, ...o, overrides: { ...base, ...(o.overrides || {}) } });
const CAIO_LOOK = { top: { color: '#3d5a80', stripe: null, sleeves: 'long' }, bottom: { color: '#2b2f36', type: 'pants' }, hat: { type: 'cap', color: '#1f2a3a' }, hair: { style: 'short', color: '#2a1d14' }, shoes: '#1e1e1e' };
const CAIO = mk('caio', 'homem', CAIO_LOOK);
const NOVO = mk('novoVigia', 'homem', { top: { color: '#7a5a2e', stripe: null, sleeves: 'long' }, bottom: { color: '#3a3a3a', type: 'pants' }, hat: { type: 'cap', color: '#8a1c1c' }, hair: { style: 'curly', color: '#1a1a1a' }, face: { mustache: true } });
const VELHO = mk('velhinho', 'velhinho', { top: { color: '#5a4a3a', stripe: null, sleeves: 'long' } });
const VIZ = mk('vizinha', 'mulher', { top: { color: '#b0563a', stripe: null, sleeves: 'long' } });
const olhaCam = (t) => ({ viraPara: [{ em: t, alvo: 'camera' }] });

const AMB = {
  chuva: { fundo: 'cidade', chao: 'grama', horario: 'nublado', clima: 'chuva' },
  seco: { fundo: 'cidade', chao: 'grama', horario: 'nublado' },
  dia: { fundo: 'cidade', chao: 'grama', horario: 'dia' },
};
const TAM = { luz: 0.035, fumaca: 0.04, vapor: 0.045, agua: 0.03, ar: 0.03 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const ETQ = (a, b, txt, pos = [0.26, 0.1]) => ({ tipo: 'etiqueta', texto: txt, pos, de: a, ate: b });
const pb = (a, b, zoom = 1.06) => ({ tipo: 'pretoebranco', de: a, ate: b, zoom });

// ---------- o lugar: rio, ponte, margens na altura do tabuleiro ----------
const H = 3;          // tabuleiro da ponte
const G = 2.95;       // topo das margens (grama)
const PISTA = 3.08;   // asfalto (ponte e ruas das margens)
const LANE = -1.6;    // faixa dos carros que atravessam (sentido +x)
const margens = (comPonte = true, someEm = null) => [
  { id: 'agua', asset: 'forma', params: { tipo: 'caixa', tamanho: [20, 0.1, 220], cor: '#2c6a94' }, pos: [0, 0, 0] },
  ...(comPonte ? [{ id: 'ponte', asset: 'ponte_viga', variante: 'baixa', pos: [0, 0, 0], ...(someEm != null ? { some: someEm } : {}) }] : []),
  { id: 'margemE', asset: 'forma', params: { tipo: 'caixa', tamanho: [60, G, 220], cor: '#4f8f45' }, pos: [-39, 0, 0] },
  { id: 'margemD', asset: 'forma', params: { tipo: 'caixa', tamanho: [60, G, 220], cor: '#4f8f45' }, pos: [39, 0, 0] },
  { id: 'ruaE', asset: 'forma', params: { tipo: 'caixa', tamanho: [52, 0.13, 6.8], cor: '#3a3d42' }, pos: [-42, G, 0] },
  { id: 'ruaD', asset: 'forma', params: { tipo: 'caixa', tamanho: [52, 0.13, 6.8], cor: '#3a3d42' }, pos: [42, G, 0] },
];
// cabine do vigia (montada com forma) — lado esquerdo; a "cidade igualzinha" tem uma cópia do outro lado
const cabine = (x = -19, sufixo = '') => [
  { id: 'cab' + sufixo, asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 2.4, 2], cor: '#d8cfb8' }, pos: [x, G, 5.7] },
  { id: 'cabTeto' + sufixo, asset: 'forma', params: { tipo: 'caixa', tamanho: [2.9, 0.16, 2.7], cor: '#7a3b2e' }, pos: [x, G + 2.4, 5.7] },
  { id: 'cabJan' + sufixo, asset: 'forma', params: { tipo: 'caixa', tamanho: [1.3, 0.8, 0.05], cor: '#ffd98a', emissivo: true }, pos: [x, G + 1.15, 4.68], anim: { pulsa: 0.02 } },
  { id: 'cabPorta' + sufixo, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.05, 1.9, 0.8], cor: '#4a3020' }, pos: [x + 1.11, G, 5.9] },
  { id: 'poste' + sufixo, asset: 'poste_luz', pos: [x + 2.4, G, 4.3], giro: 180 },
];
const cidade = () => [
  { id: 'casaE1', asset: 'casa_simples', variante: 'amarela', pos: [-28, G, -10] },
  { id: 'casaE2', asset: 'casa_simples', variante: 'azul', pos: [-38, G, -10] },
  { id: 'casaD1', asset: 'casa_simples', variante: 'amarela', pos: [28, G, -10] },
  { id: 'casaD2', asset: 'casa_simples', variante: 'azul', pos: [38, G, -10] },
  { id: 'arvE', asset: 'arvore_redonda', variante: 'escura', pos: [-23, G, -6], params: { seed: 3 }, anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.45 } } },
  { id: 'arvD', asset: 'arvore_redonda', variante: 'escura', pos: [23, G, -6], params: { seed: 3 }, anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.45 } } },
  { id: 'arvE2', asset: 'arvore_pinheiro', pos: [-14, G, 12], anim: { oscila: { eixo: 'z', amp: 0.05, freq: 0.4 } } },
  { id: 'arvD2', asset: 'arvore_pinheiro', pos: [14, G, 12], anim: { oscila: { eixo: 'z', amp: 0.05, freq: 0.4 } } },
];
const lugar = (o = {}) => [...margens(o.ponte !== false, o.ponteSome), ...cidade(), ...cabine(), ...(o.copia ? cabine(19, 'D') : [])];
const rio = () => fl('agua', [-3, 0.15, -30], [-3, 0.15, 30], { taxa: 10 });
const luzPoste = (x = -16.6) => fl('luz', [x, G + 5.6, 4.9], [x, G + 3.5, 4.9], { taxa: 5 });

// carros
const CORES = [['carro_sedan', 'branco'], ['carro_hatch', 'vermelho'], ['carro_sedan', 'azul'], ['carro_hatch', 'amarelo'], ['carro_sedan', 'verde'], ['carro_hatch', 'preto'], ['carro_sedan', 'taxi']];
const carro = (id, k, pos, giro, extra = {}) => ({ id, asset: CORES[k % 7][0], variante: CORES[k % 7][1], pos, giro, ...extra });
const farois = (id) => [fl('luz', { ancora: id, desloca: [0.6, 0.6, 2.3] }, { ancora: id, desloca: [0.6, 0.3, 6] }, { taxa: 9 }), fl('luz', { ancora: id, desloca: [-0.6, 0.6, 2.3] }, { ancora: id, desloca: [-0.6, 0.3, 6] }, { taxa: 9 })];
// o sumiço: clarão de luz subindo + raios + poeira de luz
const sumico = (x, z, t, y = PISTA) => [
  fl('luz', [x, y + 0.4, z], [x, y + 5, z], { taxa: 90, de: t, ate: t + 1.2, tamanho: 0.09 }),
  fl('fagulha', [x, y + 0.8, z], [x + 1.5, y + 3, z + 1.5], { taxa: 60, de: t, ate: t + 0.9 }),
  fl('fagulha', [x, y + 0.8, z], [x - 1.5, y + 3, z - 1.5], { taxa: 60, de: t, ate: t + 0.9 }),
  fl('eletricidade', [x - 1.6, y + 0.3, z], null, { caminho: [[x - 1.6, y + 0.3, z], [x - 0.5, y + 2.2, z + 0.4], [x + 0.6, y + 1.0, z - 0.3], [x + 1.7, y + 2.4, z]], de: t, ate: t + 0.7 }),
];
const somSumico = (t, g = 0.8) => { som('impacto', t, g); som('chiado', t, 0.25); };

// enquadramento do gancho (repetido no fim: loop)
const CAMH = { tipo: 'fixa', pos: [2.6, 4.9, -0.5], olha: [-14, 3.8, -1.6], fov: 56 };
const CAMH2 = { pos: [2.0, 4.85, -0.55], olha: [-14, 3.8, -1.6] };

// =====================================================================================
// 1  esse carro entrou na ponte (já no 1º quadro, faróis acesos, chuva)
cena((a, b) => {
  som('chuva', 0, 0.35, { dur: M[14] });
  som('motor', 0, 0.35, { dur: b + 0.3 });
  return {
    ambiente: AMB.chuva,
    objetos: [...lugar(), carro('c0', 0, [-17, PISTA, LANE], 90, { movimentos: [{ de: 0, ate: b, para: [-5.5, LANE] }] })],
    fluxos: [...farois('c0'), rio(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: CAMH.pos, olha: CAMH.olha }, para: CAMH2, fov: 56 },
    textos: [{ texto: 'ESSE CARRO NUNCA CHEGOU', de: 0, ate: b, estilo: 'titulo' }],
    elementos: [ETQ(a, b, '03:00', [0.5, 0.19])],
  };
});
// 2  e nunca chegou do outro lado (some no meio da ponte: clarão, raios, tremor)
cena((a, b) => {
  const t = a;
  somSumico(t, 1);
  return {
    transicao: 'flash', ambiente: AMB.chuva,
    objetos: lugar(),
    fluxos: [...sumico(-5.2, LANE, t), rio()],
    camera: { tipo: 'travelling', de: CAMH2, para: { pos: [1.2, 4.8, -0.6], olha: [-14, 3.8, -1.6] }, fov: 56 },
    textos: [{ texto: 'ESSE CARRO NUNCA CHEGOU', de: a, ate: b, estilo: 'titulo' }],
    efeitos: [{ tipo: 'tremor', de: t, ate: t + 0.6, intensidade: 0.8 }, { tipo: 'zoom', de: t, ate: b, para: 1.12 }],
  };
});
// 3  e ele não foi o primeiro (outro carro, outro ângulo, preto e branco)
cena((a, b) => {
  const t = a + 0.9;
  somSumico(t, 0.7);
  return {
    transicao: 'flash', ambiente: AMB.chuva,
    objetos: [...lugar(), carro('c1', 1, [-14, PISTA, LANE], 90, { movimentos: [{ de: a, ate: t + 0.2, para: [-2, LANE] }], some: t })],
    fluxos: [...farois('c1'), ...sumico(-3, LANE, t), rio()],
    camera: { tipo: 'travelling', de: { pos: [-1, 4.6, 11], olha: [-5, 3.5, -1.4] }, para: { pos: [-1.5, 4.5, 10], olha: [-3, 3.6, -1.4] }, fov: 56 },
    efeitos: [pb(a, b, 1.05)],
    elementos: [ETQ(a, b, 'CARRO Nº 2')],
  };
});
// 4  Caio era vigia noturno, numa cabine bem na entrada da ponte
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.chuva,
  objetos: lugar(),
  personagens: [CAIO([-18.6, G, 4.0], 160, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'neutral' }] })],
  fluxos: [luzPoste(), fl('agua', [-20.3, G + 2.4, 4.3], [-20.3, G, 4.3], { taxa: 8 }), fl('agua', [-17.7, G + 2.4, 4.3], [-17.7, G, 4.3], { taxa: 8 }), rio()],
  camera: { tipo: 'travelling', de: { pos: [-13.5, 5.4, -1.5], olha: [-18.6, 4.1, 4.6] }, para: { pos: [-15.0, 4.8, -0.4], olha: [-18.6, 4.0, 4.4] }, fov: 54 },
}));
// 5  todo dia, às três da manhã, um carro atravessava (passa pela cabine; ele vira para olhar)
cena((a, b) => {
  som('motor', a, 0.35, { dur: b - a });
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: [...lugar(), carro('c2', 2, [-26, PISTA, LANE], 90, { movimentos: [{ de: a, ate: b, para: [-6, LANE] }] })],
    personagens: [CAIO([-19, G, 2.6], 180, { viraPara: [{ em: a, alvo: 'c2' }] })],
    fluxos: [...farois('c2'), luzPoste(), rio()],
    camera: { tipo: 'travelling', de: { pos: [-23, 4.6, 3.6], olha: [-10, 3.6, -1] }, para: { pos: [-22.6, 4.6, 3.5], olha: [-8, 3.6, -1.2] }, fov: 56 },
    elementos: [ETQ(a, b, '03:00')],
  };
});
// 6  e no meio do caminho, simplesmente sumia (por trás dele: o carro some na ponte)
cena((a, b) => {
  const t = W.sumia + 0.1;
  somSumico(t, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: [...lugar(), carro('c2', 2, [-6, PISTA, LANE], 90, { movimentos: [{ de: a, ate: t + 0.2, para: [-1, LANE] }], some: t })],
    personagens: [CAIO([-19, G, 2.6], 80, { acoes: [{ clip: 'surprised', de: t, ate: b, expressao: 'surprised' }] })],
    fluxos: [...farois('c2'), ...sumico(-1.5, LANE, t), rio()],
    camera: { tipo: 'fixa', pos: [-22.5, 5.0, 3.2], olha: [-4, 3.6, -1.2], fov: 50 },
  };
});
// 7  sem barulho. sem batida. (close no Caio assustado; ícones x)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: lugar(),
  personagens: [CAIO([-18.6, G, 4.0], 180, { ...olhaCam(a), acoes: [{ clip: 'shake_head', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [luzPoste(), fl('agua', [-17.7, G + 2.4, 4.3], [-17.7, G, 4.3], { taxa: 8 })],
  camera: { tipo: 'enquadrar', alvo: 'caio', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 1 },
  elementos: [{ tipo: 'icone', icone: 'x', pos: [0.25, 0.4], de: a + 0.2, ate: b }, { tipo: 'icone', icone: 'x', pos: [0.75, 0.4], de: W.batida, ate: b }],
}));
// 8  sem nenhum pedaço no rio (o rio correndo, vazio, debaixo da ponte)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: lugar(),
  fluxos: [rio(), fl('agua', [3, 0.15, -30], [3, 0.15, 30], { taxa: 10 }), fl('vapor', [-6, 0.3, 4], [-6, 1.6, 4], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [-6, 1.4, 14], olha: [0, 1.6, 0] }, para: { pos: [-4, 1.2, 11], olha: [0, 1.8, 0] }, fov: 58 },
  elementos: [{ tipo: 'icone', icone: 'x', pos: [0.5, 0.42], de: a + 0.3, ate: b }],
}));
// 9  em um mês, Caio contou sete carros (anota na prancheta)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: lugar(),
  personagens: [CAIO([-18.6, G, 4.0], 20, { ...olhaCam(a), overrides: { held: { L: 'clipboard' } }, acoes: [{ clip: 'read_clipboard', de: a, ate: b, expressao: 'thinking' }] })],
  fluxos: [luzPoste(), fl('agua', [-20.3, G + 2.4, 4.3], [-20.3, G, 4.3], { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [-16.8, 4.4, 0.9], olha: [-18.6, 3.9, 4.0] }, para: { pos: [-17.2, 4.35, 1.5], olha: [-18.6, 3.95, 4.0] }, fov: 50 },
  textos: [{ texto: '7 CARROS EM 1 MÊS', de: a + 0.3, ate: b, estilo: 'destaque' }],
}));
// 10  sete carros que entraram e nunca saíram (os sete na ponte, sumindo um a um)
cena((a, b) => {
  const xs = [-13, -10, -7, -4, -1, 2, 5];
  const passo = (b - a - 0.5) / 7;
  const carros = xs.map((x, k) => carro('s' + k, k, [x, PISTA, k % 2 ? 1.6 : LANE], 90, { some: r2(a + 0.3 + k * passo) }));
  xs.forEach((x, k) => { if (k % 2 === 0) som('impacto', a + 0.3 + k * passo, 0.35); });
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: [...lugar(), ...carros],
    fluxos: xs.flatMap((x, k) => [fl('luz', [x, PISTA + 0.4, k % 2 ? 1.6 : LANE], [x, PISTA + 4, k % 2 ? 1.6 : LANE], { taxa: 40, de: r2(a + 0.3 + k * passo), ate: r2(a + 0.8 + k * passo), tamanho: 0.05 })]),
    camera: { tipo: 'travelling', de: { pos: [-4, 11, 14], olha: [-4, 3, 0] }, para: { pos: [-4, 10, 12.5], olha: [-4, 3, 0] }, fov: 58 },
    efeitos: [pb(a, b, 1.04)],
    elementos: [ETQ(a, b, 'SETE CARROS')],
  };
});
// 11  ninguém acreditava nele (de dia: a vizinha e um senhor dão de ombros)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.dia,
  objetos: lugar(),
  personagens: [
    CAIO([-18.6, G, 3.2], 0, { acoes: [{ clip: 'talk', de: a, ate: b, expressao: 'worried' }], viraPara: [{ em: a, alvo: 'vizinha' }] }),
    VIZ([-17.0, G, 2.2], -60, { acoes: [{ clip: 'shrug', de: a + 0.2, ate: b, expressao: 'neutral' }] }),
    mk('seu', 'velhinha')([-20.2, G, 2.2], 60, { acoes: [{ clip: 'shake_head', de: a + 0.4, ate: b, expressao: 'neutral' }] }),
  ],
  fluxos: [fl('ar', [-24, G + 3, 1], [-12, G + 3, 1], { taxa: 4 }), rio()],
  camera: { tipo: 'travelling', de: { pos: [-18.6, 4.6, -2.8], olha: [-18.6, 3.9, 3.0] }, para: { pos: [-18.6, 4.5, -2.2], olha: [-18.6, 3.9, 3.0] }, fov: 54 },
}));
// 12  então, numa noite de chuva, ele decidiu atravessar a pé (anda da cabine até a ponte)
cena((a, b) => {
  som('passos', a + 0.3, 0.35); som('passos', a + 2.0, 0.35);
  return {
    transicao: 'flash', ambiente: AMB.chuva,
    objetos: lugar(),
    personagens: [CAIO([-18.6, G, 4.0], 0, { movimentos: [{ de: a + 0.2, ate: a + 1.4, para: [-17.5, 0.6] }, { de: a + 1.4, ate: b, para: [-11.5, 0.6] }].map((m) => ({ ...m, clip: 'walk' })), acoes: [{ clip: 'idle', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'worried' }] })],
    fluxos: [luzPoste(), rio()],
    camera: { tipo: 'travelling', de: { pos: [-25, 4.9, -2.6], olha: [-17, 3.8, 2.0] }, para: { pos: [-20, 4.8, -2.4], olha: [-11, 3.8, 0.6] }, fov: 54 },
  };
});
// 13  às três em ponto, ele pisou na ponte (por trás, a ponte à frente)
cena((a, b) => {
  som('passos', a + 0.2, 0.4); som('impacto', a + 0.2, 0.45);
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: lugar(),
    personagens: [CAIO([-10.5, PISTA, 0.6], 90, { movimentos: [{ de: a, ate: b, para: [-7.2, 0.6], clip: 'walk' }] })],
    fluxos: [rio(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-15, 4.7, 1.2], olha: [-6, 3.9, 0.6] }, para: { pos: [-12.5, 4.6, 1.1], olha: [-4, 3.9, 0.6] }, fov: 52 },
    elementos: [ETQ(a, b, '03:00')],
  };
});
// 14  no meio do caminho... (ainda chove)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: lugar(),
  personagens: [CAIO([-7.2, PISTA, 0.6], 90, { movimentos: [{ de: a, ate: b, para: [-3.2, 0.6], clip: 'walk' }] })],
  fluxos: [rio(), fl('vapor', [-12, 0.4, 6], [-12, 2.6, 6], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [-1, 4.8, 6.5], olha: [-6, 3.9, 0.6] }, para: { pos: [0, 4.7, 6], olha: [-4, 3.9, 0.6] }, fov: 54 },
}));
// 15  a chuva parou de repente (sem chuva; ele para e olha para cima)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.seco,
  objetos: lugar(),
  personagens: [CAIO([-3.2, PISTA, 0.6], 60, { ...olhaCam(a), acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('vapor', [-3.2, 0.4, 5], [-3.2, 2.8, 5], { taxa: 8 }), fl('vapor', [-3.2, 0.4, -5], [-3.2, 2.8, -5], { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [0.6, 4.6, 4.2], olha: [-3.2, 4.0, 0.6] }, para: { pos: [0.2, 4.5, 3.6], olha: [-3.2, 4.05, 0.6] }, fov: 50 },
}));
// 16  e tudo ficou em silêncio (neblina subindo do rio, plano aberto e parado)
cena((a, b) => {
  SILENCIO.push([M[14], M[16] - 0.2]);
  return {
    transicao: 'corte', ambiente: AMB.seco,
    objetos: lugar(),
    personagens: [CAIO([-3.2, PISTA, 0.6], 90, { acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'worried' }] })],
    fluxos: [fl('vapor', [-8, 0.3, 8], [-8, 3.5, 8], { taxa: 10 }), fl('vapor', [6, 0.3, 8], [6, 3.5, 8], { taxa: 10 }), fl('vapor', [0, 0.3, -8], [0, 3.5, -8], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [-3, 9, 16], olha: [-1, 3, 0] }, para: { pos: [-2, 8.4, 14.5], olha: [-1, 3, 0] }, fov: 56 },
  };
});
// 17  do outro lado, ele viu a cidade dele. Igualzinha. (a cabine copiada do outro lado)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.seco,
  objetos: lugar({ copia: true }),
  personagens: [CAIO([0.5, PISTA, 0.6], 90, { movimentos: [{ de: a, ate: b - 0.5, para: [3.2, 0.6], clip: 'walk' }] })],
  fluxos: [luzPoste(21.4), fl('vapor', [8, 0.3, 6], [8, 3, 6], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [-3.5, 5.0, 0.8], olha: [16, 4.2, 3.6] }, para: { pos: [-2.5, 4.9, 0.9], olha: [18, 4.2, 4.2] }, fov: 54 },
  textos: [{ texto: 'IGUALZINHA', de: M[17] - 1.0, ate: b, estilo: 'destaque' }],
}));
// 18  só que lá estavam os sete carros. Parados. Com os faróis acesos.
const SETE = [[20, LANE, -90], [26, LANE, -90], [32, LANE, -90], [38, LANE, -90], [23, 1.6, -90], [29, 1.6, -90], [35, 1.6, -90]];
const seteCarros = (aparece) => SETE.map(([x, z, g], k) => carro('p' + k, k, [x, PISTA, z], g, aparece ? { aparece: r2(aparece + k * 0.18) } : {}));
const farolPara = (k, de) => { const [x, z] = SETE[k]; return fl('luz', [x - 2.3, PISTA + 0.6, z], [x - 7, PISTA + 0.3, z], { taxa: 8, ...(de ? { de } : {}) }); };
cena((a, b) => {
  som('impacto', W.parados, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.seco,
    objetos: [...lugar({ copia: true }), ...seteCarros(a + 0.3)],
    fluxos: [0, 1, 2, 3, 4, 5, 6].map((k) => farolPara(k, W.farois)),
    camera: { tipo: 'travelling', de: { pos: [12, 7.2, -7], olha: [29, 3.4, 0] }, para: { pos: [13, 6.9, -6.4], olha: [29, 3.4, 0] }, fov: 56 },
    elementos: [ETQ(a, b, 'OS SETE CARROS')],
  };
});
// 19  e os motoristas, de pé, olhando para ele
const MOTORISTAS = [
  mk('m1', 'motorista')([17.6, PISTA, -2.6], -90),
  mk('m2', 'mulher', { top: { color: '#3f6f5a', stripe: null, sleeves: 'long' } })([17.9, PISTA, -1.3], -90),
  mk('m3', 'homem', { top: { color: '#6b2d2d', stripe: null, sleeves: 'long' } })([17.6, PISTA, 1.3], -90),
  mk('m4', 'velhinha', { top: { color: '#4a4a6a', stripe: null, sleeves: 'long' } })([17.9, PISTA, 2.6], -90),
  mk('m5', 'homem', { top: { color: '#2d4a6b', stripe: null, sleeves: 'short' } })([18.4, PISTA, 0], -90),
];
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.seco,
  objetos: [...lugar({ copia: true }), ...seteCarros()],
  personagens: MOTORISTAS.map((p, k) => ({ ...p, acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'neutral' }], viraPara: [{ em: r2(a + 0.2 + k * 0.25), alvo: 'camera' }] })),
  fluxos: [0, 1, 2, 3, 4, 5, 6].map((k) => farolPara(k)),
  camera: { tipo: 'travelling', de: { pos: [8, 4.8, 0], olha: [20, 4.0, 0] }, para: { pos: [9.5, 4.7, 0], olha: [20, 4.0, 0] }, fov: 58 },
}));
// 20  um velhinho sorriu e disse: você demorou
cena((a, b) => {
  som('impacto', W.demorou, 0.8);
  return {
    transicao: 'corte', ambiente: AMB.seco,
    objetos: [...lugar({ copia: true }), ...seteCarros()],
    personagens: [VELHO([16.6, PISTA, 0], -90, { ...olhaCam(a), acoes: [{ clip: 'talk', de: W.demorou, ate: b, params: { energy: 0.5 }, expressao: 'happy' }, { clip: 'idle', de: a, ate: W.demorou, expressao: 'happy' }] }), ...MOTORISTAS],
    fluxos: [farolPara(0), farolPara(4)],
    camera: { tipo: 'travelling', de: { pos: [13.2, 4.5, 0.2], olha: [16.6, 4.1, 0] }, para: { pos: [13.9, 4.45, 0.15], olha: [16.6, 4.15, 0] }, fov: 50 },
    textos: [{ texto: 'VOCÊ DEMOROU', de: W.demorou, ate: b, estilo: 'destaque' }],
    efeitos: [{ tipo: 'zoom', de: W.demorou, ate: b, para: 1.12 }],
  };
});
// 21  Caio se virou para voltar
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.seco,
  objetos: [...lugar({ copia: true }), ...seteCarros()],
  personagens: [CAIO([11.5, PISTA, 0.6], 90, { viraPara: [{ em: a + 0.3, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 0.5, ate: b, expressao: 'surprised' }] })],
  fluxos: [farolPara(0), farolPara(4), fl('vapor', [5, 0.3, 6], [5, 3, 6], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [7.6, 4.6, 1.2], olha: [11.5, 4.0, 0.6] }, para: { pos: [8.2, 4.55, 1.1], olha: [11.5, 4.05, 0.6] }, fov: 50 },
}));
// 22  mas a ponte atrás dele não existia mais (a ponte some)
cena((a, b) => {
  const t = W.naoExistia;
  som('impacto', t, 1); som('chiado', t, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.seco,
    objetos: [...lugar({ copia: true, ponteSome: t })],
    personagens: [CAIO([12, PISTA, 1.6], -90, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('luz', [-6, 3.2, 0], [-6, 7, 0], { taxa: 90, de: t, ate: t + 1.2, tamanho: 0.09 }), fl('luz', [4, 3.2, 0], [4, 7, 0], { taxa: 90, de: t, ate: t + 1.2, tamanho: 0.09 }), fl('fagulha', [0, 3.2, 0], [0, 6, 3], { taxa: 70, de: t, ate: t + 1 }), rio()],
    camera: { tipo: 'travelling', de: { pos: [19, 6.2, 3.2], olha: [-4, 2.8, -0.5] }, para: { pos: [18.2, 6.0, 3.0], olha: [-4, 2.8, -0.5] }, fov: 56 },
    efeitos: [pb(t, b, 1.08), { tipo: 'tremor', de: t, ate: t + 0.8, intensidade: 0.8 }],
  };
});
// 23  na noite seguinte, um novo vigia começou a trabalhar na cabine
cena((a, b) => {
  som('chuva', a, 0.35, { dur: DUR - a });
  return {
    transicao: 'flash', ambiente: AMB.chuva,
    objetos: lugar(),
    personagens: [NOVO([-18.6, G, 4.0], 160, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'neutral' }] })],
    fluxos: [luzPoste(), fl('agua', [-20.3, G + 2.4, 4.3], [-20.3, G, 4.3], { taxa: 8 }), fl('agua', [-17.7, G + 2.4, 4.3], [-17.7, G, 4.3], { taxa: 8 }), rio()],
    camera: { tipo: 'travelling', de: { pos: [-13.5, 5.4, -1.5], olha: [-18.6, 4.1, 4.6] }, para: { pos: [-15.0, 4.8, -0.4], olha: [-18.6, 4.0, 4.4] }, fov: 54 },
    elementos: [ETQ(a, b, 'NOITE SEGUINTE')],
  };
});
// 24  e às três da manhã, ele viu um homem entrar na ponte (o mesmo enquadramento do gancho)
cena((a, b) => {
  som('passos', a + 0.4, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: lugar(),
    personagens: [CAIO([-9.5, PISTA, LANE], 90, { movimentos: [{ de: a, ate: b, para: [-5.6, LANE], clip: 'walk' }] })],
    fluxos: [rio(), luzPoste()],
    camera: { ...CAMH },
    elementos: [ETQ(a, b, '03:00', [0.5, 0.19])],
  };
});
// 25  e nunca chegar do outro lado (clarão: o homem some)
cena((a, b) => {
  const t = a;
  somSumico(t, 1);
  return {
    transicao: 'flash', ambiente: AMB.chuva,
    objetos: lugar(),
    fluxos: [...sumico(-5.6, LANE, t), rio(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: CAMH.pos, olha: CAMH.olha }, para: CAMH2, fov: 56 },
    efeitos: [{ tipo: 'tremor', de: t, ate: t + 0.6, intensidade: 0.8 }],
  };
});
// 26  e você? (o mesmo lugar do gancho: outro carro chegando às três -> loop)
cena((a, b) => {
  som('motor', a + 1, 0.3, { dur: b - a - 1 });
  return {
    transicao: 'corte', ambiente: AMB.chuva,
    objetos: [...lugar(), carro('c9', 0, [-30, PISTA, LANE], 90, { movimentos: [{ de: a + 0.5, ate: b, para: [-16, LANE] }] })],
    fluxos: [...farois('c9'), rio(), luzPoste()],
    camera: { ...CAMH },
    textos: [{ texto: 'VOCÊ ATRAVESSARIA ESSA PONTE?', de: a + 0.3, ate: b, estilo: 'pergunta' }],
  };
});

const sb = {
  versao: 1,
  titulo: 'A Ponte das Três da Manhã',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: fs.existsSync(path.join(pasta, 'trilha.wav')) ? 'trilha.wav' : 'narracao.wav',
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.chuva,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 2));
fs.writeFileSync(path.join(pasta, 'sons.json'), JSON.stringify({ duracao: DUR, silencio: SILENCIO, efeitos: SONS.sort((x, y) => x.t - y.t) }, null, 2));
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s; sons.json: ${SONS.length} efeitos.`);
