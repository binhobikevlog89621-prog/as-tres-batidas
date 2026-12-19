// Storyboard de "E se você comprasse casas para viver de aluguel?", alinhado aos tempos REAIS da narração.
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit. Casas: as casas PRONTAS do pack
// (casa_simples, sobrado, casa_colonial, casa_moderna) — nada de prédio nem obra.
// Também escreve sons.json (efeitos sonoros e seus tempos) para mixar-sons.mjs.
// Obs.: "anim.pos" do motor está com defeito (chavesVec), por isso o "voo" usa oscila + giro + movimentos.
// Rode: node projects/<nome>/gerar-storyboard.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/e-se-voce-comprasse-casas-para-viver-de-aluguel');
const palavras = JSON.parse(fs.readFileSync(path.join(pasta, 'palavras.json'), 'utf8'));
const voz = JSON.parse(fs.readFileSync(path.join(pasta, 'voz.json'), 'utf8'));
const PAUSA_FINAL = 3.5; // pausa no fim para o espectador comentar
const DUR = +(voz.duracao + PAUSA_FINAL).toFixed(2);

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

// ---------- marcas das cenas ----------
const W = {};
W.todos = T('todos os meses');
W.imagine1 = T('Imagine ter');
W.imagine2 = T('Imagine que');
W.tres1 = T('três casas e alugou');
W.alugou = T('alugou');
W.cada = T('cada uma');
W.isso = T('Isso significa');
W.quatro = T('quatro mil');
W.mas = T('Mas sempre');
W.inquilino = T('inquilino especial');
W.sujeito = T('O sujeito');
W.devendo = T('devendo');
W.continua = T('mas continua');
W.dono = T('dono da casa');
W.eagora = T('E agora');
W.primeiro = T('Primeiro');
W.formalizar = T('formalizar');
W.se = T('Se não funcionar');
W.legais = T('legais');
W.para = T('para recuperar');
W.brinc = T('Brincadeiras');
W.planej = T('planejamento');
W.contratos = T('contratos');
W.reserva = T('reserva');
W.cuidado = T('cuidado');
W.agora = T('Agora me conta');
W.ou = T('ou continuar');
W.dinheiro = T('dinheiro');
const FIM_VOZ = r2(voz.duracao);

// o chute: o inquilino "voa" de KICK até POUSO usando oscila (seno) — a frequência é escolhida
// para o seno começar em zero exatamente no chute e voltar a zero no pouso (meio período)
const KICK = W.para;
const POUSO_ALVO = W.brinc + 0.1;
const kVoo = Math.max(1, Math.round((KICK * 1) / (2 * (POUSO_ALVO - KICK)) ));
const FREQ = r2(1 / (2 * (POUSO_ALVO - KICK)));
// ajuste fino: sin(2π·f·KICK) = 0  →  f·KICK inteiro ou meio-inteiro
const FREQ_OK = +(Math.round(FREQ * KICK * 2) / (2 * KICK)).toFixed(5);
const POUSO = r2(KICK + 1 / (2 * FREQ_OK));
const VOO_POSITIVO = Math.round(FREQ_OK * KICK * 2) % 2 === 0; // se false, o seno começa descendo: usa amplitude negativa
void kVoo;

const M = [0, W.todos, W.imagine1, W.imagine2, W.isso, W.mas, W.sujeito, W.continua, W.eagora, W.primeiro, W.se, KICK, POUSO, W.reserva, W.cuidado, W.agora, W.ou, FIM_VOZ, DUR];

const S = [];
const SONS = [];
const som = (s, t, ganho) => SONS.push({ som: s, t: r2(t), ...(ganho ? { ganho } : {}) });
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };

// ---------- elenco fixo ----------
const DONO_LOOK = { top: { color: '#3d6fb6', stripe: null, sleeves: 'long' }, bottom: { color: '#2f3640', type: 'pants' }, hair: { style: 'short', color: '#3a2a1a' }, face: { mustache: true }, shoes: '#5a3a22' };
const INQ_LOOK = { top: { color: '#f2c94c', stripe: null, sleeves: 'short' }, bottom: { color: '#5b8f3a', type: 'shorts' }, hair: { style: 'curly', color: '#1f1a16' }, face: { beard: true }, build: 1.25, shoes: '#c94f3a' };
const DONO = (pos, giro, o = {}) => ({ id: 'dono', preset: 'homem', overrides: DONO_LOOK, pos, giro, ...o });
const INQ = (pos, giro, o = {}) => ({ id: 'inq', preset: 'homem', overrides: INQ_LOOK, pos, giro, ...o });
const DONO_PRANCHETA = { ...DONO_LOOK, held: { L: 'clipboard' } };

const AMB = {
  rua: { fundo: 'campo', chao: 'grama', horario: 'dia' },
  tarde: { fundo: 'campo', chao: 'grama', horario: 'tarde' },
  sala: { fundo: 'interior', chao: 'madeira', horario: 'dia' },
};
const TAM = { poeira: 0.05, luz: 0.05, fagulha: 0.04, neve: 0.035, ar: 0.04 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });

// ---------- a rua com as três casas prontas ----------
const CASAS = [
  { id: 'casa1', asset: 'casa_simples', variante: 'azul', pos: [-10, 0, -10] },
  { id: 'casa2', asset: 'sobrado', variante: 'salmao', pos: [0, 0, -10.5] },
  { id: 'casa3', asset: 'casa_colonial', variante: 'rosa', pos: [11, 0, -11] },
];
const PORTA = { casa1: [-10, -5.6], casa2: [-1.2, -5.6], casa3: [11, -5.8] }; // calçada em frente à porta de cada casa
const casas = (o = {}) => CASAS.map((c) => ({ ...c, ...(o[c.id] || {}) }));
const rua = () => [
  { id: 'rua', asset: 'rua_reta', giro: 90, pos: [0, 0, 0], params: { length: 44 } },
  { id: 'arb1', asset: 'arbusto', variante: 'florido', pos: [-5.6, 0, -6.4], params: { flowers: true, seed: 2 } },
  { id: 'arb2', asset: 'arbusto', pos: [5, 0, -6.4], params: { seed: 5 } },
  { id: 'arb3', asset: 'arbusto', variante: 'florido', pos: [17.5, 0, -6.6], params: { flowers: true, seed: 7 } },
  { id: 'arv1', asset: 'arvore_redonda', pos: [-16, 0, -9], params: { seed: 3 } },
  { id: 'arv2', asset: 'arvore_redonda', pos: [5.4, 0, -13], params: { seed: 8 } },
  { id: 'poste1', asset: 'poste_luz', pos: [-5, 0, -4.4] },
  { id: 'poste2', asset: 'poste_luz', pos: [6, 0, -4.4] },
  { id: 'lix', asset: 'lixeira', pos: [-7.6, 0, -4.6] },
  { id: 'casaFrente1', asset: 'casa_moderna', variante: 'quente', pos: [-8, 0, 17], giro: 180 },
  { id: 'casaFrente2', asset: 'casa_simples', variante: 'amarela', pos: [6, 0, 16.5], giro: 180 },
];
// dinheiro montado com "forma": notas verdes e moedas douradas
const nota = (id, pos, t, o = {}) => ({ id, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.42, 0.02, 0.2], cor: '#3fae5a', apoiada: false }, pos, aparece: r2(t), anim: { gira: 140, oscila: { eixo: 'y', amp: 0.12, freq: 0.8 } }, ...o });
const moeda = (id, pos, t, o = {}) => ({ id, asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.3, 0.05, 0.3], cor: '#f2c94c', brilho: true, apoiada: false }, pos, aparece: r2(t), anim: { gira: 200, eixo: 'x', oscila: { eixo: 'y', amp: 0.1, freq: 1 } }, ...o });
const maco = (id, pos, escala) => ({ id, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.3, 0.25], cor: '#2f9a4c' }, pos, anim: { escala } });

// ---------- a sala da casa alugada (montada com "forma") ----------
const sala = (o = {}) => [
  { id: 'paredeFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [9, 3.2, 0.2], cor: '#f3d9a4' }, pos: [0, 0, -2.2] },
  { id: 'paredeLado', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.2, 3.2, 8], cor: '#e9c98a' }, pos: [-4.5, 0, 1.6] },
  { id: 'rodape', asset: 'forma', params: { tipo: 'caixa', tamanho: [9, 0.15, 0.24], cor: '#9c6b3f' }, pos: [0, 0, -2.08] },
  { id: 'janela', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.8, 1.2, 0.08], cor: '#bfe3f7' }, pos: [2.6, 1.2, -2.05] },
  { id: 'janelaMoldura', asset: 'forma', params: { tipo: 'caixa', tamanho: [2, 1.4, 0.05], cor: '#ffffff' }, pos: [2.6, 1.1, -2.09] },
  { id: 'quadro', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.1, 0.75, 0.05], cor: '#e07a5f' }, pos: [-1.2, 1.5, -2.06] },
  { id: 'tapete', asset: 'forma', params: { tipo: 'cilindro', tamanho: [4, 0.02, 2.6], cor: '#7b9e89' }, pos: [0, 0, 1] },
  // sofá
  { id: 'sofaBase', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.6, 0.45, 0.95], cor: '#c0503a' }, pos: [0, 0, -0.9] },
  { id: 'sofaEncosto', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.6, 0.55, 0.28], cor: '#a8412f' }, pos: [0, 0.45, -1.28] },
  { id: 'sofaBraco1', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.28, 0.68, 0.95], cor: '#a8412f' }, pos: [-1.44, 0, -0.9] },
  { id: 'sofaBraco2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.28, 0.68, 0.95], cor: '#a8412f' }, pos: [1.44, 0, -0.9] },
  { id: 'almofada', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.4, 0.16], cor: '#f2c94c' }, pos: [0.85, 0.45, -1.05], giro: -10 },
  // TV no rack
  { id: 'rack', asset: 'forma', params: { tipo: 'caixa', tamanho: [2, 0.5, 0.5], cor: '#6b4a2f' }, pos: [0, 0, 3.4] },
  { id: 'tvCorpo', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.7, 1, 0.1], cor: '#1d1f24' }, pos: [0, 0.6, 3.45] },
  { id: 'tvTela', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.55, 0.86, 0.02], cor: '#7fd0ff', emissivo: true }, pos: [0, 0.67, 3.39], anim: { pulsa: 0.02 } },
  // mesinha com balde de pipoca e refrigerante
  { id: 'mesinha', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.9, 0.4, 0.6], cor: '#8b5e3c' }, pos: [1.9, 0, -0.5] },
  { id: 'pipoca', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.3, 0.32, 0.3], cor: '#e74c3c' }, pos: [1.8, 0.4, -0.5] },
  { id: 'pipocaTopo', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.16, 0.3], cor: '#fff3c4', apoiada: false }, pos: [1.8, 0.74, -0.5] },
  { id: 'refri', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.12, 0.26, 0.12], cor: '#2e86de' }, pos: [2.15, 0.4, -0.4] },
  { id: 'planta', asset: 'arbusto', escala: 0.55, pos: [-3.6, 0, -1.4], params: { seed: 4 } },
  { id: 'porta', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 2.1, 1], cor: '#7a4a2b' }, pos: [-4.38, 0, 3], ...(o.porta || {}) },
  { id: 'portaAberta', asset: 'forma', params: { tipo: 'caixa', tamanho: [1, 2.1, 0.08], cor: '#7a4a2b' }, pos: [-3.9, 0, 2.5], aparece: 9999, ...(o.portaAberta || {}) },
];
const comPipoca = (de, ate) => fl('neve', [1.8, 0.8, -0.5], null, { caminho: [[1.8, 0.8, -0.5], [1, 1.3, -0.5], [0.15, 1.25, -0.75]], velocidade: 1.6, taxa: 8, de, ate, tamanho: 0.05 });
const luzTV = () => fl('luz', [0, 0.9, 3.3], [0, 1, -0.6], { taxa: 6, tamanho: 0.04 });
const malas = (o = {}) => [
  { id: 'mala1', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.6, 0.45, 0.22], cor: '#8e44ad' }, pos: [-2.6, 0, 1.6], ...(o.mala1 || {}) },
  { id: 'mala2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.4, 0.22], cor: '#16a085' }, pos: [-2.6, 0.45, 1.6], ...(o.mala2 || {}) },
];

// ======================= CENAS =======================
// 1  gancho: uma casa linda e pronta; o dono chega
cena((a, b) => {
  som('passos', a + 0.3, 0.6); som('plim', a + 0.2, 0.4);
  return {
    ambiente: AMB.rua,
    objetos: [...rua(), ...casas()],
    personagens: [DONO([-6, 0, -2.5], 90, { movimentos: [{ de: a, ate: b - 0.4, para: [-1.2, -4.4], clip: 'walk' }], viraPara: [{ em: b - 0.3, alvo: 'camera' }] })],
    fluxos: [fl('luz', [-1, 3.5, -6], null, { taxa: 10, dispersao: 3 })],
    camera: { tipo: 'travelling', de: { pos: [3, 3, 7], olha: [0, 3, -10] }, para: { pos: [1.5, 2.2, 4], olha: [-0.6, 2.4, -9] }, fov: 52 },
    textos: [{ texto: 'E SE VOCÊ VIVESSE DE ALUGUEL?', de: 0.1, ate: b, estilo: 'titulo' }],
  };
});
// 2  ganhar dinheiro todo mês sem vender nada
cena((a, b) => {
  [0.2, 0.9, 1.6, 2.3].forEach((d) => som('moeda', a + d, 0.45));
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(),
      nota('n1', [-2.1, 1.6, -3.6], a + 0.2), moeda('m1', [-0.3, 2.1, -3.8], a + 0.9), nota('n2', [0.1, 1.4, -3.4], a + 1.6), moeda('m2', [-2.4, 2.3, -3.9], a + 2.3), nota('n3', [-1.2, 2.6, -4], a + 2.8)],
    personagens: [DONO([-1.2, 0, -4.4], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'talk', de: a, ate: b, fala: true, expressao: 'happy' }] })],
    fluxos: [fl('luz', [-1.2, 1.8, -4], null, { taxa: 12, dispersao: 1 })],
    camera: { tipo: 'enquadrar', alvo: 'dono', plano: 'medio', angulo: 0, elevacao: 8, deriva: 10 },
  };
});
// 3  várias casas e viver dos aluguéis
cena((a, b) => {
  som('apito_sobe', a + 1.2, 0.35);
  return {
    transicao: 'flash', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(), { id: 'carro', asset: 'carro_hatch', variante: 'vermelho', giro: 90, pos: [-22, 0, 1.6], movimentos: [{ de: a, ate: b, para: [22, 1.6] }] }],
    personagens: [DONO([0, 0, -4], 0, { acoes: [{ clip: 'cheer', de: a + 0.4, ate: b, expressao: 'laugh' }] })],
    fluxos: [fl('luz', [0, 2, -4], null, { taxa: 12, dispersao: 1.2 })],
    camera: { tipo: 'travelling', de: { pos: [-10, 5, 11], olha: [0, 2, -6] }, para: { pos: [8, 5, 11], olha: [2, 2, -6] }, fov: 52 },
  };
});
// 4  comprou três casas e alugou cada uma por mil e quinhentos
cena((a, b) => {
  const pops = [a + 0.9, a + 1.3, a + 1.7];
  pops.forEach((t) => som('plim', t, 0.35));
  som('passos', W.alugou, 0.5);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas({ casa1: { aparece: r2(pops[0]) }, casa2: { aparece: r2(pops[1]) }, casa3: { aparece: r2(pops[2]) } })],
    personagens: [
      { id: 'inqA', preset: 'mulher', pos: [-10, 0, -1.6], giro: 180, movimentos: [{ de: W.alugou - 0.4, ate: b, para: PORTA.casa1, clip: 'walk' }] },
      { id: 'inqB', preset: 'velhinho', pos: [-1.2, 0, -1.4], giro: 180, movimentos: [{ de: W.alugou - 0.2, ate: b, para: PORTA.casa2, clip: 'walk' }] },
      INQ([11, 0, -1.6], 180, { movimentos: [{ de: W.alugou, ate: b, para: PORTA.casa3, clip: 'walk' }] }),
    ],
    fluxos: pops.map((t, i) => fl('poeira', [CASAS[i].pos[0], 0.3, CASAS[i].pos[2] + 3], null, { taxa: 30, de: t, ate: t + 0.5, dispersao: 2 })),
    camera: { tipo: 'fixa', pos: [25, 10, 7], olha: [-1, 2, -10], fov: 50 },
    elementos: [0, 1, 2].map((i) => ({ tipo: 'etiqueta', texto: 'R$ 1.500', ancora: CASAS[i].id, alturaRel: 1.05, de: r2(W.cada + i * 0.25), ate: b, ponto: '#3fae5a' })),
  };
});
// 5  quatro mil e quinhentos entrando todo mês
cena((a, b) => {
  som('caixa', W.quatro, 0.55); som('moeda', a + 0.4, 0.4); som('moeda', a + 1.2, 0.4); som('moeda', a + 2.4, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(),
      { id: 'mesaRua', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.75, 0.7], cor: '#a9743f' }, pos: [0, 0, -1.6] },
      maco('maco1', [-0.35, 0.75, -1.6], [[a, 0.2], [b, 1]]), maco('maco2', [0.25, 0.75, -1.6], [[a + 0.8, 0.01], [b, 0.9]]), maco('maco3', [-0.05, 1.05, -1.6], [[a + 1.8, 0.01], [b, 0.8]])],
    personagens: [DONO([0, 0, -2.4], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'read_clipboard', de: a, ate: W.quatro + 0.6, expressao: 'happy' }, { clip: 'cheer', de: W.quatro + 0.6, ate: b, expressao: 'laugh' }] })],
    fluxos: [0, 1, 2].map((i) => fl('luz', null, null, { caminho: [[PORTA[CASAS[i].id][0], 1.2, PORTA[CASAS[i].id][1]], [CASAS[i].pos[0] * 0.5, 2.6, -3], [0, 1.2, -1.6]], velocidade: 4, taxa: 14, tamanho: 0.07 })),
    camera: { tipo: 'fixa', pos: [0, 2.3, 4.6], olha: [0, 1.3, -2], fov: 50 },
    textos: [{ texto: 'R$ 4.500 POR MÊS', de: W.quatro, ate: b, estilo: 'destaque' }],
  };
});
// 6  mas sempre aparece aquele inquilino especial…
cena((a, b) => {
  som('apito_desce', W.inquilino, 0.4); som('tv', a, 0.3);
  return {
    transicao: 'fade', ambiente: AMB.sala,
    objetos: [...sala()],
    personagens: [INQ([0, 0, -0.75], 0, { acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, { clip: 'talk', de: a, ate: b, mascara: ['face'], camada: 1, expressao: 'happy' }, { clip: 'wave', de: a + 1, ate: b, mascara: ['armR'], camada: 2, velocidade: 0.4 }] })],
    fluxos: [comPipoca(a, b), luzTV()],
    camera: { tipo: 'travelling', de: { pos: [3.4, 2.4, 4.2], olha: [0, 0.9, -0.6] }, para: { pos: [2.2, 1.9, 2.8], olha: [0, 0.9, -0.6] }, fov: 50 },
  };
});
// 7  o sujeito já está devendo três meses — o dono bate na porta
cena((a, b) => {
  som('batida', a + 0.5, 0.7); som('batida', W.devendo + 0.4, 0.7);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas()],
    personagens: [DONO([9, 0, -4], 160, { movimentos: [{ de: a, ate: a + 0.5, para: [11, -6.1], clip: 'walk' }], acoes: [{ clip: 'hammer', de: a + 0.5, ate: b, mascara: ['armR'], expressao: 'angry' }] })],
    fluxos: [fl('poeira', [11, 1.3, -6.5], null, { taxa: 10, de: a + 0.5, ate: b })],
    camera: { tipo: 'fixa', pos: [14.5, 2.2, -1], olha: [11, 1.4, -6.4], fov: 48 },
    textos: [{ texto: '3 MESES DEVENDO', de: W.devendo, ate: b, estilo: 'destaque' }],
  };
});
// 8  …mas continua vivendo como se fosse dono da casa (finge que não ouve)
cena((a, b) => {
  som('porta', a, 0.55); som('apito_sobe', W.dono - 0.4, 0.35); som('risada', W.dono + 0.2, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.sala,
    objetos: [...sala({ porta: { some: r2(a + 0.2) }, portaAberta: { aparece: r2(a + 0.2) } })],
    personagens: [
      INQ([0, 0, -0.75], 0, { acoes: [{ clip: 'sit', de: a, ate: b, params: { seatHeight: 0.45 } }, { clip: 'shake_head', de: a + 0.8, ate: a + 2, mascara: ['head', 'face'], camada: 1, expressao: 'happy' }, { clip: 'look_around', de: a + 2, ate: b, mascara: ['head', 'face'], camada: 1, expressao: 'laugh' }] }),
      DONO([-3.8, 0, 2.6], 120, { movimentos: [{ de: a + 0.2, ate: a + 1.4, para: [-1.8, 1.1], clip: 'walk' }], viraPara: [{ em: a + 1.5, alvo: 'inq' }], acoes: [{ clip: 'point', de: a + 1.5, ate: b, params: { dir: 'forward' }, expressao: 'angry' }] }),
    ],
    fluxos: [comPipoca(a, b), luzTV()],
    camera: { tipo: 'fixa', pos: [4.4, 2.4, 3], olha: [-0.7, 0.9, 0.1], fov: 54 },
    elementos: [{ tipo: 'icone', icone: 'interrogacao', ancora: 'inq', alturaRel: 1.05, tamanho: 0.12, de: W.dono - 0.5, ate: b, pulsa: true }],
  };
});
// 9  E agora? Você precisa resolver! — o dono desesperado com as contas
cena((a, b) => {
  som('apito_desce', a + 0.2, 0.35);
  const papeis = [0, 1, 2, 3, 4].map((i) => ({ id: `conta${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.32, 0.02, 0.44], cor: '#ffffff', apoiada: false }, pos: [r2(-1.6 + i * 0.8), r2(1.6 + (i % 2) * 0.6), -3.2], aparece: r2(a + 0.4 + i * 0.35), anim: { gira: 160 + i * 40, eixo: i % 2 ? 'x' : 'z', oscila: { eixo: 'y', amp: 0.15, freq: 0.7 + i * 0.1 } } }));
  return {
    transicao: 'flash', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(), ...papeis],
    personagens: [DONO([0, 0, -3.6], 0, { held: undefined, overrides: DONO_PRANCHETA, viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'read_clipboard', de: a, ate: a + 1.3, expressao: 'worried' }, { clip: 'surprised', de: a + 1.3, ate: b, expressao: 'surprised' }] })],
    fluxos: [fl('ar', [-2, 1.5, -3], [2, 2, -3], { taxa: 6 })],
    camera: { tipo: 'enquadrar', alvo: 'dono', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 0.95 },
    efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.08 }],
  };
});
// 10  primeiro, tente conversar e formalizar a cobrança
cena((a, b) => {
  som('campainha', a + 0.1, 0.45); som('plim', W.formalizar + 0.4, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(),
      { id: 'notificacao', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 0.42, 0.02], cor: '#ffffff', apoiada: false }, pos: [10.55, 1.25, -5.45], aparece: r2(W.formalizar), anim: { oscila: { eixo: 'y', amp: 0.04, freq: 1 } } }],
    personagens: [
      DONO([10, 0, -4.4], 150, { overrides: DONO_PRANCHETA, viraPara: [{ em: a, alvo: 'inq' }], acoes: [{ clip: 'talk', de: a, ate: W.formalizar, fala: true, expressao: 'neutral' }, { clip: 'read_clipboard', de: W.formalizar, ate: b, expressao: 'thinking' }] }),
      INQ([11, 0, -6.1], -30, { viraPara: [{ em: a, alvo: 'dono' }], acoes: [{ clip: 'shrug', de: a + 0.6, ate: W.formalizar, expressao: 'happy' }, { clip: 'nod', de: W.formalizar + 0.3, ate: b, expressao: 'sad' }] }),
    ],
    fluxos: [fl('ar', [10.2, 1.6, -4.6], [11, 1.6, -5.9], { taxa: 5 })],
    camera: { tipo: 'fixa', pos: [15.5, 2.1, -1.4], olha: [10.6, 1.2, -5.2], fov: 46 },
  };
});
// 11  se não funcionar, existem procedimentos legais — o inquilino sai com as malas, o dono aponta a saída
cena((a, b) => {
  som('passos', a + 0.3, 0.5); som('apito_sobe', b - 0.5, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(),
      { id: 'mala1', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.6, 0.45, 0.22], cor: '#8e44ad' }, pos: [11.7, 0, -6], movimentos: [{ de: a, ate: b, para: [11.7, -3.6] }] },
      { id: 'mala2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.4, 0.22], cor: '#16a085' }, pos: [10.3, 0, -6], movimentos: [{ de: a, ate: b, para: [10.3, -3.6] }] }],
    personagens: [
      INQ([11, 0, -6.1], 0, { movimentos: [{ de: a, ate: b, para: [11, -3.7], clip: 'carry' }], acoes: [{ clip: 'carry', de: a, ate: b, expressao: 'sad' }] }),
      DONO([8.6, 0, -3.2], 90, { overrides: DONO_PRANCHETA, acoes: [{ clip: 'point', de: a + 0.3, ate: b, params: { dir: 'forward' }, expressao: 'angry' }] }),
    ],
    fluxos: [fl('poeira', { ancora: 'inq', desloca: [0, 0.1, -0.4] }, null, { taxa: 8 })],
    camera: { tipo: 'fixa', pos: [16, 2.3, 2.6], olha: [10.4, 1.1, -4.4], fov: 48 },
  };
});
// 12  a gag: o chute de desenho animado — o inquilino sai voando com as malas
cena((a, b) => {
  som('whoosh', a - 0.15, 0.5); som('pancada', a, 0.8); som('boing', a + 0.05, 0.7); som('apito_sobe', a + 0.3, 0.35); som('pancada', b - 0.05, 0.5);
  const amp = VOO_POSITIVO ? 2.6 : -2.6;
  const voo = { oscila: { eixo: 'y', amp, freq: FREQ_OK } };
  return {
    transicao: 'flash', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(),
      { id: 'mala1', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.6, 0.45, 0.22], cor: '#8e44ad' }, pos: [11.7, 0, -3.6], movimentos: [{ de: a, ate: b, para: [12.2, 4.6] }], anim: { ...voo, gira: 400, eixo: 'x' } },
      { id: 'mala2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.5, 0.4, 0.22], cor: '#16a085' }, pos: [10.3, 0, -3.6], movimentos: [{ de: a, ate: b, para: [9.6, 4.2] }], anim: { ...voo, gira: -380, eixo: 'z' } }],
    personagens: [
      INQ([11, 0, -3.7], 0, { movimentos: [{ de: a, ate: b, para: [11, 4.4], clip: 'run' }], anim: { ...voo, giro: [[a, 0], [b, 360]], eixo: 'x' }, acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'surprised' }] }),
      DONO([11, 0, -4.7], 0, { overrides: DONO_PRANCHETA, acoes: [{ clip: 'walk', de: a - 0.05, ate: a + 0.35, mascara: ['legs'], velocidade: 2.4 }, { clip: 'cheer', de: a + 0.5, ate: b, expressao: 'laugh' }] }),
    ],
    fluxos: [fl('poeira', [11, 0.3, -4], null, { taxa: 40, de: a, ate: a + 0.6, dispersao: 0.8 }), fl('fagulha', [11, 1, -4], null, { taxa: 40, de: a, ate: a + 0.4 })],
    camera: { tipo: 'fixa', pos: [19, 3.2, 2.5], olha: [10.6, 2, -1.4], fov: 54 },
    efeitos: [{ tipo: 'tremor', de: a, ate: a + 0.35, intensidade: 0.6 }],
    textos: [{ texto: 'SÓ NO DESENHO!', de: a + 0.4, ate: b, estilo: 'destaque' }],
    elementos: [{ tipo: 'icone', icone: 'estrela', ancora: 'inq', alturaRel: 1.1, tamanho: 0.12, de: a, ate: a + 1.2, pulsa: true }],
  };
});
// 13  brincadeiras à parte: planejamento e contratos bem feitos
cena((a, b) => {
  som('plim', W.planej, 0.35); som('plim', W.contratos, 0.35);
  return {
    transicao: 'fade', ambiente: AMB.rua,
    objetos: [...rua(), ...casas()],
    personagens: [DONO([-8, 0, -3.6], 90, { overrides: DONO_PRANCHETA, movimentos: [{ de: a, ate: b, para: [3, -3.6], clip: 'walk' }], acoes: [{ clip: 'read_clipboard', de: a, ate: b, mascara: ['arms'], expressao: 'thinking' }] })],
    fluxos: [fl('luz', { ancora: 'dono', desloca: [0, 1.3, 0.4] }, null, { taxa: 8 })],
    camera: { tipo: 'travelling', de: { pos: [-7, 3, 7], olha: [-5, 2, -6] }, para: { pos: [3, 3, 7], olha: [2, 2, -6] }, fov: 52 },
    elementos: [
      { tipo: 'etiqueta', texto: 'planejamento', pos: [0.5, 0.3], ponto: '#3fae5a', de: W.planej, ate: W.contratos },
      { tipo: 'etiqueta', texto: 'contrato bem feito', pos: [0.5, 0.3], ponto: '#3fae5a', de: W.contratos, ate: b },
    ],
  };
});
// 14  reserva para manutenção (um pintor arrumando a casa)
cena((a, b) => {
  som('moeda', a + 0.2, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas(), { id: 'escada', asset: 'escada', pos: [-11.6, 0, -6.2], giro: 180 },
      { id: 'cofre', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.6, 0.5, 0.5], cor: '#ff8fab' }, pos: [-8, 0.55, -4.2], anim: { pulsa: 0.06 } },
      { id: 'cofreMesa', asset: 'caixa_madeira', pos: [-8, 0, -4.2] }],
    personagens: [
      { id: 'pintor', preset: 'construtor', pos: [-11.2, 0, -5.4], giro: 180, acoes: [{ clip: 'hammer', de: a, ate: b }] },
      DONO([-7, 0, -3.4], -60, { overrides: DONO_PRANCHETA, acoes: [{ clip: 'nod', de: a + 0.4, ate: b, expressao: 'happy' }] }),
    ],
    fluxos: [fl('fagulha', [-11.2, 1.4, -6], null, { taxa: 14 }), fl('luz', null, null, { caminho: [[-7.4, 1.3, -3.6], [-7.8, 1.6, -4], [-8, 1, -4.2]], velocidade: 1.5, taxa: 10 })],
    camera: { tipo: 'fixa', pos: [-6, 2.4, 2.4], olha: [-9.4, 1.4, -5], fov: 50 },
    elementos: [{ tipo: 'etiqueta', texto: 'reserva p/ manutenção', pos: [0.5, 0.3], ponto: '#f2c94c', de: a + 0.2, ate: b }],
  };
});
// 15  cuidado na escolha dos inquilinos (o dono recebe uma nova inquilina)
cena((a, b) => {
  som('campainha', a + 0.2, 0.35);
  return {
    transicao: 'corte', ambiente: AMB.rua,
    objetos: [...rua(), ...casas()],
    personagens: [
      { id: 'nova', preset: 'mulher', pos: [14, 0, -2.6], giro: -90, movimentos: [{ de: a, ate: a + 1.4, para: [12, -4] , clip: 'walk' }], viraPara: [{ em: a + 1.5, alvo: 'dono' }], acoes: [{ clip: 'wave', de: a + 1.5, ate: b, expressao: 'happy' }] },
      DONO([10.4, 0, -4.4], 90, { overrides: DONO_PRANCHETA, viraPara: [{ em: a, alvo: 'nova' }], acoes: [{ clip: 'read_clipboard', de: a, ate: b, expressao: 'thinking' }] }),
    ],
    fluxos: [fl('poeira', { ancora: 'nova', desloca: [0, 0.1, -0.4] }, null, { taxa: 6 })],
    camera: { tipo: 'fixa', pos: [11.6, 2, 3], olha: [11.5, 1.1, -4.2], fov: 52 },
    elementos: [{ tipo: 'etiqueta', texto: 'escolher bem o inquilino', pos: [0.5, 0.3], ponto: '#3fae5a', de: a + 0.2, ate: b }],
  };
});
// 16  agora me conta: três casas alugadas…
cena((a, b) => {
  som('moeda', a + 0.3, 0.4); som('moeda', a + 1.5, 0.4); som('moeda', a + 2.7, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...rua(), ...casas(), nota('n1', [-2, 2.2, -3.4], a + 0.3), moeda('m1', [2, 2.4, -3.6], a + 1.5), nota('n2', [0.2, 2.9, -3.8], a + 2.7)],
    personagens: [DONO([0, 0, -3.6], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'talk', de: a, ate: b, fala: true, expressao: 'happy' }] })],
    fluxos: [fl('luz', [0, 2, -4], null, { taxa: 10, dispersao: 2 })],
    camera: { tipo: 'travelling', de: { pos: [-9, 3.2, 6], olha: [4, 2.2, -8] }, para: { pos: [-7.5, 2.8, 4.5], olha: [4, 2, -8] }, fov: 54 },
    textos: [{ texto: '3 CASAS ALUGADAS…', de: a + 0.2, ate: b, estilo: 'pergunta' }],
  };
});
// 17  …ou continuar trabalhando todos os dias? (o trabalhador cansado x o dono no banco)
cena((a, b) => {
  som('passos', a + 0.2, 0.4);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...rua(), ...casas(), { id: 'bancoRua', asset: 'banco', pos: [2.4, 0, -4.4] }],
    personagens: [
      { id: 'trab', preset: 'construtor', pos: [-1.8, 0, -3], giro: 90, movimentos: [{ de: a, ate: b, para: [0.5, -3], clip: 'walk', velocidade: 0.7 }], acoes: [{ clip: 'carry', de: a, ate: b, expressao: 'sleepy' }] },
      DONO([2.4, 0, -4.3], 0, { acoes: [{ clip: 'sit', de: a, ate: b }, { clip: 'wave', de: a + 0.6, ate: b, mascara: ['armR', 'face'], camada: 1, expressao: 'laugh' }] }),
    ],
    fluxos: [fl('vapor', { ancora: 'trab', desloca: [0, 1.9, 0] }, null, { taxa: 6, tamanho: 0.05 })],
    camera: { tipo: 'fixa', pos: [0.4, 2, 5.6], olha: [0.6, 1, -3.6], fov: 54 },
    textos: [{ texto: '…OU TRABALHAR TODO DIA?', de: a + 0.2, ate: b, estilo: 'pergunta' }],
  };
});
// 18  pausa final: careta engraçada do dono e a pergunta para comentar
cena((a, b) => {
  som('apito_sobe', a + 0.3, 0.35); som('risada', a + 1, 0.35); som('plim', b - 1.2, 0.3);
  return {
    transicao: 'corte', ambiente: AMB.tarde,
    objetos: [...rua(), ...casas(), nota('n1', [-1.6, 2.4, -3.4], a + 0.4), moeda('m1', [1.6, 2.6, -3.6], a + 1.2)],
    personagens: [DONO([0, 0, -3.6], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'shrug', de: a, ate: a + 1.4, expressao: 'laugh' }, { clip: 'point', de: a + 1.4, ate: b, params: { dir: 'forward' }, expressao: 'happy' }] })],
    fluxos: [fl('luz', [0, 2, -4], null, { taxa: 10, dispersao: 2 })],
    camera: { tipo: 'enquadrar', alvo: 'dono', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 0.9 },
    textos: [{ texto: '3 CASAS OU TRABALHAR? COMENTA!', de: a, ate: b, estilo: 'pergunta' }],
  };
});

if (n !== M.length - 1) throw new Error(`Cenas (${n}) não batem com as marcas (${M.length - 1}).`);
// limpa campos auxiliares
for (const c of S) for (const p of c.personagens || []) delete p.held;

const temTrilha = fs.existsSync(path.join(pasta, 'trilha.wav'));
const sb = {
  versao: 1,
  titulo: 'E se você comprasse casas para viver de aluguel?',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: temTrilha ? 'trilha.wav' : voz.audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.rua,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 1));
fs.writeFileSync(path.join(pasta, 'sons.json'), JSON.stringify({ duracao: DUR, efeitos: SONS.sort((x, y) => x.t - y.t) }, null, 1));

const linhas = S.map((c, i) => {
  const txt = palavras.filter((p) => p.inicio >= c.inicio - 0.01 && p.inicio < c.fim - 0.01).map((p) => p.palavra).join(' ') || '(pausa final)';
  const quem = (c.personagens || []).map((p) => `${p.id}:${[...(p.movimentos || []).map((m) => m.clip), ...(p.acoes || []).map((x) => x.clip)].join('/')}`).join(', ');
  const flu = (c.fluxos || []).map((f) => f.material).join(', ');
  return `| ${i + 1} | ${c.inicio.toFixed(1)}–${c.fim.toFixed(1)} | ${txt} | ${quem} | ${flu} | ${c.ambiente?.fundo} / ${c.camera?.tipo} |`;
});
fs.writeFileSync(path.join(pasta, 'plano-animacao.md'), `# Plano de animação — ${sb.titulo}\n\n${S.length} cenas, ${DUR}s (narração ${voz.duracao}s + ${PAUSA_FINAL}s de pausa final).\n\n| Cena | Tempo | Narração | Quem age | O que flui | Cenário / câmera |\n|---|---|---|---|---|---|\n${linhas.join('\n')}\n`);
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s; sons.json: ${SONS.length} efeitos. Voo: f=${FREQ_OK} Hz, pouso ${POUSO}s, positivo=${VOO_POSITIVO}.`);
