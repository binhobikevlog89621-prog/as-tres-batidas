// Storyboard de "A foto que apareceu antes de ser tirada", alinhado aos tempos REAIS da narração.
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit.
// A casa: `sobrado` (a única casa PRONTA do pack com segundo andar; a casa_colonial é térrea).
// "Fotografias": a cena da foto aparece em preto e branco (efeito pretoebranco), com o selo FOTO e o clique.
// O "homem misterioso" é o MESMO preset com a MESMA roupa do protagonista.
// Loop: a primeira cena e a última mostram a mesma imagem (a casa com ele na janela do segundo andar).
// Também escreve sons.json para mixar-sons.mjs. Obs.: "anim.pos" do motor tem defeito; não é usado.
// Rode: node projects/<nome>/gerar-storyboard.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/a-foto-que-apareceu-antes-de-ser-tirada');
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
  T('O problema'),
  T('Um homem comprou'),
  T('Na primeira noite'),
  T('encontrou uma caixa'),
  T('Eram fotos'),
  T('Mas havia algo'),
  T('Em todas'),
  T('Sempre parado'),
  T('O comprador'),
  T('Até encontrar'),
  T('Era uma foto'),
  T('A imagem mostrava'),
  T('Ele correu'),
  T('Não havia ninguém'),
  T('Então percebeu'),
  T('No verso'),
  T('Ele decidiu'),
  T('Mas quando abriu'),
  T('Nela aparecia'),
  T('Só que havia'),
  T('Era o homem'),
  T('Assustado'),
  T('Não havia ninguém'),
  T('Quando voltou'),
  T('O homem misterioso tinha'),
  T('Naquela hora'),
  T('E ele entendeu'),
  T('Aquelas imagens'),
  T('Mostravam todas'),
  T('E todas acabavam'),
  T('se tornando'),
  T('Na última imagem'),
  T('Ela mostrava'),
  T('E na janela'),
  T('Era ele'),
  T('Você entraria'),
  T('Comenta e segue'),
  DUR,
];
cursor = 0;
const W = {};
W.morte = T('morte');
W.amanha = T('amanhã');
W.fotografias = T('fotografias antigas');
W.gelar = T('gelar');
W.roupa = T('roupa');
W.data = T('data');
W.caida = T('caída');
W.alguem = T('alguém atrás');
W.rosto = T('rosto');
W.aproximar = T('aproximar');
W.alguemJan = T('alguém observava');

const S = [];
const SONS = [];
const som = (s, t, ganho) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}) });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco: o protagonista e o "homem misterioso" têm a MESMA aparência ----------
const LOOK = { top: { color: '#7b2d3b', stripe: null, sleeves: 'long' }, bottom: { color: '#2c2f36', type: 'pants' }, hair: { style: 'short', color: '#4a3426' }, face: { beard: true, facialHairColor: '#4a3426' }, shoes: '#3a2a1e' };
const mk = (id, preset, base = {}) => (pos, giro, o = {}) => ({ id, preset, pos, giro, ...o, overrides: { ...base, ...(o.overrides || {}) } });
const ELE = mk('ele', 'homem', LOOK);
const DUPLO = (id = 'duplo') => mk(id, 'homem', LOOK);
const MULHER = mk('morMulher', 'mulher');
const CRIANCA = mk('morCrianca', 'crianca');
const VELHO = mk('morVelho', 'velhinho');
const VELHA = mk('morVelha', 'velhinha');
const olhaCam = (t) => ({ viraPara: [{ em: t, alvo: 'camera' }] });

const AMB = {
  fora: { fundo: 'campo', chao: 'grama', horario: 'tarde' },
  foraNoite: { fundo: 'campo', chao: 'grama', horario: 'nublado' },
  sala: { fundo: 'interior', chao: 'madeira', horario: 'nublado' },
};
const TAM = { poeira: 0.035, luz: 0.03, ar: 0.03, neve: 0.03, fumaca: 0.04 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const FOTO = (a, b, txt = 'FOTO') => ({ tipo: 'etiqueta', texto: txt, pos: [0.24, 0.1], ponto: '#f5f5f5', de: a, ate: b });
const pb = (a, b, zoom = 1.06) => ({ tipo: 'pretoebranco', de: a, ate: b, zoom });

// ---------- a casa por fora (sobrado de dois andares) e a janela do segundo andar ----------
const PAREDE = '#cfc8b8';
const JX = 2.2;
const casaFora = () => [
  { id: 'casa', asset: 'sobrado', pos: [0, 0, -8], params: { wall: PAREDE, roof: '#4a3b35', garage: '#6b6f75', trim: '#e8e4da' } },
  { id: 'arv1', asset: 'arvore_redonda', variante: 'escura', pos: [-7.5, 0, -6], params: { seed: 4 }, anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.4 } } },
  { id: 'arv2', asset: 'arvore_pinheiro', variante: 'alta', pos: [7.5, 0, -9], anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.35 } } },
  { id: 'arv3', asset: 'arvore_redonda', variante: 'escura', pos: [-9, 0, 2], params: { seed: 9 }, anim: { oscila: { eixo: 'z', amp: 0.05, freq: 0.45 } } },
  { id: 'cerca1', asset: 'cerca', pos: [-5.5, 0, 1.5], params: { length: 4, color: '#6b5a48' } },
  { id: 'cerca2', asset: 'cerca', pos: [5.5, 0, 1.5], params: { length: 4, color: '#6b5a48' } },
  { id: 'poste', asset: 'poste_luz', variante: 'baixo', pos: [-3.6, 0, 2] },
];
const janela2 = (o = {}) => [
  { id: 'janFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.3, 1.05, 0.05], cor: '#2b2118' }, pos: [JX, 3.95, -3.18] },
  { id: 'janTapa', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.6, 1.0, 0.14], cor: PAREDE }, pos: [JX, 2.95, -2.84] },
  { id: 'janSil', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.7, 0.08, 0.3], cor: '#e8e4da' }, pos: [JX, 3.93, -2.82] },
  { id: 'janTopo', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.6, 0.14, 0.16], cor: '#e8e4da' }, pos: [JX, 4.98, -2.84] },
  { id: 'janE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.14, 1.06, 0.16], cor: '#e8e4da' }, pos: [JX - 0.73, 3.95, -2.84] },
  { id: 'janD', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.14, 1.06, 0.16], cor: '#e8e4da' }, pos: [JX + 0.73, 3.95, -2.84] },
  { id: 'janVidro', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.32, 1.02, 0.02], cor: '#9db4c0' }, opacidade: 0.22, pos: [JX, 3.97, -2.78] },
  ...(o.ele === false ? [] : []),
];
const eleNaJanela = (t = 0) => ELE([JX, 3.0, -3.0], 0, { viraPara: [{ em: t, alvo: 'camera' }] });

// ---------- a sala ----------
const sala = (o = {}) => [
  { id: 'parFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [10, 3.4, 0.3], cor: '#8c7a62' }, pos: [0, 0, -3] },
  { id: 'faixa', asset: 'forma', params: { tipo: 'caixa', tamanho: [10, 0.8, 0.31], cor: '#6f5d48' }, pos: [0, 2.6, -2.99] },
  { id: 'parE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3.4, 9], cor: '#7e6d57' }, pos: [-5, 0, 1.5] },
  { id: 'parD', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3.4, 9], cor: '#7e6d57' }, pos: [5, 0, 1.5] },
  // janela da sala (parede esquerda)
  { id: 'janS', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.06, 1.3, 1.6], cor: '#1b2430' }, pos: [-4.84, 1, 0.4] },
  { id: 'janSMold', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.05, 1.5, 1.8], cor: '#d8d2c4' }, pos: [-4.86, 0.9, 0.4] },
  { id: 'cortina', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.05, 1.7, 0.5], cor: '#5b2a2a' }, pos: [-4.8, 0.8, -0.65], anim: { oscila: { eixo: 'z', amp: 0.04, freq: 0.3 } } },
  // porta de entrada (parede direita)
  { id: 'portaS', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 2.15, 1.05], cor: '#4a3020' }, pos: [4.82, 0, 1.2], ...(o.porta || {}) },
  { id: 'portaSMac', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.08, 0.08, 0.08], cor: '#c9a227', brilho: true, apoiada: false }, pos: [4.76, 1.05, 0.8], ...(o.porta || {}) },
  { id: 'portaSAberta', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.05, 2.15, 0.08], cor: '#4a3020' }, pos: [4.3, 0, 0.7], aparece: 9999, ...(o.portaAberta || {}) },
  { id: 'portaSVao', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.05, 2.15, 1.05], cor: '#0b0d12' }, pos: [4.85, 0, 1.2] },
  // móveis
  { id: 'sofa', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.4, 0.45, 0.9], cor: '#4f3b2c' }, pos: [0, 0, -2.1] },
  { id: 'sofaEnc', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.4, 0.6, 0.25], cor: '#43322a' }, pos: [0, 0.45, -2.48] },
  { id: 'sofaB1', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.25, 0.7, 0.9], cor: '#43322a' }, pos: [-1.32, 0, -2.1] },
  { id: 'sofaB2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.25, 0.7, 0.9], cor: '#43322a' }, pos: [1.32, 0, -2.1] },
  { id: 'mesinha', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.2, 0.42, 0.6], cor: '#5a3d26' }, pos: [0, 0, -0.7] },
  { id: 'tapete', asset: 'forma', params: { tipo: 'cilindro', tamanho: [3.6, 0.02, 2.4], cor: '#4a2a2a' }, pos: [0, 0, -0.8] },
  { id: 'quadroA', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.8, 1, 0.05], cor: '#3d4a56' }, pos: [-2.6, 1.4, -2.83] },
  { id: 'quadroB', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.7, 0.5, 0.05], cor: '#5a4a3a' }, pos: [2.5, 1.7, -2.83] },
  { id: 'relogio', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.45, 0.06, 0.45], cor: '#e8e2d0', apoiada: false }, pos: [2.5, 1.1, -2.83], anim: { giro: [[0, 90]], eixo: 'x' } },
  { id: 'abajurPe', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.06, 1.2, 0.06], cor: '#333' }, pos: [1.9, 0, -2.4] },
  { id: 'abajur', asset: 'forma', params: { tipo: 'cone', tamanho: [0.45, 0.35, 0.45], cor: '#f3d9a4', emissivo: true }, pos: [1.9, 1.2, -2.4], anim: { pulsa: o.piscar ? 0.25 : 0.01 } },
  { id: 'fioL', asset: 'tubo', params: { pontos: [[0, 3.4, 0], [0, 2.7, 0]], raio: 0.015, cor: '#222' }, pos: [-0.6, 0, -0.4] },
  { id: 'lampada', asset: 'forma', variante: 'lampada', params: { tipo: 'esfera', tamanho: [0.24, 0.24, 0.24], cor: '#ffe2a0', emissivo: true, apoiada: false }, pos: [-0.6, 2.6, -0.4], anim: { oscila: { eixo: 'x', amp: 0.08, freq: 0.35 } } },
  // a caixa de fotografias
  { id: 'caixaFotos', asset: 'caixa_madeira', escala: 0.45, pos: [-1.6, 0, 0.2], giro: 20 },
  ...(o.fotos === false ? [] : [0, 1, 2, 3, 4].map((i) => ({ id: `fotoChao${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.22, 0.012, 0.16], cor: i % 2 ? '#efe9dc' : '#d8d0bd' }, pos: [r2(-1.2 + i * 0.28), 0.01, r2(0.5 + (i % 3) * 0.12)], giro: i * 37, ...(o.fotosAparecem ? { aparece: r2(o.fotosAparecem + i * 0.25) } : {}) }))),
  ...(o.mesaFotos ? [0, 1, 2].map((i) => ({ id: `fotoMesa${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.22, 0.012, 0.16], cor: '#efe9dc' }, pos: [r2(-0.3 + i * 0.3), 0.43, -0.7], giro: i * 25 - 20, aparece: r2(o.mesaFotos + i * 0.6) })) : []),
];
// a fotografia na mão (folha branca em pé, na frente do peito)
const fotoNaMao = (pos, giro = 0, o = {}) => ({ id: 'fotoMao', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.26, 0.2, 0.012], cor: '#f4efe4', apoiada: false }, pos, giro, ...o });
const segurando = (de, ate, extra = {}) => ({ clip: 'read_clipboard', de, ate, mascara: ['arms', 'head'], camada: 1, ...extra });

// ======================= CENAS =======================
// 1  gancho visual: a FOTO — a casa e ele na janela do segundo andar (é a mesma imagem do fim: loop)
cena((a, b) => {
  som('clique', a + 0.05, 0.8); som('impacto', W.morte, 0.8); som('vento', a, 0.5);
  return {
    ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [0, 2, 0], null, { taxa: 6, dispersao: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.6, 2.6, 9], olha: [0.8, 3.4, -4] }, para: { pos: [1.2, 3.2, 6.5], olha: [JX, 4, -3.5] }, fov: 50 },
    efeitos: [pb(a, b, 1.1)],
    elementos: [{ ...FOTO(a, b), pos: [0.5, 0.17] }],
    textos: [{ texto: 'ESSA FOTO É DE AMANHÃ', de: 0.1, ate: b, estilo: 'titulo' }],
    transicao: 'flash',
  };
});
// 2  a foto tinha sido tirada amanhã (close na janela)
cena((a, b) => {
  som('impacto', W.amanha, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [JX, 4.6, -2.5], null, { taxa: 5 })],
    camera: { tipo: 'travelling', de: { pos: [JX - 0.6, 4.2, 1.6], olha: [JX, 4.2, -3] }, para: { pos: [JX - 0.2, 4.3, 0.2], olha: [JX, 4.3, -3] }, fov: 44 },
    efeitos: [pb(a, b, 1.15)],
    elementos: [FOTO(a, b)],
  };
});
// 3  um homem comprou uma casa antiga por um preço muito baixo
cena((a, b) => {
  som('vento', a, 0.5); som('passos', a + 0.6, 0.45); som('passos', a + 2.2, 0.45);
  return {
    transicao: 'fade', ambiente: AMB.fora,
    objetos: [...casaFora(), ...janela2(), { id: 'mala', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.55, 0.42, 0.2], cor: '#5a3d26' }, pos: [0.9, 0, 6], movimentos: [{ de: a, ate: b, para: [1.1, 0.6] }] }],
    personagens: [ELE([0.5, 0, 6.6], 180, { movimentos: [{ de: a, ate: b, para: [0.7, 1], clip: 'walk' }] })],
    fluxos: [fl('poeira', [0, 0.4, 3], null, { taxa: 8, dispersao: 3 })],
    camera: { tipo: 'travelling', de: { pos: [-1.6, 1.7, 9.5], olha: [0.6, 2.2, -4] }, para: { pos: [-1.2, 2.2, 8.4], olha: [0.6, 2.8, -4] }, fov: 50 },
  };
});
// 4  na primeira noite, explorando os cômodos
cena((a, b) => {
  som('passos', a + 0.2, 0.4); som('rangido', a + 1.5, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ fotos: false })],
    personagens: [ELE([4, 0, 1.2], -90, { movimentos: [{ de: a, ate: b, para: [0.8, 0.9], clip: 'walk', velocidade: 0.7 }], acoes: [{ clip: 'look_around', de: a, ate: b, mascara: ['head', 'torso'], camada: 1 }] })],
    fluxos: [fl('poeira', [0, 2.6, 0], [0, 0.3, 0], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-3.6, 2.6, 4.4], olha: [1.6, 1, -0.8] }, para: { pos: [-2.8, 2.2, 3.8], olha: [0.8, 1, -0.6] }, fov: 54 },
  };
});
// 5  encontrou uma caixa cheia de fotografias antigas
cena((a, b) => {
  som('papel', W.fotografias, 0.7); som('papel', W.fotografias + 0.8, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ fotosAparecem: W.fotografias })],
    personagens: [ELE([-1.1, 0, 0.9], -140, { acoes: [{ clip: 'crouch', de: a, ate: b, expressao: 'thinking' }] })],
    fluxos: [fl('poeira', [-1.6, 0.5, 0.2], null, { taxa: 14, de: a + 0.4, ate: b })],
    camera: { tipo: 'travelling', de: { pos: [-2.4, 1.4, 2.4], olha: [-1.5, 0.3, 0.3] }, para: { pos: [-2.2, 1.1, 1.8], olha: [-1.5, 0.25, 0.3] }, fov: 48 },
  };
});
// 6  fotos de antigos moradores (FOTO 1: mãe e filho no sofá; o homem ao fundo)
cena((a, b) => {
  som('clique', a, 0.7);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ fotos: false })],
    personagens: [MULHER([-0.4, 0, -1.95], 0, { acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, { clip: 'wave', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'happy' }] }),
      CRIANCA([0.5, 0, -1.6], 0, { acoes: [{ clip: 'cheer', de: a, ate: b, mascara: ['face', 'arms'], camada: 1, expressao: 'happy' }] }),
      DUPLO()([2.45, 0, -2.65], -15, olhaCam(a))],
    fluxos: [fl('poeira', [0, 2.4, -1], [0, 0.4, -1], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [1.0, 1.6, 3.4], olha: [1.0, 1, -2] }, para: { pos: [1.05, 1.65, 3.6], olha: [1.0, 1, -2] }, fov: 58 },
    efeitos: [pb(a, b)],
    elementos: [FOTO(a, b, 'FOTO 1')],
  };
});
// 7  mas havia algo estranho (ele aproxima a foto do rosto)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala(), fotoNaMao([-1.2, 1.25, 1.35], 160)],
  personagens: [ELE([-1, 0, 1.7], 160, { acoes: [segurando(a, b, { expressao: 'thinking' })] })],
  fluxos: [fl('poeira', [-1, 2, 1], null, { taxa: 4 })],
  camera: { tipo: 'travelling', de: { pos: [-1.6, 1.6, 0.2], olha: [-1, 1.4, 1.7] }, para: { pos: [-1.4, 1.55, 0.6], olha: [-1, 1.45, 1.7] }, fov: 44 },
  efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.1 }],
}));
// 8  em todas as fotos, ao fundo, o mesmo homem (FOTO 2: o velhinho na porta)
cena((a, b) => {
  som('clique', a, 0.7); som('papel', a + 0.2, 0.4);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ fotos: false })],
    personagens: [VELHO([3.7, 0, 1.25], -90, { acoes: [{ clip: 'wave', de: a, ate: b, expressao: 'happy' }], ...olhaCam(a) }), DUPLO()([4.3, 0, -0.9], -100, olhaCam(a))],
    fluxos: [fl('poeira', [3, 2.4, 1], [3, 0.4, 1], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-1.6, 1.7, 0.7], olha: [4, 1.1, 0.4] }, para: { pos: [-1.2, 1.7, 0.6], olha: [4, 1.1, 0.4] }, fov: 54 },
    efeitos: [pb(a, b)],
    elementos: [FOTO(a, b, 'FOTO 2')],
  };
});
// 9  sempre parado, olhando para a câmera (FOTO 3: a velhinha na janela; zoom no homem)
cena((a, b) => {
  som('clique', a, 0.7); som('impacto', a + 1.4, 0.5);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ fotos: false })],
    personagens: [VELHA([-4.2, 0, 1.2], 90, { ...olhaCam(a), acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'happy' }] }), DUPLO()([-1.8, 0, -2.5], 20, olhaCam(a))],
    fluxos: [fl('poeira', [-3, 2.4, 0], [-3, 0.4, 0], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-1.2, 1.7, 4], olha: [-2.8, 1.1, -0.6] }, para: { pos: [-1.7, 1.75, 0.4], olha: [-1.8, 1.55, -2.5] }, fov: 50 },
    efeitos: [pb(a, b, 1.12)],
    elementos: [FOTO(a, b, 'FOTO 3')],
  };
});
// 10  achou estranho, mas continuou olhando (no sofá, foto por foto)
cena((a, b) => {
  [0.3, 1.2, 2.1].forEach((d) => som('papel', a + d, 0.45));
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: a + 0.3 }), fotoNaMao([0, 1.0, -1.5], 0)],
    personagens: [ELE([0, 0, -1.95], 0, { acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, segurando(a, b, { expressao: 'thinking' })] })],
    fluxos: [fl('poeira', [0, 2.2, -1], null, { taxa: 4 })],
    camera: { tipo: 'travelling', de: { pos: [2.2, 1.8, 2.2], olha: [0, 0.9, -1.4] }, para: { pos: [1.6, 1.6, 1.4], olha: [0, 0.9, -1.4] }, fov: 50 },
  };
});
// 11  até encontrar uma foto que fez seu sangue gelar
cena((a, b) => {
  som('impacto', W.gelar, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 }), fotoNaMao([0, 1.0, -1.5], 0)],
    personagens: [ELE([0, 0, -1.95], 0, { ...olhaCam(a), acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, segurando(a, W.gelar), { clip: 'surprised', de: W.gelar, ate: b, mascara: ['face', 'head'], camada: 2, expressao: 'surprised' }] })],
    fluxos: [fl('ar', [-1, 1.4, -1.6], [1, 1.4, -1.6], { taxa: 3 })],
    camera: { tipo: 'enquadrar', alvo: 'ele', plano: 'close', angulo: 0, elevacao: 4, aproxima: 0.9 },
    efeitos: [{ tipo: 'zoom', de: W.gelar, ate: b, para: 1.15 }],
  };
});
// 12  era uma foto dele mesmo, sentado naquela sala (FOTO)
cena((a, b) => {
  som('clique', a, 0.8);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [ELE([0, 0, -1.95], 0, { ...olhaCam(a), acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, { clip: 'idle', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'neutral' }] })],
    fluxos: [fl('poeira', [0, 2.4, -1], [0, 0.4, -1], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [0, 1.6, 3.4], olha: [0, 0.9, -1.8] }, para: { pos: [0, 1.5, 2.6], olha: [0, 0.9, -1.8] }, fov: 54 },
    efeitos: [pb(a, b, 1.1)],
    elementos: [FOTO(a, b)],
  };
});
// 13  até a roupa que estava usando naquele momento
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ mesaFotos: 0 }), fotoNaMao([0.35, 1.05, -1.45], -20)],
  personagens: [ELE([0, 0, -1.95], 0, { acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, segurando(a, b, { expressao: 'worried' })] })],
  fluxos: [fl('ar', [-1, 1.2, -1.4], [1, 1.2, -1.4], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [0.9, 1.4, -0.2], olha: [0, 0.95, -1.9] }, para: { pos: [0.7, 1.3, -0.6], olha: [0, 0.9, -1.9] }, fov: 46 },
  elementos: [{ tipo: 'seta', direcao: 'baixo', ancora: 'ele', alturaRel: 1.05, tamanho: 0.11, pulsa: true, de: W.roupa, ate: b }],
  textos: [{ texto: 'A MESMA ROUPA', de: W.roupa, ate: b, estilo: 'destaque' }],
}));
// 14  ele correu até a janela
cena((a, b) => {
  som('passos', a + 0.1, 0.6); som('vento', a + 1.2, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 }), fotoNaMao([-0.2, 0.44, -0.6], 30, { params: { tipo: 'caixa', tamanho: [0.26, 0.012, 0.2], cor: '#f4efe4', apoiada: true } })],
    personagens: [ELE([0, 0, -1.4], -100, { movimentos: [{ de: a, ate: a + 2, para: [-4.2, 0.4], clip: 'run' }], viraPara: [{ em: a + 2.1, alvo: [-5, 0.4] }], acoes: [{ clip: 'look_around', de: a + 2.2, ate: b, mascara: ['head'], camada: 1 }] })],
    fluxos: [fl('poeira', { ancora: 'ele', desloca: [0, 0.1, -0.4] }, null, { taxa: 8 })],
    camera: { tipo: 'fixa', pos: [1.4, 2, 4.2], olha: [-2.6, 1, -0.2], fov: 54 },
  };
});
// 15  não havia ninguém lá fora
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.foraNoite,
  objetos: [...casaFora().filter((o) => o.id !== 'casa'), { id: 'arv4', asset: 'arvore_pinheiro', pos: [3, 0, -12] }, { id: 'banco', asset: 'banco', pos: [0, 0, -5], giro: 30 }],
  fluxos: [fl('poeira', [-4, 0.6, -4], [4, 0.6, -4], { taxa: 8 }), fl('ar', [-5, 1.5, -2], [5, 1.5, -2], { taxa: 5 })],
  camera: { tipo: 'travelling', de: { pos: [0, 1.7, 4], olha: [-2, 1.2, -6] }, para: { pos: [0, 1.7, 4], olha: [2, 1.2, -6] }, fov: 54 },
}));
// 16  então percebeu algo pior (ele vira a foto)
cena((a, b) => {
  som('papel', a + 0.6, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 }), fotoNaMao([-3.95, 1.25, 0.4], -90, { anim: { giro: [[a + 0.5, 0], [a + 1.3, 180]], eixo: 'y' } })],
    personagens: [ELE([-4.3, 0, 0.4], 90, { acoes: [segurando(a, b, { expressao: 'worried' })] })],
    fluxos: [fl('ar', [-4.6, 1.2, -0.6], [-4.6, 1.2, 1.4], { taxa: 3 })],
    camera: { tipo: 'travelling', de: { pos: [-2.4, 1.6, 1.6], olha: [-4.1, 1.25, 0.4] }, para: { pos: [-2.8, 1.5, 1.2], olha: [-4, 1.25, 0.4] }, fov: 44 },
  };
});
// 17  no verso, a data do dia seguinte
cena((a, b) => {
  som('impacto', W.data, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 }), fotoNaMao([-3.95, 1.25, 0.4], 90, { params: { tipo: 'caixa', tamanho: [0.26, 0.2, 0.012], cor: '#e9dfc8', apoiada: false } }),
      { id: 'tinta', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.012, 0.03, 0.16], cor: '#2a1a12', apoiada: false }, pos: [-3.93, 1.27, 0.4], aparece: r2(W.data - 0.4) }],
    personagens: [ELE([-4.3, 0, 0.4], 90, { acoes: [segurando(a, b, { expressao: 'surprised' })] })],
    fluxos: [fl('poeira', [-3.9, 1.5, 0.4], null, { taxa: 3, tamanho: 0.02 })],
    camera: { tipo: 'travelling', de: { pos: [-3.2, 1.35, 0.6], olha: [-3.95, 1.25, 0.4] }, para: { pos: [-3.45, 1.3, 0.5], olha: [-3.95, 1.25, 0.4] }, fov: 40 },
    efeitos: [{ tipo: 'tremor', de: W.data, ate: W.data + 0.4, intensidade: 0.3 }],
    textos: [{ texto: 'DATA: AMANHÃ', de: W.data, ate: b, estilo: 'destaque' }],
  };
});
// 18  decidiu sair imediatamente
cena((a, b) => {
  som('passos', a + 0.1, 0.6); som('passos', a + 1.3, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [ELE([-3.8, 0, 0.6], 90, { movimentos: [{ de: a, ate: b, para: [3.9, 1.2], clip: 'run' }] })],
    fluxos: [fl('poeira', { ancora: 'ele', desloca: [0, 0.1, -0.4] }, null, { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [-1.6, 1.8, 4.4], olha: [-2, 1, 0] }, para: { pos: [1.6, 1.8, 4.4], olha: [3, 1, 0.6] }, fov: 54 },
  };
});
// 19  ao abrir a porta, outra foto caída no chão
cena((a, b) => {
  som('porta', a + 0.1, 0.6); som('vento', a + 0.4, 0.6); som('papel', W.caida, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0, porta: { some: r2(a + 0.3) }, portaAberta: { aparece: r2(a + 0.3) } }),
      { id: 'fotoPorta', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.24, 0.012, 0.18], cor: '#f4efe4' }, pos: [3.9, 0.01, 1.5], giro: 25, anim: { oscila: { eixo: 'y', amp: 0.01, freq: 2 } } }],
    personagens: [ELE([3.9, 0, 0.6], 90, { viraPara: [{ em: W.caida, alvo: [3.9, 1.5] }], acoes: [{ clip: 'crouch', de: W.caida + 0.2, ate: b, expressao: 'worried' }] })],
    fluxos: [fl('poeira', [4.7, 0.4, 1.2], [3, 0.4, 1.4], { taxa: 12 }), fl('ar', [4.8, 1.2, 1.2], [2.5, 1.2, 1.2], { taxa: 4 })],
    camera: { tipo: 'fixa', pos: [1.6, 1.8, 3.6], olha: [3.9, 0.7, 1.1], fov: 50 },
  };
});
// 20  na foto: ele de costas diante da porta (FOTO)
cena((a, b) => {
  som('clique', a, 0.8);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [ELE([4.2, 0, 1.2], 90)],
    fluxos: [fl('poeira', [3.6, 2.4, 1.2], [3.6, 0.4, 1.2], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [0.6, 1.7, 1.6], olha: [4.3, 1.1, 1.2] }, para: { pos: [1, 1.7, 1.5], olha: [4.3, 1.1, 1.2] }, fov: 50 },
    efeitos: [pb(a, b)],
    elementos: [FOTO(a, b)],
  };
});
// 21  só que havia alguém atrás dele
cena((a, b) => {
  som('impacto', W.alguem + 0.3, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [ELE([4.2, 0, 1.2], 90), DUPLO()([2.9, 0, 1.15], 90)],
    fluxos: [fl('poeira', [3.4, 2.4, 1.2], [3.4, 0.4, 1.2], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [1, 1.7, 1.5], olha: [3.6, 1.1, 1.2] }, para: { pos: [1.4, 1.6, 1.45], olha: [3.4, 1.15, 1.2] }, fov: 50 },
    efeitos: [pb(a, b, 1.12), { tipo: 'tremor', de: W.alguem + 0.3, ate: W.alguem + 0.6, intensidade: 0.3 }],
    elementos: [FOTO(a, b)],
  };
});
// 22  era o homem misterioso das outras fotos
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ mesaFotos: 0 })],
  personagens: [ELE([4.2, 0, 1.2], 90), DUPLO()([2.9, 0, 1.15], 90, { viraPara: [{ em: a + 1, alvo: 'camera' }] })],
  fluxos: [fl('poeira', [2.9, 2.4, 1.2], [2.9, 0.4, 1.2], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [1.6, 1.7, 2.6], olha: [2.9, 1.4, 1.15] }, para: { pos: [2, 1.65, 2.2], olha: [2.9, 1.45, 1.15] }, fov: 46 },
  efeitos: [pb(a, b, 1.12)],
  elementos: [FOTO(a, b)],
}));
// 23  assustado, ele se virou
cena((a, b) => {
  som('susto', a + 0.3, 0.8);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0, porta: { some: 0 }, portaAberta: { aparece: 0 } }), fotoNaMao([3.55, 1.2, 0.85], -90)],
    personagens: [ELE([3.9, 0, 0.9], 90, { viraPara: [{ em: a + 0.3, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 0.3, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('ar', [4.8, 1.2, 1.2], [2, 1.2, 1.2], { taxa: 4 })],
    camera: { tipo: 'fixa', pos: [1.4, 1.6, 0.9], olha: [3.9, 1.3, 0.9], fov: 48 },
    efeitos: [{ tipo: 'tremor', de: a + 0.3, ate: a + 0.7, intensidade: 0.4 }],
  };
});
// 24  não havia ninguém (a sala vazia, a lâmpada balançando)
cena((a, b) => {
  som('vento', a, 0.5); som('rangido', a + 0.6, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0, piscar: true, porta: { some: 0 }, portaAberta: { aparece: 0 } })],
    fluxos: [fl('poeira', [0, 2.4, 0], [0, 0.3, 0], { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [3.6, 1.6, 1.2], olha: [-2, 1.2, -0.4] }, para: { pos: [3.3, 1.6, 1.1], olha: [-2, 1.2, 0.6] }, fov: 56 },
  };
});
// 25  voltou a olhar a fotografia
cena((a, b) => {
  som('papel', a + 0.3, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0, porta: { some: 0 }, portaAberta: { aparece: 0 } }), fotoNaMao([3.6, 1.25, 1.05], -60)],
    personagens: [ELE([3.9, 0, 0.9], -60, { acoes: [segurando(a, b, { expressao: 'worried' })] })],
    fluxos: [fl('ar', [4.8, 1.2, 1.2], [2, 1.2, 1.2], { taxa: 3 })],
    camera: { tipo: 'travelling', de: { pos: [3.2, 1.8, -0.4], olha: [3.7, 1.25, 1] }, para: { pos: [3.4, 1.7, 0], olha: [3.65, 1.25, 1.05] }, fov: 44 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
  };
});
// 26  o homem misterioso tinha o mesmo rosto que ele (FOTO, close)
cena((a, b) => {
  som('clique', a, 0.6); som('susto', W.rosto, 0.9);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [DUPLO()([2.9, 0, 1.15], -90, olhaCam(a))],
    fluxos: [fl('poeira', [2.9, 2.2, 1.6], [2.9, 0.5, 1.6], { taxa: 4 })],
    camera: { tipo: 'enquadrar', alvo: 'duplo', plano: 'close', angulo: 0, elevacao: 3, aproxima: 0.8 },
    efeitos: [pb(a, b, 1.15)],
    elementos: [FOTO(a, b)],
    textos: [{ texto: 'O MESMO ROSTO', de: W.rosto, ate: b, estilo: 'destaque' }],
  };
});
// 27  a câmera imaginária da fotografia pareceu se aproximar
cena((a, b) => {
  som('impacto', W.aproximar, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [DUPLO()([2.9, 0, 1.15], -90, olhaCam(a))],
    fluxos: [fl('poeira', [2.9, 2.2, 1.6], [2.9, 0.5, 1.6], { taxa: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.4, 1.6, 1.15], olha: [2.9, 1.5, 1.15] }, para: { pos: [2.1, 1.55, 1.15], olha: [2.9, 1.52, 1.15] }, fov: 46 },
    efeitos: [pb(a, b, 1.2), { tipo: 'tremor', de: W.aproximar, ate: b, intensidade: 0.25 }],
    elementos: [FOTO(a, b)],
  };
});
// 28  e ele entendeu
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.sala,
  objetos: [...sala({ mesaFotos: 0, piscar: true, porta: { some: 0 }, portaAberta: { aparece: 0 } })],
  personagens: [ELE([3.9, 0, 0.9], -90, { ...olhaCam(a), acoes: [{ clip: 'shake_head', de: a + 0.2, ate: b, expressao: 'sad' }] })],
  fluxos: [fl('ar', [4.8, 1.2, 1.2], [2, 1.2, 1.2], { taxa: 3 })],
  camera: { tipo: 'enquadrar', alvo: 'ele', plano: 'close', angulo: 0, elevacao: 2, aproxima: 0.75 },
}));
// 29  não eram antigos moradores…
cena((a, b) => {
  som('clique', a, 0.6);
  return {
    transicao: 'flash', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0 })],
    personagens: [MULHER([-1.4, 0, -0.6], 0, olhaCam(a)), VELHO([0, 0, -0.8], 0, olhaCam(a)), VELHA([1.3, 0, -0.6], 0, olhaCam(a))],
    fluxos: [fl('poeira', [0, 2.4, -0.4], [0, 0.4, -0.4], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [0, 1.6, 4.4], olha: [0, 1.1, -0.7] }, para: { pos: [0, 1.6, 3.8], olha: [0, 1.1, -0.7] }, fov: 52 },
    efeitos: [pb(a, b)],
    elementos: [FOTO(a, b), { tipo: 'icone', icone: 'x', pos: [0.78, 0.3], tamanho: 0.12, de: a + 1.4, ate: b, pulsa: true }],
  };
});
// 30  …eram todos os que compraram a casa (diante da casa)
cena((a, b) => {
  som('clique', a, 0.6); som('vento', a, 0.4);
  return {
    transicao: 'flash', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [MULHER([-1.4, 0, 0.4], 0, olhaCam(a)), VELHO([0, 0, 0.2], 0, olhaCam(a)), VELHA([1.4, 0, 0.4], 0, olhaCam(a))],
    fluxos: [fl('poeira', [0, 2, 1], null, { taxa: 5, dispersao: 3 })],
    camera: { tipo: 'travelling', de: { pos: [0, 1.8, 7.5], olha: [0, 1.6, -2] }, para: { pos: [0, 1.8, 6.8], olha: [0, 1.6, -2] }, fov: 52 },
    efeitos: [pb(a, b)],
    elementos: [FOTO(a, b, 'COMPRADORES')],
  };
});
// 31  e todos acabavam se tornando…
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.foraNoite,
  objetos: [...casaFora(), ...janela2()],
  personagens: [MULHER([-1.4, 0, 0.4], 0, olhaCam(a)), VELHO([0, 0, 0.2], 0, olhaCam(a)), VELHA([1.4, 0, 0.4], 0, olhaCam(a))],
  fluxos: [fl('poeira', [0, 2, 1], null, { taxa: 5, dispersao: 3 })],
  camera: { tipo: 'travelling', de: { pos: [0, 1.8, 6.8], olha: [0, 1.6, -2] }, para: { pos: [0, 1.75, 6.4], olha: [0, 1.6, -2] }, fov: 52 },
  efeitos: [pb(a, b)],
  elementos: [FOTO(a, b, 'COMPRADORES')],
}));
// 32  …o homem das fotografias (os três viram ele)
cena((a, b) => {
  som('impacto', a, 0.9); som('susto', a + 0.1, 0.6);
  return {
    transicao: 'flash', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [DUPLO('d1')([-1.4, 0, 0.4], 0, olhaCam(a)), DUPLO('d2')([0, 0, 0.2], 0, olhaCam(a)), DUPLO('d3')([1.4, 0, 0.4], 0, olhaCam(a))],
    fluxos: [fl('poeira', [0, 2, 1], null, { taxa: 6, dispersao: 3 })],
    camera: { tipo: 'travelling', de: { pos: [0, 1.75, 6.4], olha: [0, 1.6, -2] }, para: { pos: [0, 1.7, 5.4], olha: [0, 1.5, -2] }, fov: 52 },
    efeitos: [pb(a, b, 1.12), { tipo: 'tremor', de: a, ate: a + 0.4, intensidade: 0.35 }],
    elementos: [FOTO(a, b, 'COMPRADORES')],
  };
});
// 33  a última foto da caixa, ainda não revelada
cena((a, b) => {
  som('papel', a + 0.3, 0.6);
  return {
    transicao: 'fade', ambiente: AMB.sala,
    objetos: [...sala({ mesaFotos: 0, piscar: true, porta: { some: 0 }, portaAberta: { aparece: 0 } }), fotoNaMao([-1.35, 1.2, 0.6], 160, { params: { tipo: 'caixa', tamanho: [0.26, 0.2, 0.012], cor: '#141414', apoiada: false } })],
    personagens: [ELE([-1.2, 0, 0.95], 160, { acoes: [segurando(a, b, { expressao: 'worried' })] })],
    fluxos: [fl('poeira', [-1.6, 0.5, 0.2], null, { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-1.9, 1.6, -0.6], olha: [-1.3, 1.25, 0.7] }, para: { pos: [-1.7, 1.5, -0.2], olha: [-1.33, 1.22, 0.65] }, fov: 44 },
  };
});
// 34  ela mostrava a casa vazia (a foto se revela)
cena((a, b) => {
  som('clique', a + 0.2, 0.7); som('vento', a, 0.5);
  return {
    transicao: 'fade', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    fluxos: [fl('poeira', [0, 2, 0], null, { taxa: 6, dispersao: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0, 2.4, 11], olha: [0.6, 3.2, -4] }, para: { pos: [0.4, 2.5, 9.6], olha: [0.7, 3.3, -4] }, fov: 50 },
    efeitos: [pb(a, b, 1.05)],
    elementos: [FOTO(a, b)],
  };
});
// 35  na janela do segundo andar, alguém observava
cena((a, b) => {
  som('impacto', W.alguemJan, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [0, 2, 0], null, { taxa: 6, dispersao: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.6, 2.6, 9], olha: [0.8, 3.4, -4] }, para: { pos: [1.2, 3.2, 6.5], olha: [JX, 4, -3.5] }, fov: 50 },
    efeitos: [pb(a, b, 1.1)],
    elementos: [FOTO(a, b)],
  };
});
// 36  era ele (close na janela — a mesma imagem do começo)
cena((a, b) => {
  som('susto', a, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [JX, 4.6, -2.5], null, { taxa: 5 })],
    camera: { tipo: 'travelling', de: { pos: [JX - 0.6, 4.2, 1.6], olha: [JX, 4.2, -3] }, para: { pos: [JX - 0.2, 4.3, 0.2], olha: [JX, 4.3, -3] }, fov: 44 },
    efeitos: [pb(a, b, 1.18), { tipo: 'tremor', de: a, ate: a + 0.3, intensidade: 0.3 }],
    elementos: [FOTO(a, b)],
  };
});
// 37  você entraria nessa casa?
cena((a, b) => {
  som('vento', a, 0.5);
  return {
    transicao: 'flash', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [0, 2, 0], null, { taxa: 6, dispersao: 4 })],
    camera: { tipo: 'travelling', de: { pos: [1.2, 3.2, 6.5], olha: [JX, 4, -3.5] }, para: { pos: [0.9, 2.9, 7.8], olha: [1.6, 3.7, -3.8] }, fov: 50 },
    textos: [{ texto: 'VOCÊ ENTRARIA NESSA CASA?', de: a + 0.2, ate: b, estilo: 'pergunta' }],
  };
});
// 38  comenta e segue — a câmera volta ao enquadramento da primeira cena (loop)
cena((a, b) => {
  som('clique', b - 0.35, 0.8);
  return {
    transicao: 'corte', ambiente: AMB.foraNoite,
    objetos: [...casaFora(), ...janela2()],
    personagens: [eleNaJanela(a)],
    fluxos: [fl('poeira', [0, 2, 0], null, { taxa: 6, dispersao: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.9, 2.9, 7.8], olha: [1.6, 3.7, -3.8] }, para: { pos: [0.6, 2.6, 9], olha: [0.8, 3.4, -4] }, fov: 50 },
    efeitos: [pb(b - 0.6, b, 1.1)],
    textos: [{ texto: 'VOCÊ ENTRARIA NESSA CASA?', de: a, ate: b - 0.4, estilo: 'pergunta' }],
  };
});

if (n !== M.length - 1) throw new Error(`Cenas (${n}) não batem com as marcas (${M.length - 1}).`);

const temTrilha = fs.existsSync(path.join(pasta, 'trilha.wav'));
const sb = {
  versao: 1,
  titulo: 'A foto que apareceu antes de ser tirada',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: temTrilha ? 'trilha.wav' : voz.audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.fora,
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
