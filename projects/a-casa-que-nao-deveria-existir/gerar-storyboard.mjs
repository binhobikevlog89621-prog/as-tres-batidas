// Storyboard de "A casa que não deveria existir", alinhado aos tempos REAIS da narração.
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit (cenário montado com "forma").
// Revelação gradual: escavação → parede de concreto → porta → escada → casa → TV com a quinta pessoa (pico).
// Também escreve sons.json (efeitos e tempos) para mixar-sons.mjs.
// Obs.: "anim.pos" do motor está com defeito (chavesVec); nada aqui usa keyframes de posição.
// Rode: node projects/a-casa-que-nao-deveria-existir/gerar-storyboard.mjs projects/a-casa-que-nao-deveria-existir

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/a-casa-que-nao-deveria-existir');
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
  T('até encontrarem'),
  T('Mas o que havia'),
  T('Era uma manhã'),
  T('algo estranho'),
  T('Primeiro parecia'),
  T('Mas depois de cavarem'),
  T('os trabalhadores descobriram'),
  T('com uma maçaneta'),
  T('Um deles tentou'),
  T('Depois de muito esforço'),
  T('Do outro lado'),
  T('até uma casa inteira'),
  T('As paredes'),
  T('Havia móveis'),
  T('O mais assustador'),
  T('Parecia que alguém'),
  T('Um dos trabalhadores decidiu'),
  T('Enquanto os outros'),
  T('ele caminhou'),
  T('Foi quando ouviu'),
  T('Ele se aproximou'),
  T('Ninguém respondeu'),
  T('Mas a maçaneta'),
  T('Apavorado'),
  T('Quando chegou'),
  T('Todos olhavam'),
  T('Na tela'),
  T('mas havia um detalhe'),
  T('A câmera mostrava'),
  T('Só que'),
  T('Naquele momento'),
  T('Vocês demoraram'),
  T('Os trabalhadores fugiram'),
  T('Mas semanas depois'),
  T('descobriram algo'),
  T('A porta nunca'),
  T('E durante'),
  T('havia alguém observando'),
  T('E você'),
  T('Deixa o like'),
  DUR,
];
cursor = 0;
const W = {};
W.porta0 = T('porta enterrada');
W.estranho = T('estranho');
W.concreto = T('concreto');
W.porta1 = T('porta antiga');
W.trancada = T('trancada');
W.arrombar = T('arrombar');
W.batidas = T('três batidas');
W.tem = T('Tem alguém');
W.girar = T('girar');
W.ligada = T('ligada');
W.cinco = T('cinco pessoas');
W.quatro = T('apenas quatro');
W.vocesDem = T('Vocês demoraram');
W.janela = T('janela');

const S = [];
const SONS = [];
const som = (s, t, ganho) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}) });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco fixo: quatro trabalhadores + a "quinta pessoa" ----------
const mk = (id, preset, base = {}) => (pos, giro, o = {}) => ({ id, preset, pos, giro, ...o, overrides: { ...base, ...(o.overrides || {}) } });
const OP = mk('op', 'construtor'); // o que entra na casa
const SERV = mk('serv', 'servente');
const HOM = mk('hom', 'homem', { hat: { type: 'hardhat', color: '#f2c94c' }, top: { color: '#d35400', stripe: '#f5f5f5' } });
const MUL = mk('mul', 'mulher', { hat: { type: 'hardhat', color: '#ffffff' }, top: { color: '#2e86de', stripe: '#f2c94c' } });
const SOMBRA = mk('sombra', 'homem', { skin: '#0b0b0d', top: { color: '#0b0b0d', stripe: null }, bottom: { color: '#0b0b0d', type: 'pants' }, shoes: '#0b0b0d', hair: { style: 'bald', color: '#0b0b0d' }, hat: { type: 'none' } });
const quatro = (o = {}) => [OP(...(o.op || [[0, 0, 1.2], 0])), SERV(...(o.serv || [[-1.3, 0, 1.6], 0])), HOM(...(o.hom || [[1.3, 0, 1.6], 0])), MUL(...(o.mul || [[0.6, 0, 2.6], 0]))];

const AMB = {
  dia: { fundo: 'campo', chao: 'terra', horario: 'dia' },
  nublado: { fundo: 'campo', chao: 'terra', horario: 'nublado' },
  tarde: { fundo: 'campo', chao: 'terra', horario: 'tarde' },
  casa: { fundo: 'interior', chao: 'madeira', horario: 'tarde' },
  escuro: { fundo: 'interior', chao: 'madeira', horario: 'nublado' },
};
const TAM = { poeira: 0.05, luz: 0.04, fagulha: 0.04, vapor: 0.04, ar: 0.04 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const REC = (a, b, txt = 'REC') => ({ tipo: 'etiqueta', texto: txt, pos: [0.26, 0.1], ponto: '#ff2d2d', de: a, ate: b });

// ---------- o terreno (superfície) ----------
const terreno = (o = {}) => [
  { id: 'arv1', asset: 'arvore_redonda', pos: [-13, 0, -8], params: { seed: 3 } },
  { id: 'arv2', asset: 'arvore_pinheiro', pos: [12, 0, -10] },
  { id: 'arv3', asset: 'arvore_redonda', variante: 'escura', pos: [15, 0, 6], params: { seed: 6 } },
  { id: 'cerca1', asset: 'cerca', pos: [-8, 0, 9], params: { length: 4 } },
  { id: 'cerca2', asset: 'cerca', pos: [-4, 0, 9], params: { length: 4 } },
  { id: 'barr1', asset: 'barreira', pos: [-2.6, 0, 3.2], params: { length: 2 } },
  { id: 'barr2', asset: 'barreira', pos: [2.6, 0, 3.2], params: { length: 2 } },
  { id: 'cone1', asset: 'cone', pos: [4.4, 0, 3] },
  { id: 'fund', asset: 'casa_obra', pos: [9, 0, -4], giro: -15, params: { progress: 0.1 } },
  { id: 'tij', asset: 'pilha_tijolos', pos: [6, 0, 2.5] },
  { id: 'cim', asset: 'saco_cimento', variante: 'muitos', pos: [7.4, 0, 3.2] },
  ...(o.semBuraco ? [] : [
    { id: 'buraco', asset: 'forma', params: { tipo: 'caixa', tamanho: [5.4, 0.04, 4], cor: '#1a120c' }, pos: [0, 0, 0] },
    { id: 'borda1', asset: 'monte', params: { material: 'terra', raio: 1.6 }, pos: [-3.6, 0, -1.5], escala: 0.8 },
    { id: 'borda2', asset: 'monte', params: { material: 'terra', raio: 1.6 }, pos: [3.6, 0, -1.8], escala: 0.7 },
  ]),
];

// ---------- o buraco por dentro (3 metros de terra em volta) ----------
const buraco = (o = {}) => [
  { id: 'terraFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [14, 3.4, 1.4], cor: '#7a5230' }, pos: [0, 0, -3.4] },
  { id: 'terraEsq', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 3.4, 10], cor: '#6f4a2b' }, pos: [-6, 0, 1.5] },
  { id: 'terraDir', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 3.4, 10], cor: '#6f4a2b' }, pos: [6, 0, 1.5] },
  { id: 'concreto', asset: 'forma', params: { tipo: 'caixa', tamanho: [5, 3.1, 0.5], cor: '#9c9a94' }, pos: [0, 0, -2.55], ...(o.concreto || {}) },
  ...(o.porta === false ? [] : [
    { id: 'moldura', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.6, 2.4, 0.12], cor: '#5e4a36' }, pos: [0, 0, -2.25], ...(o.moldura || {}) },
    { id: 'vao', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.25, 2.15, 0.04], cor: '#050506' }, pos: [0, 0.02, -2.18], ...(o.vao || {}) },
    { id: 'porta', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.25, 2.15, 0.1], cor: '#4a3a2a' }, pos: [0, 0.02, -2.12], ...(o.portaF || {}) },
    { id: 'macaneta', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.13, 0.13, 0.13], cor: '#8a4b23', brilho: true, apoiada: false }, pos: [0.45, 1.05, -2.02], ...(o.macaneta || {}) },
    { id: 'portaAberta', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.1, 2.15, 1.25], cor: '#4a3a2a' }, pos: [-0.62, 0.02, -1.5], aparece: 9999, ...(o.portaAberta || {}) },
  ]),
  // terra ainda cobrindo a parede (some conforme cavam)
  ...[-1.8, -0.6, 0.6, 1.8].map((x, i) => ({ id: `cobre${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [1.3, 3.1, 0.6], cor: i % 2 ? '#7d5634' : '#73502f' }, pos: [x, 0, -1.95], ...(o.cobre ? o.cobre(i) : { some: 0 }) })),
  { id: 'escadaMao', asset: 'escada', variante: 'alta', pos: [-4.8, 0, 2], giro: 90 },
  { id: 'lamp', asset: 'forma', variante: 'lampada', params: { tipo: 'esfera', tamanho: [0.3, 0.3, 0.3], cor: '#ffe08a', emissivo: true, apoiada: false }, pos: [3.4, 3.1, -2.4], anim: { oscila: { eixo: 'x', amp: 0.06, freq: 0.5 } } },
  ...(o.janela ? o.janela : []),
];
const PA = 'pa'; // pás na mão
const comPa = { held: { R: 'shovel' } };

// ---------- a escada que desce (degraus de forma, do alto até o chão da casa) ----------
const escadaria = (o = {}) => [
  ...Array.from({ length: 10 }, (_, i) => ({ id: `degrau${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [1.6, r2(3 - i * 0.3), 0.4], cor: i % 2 ? '#8d8478' : '#958c80' }, pos: [0, 0, r2(-6 + i * 0.4)] })),
  { id: 'escParE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.25, 4.8, 9], cor: '#4e4840' }, pos: [-0.95, 0, -4] },
  { id: 'escParD', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.25, 4.8, 9], cor: '#4e4840' }, pos: [0.95, 0, -4] },
  { id: 'escTeto', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 0.2, 9], cor: '#2e2a25', apoiada: false }, pos: [0, 4.8, -4] },
  { id: 'escFim', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.7, 2.4, 0.1], cor: '#ffcf87', emissivo: true }, pos: [0, 0, 0.4] },
  { id: 'escTopo', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 3, 2], cor: '#7a5230' }, pos: [0, 0, -7.2] },
  { id: 'escLuz', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.18, 0.18, 0.18], cor: '#ffd98a', emissivo: true, apoiada: false }, pos: [0.7, 3.4, -5.4], ...(o.luz || {}) },
];

// ---------- a casa debaixo da terra ----------
const casa = (o = {}) => [
  { id: 'parFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [10, 3.4, 0.3], cor: '#cbb89a' }, pos: [0, 0, -3] },
  { id: 'parE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3.4, 9], cor: '#bba887' }, pos: [-5, 0, 1.4] },
  { id: 'rodapeC', asset: 'forma', params: { tipo: 'caixa', tamanho: [10, 0.15, 0.34], cor: '#6b4a2f' }, pos: [0, 0, -2.84] },
  { id: 'papel', asset: 'forma', params: { tipo: 'caixa', tamanho: [10, 0.9, 0.31], cor: '#b59a74' }, pos: [0, 2.5, -2.99] },
  { id: 'quadroC', asset: 'forma', params: { tipo: 'caixa', tamanho: [1, 0.7, 0.05], cor: '#5d6d7e' }, pos: [-2.6, 1.5, -2.83] },
  { id: 'quadroC2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.6, 0.8, 0.05], cor: '#7d5a44' }, pos: [3.8, 1.4, -2.83] },
  { id: 'tapeteC', asset: 'forma', params: { tipo: 'cilindro', tamanho: [3.6, 0.02, 2.4], cor: '#7b3b3b' }, pos: [-1.6, 0, 0.6] },
  // mesa posta
  { id: 'mesaC', asset: 'forma', params: { tipo: 'caixa', tamanho: [2, 0.78, 1.1], cor: '#6b4a2e' }, pos: [2.4, 0, -0.8] },
  ...[[1.8, -1.05], [3, -1.05], [1.8, -0.55], [3, -0.55]].map(([x, z], i) => ({ id: `prato${i}`, asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.34, 0.03, 0.34], cor: '#f4f1ea' }, pos: [x, 0.78, z] })),
  { id: 'xicara', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.12, 0.12, 0.12], cor: '#f4f1ea' }, pos: [2.4, 0.78, -0.8] },
  { id: 'vela', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.07, 0.3, 0.07], cor: '#f8f3e0' }, pos: [2.4, 0.78, -1.15] },
  { id: 'chama', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.06, 0.1, 0.06], cor: '#ffb648', emissivo: true, apoiada: false }, pos: [2.4, 1.14, -1.15], anim: { pulsa: 0.15 } },
  ...[[1.6, -1.6, 0], [3.2, -1.6, 0], [1.6, 0, 180], [3.2, 0, 180]].map(([x, z, g], i) => ({ id: `cadeira${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.45, 0.9, 0.45], cor: '#5a3d26' }, pos: [x, 0, z], giro: g })),
  // sofá e TV antiga
  { id: 'sofaC', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 0.45, 0.85], cor: '#556b2f' }, pos: [-2, 0, -2.2] },
  { id: 'sofaC2', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 0.5, 0.25], cor: '#465a26' }, pos: [-2, 0.45, -2.55] },
  { id: 'rackC', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.2, 0.55, 0.6], cor: '#5a3d26' }, pos: [-2, 0, 2.6] },
  { id: 'tvCaixa', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.9, 0.7, 0.7], cor: '#6e5638' }, pos: [-2, 0.55, 2.6], giro: 180 },
  { id: 'tvTela', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.62, 0.48, 0.02], cor: o.tvLigada ? '#cfe8ff' : '#2a2e33', emissivo: !!o.tvLigada }, pos: [-2.05, 0.66, 2.24], ...(o.tvLigada ? { anim: { pulsa: 0.04 } } : {}) },
  { id: 'antena', asset: 'tubo', params: { pontos: [[-0.25, 0, 0], [0, -0.45, 0], [0.25, 0, 0]], raio: 0.012, cor: '#999' }, pos: [-2, 1.7, 2.6] },
  { id: 'abajur', asset: 'forma', params: { tipo: 'cone', tamanho: [0.4, 0.35, 0.4], cor: '#f3e3b5', emissivo: true }, pos: [-3.6, 1.1, -2.4] },
  { id: 'abajurPe', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.06, 1.1, 0.06], cor: '#444' }, pos: [-3.6, 0, -2.4] },
  { id: 'fioC', asset: 'tubo', params: { pontos: [[0, 3.4, 0], [0, 2.8, 0]], raio: 0.015, cor: '#222' }, pos: [0.5, 0, 0] },
  { id: 'lampC', asset: 'forma', variante: 'lampada', params: { tipo: 'esfera', tamanho: [0.28, 0.28, 0.28], cor: '#ffe7a0', emissivo: true, apoiada: false }, pos: [0.5, 2.7, 0], anim: { oscila: { eixo: 'x', amp: 0.08, freq: 0.4 } } },
  // a escada que chega na sala (os últimos degraus, à direita)
  ...Array.from({ length: 4 }, (_, i) => ({ id: `degC${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, r2(1.2 - i * 0.3), 0.4], cor: '#8d8478' }, pos: [4.2, 0, r2(-2.6 + i * 0.4)] })),
];
// o corredor até o quarto
const corredor = (o = {}) => [
  { id: 'corE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3, 14], cor: '#a8977a' }, pos: [-1.3, 0, -3] },
  { id: 'corD', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3, 14], cor: '#a8977a' }, pos: [1.3, 0, -3] },
  { id: 'corFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.6, 3, 0.3], cor: '#9a896d' }, pos: [0, 0, -10] },
  { id: 'corTeto', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.9, 0.2, 14], cor: '#8c7d64', apoiada: false }, pos: [0, 3.1, -3] },
  ...[-1, -5].map((z, i) => ({ id: `quadroCor${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.05, 0.6, 0.8], cor: '#6d5a4a' }, pos: [-1.13, 1.4, z] })),
  ...[0, -4, -8].map((z, i) => ({ id: `luzCor${i}`, asset: 'forma', params: { tipo: 'esfera', tamanho: [0.16, 0.16, 0.16], cor: '#ffd98a', emissivo: true, apoiada: false }, pos: [0, 2.9, z], ...(o.luz ? o.luz(i) : {}) })),
  // a porta do quarto (no lado direito do corredor)
  { id: 'portaQ', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 2.1, 1], cor: '#5a3d26' }, pos: [1.12, 0, -6.5], ...(o.portaQ || {}) },
  { id: 'macQ', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 0.05, 0.2], cor: '#c9a227', brilho: true, apoiada: false }, pos: [1.05, 1.02, -6.15], ...(o.macQ || {}) },
];
const janelaQueNaoExiste = (t) => [
  { id: 'janMold', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.3, 1, 0.1], cor: '#3b2f25' }, pos: [3.6, 1.4, -2.62], aparece: r2(t) },
  { id: 'janVidro', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.1, 0.8, 0.05], cor: '#1a1d22' }, pos: [3.6, 1.5, -2.55], aparece: r2(t) },
  { id: 'janCabeca', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.34, 0.4, 0.2], cor: '#000000', apoiada: false }, pos: [3.6, 1.95, -2.5], aparece: r2(t + 0.8) },
  { id: 'janOmbro', asset: 'forma', params: { tipo: 'capsula', tamanho: [0.6, 0.3, 0.2], cor: '#000000', apoiada: false }, pos: [3.6, 1.62, -2.5], aparece: r2(t + 0.8) },
  { id: 'janOlho1', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.05, 0.05, 0.03], cor: '#ffffff', emissivo: true, apoiada: false }, pos: [3.53, 2, -2.39], aparece: r2(t + 1.2) },
  { id: 'janOlho2', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.05, 0.05, 0.03], cor: '#ffffff', emissivo: true, apoiada: false }, pos: [3.67, 2, -2.39], aparece: r2(t + 1.2) },
];

// ======================= CENAS =======================
// 1  gancho: construindo uma casa num terreno vazio
cena((a, b) => {
  som('escavadeira', a, 0.4);
  return {
    ambiente: AMB.dia,
    objetos: [...terreno({ semBuraco: true }), { id: 'esc', asset: 'escavadeira', pos: [-2, 0, -4], params: { ciclo: 3.5, fase: -a } },
      { id: 'monte', asset: 'monte', variante: 'terra', pos: [-7.5, 0, -3], params: { raio: 1.8 }, etapa: [[a, 0.3], [b, 0.6]] }],
    personagens: [SERV([3.4, 0, 0.6], -60, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] }),
      HOM([7, 0, -1], 200, { acoes: [{ clip: 'hammer', de: a, ate: b }] }),
      OP([1, 0, 4], 160, { movimentos: [{ de: a, ate: b, para: [0.4, 1.6], clip: 'carry' }] })],
    fluxos: [fl('terra', [-6.4, 3, -3.6], [-7.5, 0.8, -3], { taxa: 30 }), fl('poeira', [-7.5, 0.8, -3], null, { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [8, 5, 12], olha: [0, 1.2, -2] }, para: { pos: [6, 4, 10], olha: [0, 1.2, -2] }, fov: 50 },
    textos: [{ texto: 'O QUE HAVIA LÁ EMBAIXO?', de: 0.1, ate: b, estilo: 'titulo' }],
  };
});
// 2  até encontrarem uma porta enterrada a três metros (relance)
cena((a, b) => {
  som('rangido', W.porta0, 0.4);
  return {
    transicao: 'flash', ambiente: AMB.nublado,
    objetos: [...buraco()],
    personagens: [OP([0.4, 0, 1.6], 180, { acoes: [{ clip: 'crouch', de: a, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('poeira', [0, 2.4, -1.9], [0, 0, -1.6], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [0.6, 5.5, 3.5], olha: [0, 1, -2.2] }, para: { pos: [0.4, 3.6, 2.6], olha: [0, 1.1, -2.2] }, fov: 50 },
    textos: [{ texto: '3 METROS DE PROFUNDIDADE', de: W.porta0 + 0.6, ate: b, estilo: 'destaque' }],
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
  };
});
// 3  mas o que havia lá embaixo não fazia sentido (escada descendo no escuro)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.escuro,
  objetos: [...escadaria({ luz: { anim: { pulsa: 0.4 } } })],
  fluxos: [fl('poeira', [0, 3, -5], [0, 0.4, -2], { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [0, 4.4, -7.6], olha: [0, 0.6, -1.5] }, para: { pos: [0, 3.8, -6.6], olha: [0, 0.4, -1.2] }, fov: 55 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.08 }],
}));
// 4  era uma manhã comum: a escavadeira cava
cena((a, b) => {
  som('escavadeira', a, 0.5);
  return {
    transicao: 'fade', ambiente: AMB.dia,
    objetos: [...terreno({ semBuraco: true }), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -3.5], params: { ciclo: 3, fase: -a } },
      { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -3.5], params: { raio: 1.8 }, etapa: [[a, 0.4], [b, 0.8]] }],
    personagens: [SERV([4.2, 0, 1.4], -40, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] })],
    fluxos: [fl('terra', [-4.6, 3.2, -3.5], [-5.2, 0.8, -3.5], { taxa: 35 }), fl('poeira', [-5.2, 1, -3.5], null, { taxa: 10 })],
    camera: { tipo: 'enquadrar', alvo: 'esc', plano: 'geral', angulo: 35, elevacao: 14, deriva: -15 },
  };
});
// 5  …encontrou algo estranho debaixo da terra (a pá bate em algo duro)
cena((a, b) => {
  som('concreto', a + 0.3, 0.8);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...terreno(), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -5.5], params: { ciclo: 3, fase: -a } }],
    personagens: [SERV([-2, 0, 2.2], 120, { overrides: comPa, viraPara: [{ em: a + 0.5, alvo: [0, 0] }], acoes: [{ clip: 'surprised', de: a + 0.5, ate: b, expressao: 'surprised' }] }),
      OP([2, 0, 2.4], -120, { viraPara: [{ em: a + 0.6, alvo: [0, 0] }], acoes: [{ clip: 'point', de: a + 0.7, ate: b, params: { dir: 'down' } }] })],
    fluxos: [fl('fagulha', [0, 0.3, -0.6], null, { taxa: 60, de: a + 0.3, ate: a + 0.9 }), fl('poeira', [0, 0.3, -0.4], null, { taxa: 25, de: a + 0.3, ate: b })],
    camera: { tipo: 'travelling', de: { pos: [0, 5.5, 7], olha: [0, 0.6, -0.5] }, para: { pos: [0, 4.6, 5.6], olha: [0, 0.4, -0.5] }, fov: 48 },
    efeitos: [{ tipo: 'tremor', de: a + 0.3, ate: a + 0.7, intensidade: 0.5 }],
  };
});
// 6  primeiro, parecia apenas uma parede de concreto
cena((a, b) => {
  som('concreto', a + 0.6, 0.5); som('concreto', a + 1.8, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...buraco({ porta: false, cobre: (i) => (i === 1 || i === 2 ? { some: r2(a + 0.8 + i * 0.5) } : {}) })],
    personagens: [SERV([-1.3, 0, 0.4], 180, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] }), HOM([1.4, 0, 0.5], 180, { overrides: comPa, acoes: [{ clip: 'dig', de: a + 0.3, ate: b }] })],
    fluxos: [fl('terra', [0, 2, -1.7], [0, 0, -0.8], { taxa: 25, dispersao: 1 }), fl('poeira', [0, 1, -1.5], null, { taxa: 10 })],
    camera: { tipo: 'fixa', pos: [0.4, 2.2, 5.6], olha: [0, 1.4, -2], fov: 50 },
  };
});
// 7  depois de cavarem um pouco mais…
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...buraco({ porta: false, cobre: (i) => (i === 0 || i === 3 ? { some: r2(a + 0.6 + i * 0.25) } : { some: 0 }) })],
  personagens: [SERV([-1.6, 0, 0.3], 160, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] }), HOM([1.7, 0, 0.3], 200, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] }),
    OP([0, 0, 1.6], 180, { overrides: comPa, acoes: [{ clip: 'dig', de: a + 0.2, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'serv', desloca: [0.3, 1, 0.6] }, [-4, 0.3, 2], { taxa: 14, arco: 1.3 }), fl('terra', { ancora: 'hom', desloca: [0.3, 1, 0.6] }, [4, 0.3, 2], { taxa: 14, arco: 1.3 })],
  camera: { tipo: 'travelling', de: { pos: [-3.5, 3, 5.5], olha: [0, 1.2, -1] }, para: { pos: [-2, 2.6, 4.8], olha: [0, 1.2, -1] }, fov: 50 },
}));
// 8  descobriram uma porta antiga
cena((a, b) => {
  som('rangido', a + 0.3, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.nublado,
    objetos: [...buraco({ moldura: { aparece: r2(a + 0.3) }, vao: { aparece: r2(a + 0.3) }, portaF: { aparece: r2(a + 0.5) }, macaneta: { aparece: r2(a + 0.9) } })],
    personagens: [SERV([-1.7, 0, 0.4], 30, { overrides: comPa, viraPara: [{ em: a + 0.4, alvo: [0, -2] }], acoes: [{ clip: 'surprised', de: a + 0.5, ate: b }] }),
      HOM([1.7, 0, 0.4], -30, { overrides: comPa, viraPara: [{ em: a + 0.4, alvo: [0, -2] }], acoes: [{ clip: 'surprised', de: a + 0.6, ate: b }] }),
      OP([1.1, 0, 1.6], 200, { acoes: [{ clip: 'point', de: a + 0.6, ate: b, params: { dir: 'forward' } }] })],
    fluxos: [fl('poeira', [0, 1.2, -1.9], null, { taxa: 18, de: a + 0.3, ate: a + 1.5, dispersao: 0.8 })],
    camera: { tipo: 'fixa', pos: [0, 1.7, 5.4], olha: [0, 1.2, -2], fov: 46 },
  };
});
// 9  com uma maçaneta enferrujada (close)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...buraco({ macaneta: { anim: { pulsa: 0.04 } } })],
  personagens: [OP([0.6, 0, 0.1], 180, { acoes: [{ clip: 'point', de: a + 0.3, ate: b, params: { dir: 'forward' } }] })],
  fluxos: [fl('poeira', [0.45, 1.1, -1.95], null, { taxa: 5, tamanho: 0.025 })],
  camera: { tipo: 'travelling', de: { pos: [1.2, 1.25, -0.6], olha: [0.45, 1.05, -2.02] }, para: { pos: [0.95, 1.15, -1.2], olha: [0.45, 1.05, -2.02] }, fov: 40 },
}));
// 10  tentou abrir, mas estava trancada
cena((a, b) => {
  som('trinco', a + 0.8, 0.7); som('trinco', W.trancada, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.nublado,
    objetos: [...buraco({ portaF: { anim: { oscila: { eixo: 'z', amp: 0.01, freq: 4 } } } })],
    personagens: [OP([0.3, 0, -1.4], 180, { acoes: [{ clip: 'push', de: a + 0.4, ate: W.trancada, expressao: 'angry' }, { clip: 'shake_head', de: W.trancada + 0.2, ate: b }] }),
      SERV([-1.6, 0, 0.4], 150, { overrides: comPa }), HOM([-2.6, 0, 1], 150, { overrides: comPa, acoes: [{ clip: 'shrug', de: W.trancada, ate: b }] })],
    fluxos: [fl('poeira', [0, 2.1, -2.05], null, { taxa: 8 })],
    camera: { tipo: 'fixa', pos: [3.2, 1.9, 1.2], olha: [0, 1.1, -1.7], fov: 50 },
  };
});
// 11  conseguiram arrombar a entrada
cena((a, b) => {
  [a + 0.4, a + 1.1, a + 1.8].forEach((t) => som('concreto', t, 0.6)); som('arrombar', W.arrombar + 0.3, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.nublado,
    objetos: [...buraco({ portaF: { some: r2(W.arrombar + 0.3) }, macaneta: { some: r2(W.arrombar + 0.3) }, portaAberta: { aparece: r2(W.arrombar + 0.3) } })],
    personagens: [OP([0.4, 0, -1.3], 180, { acoes: [{ clip: 'push', de: a, ate: W.arrombar + 0.3 }, { clip: 'surprised', de: W.arrombar + 0.4, ate: b }] }),
      SERV([-0.6, 0, -1.2], 160, { overrides: { held: { R: 'hammer' } }, acoes: [{ clip: 'hammer', de: a, ate: W.arrombar + 0.3 }, { clip: 'surprised', de: W.arrombar + 0.5, ate: b }] }),
      HOM([1.9, 0, 0.6], 210, { overrides: comPa, acoes: [{ clip: 'look_around', de: a, ate: b }] })],
    fluxos: [fl('poeira', [0, 1.2, -1.9], null, { taxa: 45, de: W.arrombar + 0.3, ate: b, dispersao: 1 })],
    camera: { tipo: 'fixa', pos: [-2.6, 2, 3.4], olha: [0, 1.2, -1.6], fov: 48 },
    efeitos: [{ tipo: 'tremor', de: W.arrombar + 0.3, ate: W.arrombar + 0.8, intensidade: 0.6 }],
  };
});
// 12  do outro lado havia uma escada que descia
cena((a, b) => {
  som('passos', a + 0.6, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...escadaria({ luz: { anim: { pulsa: 0.3 } } })],
    fluxos: [fl('poeira', [0, 3.4, -5.6], [0, 0.4, -2.4], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [0, 4.6, -8.2], olha: [0, 1, -2] }, para: { pos: [0, 3.8, -5.6], olha: [0, 0.6, -1] }, fov: 55 },
  };
});
// 13  até uma casa inteira (revelação)
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.casa,
  objetos: [...casa()],
  personagens: [OP([4.2, 0, -0.4], 200, { movimentos: [{ de: a, ate: b, para: [3, 1], clip: 'walk' }], acoes: [{ clip: 'look_around', de: a, ate: b, mascara: ['head'], camada: 1 }] })],
  fluxos: [fl('luz', [0.5, 2.6, 0], null, { taxa: 6, dispersao: 1 })],
  camera: { tipo: 'travelling', de: { pos: [6.4, 3.8, 5.6], olha: [0, 1, -1] }, para: { pos: [5.2, 2.8, 5.2], olha: [0, 1, -1] }, fov: 56 },
}));
// 14  as paredes estavam intactas
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa()],
  personagens: [OP([1.6, 0, 1.2], -30, { viraPara: [{ em: a + 1, alvo: [-2.6, -3] }], acoes: [{ clip: 'point', de: a + 1, ate: b, params: { dir: 'forward' } }] })],
  fluxos: [fl('luz', [-2.6, 1.6, -2.7], null, { taxa: 5 })],
  camera: { tipo: 'travelling', de: { pos: [-4, 1.8, 2.6], olha: [-1, 1.6, -3] }, para: { pos: [-1.2, 1.8, 2.8], olha: [1.5, 1.5, -3] }, fov: 52 },
}));
// 15  móveis, uma mesa posta e até uma televisão antiga
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa()],
  fluxos: [fl('fumaca', [2.4, 1.2, -1.15], null, { taxa: 4, tamanho: 0.03 })],
  camera: { tipo: 'travelling', de: { pos: [3.6, 1.9, 1.6], olha: [2.4, 0.8, -0.8] }, para: { pos: [-1.6, 1.3, 0.4], olha: [-2.05, 0.75, 2.6] }, fov: 50 },
}));
// 16  não existia poeira em lugar nenhum
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa()],
  personagens: [OP([2.2, 0, 0.1], 180, { acoes: [{ clip: 'crouch', de: a, ate: b, expressao: 'worried' }] }),
    SERV([3.8, 0, 1.4], -120, { movimentos: [{ de: a, ate: a + 1.6, para: [3.4, 0.8], clip: 'walk' }], acoes: [{ clip: 'look_around', de: a + 1.6, ate: b }] })],
  fluxos: [fl('luz', [2.4, 0.9, -0.8], null, { taxa: 8, dispersao: 0.6 })],
  camera: { tipo: 'fixa', pos: [4.2, 1.9, -2.4], olha: [2.2, 0.7, 0], fov: 50 },
  textos: [{ texto: 'NENHUMA POEIRA', de: a + 0.4, ate: b, estilo: 'destaque' }],
}));
// 17  parecia que alguém ainda morava ali (a xícara ainda quente)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa()],
  fluxos: [fl('vapor', [2.4, 0.92, -0.8], null, { taxa: 14, subida: 0.6, tamanho: 0.012 })],
  camera: { tipo: 'travelling', de: { pos: [2.9, 1.25, 0], olha: [2.4, 0.85, -0.8] }, para: { pos: [2.7, 1.15, -0.25], olha: [2.4, 0.85, -0.8] }, fov: 38 },
  efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.1 }],
}));
// 18  um dos trabalhadores decide entrar
cena((a, b) => {
  som('passos', a + 0.4, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.nublado,
    objetos: [...buraco({ portaF: { some: 0 }, macaneta: { some: 0 }, portaAberta: { aparece: 0 } })],
    personagens: [OP([0.6, 0, 1.4], 180, { movimentos: [{ de: a + 0.3, ate: b, para: [0, -1.9], clip: 'walk' }] }),
      SERV([-1.8, 0, 1], 160, { overrides: comPa, acoes: [{ clip: 'shake_head', de: a + 0.4, ate: b, expressao: 'worried' }] }),
      HOM([1.9, 0, 1.2], 210, { overrides: comPa }), MUL([2.4, 0, 2.4], 220, { acoes: [{ clip: 'think', de: a, ate: b }] })],
    fluxos: [fl('poeira', { ancora: 'op', desloca: [0, 0.1, 0.3] }, null, { taxa: 6 })],
    camera: { tipo: 'fixa', pos: [0.4, 2.2, 6.4], olha: [0.2, 1.2, -1.4], fov: 48 },
  };
});
// 19  os outros esperam do lado de fora
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...buraco({ portaF: { some: 0 }, macaneta: { some: 0 }, portaAberta: { aparece: 0 } })],
  personagens: [SERV([-1.6, 0, 0.4], 200, { overrides: comPa, acoes: [{ clip: 'look_around', de: a, ate: b }] }), HOM([1.6, 0, 0.4], 160, { overrides: comPa, acoes: [{ clip: 'think', de: a, ate: b }] }),
    MUL([0, 0, 1.4], 180, { acoes: [{ clip: 'crouch', de: a + 0.5, ate: b }] })],
  fluxos: [fl('poeira', [0, 1.2, -2], null, { taxa: 6 })],
  camera: { tipo: 'fixa', pos: [-0.6, 1.9, -1.4], olha: [0, 1.1, 2], fov: 50 },
}));
// 20  ele caminhou pelos corredores
cena((a, b) => {
  som('passos', a, 0.5); som('passos', a + 1.6, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...corredor()],
    personagens: [OP([0, 0, 2], 180, { movimentos: [{ de: a, ate: b, para: [0, -3.4], clip: 'walk', velocidade: 0.8 }], acoes: [{ clip: 'look_around', de: a, ate: b, mascara: ['head'], camada: 1 }] })],
    fluxos: [fl('poeira', [0, 2.8, -4], [0, 0.5, -2], { taxa: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.3, 2.2, 5], olha: [0, 1.2, -2] }, para: { pos: [0.2, 2, 2], olha: [0, 1.1, -5] }, fov: 55 },
  };
});
// 21  ouviu três batidas vindas de um quarto
cena((a, b) => {
  const tocs = [W.batidas + 0.5, W.batidas + 1, W.batidas + 1.5];
  tocs.forEach((t) => som('batida', t, 0.8));
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...corredor({ portaQ: { anim: { oscila: { eixo: 'x', amp: 0.01, freq: 6 } } } })],
    personagens: [OP([0, 0, -3.4], 180, { viraPara: [{ em: W.batidas + 0.6, alvo: [1.1, -6.5] }], acoes: [{ clip: 'surprised', de: W.batidas + 0.6, ate: b, expressao: 'surprised' }] })],
    fluxos: tocs.map((t) => fl('poeira', [1, 2.1, -6.5], null, { taxa: 30, de: t, ate: t + 0.25 })),
    camera: { tipo: 'fixa', pos: [-0.6, 1.7, -8.6], olha: [0.2, 1.3, -4], fov: 52 },
    efeitos: tocs.map((t) => ({ tipo: 'tremor', de: t, ate: t + 0.25, intensidade: 0.35 })),
  };
});
// 22  ele se aproxima lentamente: "Tem alguém aí?"
cena((a, b) => {
  som('passos', a + 0.2, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...corredor()],
    personagens: [OP([0, 0, -3.4], 180, { movimentos: [{ de: a, ate: W.tem - 0.3, para: [0.4, -5.9], clip: 'walk', velocidade: 0.6 }], viraPara: [{ em: W.tem - 0.2, alvo: [1.1, -6.5] }], acoes: [{ clip: 'talk', de: W.tem, ate: b, fala: true, expressao: 'worried' }] })],
    fluxos: [fl('poeira', [0.6, 2.6, -6], null, { taxa: 4 })],
    camera: { tipo: 'travelling', de: { pos: [-0.7, 1.8, -1], olha: [0.4, 1.2, -6] }, para: { pos: [-0.7, 1.7, -3.2], olha: [0.6, 1.2, -6.3] }, fov: 52 },
  };
});
// 23  ninguém respondeu
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.escuro,
  objetos: [...corredor({ luz: (i) => (i === 2 ? { anim: { pulsa: 0.5 } } : {}) })],
  personagens: [OP([0.4, 0, -5.9], 90, { acoes: [{ clip: 'think', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [fl('ar', [-1, 1.5, -6], [1, 1.5, -6], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [-0.9, 1.7, -8.6], olha: [0.6, 1.3, -6] }, para: { pos: [-0.9, 1.6, -7.8], olha: [0.6, 1.3, -6] }, fov: 50 },
}));
// 24  a maçaneta começou a girar sozinha
cena((a, b) => {
  som('rangido', W.girar - 0.6, 0.5); som('susto', W.girar, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...corredor({ macQ: { anim: { giro: [[a, 0], [W.girar, 0], [W.girar + 0.8, -70], [b, -70]], eixo: 'x' } } })],
    fluxos: [fl('poeira', [1, 1.05, -6.2], null, { taxa: 6, tamanho: 0.025 })],
    camera: { tipo: 'travelling', de: { pos: [0.1, 1.15, -5.5], olha: [1.05, 1.02, -6.15] }, para: { pos: [0.4, 1.1, -5.8], olha: [1.05, 1.02, -6.15] }, fov: 40 },
    efeitos: [{ tipo: 'zoom', de: W.girar, ate: b, para: 1.15 }],
  };
});
// 25  apavorado, ele correu de volta
cena((a, b) => {
  som('passos', a + 0.1, 0.6); som('passos', a + 1.4, 0.6);
  return {
    transicao: 'flash', ambiente: AMB.escuro,
    objetos: [...corredor()],
    personagens: [OP([0.4, 0, -5.9], 0, { movimentos: [{ de: a + 0.2, ate: b, para: [0, 1.8], clip: 'run' }], acoes: [{ clip: 'surprised', de: a + 0.2, ate: b, mascara: ['face'], camada: 1, expressao: 'surprised' }] })],
    fluxos: [fl('poeira', { ancora: 'op', desloca: [0, 0.1, -0.4] }, null, { taxa: 10 })],
    camera: { tipo: 'fixa', pos: [0, 1.8, 4.6], olha: [0, 1.2, -3], fov: 52 },
  };
});
// 26  os colegas completamente imóveis (de costas, olhando algo)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa({ tvLigada: true })],
  personagens: [SERV([-2.8, 0, 0.6], 180), HOM([-1.2, 0, 0.4], 180), MUL([-2, 0, -0.6], 180),
    OP([4.2, 0, -0.8], 220, { movimentos: [{ de: a, ate: a + 1.8, para: [2.2, 0.4], clip: 'run' }], acoes: [{ clip: 'surprised', de: a + 1.9, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('luz', [-2, 0.7, 2.2], [-2, 1, 0], { taxa: 8 })],
  camera: { tipo: 'fixa', pos: [0.8, 2.4, -2.6], olha: [-1.8, 1, 1.6], fov: 58 },
}));
// 27  todos olhavam para uma televisão ligada
cena((a, b) => {
  som('chiado', W.ligada - 0.6, 0.45);
  return {
    transicao: 'corte', ambiente: AMB.casa,
    objetos: [...casa({ tvLigada: true })],
    personagens: [SERV([-2.8, 0, 0.6], 0), HOM([-1.2, 0, 0.4], 0), MUL([-2, 0, -0.6], 0), OP([0.4, 0, -0.2], 20)],
    fluxos: [fl('luz', [-2, 0.7, 2.2], [-2, 1.2, 0], { taxa: 10 }), fl('eletricidade', null, null, { caminho: [[-2.3, 0.55, 2.22], [-2, 0.75, 2.22], [-1.8, 0.6, 2.22]], velocidade: 1, taxa: 8, tamanho: 0.018 })],
    camera: { tipo: 'travelling', de: { pos: [-1.6, 1.8, -3.2], olha: [-2, 0.8, 2.4] }, para: { pos: [-1.8, 1.4, -1.8], olha: [-2, 0.75, 2.4] }, fov: 50 },
  };
});
// 28  na tela: uma imagem ao vivo dos próprios trabalhadores (visão da TV)
const tvView = (a, b, cinco, extra = {}) => ({
  ambiente: AMB.casa,
  objetos: [...casa({ tvLigada: true })],
  personagens: [SERV([-2.8, 0, 0.6], 0), HOM([-1.2, 0, 0.4], 0), MUL([-2, 0, -0.6], 0), OP([0.4, 0, -0.2], 20),
    ...(cinco ? [SOMBRA([-1.6, 0, -1.9], 0, { viraPara: [{ em: a, alvo: 'camera' }] })] : [])],
  fluxos: [fl('poeira', [-1, 2.4, 0], [-1, 0.2, 0], { taxa: 8, tamanho: 0.03 })],
  camera: { tipo: 'travelling', de: { pos: [-1.2, 2.8, 4.2], olha: [-1.2, 0.9, -0.8] }, para: { pos: [-1.2, 2.6, 3.8], olha: [-1.2, 0.9, -0.8] }, fov: 62 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.06 }],
  elementos: [REC(a, b, 'AO VIVO')],
  ...extra,
});
cena((a, b) => { som('chiado', a, 0.35); return { transicao: 'flash', ...tvView(a, b, false) }; });
// 29  mas havia um detalhe impossível (o rosto dele)
cena((a, b) => {
  som('susto', a + 0.3, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.casa,
    objetos: [...casa({ tvLigada: true })],
    personagens: [OP([0.4, 0, -0.2], -150, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'surprised' }] }), HOM([-1.2, 0, 0.4], 0)],
    fluxos: [fl('luz', [-2, 0.7, 2.2], [0.3, 1.5, -0.1], { taxa: 8 })],
    camera: { tipo: 'enquadrar', alvo: 'op', plano: 'close', angulo: 0, elevacao: 4, aproxima: 0.8 },
    elementos: [{ tipo: 'icone', icone: 'alerta', pos: [0.5, 0.3], tamanho: 0.13, de: a + 0.4, ate: b, pulsa: true }],
  };
});
// 30  a câmera mostrava cinco pessoas (a sombra atrás deles)
cena((a, b) => {
  som('susto', W.cinco + 0.2, 0.8); som('chiado', a, 0.3);
  return { transicao: 'flash', ...tvView(a, b, true, { elementos: [REC(a, b, 'AO VIVO')], textos: [{ texto: '5 PESSOAS', de: W.cinco + 0.3, ate: b, estilo: 'destaque' }], efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.12 }, { tipo: 'tremor', de: W.cinco + 0.2, ate: W.cinco + 0.6, intensidade: 0.3 }] }) };
});
// 31  do lado de fora, eram apenas quatro (eles olham para trás: ninguém)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.casa,
  objetos: [...casa({ tvLigada: true })],
  personagens: [SERV([-2.8, 0, 0.6], 0, { viraPara: [{ em: a + 0.3, alvo: [-1.6, -2.5] }], acoes: [{ clip: 'look_around', de: a + 0.4, ate: b }] }),
    HOM([-1.2, 0, 0.4], 0, { viraPara: [{ em: a + 0.5, alvo: [-1.6, -2.5] }], acoes: [{ clip: 'surprised', de: a + 0.6, ate: b }] }),
    MUL([-2, 0, -0.6], 0, { viraPara: [{ em: a + 0.4, alvo: [-1.6, -2.5] }], acoes: [{ clip: 'look_around', de: a + 0.5, ate: b }] }),
    OP([0.4, 0, -0.2], 20, { viraPara: [{ em: a + 0.6, alvo: [-1.6, -2.5] }] })],
  fluxos: [fl('ar', [-3, 1.4, -1.9], [0, 1.4, -1.9], { taxa: 4, tamanho: 0.02 })],
  camera: { tipo: 'fixa', pos: [-1.4, 2.6, -2.5], olha: [-1.2, 0.9, 0.6], fov: 56 },
  textos: [{ texto: 'MAS SÓ HAVIA 4', de: W.quatro, ate: b, estilo: 'destaque' }],
}));
// 32  naquele momento, uma voz saiu da televisão
cena((a, b) => {
  som('chiado', a, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.escuro,
    objetos: [...casa({ tvLigada: true })],
    fluxos: [fl('eletricidade', null, null, { caminho: [[-2.3, 0.5, 2.22], [-2, 0.8, 2.22], [-1.75, 0.55, 2.22]], velocidade: 1.4, taxa: 14, tamanho: 0.018 })],
    camera: { tipo: 'travelling', de: { pos: [-2, 1.1, 0.2], olha: [-2.05, 0.66, 2.3] }, para: { pos: [-2, 0.9, 1.2], olha: [-2.05, 0.66, 2.3] }, fov: 44 },
    efeitos: [{ tipo: 'tremor', de: a + 0.5, ate: b, intensidade: 0.12 }],
  };
});
// 33  "Vocês demoraram muito para voltar." (a sombra na tela)
cena((a, b) => {
  som('susto', a, 0.9);
  return {
    transicao: 'flash', ambiente: AMB.escuro,
    objetos: [...casa({ tvLigada: true })],
    personagens: [SOMBRA([-1.6, 0, -1.9], 0, { viraPara: [{ em: a, alvo: 'camera' }], movimentos: [{ de: a, ate: b, para: [-1.6, -0.6], clip: 'walk', velocidade: 0.5 }] })],
    fluxos: [fl('poeira', [-1.6, 2.4, -1], null, { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [-1.6, 1.9, 1.6], olha: [-1.6, 1.4, -1.6] }, para: { pos: [-1.6, 1.7, 1.2], olha: [-1.6, 1.4, -1] }, fov: 50 },
    efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.15 }],
    elementos: [REC(a, b, 'AO VIVO')], textos: [{ texto: '"VOCÊS DEMORARAM"', de: a + 0.2, ate: b, estilo: 'destaque' }],
  };
});
// 34  fugiram e nunca mais voltaram
cena((a, b) => {
  som('passos', a, 0.6); som('passos', a + 1.2, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...terreno(), { id: 'cam', asset: 'caminhao_cacamba', variante: 'amarelo', pos: [-8, 0, 6], giro: 90, movimentos: [{ de: a + 0.6, ate: b, para: [-22, 6] }] }],
    personagens: [OP([0, 0, 1.4], 0, { movimentos: [{ de: a, ate: b, para: [-2, 10], clip: 'run' }] }), SERV([-1.2, 0, 1], 0, { movimentos: [{ de: a, ate: b, para: [-4.5, 9.5], clip: 'run' }] }),
      HOM([1.2, 0, 1.2], 0, { movimentos: [{ de: a + 0.2, ate: b, para: [1, 10], clip: 'run' }] }), MUL([0.4, 0, 0.2], 0, { movimentos: [{ de: a + 0.3, ate: b, para: [-0.6, 9.5], clip: 'run' }] })],
    fluxos: [fl('poeira', { ancora: 'cam', desloca: [0, 0.3, -4.5] }, null, { taxa: 12 })],
    camera: { tipo: 'travelling', de: { pos: [5, 4, -7], olha: [-1, 1, 4] }, para: { pos: [3.5, 4.5, -9], olha: [-2, 1, 6] }, fov: 50 },
  };
});
// 35  semanas depois: as imagens da câmera de segurança
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.casa,
  objetos: [{ id: 'mesaEsc', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.8, 0.75, 0.8], cor: '#7a5a3a' }, pos: [0, 0, 0] },
    { id: 'monitor', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.9, 0.6, 0.08], cor: '#1d1f24' }, pos: [0, 0.75, -0.15] },
    { id: 'monitorTela', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.8, 0.5, 0.02], cor: '#bfe3ff', emissivo: true }, pos: [0, 0.8, -0.1], anim: { pulsa: 0.03 } },
    { id: 'paredeEsc', asset: 'forma', params: { tipo: 'caixa', tamanho: [6, 3, 0.2], cor: '#c9c3b5' }, pos: [0, 0, -1.6] },
    { id: 'calendario', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.6, 0.03], cor: '#f4f1ea' }, pos: [1.6, 1.5, -1.48] }],
  personagens: [OP([-0.35, 0, 0.9], 180, { acoes: [{ clip: 'sit', de: a, ate: b }] }), ENG_safe([1, 0, 1.3], 200, a, b)],
  fluxos: [fl('luz', [0, 1.05, -0.08], [0, 1.4, 0.9], { taxa: 6, tamanho: 0.02 })],
  camera: { tipo: 'fixa', pos: [-1.8, 1.7, 2.6], olha: [0, 0.9, -0.1], fov: 50 },
}));
function ENG_safe(pos, giro, a, b) { return { id: 'eng', preset: 'engenheiro', pos, giro, acoes: [{ clip: 'read_clipboard', de: a, ate: b }] }; }
// 36  descobriram algo ainda pior
cena((a, b) => {
  som('susto', a + 0.2, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.casa,
    objetos: [{ id: 'mesaEsc', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.8, 0.75, 0.8], cor: '#7a5a3a' }, pos: [0, 0, 0] },
      { id: 'monitor', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.9, 0.6, 0.08], cor: '#1d1f24' }, pos: [0, 0.75, -0.15] },
      { id: 'monitorTela', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.8, 0.5, 0.02], cor: '#bfe3ff', emissivo: true }, pos: [0, 0.8, -0.1], anim: { pulsa: 0.05 } },
      { id: 'paredeEsc', asset: 'forma', params: { tipo: 'caixa', tamanho: [6, 3, 0.2], cor: '#c9c3b5' }, pos: [0, 0, -1.6] }],
    personagens: [OP([-0.35, 0, 0.9], 180, { viraPara: [{ em: a + 0.3, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 0.3, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('luz', [0, 1.05, -0.08], [-0.35, 1.6, 0.9], { taxa: 8, tamanho: 0.02 })],
    camera: { tipo: 'fixa', pos: [-0.2, 1.6, -1.2], olha: [-0.35, 1.3, 0.9], fov: 46 },
  };
});
// 37  a porta nunca tinha sido aberta (gravação de segurança)
cena((a, b) => {
  som('chiado', a, 0.3);
  return {
    transicao: 'flash', ambiente: AMB.nublado,
    objetos: [...buraco()],
    personagens: [OP([0.6, 0, 1], 180), SERV([-1.6, 0, 0.6], 160, { overrides: comPa }), HOM([1.8, 0, 0.6], 210, { overrides: comPa, acoes: [{ clip: 'look_around', de: a, ate: b }] }), MUL([-0.4, 0, 2], 180)],
    fluxos: [fl('poeira', [0, 2.6, -1.8], [0, 0.5, -1.2], { taxa: 6 })],
    camera: { tipo: 'fixa', pos: [4.6, 4.6, 5], olha: [0, 1, -1.2], fov: 52 },
    efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.05 }],
    elementos: [REC(a, b, 'CÂMERA 02')], textos: [{ texto: 'A PORTA NUNCA ABRIU', de: a + 0.3, ate: b, estilo: 'destaque' }],
  };
});
// 38  e, durante todo aquele tempo…
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...buraco()],
  personagens: [OP([0.6, 0, 1], 180, { acoes: [{ clip: 'push', de: a, ate: b }] }), SERV([-1.6, 0, 0.6], 160, { overrides: comPa, acoes: [{ clip: 'dig', de: a, ate: b }] }), HOM([1.8, 0, 0.6], 210, { overrides: comPa }), MUL([-0.4, 0, 2], 180, { acoes: [{ clip: 'think', de: a, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'serv', desloca: [0.3, 1, 0.6] }, [-4, 0.3, 2], { taxa: 10, arco: 1.2 })],
  camera: { tipo: 'travelling', de: { pos: [4.6, 4.6, 5], olha: [0, 1, -1.2] }, para: { pos: [4.2, 4.2, 4.4], olha: [1, 1.2, -1.6] }, fov: 52 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.05 }],
  elementos: [REC(a, b, 'CÂMERA 02')],
}));
// 39  alguém observando por uma janela que não existia
cena((a, b) => {
  som('susto', W.janela - 0.2, 0.9); som('rangido', a + 0.5, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.nublado,
    objetos: [...buraco({ janela: janelaQueNaoExiste(a + 0.6) })],
    personagens: [OP([0.6, 0, 1], 180), SERV([-1.6, 0, 0.6], 160, { overrides: comPa }), HOM([1.8, 0, 0.6], 210, { overrides: comPa })],
    fluxos: [fl('poeira', [3.6, 2.4, -2.3], null, { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [3, 3.6, 3.4], olha: [2.4, 1.4, -2] }, para: { pos: [3.4, 2.4, 1], olha: [3.6, 1.7, -2.5] }, fov: 50 },
    efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.12 }],
    elementos: [REC(a, b, 'CÂMERA 02')], textos: [{ texto: 'UMA JANELA QUE NÃO EXISTE', de: W.janela, ate: b, estilo: 'destaque' }],
  };
});
// 40  e você… teria coragem de descer naquela escada?
cena((a, b) => {
  som('rangido', a + 0.4, 0.35);
  return {
    transicao: 'fade', ambiente: AMB.escuro,
    objetos: [...escadaria({ luz: { anim: { pulsa: 0.5 } } })],
    personagens: [SOMBRA([0, 0, -1.4], 180, { viraPara: [{ em: a, alvo: 'camera' }] })],
    fluxos: [fl('poeira', [0, 3, -5], [0, 0.4, -2], { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [0, 4.4, -7.8], olha: [0, 0.8, -1.4] }, para: { pos: [0, 4, -7], olha: [0, 0.8, -1.4] }, fov: 52 },
    textos: [{ texto: 'VOCÊ DESCERIA ESSA ESCADA?', de: a + 0.2, ate: b, estilo: 'pergunta' }],
  };
});
// 41  deixa o like e segue o perfil
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.escuro,
  objetos: [...escadaria({ luz: { anim: { pulsa: 0.6 } } })],
  personagens: [SOMBRA([0, 0, -1.4], 180, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'wave', de: a + 0.6, ate: b }] })],
  fluxos: [fl('poeira', [0, 3, -5], [0, 0.4, -2], { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [0, 4, -7], olha: [0, 0.8, -1.4] }, para: { pos: [0, 3.6, -6.2], olha: [0, 0.9, -1.4] }, fov: 52 },
  textos: [{ texto: 'VOCÊ DESCERIA ESSA ESCADA?', de: a, ate: b - 0.1, estilo: 'pergunta' }],
}));

if (n !== M.length - 1) throw new Error(`Cenas (${n}) não batem com as marcas (${M.length - 1}).`);
void PA;

const temTrilha = fs.existsSync(path.join(pasta, 'trilha.wav'));
const sb = {
  versao: 1,
  titulo: 'A casa que não deveria existir',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: temTrilha ? 'trilha.wav' : voz.audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.dia,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 1));
fs.writeFileSync(path.join(pasta, 'sons.json'), JSON.stringify({ duracao: DUR, efeitos: SONS.sort((x, y) => x.t - y.t) }, null, 1));
const linhas = S.map((c, i) => {
  const txt = palavras.filter((p) => p.inicio >= c.inicio - 0.01 && p.inicio < c.fim - 0.01).map((p) => p.palavra).join(' ');
  const quem = (c.personagens || []).map((p) => `${p.id}:${[...(p.movimentos || []).map((m) => m.clip), ...(p.acoes || []).map((x) => x.clip)].join('/')}`).join(', ');
  return `| ${i + 1} | ${c.inicio.toFixed(1)}–${c.fim.toFixed(1)} | ${txt} | ${quem} | ${(c.fluxos || []).map((f) => f.material).join(', ')} | ${c.ambiente?.fundo} / ${c.camera?.tipo} |`;
});
fs.writeFileSync(path.join(pasta, 'plano-animacao.md'), `# Plano de animação — ${sb.titulo}\n\n${S.length} cenas, ${DUR}s.\n\n| Cena | Tempo | Narração | Quem age | O que flui | Cenário / câmera |\n|---|---|---|---|---|---|\n${linhas.join('\n')}\n`);
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s; sons.json: ${SONS.length} efeitos.`);
