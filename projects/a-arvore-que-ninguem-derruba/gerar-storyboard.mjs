// Storyboard de "A Árvore Que Ninguém Derruba", alinhado aos tempos REAIS da narração (palavras.json).
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit.
// A escavadeira do kit já cava, gira e despeja sozinha (é o "trabalhando sozinha" do gancho).
// Capacetes = domo (forma esfera meio enterrada) + aba (forma cilindro). O círculo cavado = disco escuro que cresce (anim escala).
// Loop: a primeira e a última cena mostram a escavadeira cavando sozinha à noite, no mesmo enquadramento.
// Também escreve sons.json para mixar-sons.mjs. Obs.: "anim.pos" do motor tem defeito; não é usado.
// Rode: node projects/<nome>/gerar-storyboard.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/a-arvore-que-ninguem-derruba');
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
  T('E não tem'),
  T('Tudo começou'),
  T('Mas bem no caminho'),
  T('Sozinha no meio'),
  T('Um velhinho'),
  T('O chefe da obra'),
  T('A escavadeira empurrou'),
  T('E ela não'),
  T('Na manhã seguinte'),
  T('Cavando sozinha'),
  T('E o operador'),
  T('No buraco'),
  T('Capacetes'),
  T('Dezenas'),
  T('O velhinho contou'),
  T('Nenhum operário'),
  T('O chefe mandou'),
  T('Mas já era'),
  T('Naquela noite'),
  T('E começaram'),
  T('De manhã'),
  T('Só tinha'),
  T('O capacete do chefe'),
  T('E você'),
  DUR,
];
cursor = 0;
const W = {};
W.enorme = T('Enorme');
W.riu = T('riu');
W.centimetro = T('centímetro');

const S = [];
const SONS = [];
const som = (s, t, ganho, extra = {}) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}), ...extra });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco ----------
const mk = (id, preset, base = {}) => (pos, giro, o = {}) => ({ id, preset, pos, giro, ...o, overrides: { ...base, ...(o.overrides || {}) } });
const CHEFE = mk('chefe', 'engenheiro', { hat: { type: 'hardhat', color: '#d0392b' } });
const OPER = mk('operador', 'construtor', { hat: { type: 'hardhat', color: '#f2c230' } });
const OP1 = mk('op1', 'servente', { hat: { type: 'hardhat', color: '#f2c230' }, held: { R: 'shovel' } });
const OP2 = mk('op2', 'construtor', { hat: { type: 'hardhat', color: '#f2c230' }, top: { color: '#3d6fb6', stripe: null, sleeves: 'long' } });
const VELHO = mk('velho', 'velhinho', { top: { color: '#6b5a3a', stripe: null, sleeves: 'long' } });
const olhaCam = (t) => ({ viraPara: [{ em: t, alvo: 'camera' }] });

const AMB = {
  noite: { fundo: 'floresta', chao: 'terra', horario: 'nublado', clima: 'chuva' },
  dia: { fundo: 'floresta', chao: 'terra', horario: 'dia' },
  tarde: { fundo: 'floresta', chao: 'terra', horario: 'tarde' },
};
const TAM = { poeira: 0.04, luz: 0.035, fumaca: 0.045, vapor: 0.05, ar: 0.03, terra: 0.06 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const ETQ = (a, b, txt, pos = [0.26, 0.1]) => ({ tipo: 'etiqueta', texto: txt, pos, de: a, ate: b });
const pb = (a, b, zoom = 1.06) => ({ tipo: 'pretoebranco', de: a, ate: b, zoom });

// ---------- a clareira, a árvore e a estrada aberta até ela ----------
const ARV = [0, 0, -6];
const clareira = () => [
  { id: 'arvore', asset: 'arvore_redonda', variante: 'grande', pos: ARV, params: { height: 15, seed: 4 }, anim: { oscila: { eixo: 'x', amp: 0.03, freq: 0.25 } } },
  { id: 'estrada', asset: 'forma', params: { tipo: 'caixa', tamanho: [7, 0.04, 44], cor: '#9a7350' }, pos: [0, 0, 24] },
  ...[-14, -9, 9, 14].map((x, i) => ({ id: 'pin' + i, asset: 'arvore_pinheiro', variante: i % 2 ? 'alta' : 'clara', pos: [x, 0, -12 - (i % 2) * 3], anim: { oscila: { eixo: 'x', amp: 0.04, freq: 0.4 + i * 0.03 } } })),
  ...[[-15, 6], [15, 4], [-13, 16], [13, 18]].map(([x, z], i) => ({ id: 'arvL' + i, asset: 'arvore_redonda', variante: 'escura', pos: [x, 0, z], params: { seed: 5 + i }, anim: { oscila: { eixo: 'z', amp: 0.04, freq: 0.45 } } })),
  ...[8, 13, 18].flatMap((z, i) => [{ id: 'coneE' + i, asset: 'cone', pos: [-3.8, 0, z] }, { id: 'coneD' + i, asset: 'cone', pos: [3.8, 0, z] }]),
  { id: 'placaObra', asset: 'barreira', pos: [-5.5, 0, 10], giro: 90 },
];
// escavadeira principal (na ponta da estrada, de frente para a árvore)
const ESC = (pos = [0, 0, 4], giro = 180, extra = {}) => ({ id: 'esc', asset: 'escavadeira', pos, giro, params: { cor: '#f2c94c', ciclo: 5 }, ...extra });
// capacete: domo meio enterrado + aba
const capacete = (id, x, z, cor = '#f2c230', extra = {}) => [
  { id: id + 'a', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.56, 0.03, 0.6], cor }, pos: [x, 0.03, z], ...extra },
  { id: id + 'd', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.42, 0.32, 0.48], cor, apoiada: false }, pos: [x, 0.05, z], ...extra },
];
// o buraco que a escavadeira cavou sozinha (ao lado da árvore) e os capacetes dentro
const BUR = [-3.6, -0.4];
const buraco = () => [{ id: 'buraco', asset: 'forma', params: { tipo: 'cilindro', tamanho: [3.6, 0.05, 3.6], cor: '#2b1d12' }, pos: [BUR[0], 0, BUR[1]] }];
const CAPS = [[-0.9, -0.5], [-0.2, -0.9], [0.6, -0.4], [-0.6, 0.4], [0.3, 0.3], [1.0, 0.6], [-1.2, 0.9], [0.1, 1.1], [0.9, -1.1], [-0.4, -1.4], [1.3, -0.2], [-1.4, -0.1]];
const capacetes = (qtd = 12, aparece = null) => CAPS.slice(0, qtd).flatMap(([dx, dz], k) => capacete('cap' + k, BUR[0] + dx, BUR[1] + dz, '#f2c230', aparece != null ? { aparece: r2(aparece + k * 0.12) } : {}));
const ESC2 = (extra = {}) => ({ id: 'esc', asset: 'escavadeira', pos: [-9, 0, -0.4], giro: 90, params: { cor: '#f2c94c', ciclo: 5 }, ...extra });
const monte2 = (prog = 1) => ({ id: 'monte2', asset: 'monte', variante: 'terra', pos: [-9, 0, 5], ...(Array.isArray(prog) ? { etapa: prog } : { params: { progress: prog } }) });
const poeira = (x, z, extra = {}) => fl('poeira', [x, 0.3, z], [x, 1.8, z], { taxa: 8, ...extra });
const farolEsc = (id) => fl('luz', { ancora: id, desloca: [-0.7, 2.4, 1.4] }, { ancora: id, desloca: [-0.7, 0.4, 6] }, { taxa: 10 });

// =====================================================================================
// 1  essa escavadeira está cavando sozinha (noite, neblina, cabine vazia) — mesmo enquadramento do fim
const ESCN = (fase) => ({ id: 'esc', asset: 'escavadeira', pos: [0, 0, 3], giro: 0, params: { cor: '#f2c94c', ciclo: 6, fase } });
const CAM1 = { tipo: 'travelling', de: { pos: [-6.5, 3.6, 15], olha: [-0.4, 2.0, 4.5] }, para: { pos: [-5.2, 3.3, 13], olha: [-0.4, 2.1, 4.5] }, fov: 56 };
cena((a, b) => {
  som('escavadeira', a, 0.5); som('vento', a, 0.35);
  return {
    ambiente: AMB.noite,
    objetos: [...clareira(), ESCN(-2.6), { id: 'monteN', asset: 'monte', variante: 'terra', pos: [-5, 0, 3], etapa: [[a, 0.3], [b, 0.5]] }],
    fluxos: [farolEsc('esc'), poeira(0, 8), fl('vapor', [-6, 0.2, 8], [-6, 1.4, 8], { taxa: 6 }), fl('vapor', [5, 0.2, 6], [5, 1.4, 6], { taxa: 6 })],
    camera: CAM1,
    textos: [{ texto: 'QUEM ESTÁ DIRIGINDO?', de: 0, ate: b, estilo: 'titulo' }],
  };
});
// 2  e não tem ninguém dentro dela (close na cabine vazia)
cena((a, b) => {
  som('impacto', a + 0.2, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...clareira(), ESCN(-2.6), { id: 'monteN', asset: 'monte', variante: 'terra', pos: [-5, 0, 3], etapa: [[a, 0.5], [b, 0.6]] }],
    fluxos: [farolEsc('esc'), poeira(0, 8)],
    camera: { tipo: 'travelling', de: { pos: [-2.6, 3.2, 8.2], olha: [-0.7, 2.7, 3.6] }, para: { pos: [-2.1, 3.1, 7.2], olha: [-0.7, 2.7, 3.6] }, fov: 46 },
    elementos: [{ tipo: 'icone', icone: 'interrogacao', pos: [0.75, 0.3], de: a + 0.3, ate: b }],
    efeitos: [{ tipo: 'tremor', de: a + 0.2, ate: a + 0.6, intensidade: 0.4 }],
  };
});
// 3  tudo começou com uma obra simples: abrir uma estrada no meio da floresta (dia)
cena((a, b) => {
  som('escavadeira', a + 0.5, 0.35); som('motor', a, 0.3, { dur: b - a });
  return {
    transicao: 'flash', ambiente: AMB.dia,
    objetos: [...clareira(), ESC([0, 0, 14], 180), { id: 'cac', asset: 'caminhao_cacamba', pos: [1.6, 0, 40], giro: 180, movimentos: [{ de: a, ate: b, para: [1.6, 24] }] }, { id: 'monteE', asset: 'monte', variante: 'terra', pos: [5, 0, 14], etapa: [[a, 0.2], [b, 0.6]] }],
    personagens: [OP1([-2.6, 0, 18], 200, { acoes: [{ clip: 'dig', de: a, ate: b }] }), CHEFE([3.2, 0, 21], 200, { acoes: [{ clip: 'read_clipboard', de: a, ate: b }] })],
    fluxos: [poeira(0, 9.5), fl('fumaca', { ancora: 'cac', desloca: [0.9, 2.8, -1] }, { ancora: 'cac', desloca: [0.9, 4.5, -2] }, { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [6, 9, 34], olha: [0, 1.5, 12] }, para: { pos: [5, 8, 30], olha: [0, 2, 8] }, fov: 56 },
  };
});
// 4  mas bem no caminho tinha uma árvore. Enorme. (a câmera sobe pelo tronco)
cena((a, b) => {
  som('impacto', W.enorme, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), ESC([0, 0, 14], 180)],
    personagens: [CHEFE([0.8, 0, 3.4], 180, { acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('ar', [-5, 6, -4], [5, 6, -4], { taxa: 5 })],
    camera: { tipo: 'travelling', de: { pos: [2.2, 1.6, 7], olha: [0, 1.6, -6] }, para: { pos: [2.4, 2.0, 7.5], olha: [0, 9, -6] }, fov: 60 },
  };
});
// 5  sozinha no meio de uma clareira (plano aéreo girando)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...clareira(), ESC([0, 0, 14], 180)],
  personagens: [CHEFE([0.8, 0, 3.4], 180)],
  fluxos: [fl('ar', [-8, 8, -4], [8, 8, -4], { taxa: 5 })],
  camera: { tipo: 'travelling', de: { pos: [-14, 20, 12], olha: [0, 3, -5] }, para: { pos: [-6, 21, 16], olha: [0, 3, -5] }, fov: 56 },
}));
// 6  um velhinho da região avisou: essa árvore ninguém derruba
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...clareira(), ESC([0, 0, 24], 180)],
  personagens: [VELHO([-1.6, 0, 6], 135, { ...olhaCam(a), acoes: [{ clip: 'talk', de: a, ate: b, params: { energy: 0.6 }, expressao: 'worried' }, { clip: 'point', de: b - 1.6, ate: b, camada: 1, mascara: ['armR'], params: { side: 'R', dir: 'forward' } }] }),
    CHEFE([0.4, 0, 7.4], -60, { viraPara: [{ em: a, alvo: 'velho' }] })],
  fluxos: [fl('ar', [-5, 3, 2], [5, 3, 2], { taxa: 4 })],
  camera: { tipo: 'travelling', de: { pos: [-0.6, 1.6, 9.6], olha: [-1.4, 1.35, 6] }, para: { pos: [-0.8, 1.55, 9.0], olha: [-1.5, 1.35, 6] }, fov: 50 },
  textos: [{ texto: 'NINGUÉM DERRUBA ESSA ÁRVORE', de: a + 1.2, ate: b, estilo: 'destaque' }],
}));
// 7  o chefe da obra riu, e mandou passar a máquina por cima
cena((a, b) => {
  som('escavadeira', b - 1.5, 0.45);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), ESC([0, 0, 12], 180, { movimentos: [{ de: a + 1.2, ate: b, para: [0, 7] }] })],
    personagens: [CHEFE([2.6, 0, 7.6], -100, { ...olhaCam(a), acoes: [{ clip: 'cheer', de: W.riu, ate: W.riu + 1.0, expressao: 'laugh' }, { clip: 'point', de: W.riu + 1.0, ate: b, params: { side: 'R', dir: 'forward' }, expressao: 'happy' }] })],
    fluxos: [poeira(0, 9, { taxa: 10 }), fl('fumaca', { ancora: 'esc', desloca: [0.8, 2.6, -2.2] }, { ancora: 'esc', desloca: [0.8, 4.5, -3] }, { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [5.6, 1.8, 11.5], olha: [2.4, 1.5, 7.4] }, para: { pos: [5.4, 1.9, 11.8], olha: [1.6, 1.6, 7] }, fov: 52 },
  };
});
// 8  a escavadeira empurrou a árvore o dia inteiro (vai e volta contra o tronco; poeira; tremor)
cena((a, b) => {
  const d = (b - a) / 4;
  [0, 1, 2, 3].forEach((k) => som('pancada', a + k * d + d * 0.5, 0.45));
  som('escavadeira', a, 0.4);
  const mov = [0, 1, 2, 3].map((k) => ({ de: r2(a + k * d), ate: r2(a + k * d + d * 0.5), para: [0, k % 2 ? 6.4 : 5.6] }));
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...clareira(), ESC([0, 0, 6.4], 180, { movimentos: mov })],
    fluxos: [poeira(0, -4.6, { taxa: 14 }), poeira(0.8, -4.4, { taxa: 10 }), fl('fumaca', { ancora: 'esc', desloca: [0.8, 2.6, -2.2] }, { ancora: 'esc', desloca: [0.8, 4.5, -3] }, { taxa: 8 })],
    personagens: [CHEFE([5.5, 0, 6.5], -120, { acoes: [{ clip: 'read_clipboard', de: a, ate: b, expressao: 'angry' }] })],
    camera: { tipo: 'travelling', de: { pos: [15, 6, 12], olha: [0, 2.5, 1.5] }, para: { pos: [13.5, 5.5, 10.5], olha: [0, 2.5, 1.2] }, fov: 60 },
    efeitos: [{ tipo: 'tremor', de: a + d * 0.5, ate: a + d * 0.8, intensidade: 0.3 }, { tipo: 'tremor', de: a + d * 2.5, ate: a + d * 2.8, intensidade: 0.3 }],
    elementos: [ETQ(a, b, 'O DIA INTEIRO')],
  };
});
// 9  e ela não se mexeu nem um centímetro (close no tronco, o chefe bravo)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...clareira(), ESC([0, 0, 6.2], 180)],
  personagens: [CHEFE([2.8, 0, -2.6], -70, { acoes: [{ clip: 'shake_head', de: a, ate: b, expressao: 'angry' }] })],
  fluxos: [poeira(0, -4.6, { taxa: 6 }), fl('ar', [-3, 2, -3], [3, 2, -3], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [4.6, 1.5, 1.4], olha: [0.5, 1.6, -5.4] }, para: { pos: [4.2, 1.5, 0.8], olha: [0.6, 1.6, -5.4] }, fov: 52 },
  elementos: [{ tipo: 'icone', icone: 'x', pos: [0.3, 0.38], de: W.centimetro, ate: b }],
}));
// 10  na manhã seguinte, a escavadeira estava em outro lugar (os operários chegam e param)
cena((a, b) => {
  som('passos', a + 0.3, 0.35); som('escavadeira', a + 1, 0.45);
  return {
    transicao: 'flash', ambiente: AMB.dia,
    objetos: [...clareira(), ESC2(), monte2([[a, 0.4], [b, 0.6]]), ...buraco()],
    personagens: [OP1([-1.6, 0, 12], 180, { movimentos: [{ de: a, ate: a + 1.8, para: [-1.6, 9.2], clip: 'walk' }], acoes: [{ clip: 'surprised', de: a + 2, ate: b, expressao: 'surprised' }] }),
      OP2([0.4, 0, 12.4], 180, { movimentos: [{ de: a, ate: a + 1.8, para: [0.4, 9.6], clip: 'walk' }], acoes: [{ clip: 'point', de: a + 2.2, ate: b, params: { side: 'R', dir: 'forward' }, expressao: 'surprised' }] }),
      CHEFE([2.2, 0, 12.6], 190, { movimentos: [{ de: a, ate: a + 1.8, para: [2.2, 10.0], clip: 'walk' }] })],
    fluxos: [poeira(BUR[0], BUR[1], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [1, 3.6, 18], olha: [-4, 1.5, 2] }, para: { pos: [0.5, 3.4, 16.5], olha: [-5, 1.5, 1] }, fov: 56 },
    elementos: [ETQ(a, b, 'MANHÃ SEGUINTE')],
  };
});
// 11  cavando sozinha (close: a máquina cava, ninguém na cabine)
cena((a, b) => {
  som('escavadeira', a, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), ESC2(), monte2([[a, 0.6], [b, 0.66]]), ...buraco()],
    fluxos: [poeira(BUR[0], BUR[1], { taxa: 12 })],
    camera: { tipo: 'travelling', de: { pos: [-6.2, 3.2, 3.2], olha: [-8.6, 2.6, -0.4] }, para: { pos: [-6.4, 3.1, 2.7], olha: [-8.6, 2.6, -0.4] }, fov: 50 },
  };
});
// 12  e o operador tinha sumido (o chefe e os operários procuram)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...clareira(), ESC2(), monte2(0.66), ...buraco()],
  personagens: [CHEFE([1.2, 0, 7.2], 160, { ...olhaCam(a), acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] }),
    OP2([-1.0, 0, 8.4], 200, { acoes: [{ clip: 'shrug', de: a + 0.4, ate: b, expressao: 'worried' }] })],
  fluxos: [poeira(BUR[0], BUR[1], { taxa: 8 }), fl('ar', [-4, 2.5, 6], [4, 2.5, 6], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [0.6, 1.8, 11.6], olha: [0.4, 1.4, 7.4] }, para: { pos: [0.6, 1.75, 11.0], olha: [0.4, 1.45, 7.4] }, fov: 52 },
  elementos: [{ tipo: 'icone', icone: 'interrogacao', ancora: 'chefe', alturaRel: 1.15, de: a + 0.5, ate: b }],
}));
// 13  no buraco que ela cavou, os operários encontraram uma coisa (agachados na beira)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...clareira(), ESC2(), monte2(0.66), ...buraco(), ...capacetes(3)],
  personagens: [OP1([-2.6, 0, 2.2], 200, { acoes: [{ clip: 'crouch', de: a + 0.3, ate: b, expressao: 'worried' }] }), OP2([-4.4, 0, 2.3], 160, { acoes: [{ clip: 'crouch', de: a + 0.6, ate: b, expressao: 'surprised' }] })],
  fluxos: [poeira(BUR[0], BUR[1], { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [-3.4, 3.4, 6.6], olha: [-3.6, 0.6, 0] }, para: { pos: [-3.4, 3.0, 5.6], olha: [-3.6, 0.4, -0.2] }, fov: 52 },
}));
// 14  capacetes. (de cima, dentro do buraco)
cena((a, b) => {
  som('impacto', a, 0.9);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), ...buraco(), ...capacetes(6)],
    fluxos: [poeira(BUR[0], BUR[1], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-3.6, 4.2, 1.4], olha: [-3.6, 0, -0.4] }, para: { pos: [-3.6, 3.4, 1.0], olha: [-3.6, 0, -0.4] }, fov: 50 },
    efeitos: [{ tipo: 'tremor', de: a, ate: a + 0.5, intensidade: 0.6 }],
  };
});
// 15  dezenas de capacetes amarelos, enterrados (vão aparecendo, um a um)
cena((a, b) => {
  som('susto', a + 0.3, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), ...buraco(), ...capacetes(6), ...CAPS.slice(6).flatMap(([dx, dz], k) => capacete('capN' + k, BUR[0] + dx, BUR[1] + dz, '#f2c230', { aparece: r2(a + 0.2 + k * 0.2) }))],
    fluxos: [poeira(BUR[0], BUR[1], { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [-3.6, 5.2, 2.6], olha: [-3.6, 0, -0.4] }, para: { pos: [-3.6, 5.8, 3.4], olha: [-3.6, 0, -0.4] }, fov: 54 },
    textos: [{ texto: 'DEZENAS DE CAPACETES', de: a + 0.3, ate: b, estilo: 'destaque' }],
  };
});
// 16  o velhinho contou: há trinta anos, outra obra tentou derrubar essa mesma árvore (lembrança P&B)
cena((a, b) => {
  som('escavadeira', a + 0.5, 0.3);
  return {
    transicao: 'flash', ambiente: AMB.dia,
    objetos: [...clareira(), { id: 'cacV', asset: 'caminhao_cacamba', variante: 'azul', pos: [2, 0, 9], giro: 180 }, { id: 'escV', asset: 'escavadeira', pos: [-2, 0, 5], giro: 180, params: { cor: '#c9a227', ciclo: 6 } }],
    personagens: [mk('v1', 'construtor', { hat: { type: 'hardhat', color: '#f2c230' } })([3.6, 0, 2], 200, { acoes: [{ clip: 'hammer', de: a, ate: b }] }),
      mk('v2', 'servente', { hat: { type: 'hardhat', color: '#f2c230' }, held: { R: 'shovel' } })([-4.8, 0, 1], 140, { acoes: [{ clip: 'dig', de: a, ate: b }] }),
      mk('v3', 'construtor', { hat: { type: 'hardhat', color: '#f2c230' } })([1.6, 0, -1.2], 180, { acoes: [{ clip: 'point', de: a, ate: b, params: { side: 'R', dir: 'forward' } }] })],
    fluxos: [poeira(-2, 0.5, { taxa: 10 })],
    camera: { tipo: 'travelling', de: { pos: [8, 5, 14], olha: [0, 3, -2] }, para: { pos: [6, 4.6, 12], olha: [0, 3, -3] }, fov: 56 },
    efeitos: [pb(a, b, 1.05)],
    elementos: [ETQ(a, b, 'HÁ 30 ANOS')],
  };
});
// 17  nenhum operário voltou para casa (P&B: máquinas paradas e capacetes no chão)
cena((a, b) => {
  som('impacto', a + 0.2, 0.7); som('vento', a, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...clareira(), { id: 'cacV', asset: 'caminhao_cacamba', variante: 'azul', pos: [2, 0, 9], giro: 180 }, ...capacete('cv1', 3.6, 2.2), ...capacete('cv2', -4.8, 1.2), ...capacete('cv3', 1.6, -1.0)],
    fluxos: [fl('poeira', [-6, 0.3, 4], [6, 0.6, 2], { taxa: 8 }), fl('ar', [-6, 2, 3], [6, 2, 1], { taxa: 5 })],
    camera: { tipo: 'travelling', de: { pos: [6, 4.4, 12], olha: [0, 1.5, -1] }, para: { pos: [5.2, 4.0, 10.5], olha: [0, 1.3, -1] }, fov: 56 },
    efeitos: [pb(a, b, 1.08)],
    elementos: [{ tipo: 'icone', icone: 'x', pos: [0.5, 0.34], de: a + 0.4, ate: b }],
  };
});
// 18  o chefe mandou parar tudo (grita; os operários vão embora)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.tarde,
  objetos: [...clareira(), ESC2(), monte2(0.66), ...buraco(), ...capacetes(12)],
  personagens: [CHEFE([1.0, 0, 7.4], 180, { ...olhaCam(a), acoes: [{ clip: 'talk', de: a, ate: b, params: { energy: 1.4 }, expressao: 'angry' }] }),
    OP1([-1.4, 0, 9], 0, { movimentos: [{ de: a + 0.3, ate: b, para: [-1.4, 14], clip: 'walk' }] }), OP2([3.0, 0, 9.4], 10, { movimentos: [{ de: a + 0.5, ate: b, para: [3.6, 14.4], clip: 'walk' }] })],
  fluxos: [fl('ar', [-4, 2.5, 6], [4, 2.5, 6], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [1.0, 1.9, 3.6], olha: [1.0, 1.5, 9] }, para: { pos: [1.0, 1.9, 4.2], olha: [1.0, 1.5, 9] }, fov: 54 },
}));
// 19  mas já era tarde (a árvore contra o pôr do sol; as folhas tremem)
cena((a, b) => {
  som('vento', a, 0.5); som('impacto', a + 0.4, 0.6);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...clareira().map((o) => (o.id === 'arvore' ? { ...o, anim: { oscila: { eixo: 'x', amp: 0.12, freq: 1.2 } } } : o))],
    fluxos: [fl('ar', [-6, 7, -6], [6, 9, -6], { taxa: 8 }), fl('poeira', [-4, 0.3, -3], [4, 1.5, -3], { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [0, 1.2, 6], olha: [0, 6, -6] }, para: { pos: [0, 1.2, 5], olha: [0, 7, -6] }, fov: 60 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.1 }],
  };
});
// 20  naquela noite, todas as máquinas ligaram sozinhas (faróis acendem, tambor gira, fumaça)
const CIRC = [0, 120, 240].map((th, k) => { const r = (th * Math.PI) / 180; return { id: 'escC' + k, x: r2(ARV[0] + 9.5 * Math.sin(r)), z: r2(ARV[2] + 9.5 * Math.cos(r)), giro: th + 180 }; });
const maquinasNoite = (a, ligam = null) => [
  ...CIRC.map((c, k) => ({ id: c.id, asset: 'escavadeira', pos: [c.x, 0, c.z], giro: c.giro, params: { cor: '#f2c94c', ciclo: 5 + k * 0.6, fase: -(ligam ?? a) } })),
  { id: 'bet', asset: 'betoneira', pos: [9, 0, 8], giro: -40 },
  { id: 'cac', asset: 'caminhao_cacamba', pos: [-9, 0, 9], giro: 40 },
];
const faroisNoite = (de) => [...CIRC.map((c) => fl('luz', { ancora: c.id, desloca: [-0.7, 2.4, 1.4] }, { ancora: c.id, desloca: [-0.7, 0.4, 6] }, { taxa: 10, ...(de ? { de } : {}) })),
  fl('luz', { ancora: 'bet', desloca: [0.8, 1, 4.8] }, { ancora: 'bet', desloca: [0.8, 0.4, 9] }, { taxa: 10, ...(de ? { de } : {}) }),
  fl('luz', { ancora: 'cac', desloca: [0.8, 1, 4.6] }, { ancora: 'cac', desloca: [0.8, 0.4, 9] }, { taxa: 10, ...(de ? { de } : {}) })];
cena((a, b) => {
  const lig = a + 0.8;
  som('motor', lig, 0.5, { dur: b - lig }); som('impacto', lig, 0.6);
  return {
    transicao: 'flash', ambiente: AMB.noite,
    objetos: [...clareira(), ...maquinasNoite(a, lig)],
    fluxos: [...faroisNoite(lig), fl('fumaca', { ancora: 'cac', desloca: [0.9, 2.8, -1] }, { ancora: 'cac', desloca: [0.9, 4.5, -2] }, { taxa: 8, de: lig }), fl('vapor', [0, 0.2, 2], [0, 1.4, 2], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [0, 5, 20], olha: [0, 2, 0] }, para: { pos: [0, 4.6, 17], olha: [0, 2, -1] }, fov: 58 },
  };
});
// 21  e começaram a cavar em volta da árvore, fazendo um círculo (de cima; o círculo escuro cresce)
cena((a, b) => {
  som('escavadeira', a, 0.5); som('escavadeira', a + 2.5, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.noite,
    objetos: [...clareira(), ...maquinasNoite(a, M[19] + 0.8),
      { id: 'circulo', asset: 'forma', params: { tipo: 'cilindro', tamanho: [11, 0.05, 11], cor: '#24170d' }, pos: [ARV[0], 0, ARV[2]], anim: { escala: [[a, 0.35], [b, 1]] } },
      ...CIRC.map((c, k) => ({ id: 'monteC' + k, asset: 'monte', variante: 'terra', pos: [r2(c.x + 4 * Math.cos((c.giro * Math.PI) / 180)), 0, r2(c.z - 4 * Math.sin((c.giro * Math.PI) / 180))], etapa: [[a, 0.2], [b, 0.8]] }))],
    fluxos: [...faroisNoite(), ...CIRC.map((c) => poeira(r2((c.x + ARV[0]) / 2), r2((c.z + ARV[2]) / 2), { taxa: 10 }))],
    camera: { tipo: 'travelling', de: { pos: [0, 30, 14], olha: [0, 0, -6] }, para: { pos: [6, 28, 12], olha: [0, 0, -6] }, fov: 58 },
  };
});
// 22  de manhã, a obra estava vazia (máquinas paradas, o círculo pronto)
cena((a, b) => {
  som('vento', a, 0.45);
  return {
    transicao: 'flash', ambiente: AMB.dia,
    objetos: [...clareira(), ...CIRC.map((c) => ({ id: c.id, asset: 'escavadeira', pos: [c.x, 0, c.z], giro: c.giro, params: { cor: '#f2c94c', ciclo: 1000, fase: 0 } })),
      { id: 'bet', asset: 'betoneira', pos: [9, 0, 8], giro: -40 }, { id: 'cac', asset: 'caminhao_cacamba', pos: [-9, 0, 9], giro: 40 },
      { id: 'circulo', asset: 'forma', params: { tipo: 'cilindro', tamanho: [11, 0.05, 11], cor: '#24170d' }, pos: [ARV[0], 0, ARV[2]] }],
    fluxos: [fl('ar', [-8, 3, 2], [8, 3, 2], { taxa: 4 }), fl('poeira', [-6, 0.3, 4], [6, 0.6, 2], { taxa: 6 })],
    camera: { tipo: 'travelling', de: { pos: [-10, 7, 16], olha: [0, 1.5, -4] }, para: { pos: [-8, 6.4, 14], olha: [0, 1.5, -4] }, fov: 56 },
  };
});
// 23  só tinha um capacete novo, em cima da terra (o capacete branco do chefe, close)
const CAPCHEFE = [0.6, 0.2];
const prancheta = () => [{ id: 'pranch', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.36, 0.02, 0.46], cor: '#8a5a2b' }, pos: [1.25, 0, 0.55], giro: 25 }, { id: 'papel', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 0.03, 0.36], cor: '#f4f1e8' }, pos: [1.25, 0, 0.57], giro: 25 }];
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...clareira(), { id: 'circulo', asset: 'forma', params: { tipo: 'cilindro', tamanho: [11, 0.05, 11], cor: '#24170d' }, pos: [ARV[0], 0, ARV[2]] }, ...capacete('capC', CAPCHEFE[0], CAPCHEFE[1], '#d0392b'), ...prancheta()],
  fluxos: [fl('poeira', [-2, 0.2, 0.2], [3, 0.5, 0.2], { taxa: 6 }), fl('ar', [-3, 1, 0], [3, 1, 0], { taxa: 3 })],
  camera: { tipo: 'travelling', de: { pos: [0.6, 2.4, 3.6], olha: [0.6, 0.1, 0.2] }, para: { pos: [0.6, 1.4, 2.0], olha: [0.6, 0.1, 0.2] }, fov: 50 },
}));
// 24  o capacete do chefe. (P&B, zoom, impacto)
cena((a, b) => {
  som('impacto', a, 1);
  return {
    transicao: 'corte', ambiente: AMB.dia,
    objetos: [...clareira(), { id: 'circulo', asset: 'forma', params: { tipo: 'cilindro', tamanho: [11, 0.05, 11], cor: '#24170d' }, pos: [ARV[0], 0, ARV[2]] }, ...capacete('capC', CAPCHEFE[0], CAPCHEFE[1], '#d0392b'), ...prancheta()],
    fluxos: [fl('ar', [-3, 1, 0], [3, 1, 0], { taxa: 3 })],
    camera: { tipo: 'travelling', de: { pos: [0.6, 1.2, 1.8], olha: [0.6, 0.15, 0.2] }, para: { pos: [0.6, 1.0, 1.4], olha: [0.6, 0.15, 0.2] }, fov: 48 },
    efeitos: [pb(a, b, 1.1), { tipo: 'tremor', de: a, ate: a + 0.5, intensidade: 0.6 }],
    textos: [{ texto: 'O CAPACETE DO CHEFE', de: a + 0.1, ate: b, estilo: 'destaque' }],
  };
});
// 25  e você? (de volta ao início: a escavadeira cavando sozinha à noite -> loop)
cena((a, b) => {
  som('escavadeira', a + 0.5, 0.45); som('vento', a, 0.35);
  return {
    transicao: 'flash', ambiente: AMB.noite,
    objetos: [...clareira(), ESCN(-a - 0.4), { id: 'monteN', asset: 'monte', variante: 'terra', pos: [-5, 0, 3], etapa: [[a, 0.1], [b, 0.3]] }],
    fluxos: [farolEsc('esc'), poeira(0, 8), fl('vapor', [-6, 0.2, 8], [-6, 1.4, 8], { taxa: 6 })],
    camera: { ...CAM1, de: CAM1.para, para: CAM1.de },
    textos: [{ texto: 'VOCÊ DERRUBARIA ESSA ÁRVORE?', de: a + 0.3, ate: b, estilo: 'pergunta' }],
  };
});

const sb = {
  versao: 1,
  titulo: 'A Árvore Que Ninguém Derruba',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: fs.existsSync(path.join(pasta, 'trilha.wav')) ? 'trilha.wav' : 'narracao.wav',
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.dia,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 2));
fs.writeFileSync(path.join(pasta, 'sons.json'), JSON.stringify({ duracao: DUR, efeitos: SONS.sort((x, y) => x.t - y.t) }, null, 2));
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s; sons.json: ${SONS.length} efeitos.`);
