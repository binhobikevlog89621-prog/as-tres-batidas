// Storyboard de "O Ônibus das Onze", alinhado aos tempos REAIS da narração (frases.json / palavras.json).
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit.
// O ponto de ônibus é montado com banco + poste_luz + cobertura (forma). A porta "aberta" é um painel escuro (forma)
// sobre a porta do asset `onibus`. O interior aparece com `opacidade` no ônibus.
// Loop: a primeira e a última cena usam o mesmo enquadramento do ponto (no fim, o ponto está vazio).
// Também escreve sons.json para mixar-sons.mjs. Obs.: "anim.pos" do motor tem defeito; não é usado.
// Rode: node projects/<nome>/gerar-storyboard.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/o-onibus-das-onze');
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
  T('E ninguém nunca'),
  T('Rafael saía'),
  T('e sempre esperava'),
  T('Naquela noite'),
  T('E o ônibus chegou'),
  T('A porta abriu sozinha'),
  T('Lá dentro'),
  T('Rafael deu'),
  T('Mas uma senhora'),
  T('Ela disse'),
  T('Esse não volta'),
  T('O ônibus fechou'),
  T('Na noite seguinte'),
  T('Às onze em ponto'),
  T('Só que dessa vez ele'),
  T('Na janela'),
  T('Rafael correu'),
  T('De manhã'),
  T('A senhora do ponto'),
  T('Antes mesmo'),
  T('Ela não estava'),
  T('Ela estava esperando'),
  T('Hoje é'),
  T('O ônibus acabou'),
  T('E o motorista chamou'),
  T('Só que dessa vez não tem'),
  T('E você'),
  DUR,
];
cursor = 0;
const W = {};
W.acenando = T('Acenando');
W.gelou = T('gelou');
W.porta2 = T('A porta abriu.');
W.nome = T('nome');
W.correndo = T('correndo');

const S = [];
const SONS = [];
const som = (s, t, ganho, extra = {}) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}), ...extra });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco ----------
const mk = (id, preset, base = {}) => (pos, giro, o = {}) => ({ id, preset, pos, giro, ...o, overrides: { ...base, ...(o.overrides || {}) } });
const RAF = mk('rafael', 'homem', { top: { color: '#2f4f7a', stripe: null, sleeves: 'long' }, bottom: { color: '#33343a', type: 'pants' }, hair: { style: 'short', color: '#2a1d14' }, shoes: '#222222' });
const VELHA = mk('senhora', 'velhinha', { top: { color: '#6b4a6e', stripe: null, sleeves: 'long' }, bottom: { color: '#4a3a4c', type: 'skirt' } });
const MOT = mk('motorista', 'motorista', { top: { color: '#1f2a3a', stripe: null, sleeves: 'long' } });
const VIZ = mk('vizinha', 'mulher', { top: { color: '#c0583a', stripe: null, sleeves: 'short' } });
const PASS = (id, preset, cor) => mk(id, preset, { top: { color: cor, stripe: null, sleeves: 'long' } });
const olhaCam = (t) => ({ viraPara: [{ em: t, alvo: 'camera' }] });
const sentado = (a, b, extra = {}) => ({ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 }, ...extra });

const AMB = {
  noite: { fundo: 'cidade', chao: 'asfalto', horario: 'nublado', clima: 'chuva' },
  manha: { fundo: 'cidade', chao: 'grama', horario: 'dia' },
};
const TAM = { poeira: 0.035, luz: 0.03, ar: 0.03, fumaca: 0.04, vapor: 0.04, agua: 0.03 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const ETQ = (a, b, txt) => ({ tipo: 'etiqueta', texto: txt, pos: [0.26, 0.1], de: a, ate: b });
const pb = (a, b, zoom = 1.06) => ({ tipo: 'pretoebranco', de: a, ate: b, zoom });

// ---------- a rua e o ponto ----------
const CALC = 0.2; // altura da calçada
const rua = () => [
  { id: 'rua', asset: 'rua_reta', pos: [0, 0, 0], giro: 90, params: { length: 60 } },
  { id: 'loja', asset: 'loja', variante: 'padaria', pos: [-9, CALC, -11], params: { wall: '#bfb6a6' } },
  { id: 'casaF', asset: 'casa_simples', variante: 'azul', pos: [9, CALC, -11] },
  { id: 'arv1', asset: 'arvore_redonda', variante: 'escura', pos: [-8, CALC, -7.5], params: { seed: 3 }, anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.5 } } },
  { id: 'arv2', asset: 'arvore_redonda', variante: 'escura', pos: [5, CALC, -7.5], params: { seed: 6 }, anim: { oscila: { eixo: 'z', amp: 0.05, freq: 0.42 } } },
  { id: 'arv3', asset: 'arvore_redonda', variante: 'escura', pos: [-6, CALC, 7], params: { seed: 8 }, anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.47 } } },
  { id: 'posteR', asset: 'poste_luz', pos: [12, CALC, 4.8] },
];
const ponto = () => [
  { id: 'banco', asset: 'banco', pos: [0, CALC, -4.95], params: { color: '#6b4a2b' } },
  { id: 'poste', asset: 'poste_luz', pos: [2.4, CALC, -5.3], giro: 180 },
  { id: 'cob', asset: 'forma', params: { tipo: 'caixa', tamanho: [3.4, 0.12, 1.7], cor: '#3d4a57' }, pos: [0, 2.6, -4.85] },
  { id: 'cobP1', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.08, 2.4, 0.08], cor: '#555b62' }, pos: [-1.5, CALC, -5.5] },
  { id: 'cobP2', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.08, 2.4, 0.08], cor: '#555b62' }, pos: [1.5, CALC, -5.5] },
  { id: 'placa', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.35, 0.05], cor: '#2f6db5' }, pos: [-1.5, 2.0, -5.45] },
];
const pinga = () => fl('agua', [-1.6, 2.6, -4.1], [-1.6, CALC, -4.1], { taxa: 8 });
const pinga2 = () => fl('agua', [1.6, 2.6, -4.1], [1.6, CALC, -4.1], { taxa: 8 });
const luzPoste = () => fl('luz', [2.4, 5.6, -4.4], [2.4, 3.6, -4.4], { taxa: 5 });

// ---------- o ônibus (parado no ponto: x=0, z=-1.8, frente para +x; porta do lado do ponto em x=2) ----------
const BUS_Z = -1.8;
const BUS = (o = {}) => ({ id: 'bus', asset: 'onibus', pos: [0, 0.06, BUS_Z], giro: 90, params: { color: '#d9d5c9', stripe: '#6b1f24' }, ...o });
const chega = (a, dur = 2.6, de = -32) => ({ pos: [de, 0.06, BUS_Z], movimentos: [{ de: a, ate: a + dur, para: [0, BUS_Z] }] });
const portaAberta = (ap, so) => ({ id: 'portaAb', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.1, 1.8, 0.05], cor: '#14171b' }, pos: [2, 0.91, -3.1], ...(ap != null ? { aparece: ap } : {}), ...(so != null ? { some: so } : {}) });
const farol = () => [fl('luz', { ancora: 'bus', desloca: [0.9, 0.7, 5.1] }, { ancora: 'bus', desloca: [0.9, 0.4, 9] }, { taxa: 10 }), fl('luz', { ancora: 'bus', desloca: [-0.9, 0.7, 5.1] }, { ancora: 'bus', desloca: [-0.9, 0.4, 9] }, { taxa: 10 })];
const escape = () => fl('fumaca', { ancora: 'bus', desloca: [0.8, 0.4, -5.1] }, { ancora: 'bus', desloca: [0.8, 1.5, -6.5] }, { taxa: 8 });
const vaporPorta = (t) => fl('vapor', [2, 0.4, -3.2], [2, 1.6, -3.9], { taxa: 14, de: t, ate: t + 1.4 });
// interior: motorista na frente (lado oposto ao ponto) e bancos do lado do ponto
const motorista = (a, b, o = {}) => MOT([4, 0.51, -1.2], 90, { acoes: [sentado(a, b), ...(o.acoes || [])], ...(o.vira ? olhaCam(o.vira) : {}) });
const banquinhos = () => [-3, -1.5, 0].map((x, i) => ({ id: `assento${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.45, 0.5], cor: '#4a2f2f' }, pos: [x, 0.51, -2.4] }));

// =====================================================================================
// 1  gancho: o ônibus vazio chega no ponto vazio (mesmo enquadramento do fim: loop)
const CAM1 = { tipo: 'fixa', pos: [7.5, 3.4, 7.5], olha: [0.3, 1.3, -3.2], fov: 60 };
cena((a, b) => {
  som('chuva', a, 0.35, { dur: M[18] - a });
  return {
    ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(chega(a, 2.4, -16))],
    fluxos: [...farol(), pinga(), luzPoste()],
    camera: { ...CAM1, tipo: 'travelling', de: { pos: CAM1.pos, olha: CAM1.olha }, para: { pos: [7, 3.3, 7], olha: [0.3, 1.3, -3.2] }, fov: 60 },
    textos: [{ texto: 'NINGUÉM ENTRA NESSE ÔNIBUS', de: 0.1, ate: b, estilo: 'titulo' }],
    elementos: [{ ...ETQ(a, b, '23:00'), pos: [0.5, 0.19] }],
  };
});
// 2  ninguém nunca entra nele (o ônibus parado, o ponto vazio, a fumaça do escapamento)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS()],
  fluxos: [escape(), pinga(), pinga2(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [-1.5, 0.9, -6.6], olha: [1, 1.4, -2.5] }, para: { pos: [-0.8, 1.0, -6.4], olha: [1.2, 1.5, -2.5] }, fov: 56 },
  elementos: [{ tipo: 'icone', icone: 'proibido', ancora: 'banco', alturaRel: 1.6, de: a + 0.4, ate: b }],
}));
// 3  Rafael saía tarde do trabalho (anda pela calçada na chuva; um carro passa)
cena((a, b) => {
  som('passos', a + 0.2, 0.35); som('passos', a + 1.8, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), { id: 'carro', asset: 'carro_sedan', variante: 'azul', pos: [-25, 0.06, 1.7], giro: 90, movimentos: [{ de: a, ate: b, para: [25, 1.7] }] }],
    personagens: [RAF([-6.5, CALC, -4.3], 90, { movimentos: [{ de: a, ate: b, para: [-1.6, -4.3], clip: 'walk' }], acoes: [{ clip: 'idle', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'sleepy' }] })],
    fluxos: [pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-4.5, 1.6, 0.2], olha: [-5.8, 1.1, -4.3] }, para: { pos: [-1.5, 1.6, 0.2], olha: [-2.2, 1.1, -4.3] }, fov: 52 },
  };
});
// 4  e sempre esperava ali, debaixo do mesmo poste (senta no banco)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto()],
  personagens: [RAF([0.4, CALC, -4.85], 0, { acoes: [sentado(a, b), { clip: 'look_around', de: a + 0.5, ate: b, mascara: ['head', 'face'], camada: 1, expressao: 'neutral' }] })],
  fluxos: [pinga(), pinga2(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [1.6, 2.8, -0.8], olha: [0.8, 1.8, -4.9] }, para: { pos: [1.4, 2.2, -1.4], olha: [0.6, 1.2, -4.9] }, fov: 56 },
}));
// 5  naquela noite chovia muito (close, ele olha a chuva pingando da cobertura)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto()],
  personagens: [RAF([0.4, CALC, -4.85], 0, { acoes: [sentado(a, b), { clip: 'think', de: a, ate: b, mascara: ['head', 'face'], camada: 1, expressao: 'worried' }] })],
  fluxos: [pinga(), pinga2(), fl('agua', [-0.5, 2.6, -4.05], [-0.5, CALC, -4.05], { taxa: 10 }), fl('agua', [0.6, 2.6, -4.05], [0.6, CALC, -4.05], { taxa: 10 })],
  camera: { tipo: 'travelling', de: { pos: [0.4, 1.3, -2.6], olha: [0.4, 1.15, -4.9] }, para: { pos: [0.4, 1.3, -2.9], olha: [0.4, 1.2, -4.9] }, fov: 50 },
}));
// 6  e o ônibus chegou sem fazer nenhum barulho (de frente, faróis acesos; ele se levanta)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS(chega(a, b - a - 0.5, -30))],
  personagens: [RAF([0.8, CALC, -4.5], 0, { acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'surprised' }], viraPara: [{ em: a, alvo: 'bus' }] })],
  fluxos: [...farol(), pinga2()],
  camera: { tipo: 'fixa', pos: [8.5, 1.5, -5.4], olha: [-4, 1.4, -2.6], fov: 58 },
}));
// 7  a porta abriu sozinha (close na porta, vapor)
cena((a, b) => {
  som('pneumatica', a + 0.3, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(), portaAberta(a + 0.4)],
    fluxos: [vaporPorta(a + 0.3), pinga2()],
    camera: { tipo: 'travelling', de: { pos: [3.2, 1.5, -6.3], olha: [2, 1.6, -3.1] }, para: { pos: [2.9, 1.5, -5.6], olha: [2, 1.6, -3.1] }, fov: 54 },
  };
});
// 8  lá dentro, só o motorista, sorrindo (vista por dentro: o ônibus fica transparente)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS({ opacidade: 0.4 }), portaAberta(), ...banquinhos(), { id: 'painel', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 0.12, 1.6], cor: '#59d8ff', emissivo: true }, pos: [4.8, 1.3, -1.8], anim: { pulsa: 0.2 } }],
  personagens: [motorista(a, b, { vira: a + 0.4, acoes: [{ clip: 'nod', de: a + 0.8, ate: b, mascara: ['head', 'face'], camada: 1, expressao: 'laugh' }] })],
  fluxos: [fl('luz', [4.8, 1.5, -1.8], [4.2, 2.4, -1.3], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [4.4, 1.9, -5.6], olha: [4, 1.5, -1.2] }, para: { pos: [4.2, 1.8, -4.6], olha: [4, 1.45, -1.2] }, fov: 50 },
}));
// 9  Rafael deu um passo para entrar
cena((a, b) => {
  som('passos', a + 0.1, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
    personagens: [RAF([1.0, CALC, -4.6], 30, { movimentos: [{ de: a + 0.1, ate: b - 0.3, para: [1.7, -3.75], clip: 'walk' }] })],
    fluxos: [fl('luz', [2, 1.6, -3.1], [2, 1.6, -4.2], { taxa: 6 }), pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-0.6, 2.2, -8.4], olha: [1.8, 1.4, -3.2] }, para: { pos: [-0.2, 2.0, -7.6], olha: [1.8, 1.4, -3.2] }, fov: 52 },
  };
});
// 10  mas uma senhora segurou o braço dele
cena((a, b) => {
  som('impacto', a + 0.6, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
    personagens: [
      RAF([1.7, CALC, -3.75], 0, { acoes: [{ clip: 'surprised', de: a + 0.7, ate: b, mascara: ['head', 'face', 'torso'], expressao: 'surprised' }], viraPara: [{ em: a + 0.6, alvo: 'senhora' }] }),
      VELHA([0.2, CALC, -4.6], 50, { movimentos: [{ de: a, ate: a + 0.8, para: [1.0, -4.0], clip: 'walk' }], acoes: [{ clip: 'point', de: a + 0.8, ate: b, params: { side: 'R', dir: 'forward' }, expressao: 'worried' }] }),
    ],
    fluxos: [pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [5.6, 1.5, -5.2], olha: [1.3, 1.2, -3.9] }, para: { pos: [5.0, 1.45, -4.9], olha: [1.3, 1.2, -3.9] }, fov: 50 },
  };
});
// 11  ela disse, baixinho: não entra nesse (close nela, o ônibus atrás)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
  personagens: [VELHA([1.0, CALC, -4.0], 180, { ...olhaCam(a), acoes: [{ clip: 'talk', de: a, ate: b, params: { energy: 0.4 }, expressao: 'worried' }] }),
    RAF([1.7, CALC, -3.75], 0, { viraPara: [{ em: a, alvo: 'senhora' }] })],
  fluxos: [pinga(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [0.9, 1.4, -6.6], olha: [1.1, 1.15, -4.0] }, para: { pos: [0.9, 1.35, -6.1], olha: [1.1, 1.15, -4.0] }, fov: 46 },
}));
// 12  esse não volta (balança a cabeça, zoom)
cena((a, b) => {
  som('impacto', a, 0.55);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
    personagens: [VELHA([1.0, CALC, -4.0], 180, { ...olhaCam(a), acoes: [{ clip: 'shake_head', de: a, ate: b, expressao: 'sad' }] }),
      RAF([1.7, CALC, -3.75], 0, { viraPara: [{ em: a, alvo: 'senhora' }] })],
    fluxos: [pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [0.95, 1.3, -5.8], olha: [1.0, 1.5, -4.0] }, para: { pos: [0.95, 1.28, -5.4], olha: [1.0, 1.5, -4.0] }, fov: 46 },
    textos: [{ texto: 'ESSE NÃO VOLTA', de: a + 0.2, ate: b, estilo: 'destaque' }],
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
  };
});
// 13  o ônibus fechou a porta e sumiu no fim da rua
cena((a, b) => {
  som('pneumatica', a + 0.1, 0.5); som('motor', a + 0.5, 0.45, { dur: b - a });
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS({ movimentos: [{ de: a + 0.8, ate: b, para: [34, BUS_Z] }] }), portaAberta(null, a + 0.4)],
    personagens: [RAF([1.7, CALC, -3.75], 60, { viraPara: [{ em: a + 0.9, alvo: 'bus' }] }), VELHA([1.0, CALC, -4.0], 60, { viraPara: [{ em: a + 0.9, alvo: 'bus' }] })],
    fluxos: [escape(), pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-3.2, 2.2, -8.6], olha: [4, 1.3, -2.2] }, para: { pos: [-3.0, 2.3, -8.4], olha: [7, 1.3, -2.2] }, fov: 54 },
  };
});
// 14  na noite seguinte, a senhora não estava no ponto
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto()],
  personagens: [RAF([0.4, CALC, -4.85], 0, { acoes: [sentado(a, b), { clip: 'look_around', de: a, ate: b, mascara: ['head', 'face', 'torso'], camada: 1, expressao: 'worried' }] })],
  fluxos: [pinga(), pinga2(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [0, 1.7, -1.4], olha: [0, 1.1, -4.9] }, para: { pos: [0, 1.6, -1.9], olha: [0, 1.05, -4.9] }, fov: 56 },
  elementos: [ETQ(a, b, 'NOITE 2'), { tipo: 'icone', icone: 'interrogacao', pos: [0.3, 0.42], de: a + 0.6, ate: b }],
}));
// 15  às onze em ponto, o ônibus parou de novo (vindo de frente para a câmera)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS(chega(a, b - a - 0.4, -28))],
  personagens: [RAF([0.8, CALC, -4.5], 0, { viraPara: [{ em: a, alvo: 'bus' }] })],
  fluxos: [...farol(), pinga()],
  camera: { tipo: 'fixa', pos: [10.5, 1.2, -2.6], olha: [-2, 1.6, -2.2], fov: 56 },
  elementos: [ETQ(a, b, '23:00')],
}));
// 16  só que dessa vez, ele não estava vazio (passageiros lá dentro, todos viram para ele)
cena((a, b) => {
  som('impacto', a, 0.8);
  const pass = [PASS('p1', 'velhinho', '#4b4b4b')([-3, 0.51, -2.4], 90), PASS('p2', 'mulher', '#3d3d48')([0, 0.51, -2.4], 90), PASS('p3', 'homem', '#2f2f2f')([-1.5, 0.51, -1.2], 90)];
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS({ opacidade: 0.3 }), ...banquinhos(), portaAberta()],
    personagens: [...pass.map((p) => ({ ...p, acoes: [sentado(a, b, { expressao: 'neutral' })], viraPara: [{ em: a + 0.8, alvo: 'camera' }] })), motorista(a, b), RAF([0.8, CALC, -4.5], 0)],
    fluxos: [escape(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-0.6, 1.7, -7.8], olha: [-0.8, 1.4, -2.2] }, para: { pos: [-0.7, 1.65, -7.0], olha: [-0.8, 1.4, -2.2] }, fov: 58 },
  };
});
// 17  na janela, sentada, estava a senhora. Acenando para ele.
cena((a, b) => {
  som('susto', W.acenando, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS({ opacidade: 0.22 }), ...banquinhos()],
    personagens: [VELHA([-1.5, 0.51, -2.45], 180, { ...olhaCam(a), acoes: [sentado(a, b, { expressao: 'happy' }), { clip: 'wave', de: W.acenando, ate: b, camada: 1, mascara: ['armR', 'head', 'face'], expressao: 'happy' }] })],
    fluxos: [fl('agua', [-2.6, 2.9, -3.1], [-2.6, 0.4, -3.1], { taxa: 8 }), fl('agua', [-0.4, 2.9, -3.1], [-0.4, 0.4, -3.1], { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [-1.5, 1.6, -5.1], olha: [-1.5, 1.4, -2.45] }, para: { pos: [-1.5, 1.6, -4.4], olha: [-1.5, 1.45, -2.45] }, fov: 50 },
    efeitos: [pb(W.acenando, b, 1.1), { tipo: 'tremor', de: W.acenando, ate: W.acenando + 0.5, intensidade: 0.5 }],
  };
});
// 18  Rafael correu para casa e não dormiu
cena((a, b) => {
  som('passos', a, 0.45); som('passos', a + 0.9, 0.45);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), { id: 'carro', asset: 'carro_hatch', variante: 'vermelho', pos: [25, 0.06, 1.7], giro: -90, movimentos: [{ de: a, ate: b, para: [-25, 1.7] }] }],
    personagens: [RAF([0.6, CALC, -4.3], -90, { movimentos: [{ de: a, ate: b, para: [-7.5, -4.3], clip: 'run' }], acoes: [{ clip: 'idle', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'surprised' }] })],
    fluxos: [pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [-1, 1.6, 0.6], olha: [-0.5, 1.1, -4.3] }, para: { pos: [-5.5, 1.6, 0.6], olha: [-6.5, 1.1, -4.3] }, fov: 54 },
  };
});
// 19  de manhã, a vizinha contou uma coisa que gelou o sangue dele
const manhaObjs = () => [
  { id: 'casaRaf', asset: 'casa_simples', variante: 'amarela', pos: [-3.5, 0, -7] },
  { id: 'casaViz', asset: 'casa_simples', variante: 'verde', pos: [5, 0, -7.5] },
  { id: 'cercaM', asset: 'cerca', params: { length: 4, color: '#ffffff' }, pos: [0.6, 0, -2.6], giro: 90 },
  { id: 'arvM', asset: 'arvore_frutifera', variante: 'laranja', pos: [1.5, 0, -6], anim: { oscila: { eixo: 'x', amp: 0.04, freq: 0.4 } } },
  { id: 'arbM', asset: 'arbusto', variante: 'florido', pos: [-1, 0, -2.2], anim: { oscila: { eixo: 'z', amp: 0.04, freq: 0.5 } } },
];
cena((a, b) => {
  som('impacto', W.gelou, 0.6);
  return {
    transicao: 'flash', ambiente: AMB.manha,
    objetos: manhaObjs(),
    personagens: [VIZ([1.4, 0, -1.6], -90, { acoes: [{ clip: 'talk', de: a, ate: b, expressao: 'worried' }] }), RAF([-0.2, 0, -1.6], 90, { acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'sleepy' }] })],
    fluxos: [fl('ar', [-3, 2.5, -1], [3, 2.5, -1], { taxa: 4 })],
    camera: { tipo: 'travelling', de: { pos: [0.4, 1.6, 3.6], olha: [0.6, 1.1, -1.6] }, para: { pos: [0.5, 1.55, 2.8], olha: [0.6, 1.1, -1.6] }, fov: 54 },
    elementos: [ETQ(a, b, 'DE MANHÃ')],
  };
});
// 20  a senhora do ponto tinha morrido três dias antes
cena((a, b) => {
  som('impacto', a + 0.3, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.manha,
    objetos: manhaObjs(),
    personagens: [RAF([-0.2, 0, -1.6], 90, { ...olhaCam(a), acoes: [{ clip: 'surprised', de: a + 0.3, ate: b, expressao: 'surprised' }] }), VIZ([1.4, 0, -1.6], -90, { acoes: [{ clip: 'nod', de: a, ate: b, expressao: 'sad' }] })],
    fluxos: [fl('ar', [-3, 2.5, -1], [3, 2.5, -1], { taxa: 4 })],
    camera: { tipo: 'enquadrar', alvo: 'rafael', plano: 'close', angulo: -70, elevacao: 4, aproxima: 0.9 },
    textos: [{ texto: 'MORREU 3 DIAS ANTES', de: a + 0.4, ate: b, estilo: 'destaque' }],
    efeitos: [pb(a + 0.3, b, 1.12), { tipo: 'tremor', de: a + 0.3, ate: a + 0.8, intensidade: 0.5 }],
  };
});
// 21  antes mesmo de segurar o braço dele (lembrança em preto e branco)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
  personagens: [
    RAF([1.7, CALC, -3.75], 0, { acoes: [{ clip: 'surprised', de: a, ate: b, mascara: ['head', 'face', 'torso'], expressao: 'surprised' }], viraPara: [{ em: a, alvo: 'senhora' }] }),
    VELHA([1.0, CALC, -4.0], 50, { acoes: [{ clip: 'point', de: a, ate: b, params: { side: 'R', dir: 'forward' }, expressao: 'worried' }] }),
  ],
  fluxos: [pinga(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [4.6, 1.4, -5.0], olha: [1.3, 1.2, -3.9] }, para: { pos: [4.0, 1.35, -4.8], olha: [1.3, 1.2, -3.9] }, fov: 48 },
  efeitos: [pb(a, b, 1.08)],
  elementos: [ETQ(a, b, 'NOITE 1')],
}));
// 22  ela não estava esperando o ônibus (a senhora sozinha no banco, lembrança)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto()],
  personagens: [VELHA([-0.4, CALC, -4.85], 0, { acoes: [sentado(a, b, { expressao: 'sad' }), { clip: 'look_around', de: a, ate: b, mascara: ['head', 'face'], camada: 1, expressao: 'sad' }] })],
  fluxos: [pinga(), pinga2(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [3.6, 2.4, -0.6], olha: [-0.2, 1.0, -4.9] }, para: { pos: [3.0, 2.0, -1.2], olha: [-0.2, 1.0, -4.9] }, fov: 54 },
  efeitos: [pb(a, b, 1.06)],
}));
// 23  ela estava esperando o Rafael. Para avisar. (ela olha para a câmera e aponta)
cena((a, b) => {
  som('impacto', b - 1.2, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto()],
    personagens: [VELHA([-0.4, CALC, -4.85], 0, { ...olhaCam(a), acoes: [sentado(a, b, { expressao: 'worried' }), { clip: 'point', de: a + 0.6, ate: b, camada: 1, mascara: ['armR'], params: { side: 'R', dir: 'forward' } }] })],
    fluxos: [pinga(), fl('agua', [-0.9, 2.6, -4.05], [-0.9, CALC, -4.05], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [-0.4, 1.25, -2.8], olha: [-0.4, 1.0, -4.85] }, para: { pos: [-0.4, 1.2, -3.2], olha: [-0.4, 1.0, -4.85] }, fov: 48 },
    efeitos: [pb(a, b, 1.1)],
  };
});
// 24  hoje é a terceira noite. E está chovendo de novo.
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.noite,
  objetos: [...rua(), ...ponto()],
  personagens: [RAF([0.6, CALC, -4.5], 0, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [pinga(), pinga2(), luzPoste()],
  camera: { tipo: 'travelling', de: { pos: [-5, 4.2, 4], olha: [0.4, 1.0, -4.5] }, para: { pos: [-4, 3.6, 3], olha: [0.4, 1.0, -4.5] }, fov: 50 },
  elementos: [ETQ(a, b, 'NOITE 3')],
}));
// 25  o ônibus acabou de parar. A porta abriu.
cena((a, b) => {
  som('pneumatica', W.porta2, 0.75);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(chega(a, Math.max(1, W.porta2 - a - 0.4), -26)), portaAberta(W.porta2)],
    personagens: [RAF([1.0, CALC, -4.6], 30, { viraPara: [{ em: a, alvo: 'bus' }] })],
    fluxos: [...farol(), vaporPorta(W.porta2), pinga()],
    camera: { tipo: 'travelling', de: { pos: [-0.6, 2.2, -8.4], olha: [1.8, 1.4, -3.2] }, para: { pos: [-0.2, 2.0, -7.8], olha: [1.8, 1.4, -3.2] }, fov: 52 },
  };
});
// 26  e o motorista chamou o Rafael pelo nome
cena((a, b) => {
  som('impacto', W.nome, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS({ opacidade: 0.4 }), portaAberta(), ...banquinhos(), { id: 'painel', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 0.12, 1.6], cor: '#59d8ff', emissivo: true }, pos: [4.8, 1.3, -1.8], anim: { pulsa: 0.2 } }],
    personagens: [motorista(a, b, { vira: a, acoes: [{ clip: 'talk', de: a, ate: b, camada: 1, mascara: ['head', 'face', 'armR'], expressao: 'laugh' }] })],
    fluxos: [fl('luz', [4.8, 1.5, -1.8], [4.2, 2.4, -1.3], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [4.1, 1.75, -4.4], olha: [4, 1.5, -1.2] }, para: { pos: [4.05, 1.7, -3.7], olha: [4, 1.52, -1.2] }, fov: 46 },
    efeitos: [{ tipo: 'tremor', de: W.nome, ate: W.nome + 0.5, intensidade: 0.5 }, { tipo: 'zoom', de: a, ate: b, para: 1.1 }],
  };
});
// 27  só que dessa vez, não tem ninguém para segurar o braço dele (ele dá um passo)
cena((a, b) => {
  som('passos', a + 1.2, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS(), portaAberta()],
    personagens: [RAF([1.0, CALC, -4.6], 30, { movimentos: [{ de: a + 1.0, ate: b - 0.4, para: [1.75, -3.6], clip: 'walk' }] })],
    fluxos: [fl('luz', [2, 1.6, -3.1], [2, 1.6, -4.2], { taxa: 6 }), pinga(), luzPoste()],
    camera: { tipo: 'travelling', de: { pos: [4.8, 1.6, -5.4], olha: [1.3, 1.2, -4.0] }, para: { pos: [4.2, 1.55, -5.1], olha: [1.5, 1.25, -3.8] }, fov: 52 },
    elementos: [{ tipo: 'icone', icone: 'interrogacao', ancora: 'banco', alturaRel: 1.4, de: a + 0.4, ate: b }],
  };
});
// 28  e você? (o mesmo enquadramento do início: o ponto agora vazio, a porta fecha e o ônibus parte -> loop)
cena((a, b) => {
  som('pneumatica', a + 2.0, 0.5); som('motor', a + 2.6, 0.4, { dur: b - a - 2.6 });
  som('chuva', a, 0.35, { dur: b - a });
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...rua(), ...ponto(), BUS({ movimentos: [{ de: a + 3.0, ate: b, para: [26, BUS_Z] }] }), portaAberta(null, a + 2.2)],
    fluxos: [escape(), pinga(), luzPoste()],
    camera: { ...CAM1 },
    textos: [{ texto: 'VOCÊ ENTRARIA OU CORRERIA?', de: a + 0.3, ate: b, estilo: 'pergunta' }],
  };
});

// chuva também na terceira noite e na lembrança
som('chuva', M[20], 0.3, { dur: M[27] - M[20] });

const sb = {
  versao: 1,
  titulo: 'O Ônibus das Onze',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: fs.existsSync(path.join(pasta, 'trilha.wav')) ? 'trilha.wav' : 'narracao.wav',
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.noite,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 2));
fs.writeFileSync(path.join(pasta, 'sons.json'), JSON.stringify({ duracao: DUR, efeitos: SONS.sort((x, y) => x.t - y.t) }, null, 2));
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s; sons.json: ${SONS.length} efeitos.`);
