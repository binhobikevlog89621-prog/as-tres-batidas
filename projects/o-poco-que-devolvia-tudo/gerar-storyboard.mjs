// Storyboard de "O Poço Que Devolvia Tudo", alinhado aos tempos REAIS da narração.
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit (nada de código de render próprio).
// Obs.: "anim.pos" do motor está com defeito (chavesVec), por isso nada aqui usa keyframes de posição.
// Rode: node projects/o-poco-que-devolvia-tudo/gerar-storyboard.mjs projects/o-poco-que-devolvia-tudo

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/o-poco-que-devolvia-tudo');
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

const M = [
  0,
  T('mas o que voltou'),
  T('Tudo começou'),
  T('para preparar o terreno'),
  T('Durante a escavação'),
  T('uma estrutura de pedras'),
  T('Quando os trabalhadores limparam'),
  T('Um dos homens'),
  T('Não conseguiu'),
  T('Todos ficaram esperando'),
  T('Mas em vez disso'),
  T('Toc'),
  T('O trabalhador achou'),
  T('Dessa vez'),
  T('e a pedra voltou'),
  T('Os outros começaram'),
  T('até que um deles'),
  T('A pedra que havia'),
  T('Mesmo assim'),
  T('Um dos trabalhadores amarrou'),
  T('e começou a descer'),
  T('A imagem mostrava'),
  T('De repente'),
  T('No lugar delas'),
  T('Mas havia um detalhe'),
  T('Na gravação'),
  T('O homem que segurava'),
  T('Ele olhou'),
  T('Todos ainda estavam'),
  T('Foi quando a corda'),
  T('alguma coisa começou'),
  T('O trabalhador tentou'),
  T('mas ouviu uma voz'),
  T('Era a própria voz'),
  T('E ela dizia'),
  T('Na mesma hora'),
  T('Os trabalhadores abandonaram'),
  T('Na manhã seguinte'),
  T('O poço estava coberto'),
  T('Ele pensou'),
  T('Mas quando se aproximou'),
  T('Toc'),
  T('E uma voz gritou'),
  T('Se você encontrasse'),
  T('teria coragem'),
  DUR,
];
cursor = 0;
const W = {};
W.jogou1 = T('jogou lá dentro');
W.toc1 = [T('Toc'), T('toc'), T('toc')];
W.jogou2 = T('jogou outra pedra');
W.bateu = T('bateu na lateral');
W.desaparecer = T('desaparecer');
W.voz = T('Não deixem');
W.caiu = T('caiu no fundo');
W.toc2 = [T('Toc'), T('toc'), T('toc')];
W.sua = T('sua vez');

const S = [];
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };
const r2 = (x) => +x.toFixed(2);

// ---------- elenco fixo ----------
const OP = (pos, giro, o = {}) => ({ id: 'op', preset: 'construtor', pos, giro, ...o }); // o trabalhador que joga as pedras e desce a câmera
const SERV = (pos, giro, o = {}) => ({ id: 'serv', preset: 'servente', pos, giro, ...o }); // colega com a pá
const HOM = (pos, giro, o = {}) => ({ id: 'hom', preset: 'homem', pos, giro, overrides: { hat: { type: 'hardhat', color: '#f2c94c' } }, ...o }); // terceiro colega
const ENG = (pos, giro, o = {}) => ({ id: 'eng', preset: 'engenheiro', pos, giro, ...o }); // responsável pela obra

const AMB = {
  dia: { fundo: 'campo', chao: 'terra', horario: 'dia' },
  tarde: { fundo: 'campo', chao: 'terra', horario: 'tarde' },
  nublado: { fundo: 'campo', chao: 'terra', horario: 'nublado' },
  chuva: { fundo: 'campo', chao: 'terra', horario: 'nublado', clima: 'chuva' },
};
const TAM = { poeira: 0.05, ar: 0.04, vapor: 0.06, fagulha: 0.04 };
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...(TAM[material] ? { tamanho: TAM[material] } : {}), ...extra });
const REC = (a, b) => ({ texto: '● REC', de: a, ate: b, estilo: 'rodape' });

// ---------- cenário fixo do terreno ----------
const entorno = () => [
  { id: 'arv1', asset: 'arvore_redonda', pos: [-12, 0, 8], params: { seed: 3 } },
  { id: 'arv2', asset: 'arvore_pinheiro', pos: [11, 0, 7] },
  { id: 'arv3', asset: 'arvore_redonda', variante: 'escura', pos: [14, 0, -9], params: { seed: 6 } },
  { id: 'arv4', asset: 'arvore_pinheiro', variante: 'alta', pos: [-15, 0, -12] },
  { id: 'cerca1', asset: 'cerca', pos: [-6, 0, 10], params: { length: 4 } },
  { id: 'cerca2', asset: 'cerca', pos: [-2, 0, 10], params: { length: 4 } },
  { id: 'barr', asset: 'barreira', pos: [4, 0, 10], params: { length: 3 } },
  { id: 'cone1', asset: 'cone', pos: [7, 0, 9.5] },
  { id: 'casa', asset: 'casa_obra', pos: [8, 0, -8], giro: -20, params: { progress: 0.08 } },
  { id: 'tij', asset: 'pilha_tijolos', pos: [5, 0, -3] },
  { id: 'cim', asset: 'saco_cimento', variante: 'muitos', pos: [6.5, 0, -2.5] },
];
const ferramentas = () => [
  { id: 'carr', asset: 'carrinho_mao', pos: [3.5, 0, 3], giro: 30 },
  { id: 'caixa', asset: 'caixa_madeira', pos: [-2.6, 0, 2.6], giro: 15 },
];
// o poço de pedra (no centro do terreno)
const PEDRAS = Array.from({ length: 12 }, (_, i) => i);
const poco = (o = {}) => [
  { id: 'pocoParede', asset: 'forma', params: { tipo: 'cilindro', tamanho: [2.6, 0.85, 2.6], cor: '#8a8178' }, pos: [0, 0, 0], ...(o.parede || {}) },
  { id: 'pocoBoca', asset: 'forma', params: { tipo: 'cilindro', tamanho: [1.95, 0.87, 1.95], cor: '#050506' }, pos: [0, 0, 0], ...(o.boca || {}) },
  ...PEDRAS.map((i) => {
    const a = (i / 12) * Math.PI * 2;
    return { id: `pedraBorda${i}`, asset: 'forma', params: { tipo: 'esfera', tamanho: [0.5, 0.32, 0.5], cor: i % 3 ? '#9b9184' : '#7d746a', apoiada: false }, pos: [r2(Math.sin(a) * 1.2), 0.86, r2(Math.cos(a) * 1.2)], ...(o.pedras ? o.pedras(i) : {}) };
  }),
];
// a corda saindo da mão do trabalhador e entrando no poço
const corda = (o = {}) => ({ id: 'corda', asset: 'tubo', pos: [0, 0, 0], params: { pontos: [[0, 1.15, 1.75], [0, 1.0, 0.4], [0, 0.9, 0], [0, -1, 0]], raio: 0.025, cor: '#d8c59a' }, ...o });
const tablet = (o = {}) => ({ id: 'tela', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.34, 0.24, 0.03], cor: '#9fd3ff', emissivo: true }, pos: [0.25, 1.22, 1.72], ...o });
// o poço por dentro (para a visão da câmera descendo): anéis de pedra cada vez mais escuros
const tons = ['#a39888', '#8f8576', '#7b7265', '#686054', '#554f45', '#443f37', '#36322c', '#2a2723', '#201e1b', '#181614', '#121110', '#0c0b0a'];
const dentroDoPoco = (o = {}) => {
  const objs = [];
  tons.forEach((cor, k) => {
    for (let i = 0; i < 10; i++) {
      const a = (i / 10) * 360 + (k % 2) * 18;
      const rad = (a * Math.PI) / 180;
      objs.push({ id: `anel${k}_${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.78, 0.8, 0.35], cor }, pos: [r2(Math.sin(rad) * 1.15), r2(11.2 - k * 0.82), r2(Math.cos(rad) * 1.15)], giro: r2(a), ...(o.anel ? o.anel(k, i) : {}) });
    }
  });
  objs.push({ id: 'fundoEscuro', asset: 'forma', params: { tipo: 'cilindro', tamanho: [2.2, 0.05, 2.2], cor: '#000000' }, pos: [0, 1.4, 0], ...(o.fundo || {}) });
  return objs;
};

// ======================= CENAS =======================
// 1  gancho: a pedra é jogada no poço
cena((a, b) => ({
  ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'point', de: a + 0.3, ate: a + 1.2, params: { dir: 'down' } }, { clip: 'crouch', de: a + 1.4, ate: b }] }),
    SERV([-1.9, 0, 1.4], 140), HOM([1.9, 0, 1.4], -140)],
  fluxos: [fl('pedra', { ancora: 'op', desloca: [0.2, 1.3, 0.5] }, [0, 0.6, 0], { taxa: 3, de: a + 0.4, ate: a + 1.4, tamanho: 0.2 })],
  camera: { tipo: 'travelling', de: { pos: [0, 5.2, -6.8], olha: [0, 0.9, 1] }, para: { pos: [0, 4.4, -5.8], olha: [0, 0.9, 1] }, fov: 50 },
  textos: [{ texto: 'O QUE VOLTOU DO POÇO?', de: 0.1, ate: b - 0.1, estilo: 'titulo' }],
}));
// 2  todos abandonam a obra (flash-forward)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco(), ...ferramentas()],
  personagens: [OP([0, 0, 2], 0, { movimentos: [{ de: a, ate: b, para: [-1, 13], clip: 'run' }] }),
    SERV([-1.6, 0, 1], 0, { movimentos: [{ de: a + 0.2, ate: b, para: [-4, 12], clip: 'run' }] }),
    HOM([1.6, 0, 1], 0, { movimentos: [{ de: a + 0.4, ate: b, para: [3, 12], clip: 'run' }] })],
  fluxos: [fl('poeira', { ancora: 'op', desloca: [0, 0.1, -0.4] }, null, { taxa: 10, tamanho: 0.08 })],
  camera: { tipo: 'fixa', pos: [0, 2.2, 18], olha: [0, 1, 3], fov: 46 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.08 }],
}));
// 3  a equipe chega ao terreno
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.dia,
  objetos: [...entorno(), { id: 'cam', asset: 'caminhao_cacamba', variante: 'amarelo', pos: [-20, 0, 6], giro: 90, movimentos: [{ de: a, ate: b, para: [-9, 6] }] }],
  personagens: [OP([9, 0, 7], -90, { movimentos: [{ de: a, ate: b, para: [3, 4], clip: 'walk' }] }),
    SERV([10, 0, 8.3], -90, { movimentos: [{ de: a + 0.3, ate: b, para: [4.5, 5.4], clip: 'walk' }] }),
    HOM([10.5, 0, 6], -90, { movimentos: [{ de: a + 0.5, ate: b, para: [5, 3], clip: 'walk' }] })],
  fluxos: [fl('poeira', { ancora: 'cam', desloca: [0, 0.3, -4.5] }, null, { taxa: 12 })],
  camera: { tipo: 'travelling', de: { pos: [-4, 3.4, 13], olha: [4, 0.9, 5] }, para: { pos: [-3, 3, 11.5], olha: [3.5, 0.9, 4.5] }, fov: 48 },
}));
// 4  preparando o terreno da casa
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...entorno().filter((o) => o.id !== 'casa'), { id: 'casa', asset: 'casa_obra', pos: [8, 0, -8], giro: -20, etapa: [[a, 0], [b, 0.1]] },
    { id: 'carr', asset: 'carrinho_mao', pos: [-2, 0, 2], giro: 90, movimentos: [{ de: a, ate: b, para: [3, 2] }] }],
  personagens: [SERV([-3, 0, 2], 90, { movimentos: [{ de: a, ate: b, para: [2, 2], clip: 'push' }] }),
    HOM([5, 0, -4], 160, { acoes: [{ clip: 'hammer', de: a, ate: b }] }),
    OP([2, 0, -1], -40, { acoes: [{ clip: 'dig', de: a, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'op', desloca: [0.4, 1, 0.6] }, [3.5, 0.3, 0.5], { taxa: 12, arco: 1.2 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'geral', angulo: 30, elevacao: 18, deriva: -15 },
}));
// 5  a escavadeira cava
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.dia,
  objetos: [...entorno(), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -3.5], params: { ciclo: 3, fase: -a } },
    { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -3.5], params: { raio: 2 }, etapa: [[a, 0.2], [b, 0.8]] }],
  personagens: [SERV([4, 0, 2], -30, { acoes: [{ clip: 'dig', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-5.2, 1, -3.5], null, { taxa: 14 }), fl('terra', [-4.6, 3.2, -3.5], [-5.2, 0.8, -3.5], { taxa: 35 })],
  camera: { tipo: 'enquadrar', alvo: 'esc', plano: 'geral', angulo: 35, elevacao: 14, deriva: -18 },
}));
// 6  uma estrutura de pedras escondida debaixo da terra
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...entorno(), ...poco({ boca: { aparece: r2(b - 1) }, pedras: (i) => ({ aparece: r2(a + 0.4 + i * 0.25) }) }),
    { id: 'cobre', asset: 'monte', params: { material: 'terra', raio: 2.2 }, pos: [0, 0, 0], etapa: [[a, 1], [b, 0.3]] },
    { id: 'esc', asset: 'escavadeira', pos: [-1, 0, -7.5], params: { ciclo: 3, fase: -a } }],
  fluxos: [fl('terra', [0, 1.5, 0], [0, 0, 2.5], { taxa: 30, dispersao: 1.2, espalha: 1.4 }), fl('poeira', [0, 0.5, 0.8], null, { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [3.5, 6, 6], olha: [0, 0.5, 0] }, para: { pos: [2.2, 3.4, 4.2], olha: [0, 0.6, 0] }, fov: 48 },
}));
// 7  eles limpam o local: um poço antigo
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...entorno(), ...poco(), { id: 'cobre', asset: 'monte', params: { material: 'terra', raio: 2.2 }, pos: [0, 0, 0], etapa: [[a, 0.3], [a + 1.6, 0]] }],
  personagens: [SERV([-1.9, 0, 1.2], 130, { acoes: [{ clip: 'dig', de: a, ate: b }] }), HOM([1.9, 0, 1.2], -130, { acoes: [{ clip: 'dig', de: a + 0.3, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'serv', desloca: [0.3, 1, 0.6] }, [-4, 0.3, 3], { taxa: 14, arco: 1.3 }), fl('poeira', [0, 0.4, 0], null, { taxa: 12, de: a, ate: a + 1.8 })],
  camera: { tipo: 'enquadrar', alvo: 'pocoParede', plano: 'medio', angulo: 0, elevacao: 25, deriva: 20 },
}));
// 8  um dos homens se aproxima e olha para dentro
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([2.5, 0, 5], 200, { movimentos: [{ de: a, ate: a + 2.2, para: [0, 2.1], clip: 'walk' }], viraPara: [{ em: a + 2.3, alvo: [0, 0] }], acoes: [{ clip: 'crouch', de: a + 2.4, ate: b }] }),
    SERV([-2.4, 0, 1.6], 120), HOM([2.4, 0, 1.2], -120)],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 6, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'medio', angulo: 35, elevacao: 12, deriva: -12 },
}));
// 9  não conseguiu ver o fundo... então joga uma pedra
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'crouch', de: a, ate: W.jogou1 - 0.6 }, { clip: 'point', de: W.jogou1 - 0.5, ate: b, params: { dir: 'down' } }] })],
  fluxos: [fl('pedra', { ancora: 'op', desloca: [0.2, 1.2, 0.5] }, [0, -0.5, 0], { taxa: 2, de: W.jogou1 - 0.3, ate: W.jogou1 + 0.3, tamanho: 0.2 })],
  camera: { tipo: 'travelling', de: { pos: [3.6, 2.5, 0.4], olha: [0.2, 0.8, 1.3] }, para: { pos: [3.1, 2.3, 0.6], olha: [0.1, 0.7, 1.2] }, fov: 46 },
}));
// 10  todos esperando o barulho da água
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] }),
    SERV([-2, 0, 1.3], 120, { acoes: [{ clip: 'look_around', de: a, ate: b - 1.5 }, { clip: 'think', de: b - 1.5, ate: b }] }),
    HOM([2, 0, 1.3], -120, { acoes: [{ clip: 'think', de: a + 0.4, ate: b }] })],
  fluxos: [fl('ar', [0, 1.2, 0], [0, 3, 0], { taxa: 4 })],
  camera: { tipo: 'fixa', pos: [0, 3.4, -5.5], olha: [0, 0.9, 1.2], fov: 46 },
}));
// 11  mas ouviram três batidas
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { viraPara: [{ em: a + 0.6, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 0.6, ate: b, expressao: 'surprised' }] }),
    SERV([-2, 0, 1.3], 120, { acoes: [{ clip: 'surprised', de: a + 0.9, ate: b }] }), HOM([2, 0, 1.3], -120, { acoes: [{ clip: 'surprised', de: a + 1.1, ate: b }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 10, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'medio', angulo: 0, elevacao: 10, aproxima: 0.85 },
}));
// 12  toc... toc... toc... (a boca do poço treme a cada batida)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco({ boca: { anim: { pulsa: 0.02 } } })],
  fluxos: W.toc1.map((t) => fl('poeira', [0, 0.9, 0], null, { taxa: 40, de: t, ate: t + 0.3, dispersao: 0.8 })),
  camera: { tipo: 'travelling', de: { pos: [0, 4, 1.2], olha: [0, 0, 0] }, para: { pos: [0, 2.6, 0.8], olha: [0, 0, 0] }, fov: 50 },
  efeitos: W.toc1.map((t) => ({ tipo: 'tremor', de: t, ate: t + 0.35, intensidade: 0.5 })),
}));
// 13  ele joga outra pedra
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'shrug', de: a, ate: W.jogou2 - 0.3 }, { clip: 'point', de: W.jogou2 - 0.2, ate: b, params: { dir: 'down' } }] }),
    SERV([-2, 0, 1.3], 120), HOM([2, 0, 1.3], -120, { acoes: [{ clip: 'shake_head', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [fl('pedra', { ancora: 'op', desloca: [0.2, 1.3, 0.5] }, [0, -0.5, 0], { taxa: 2, de: W.jogou2, ate: W.jogou2 + 0.6, tamanho: 0.2 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'geral', angulo: 150, elevacao: 18, deriva: -15 },
}));
// 14  alguma coisa bate na lateral do poço
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('fagulha', [0.4, 0.7, -0.4], null, { taxa: 50, de: W.bateu, ate: W.bateu + 0.5 }), fl('poeira', [0, 0.9, 0], null, { taxa: 20, de: W.bateu, ate: b, tamanho: 0.07 })],
  camera: { tipo: 'travelling', de: { pos: [0, 3.4, -1.8], olha: [0, 0.4, 0.2] }, para: { pos: [0, 2.8, -1.2], olha: [0, 0.4, 0.3] }, fov: 50 },
  efeitos: [{ tipo: 'tremor', de: W.bateu, ate: W.bateu + 0.4, intensidade: 0.4 }],
}));
// 15  e a pedra volta, caindo aos pés dele
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco(), { id: 'pedraVolta', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.22, 0.3], cor: '#8f8a83' }, pos: [0.3, 0, 2.6], aparece: r2(a + 1.1) }],
  personagens: [OP([0, 0, 2.1], 180, { viraPara: [{ em: a + 1.2, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 1.1, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('pedra', [0, 0.9, 0], [0.3, 0.1, 2.6], { taxa: 3, de: a + 0.2, ate: a + 0.6, arco: 2.4, tamanho: 0.22 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'medio', angulo: 20, elevacao: 22, aproxima: 0.85 },
  elementos: [{ tipo: 'icone', icone: 'exclamacao', ancora: 'op', alturaRel: 1.25, de: a + 1.2, ate: b, tamanho: 0.15, pulsa: true }],
}));
// 16  os outros começam a rir
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco(), { id: 'pedraVolta', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.22, 0.3], cor: '#8f8a83' }, pos: [0.3, 0, 2.6] }],
  personagens: [SERV([-2, 0, 1.3], 60, { acoes: [{ clip: 'cheer', de: a, ate: b, expressao: 'laugh' }] }), HOM([2, 0, 1.3], -60, { acoes: [{ clip: 'shrug', de: a, ate: b, expressao: 'laugh' }] }),
    OP([0, 0, 2.1], 0, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [fl('poeira', [0, 0.1, 3], null, { taxa: 6, tamanho: 0.06 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.2, 8.5], olha: [0, 1, 1.6] }, para: { pos: [0.6, 2.1, 7.5], olha: [0, 1, 1.6] }, fov: 46 },
}));
// 17  até que um deles percebe algo
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco(), { id: 'pedraVolta', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.22, 0.3], cor: '#8f8a83' }, pos: [0.3, 0, 2.6] }],
  personagens: [SERV([-1.6, 0, 2.2], 80, { movimentos: [{ de: a, ate: a + 1.2, para: [-0.4, 2.8], clip: 'walk' }], acoes: [{ clip: 'crouch', de: a + 1.3, ate: b, expressao: 'worried' }] }),
    HOM([2, 0, 1.3], -60, { acoes: [{ clip: 'nod', de: a, ate: b }] })],
  fluxos: [fl('poeira', [0.3, 0.05, 2.6], null, { taxa: 6, tamanho: 0.04 })],
  camera: { tipo: 'fixa', pos: [2.6, 1.8, 5.8], olha: [-0.3, 0.6, 2.6], fov: 44 },
}));
// 18  a pedra estava completamente seca
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.nublado,
  objetos: [...poco(), { id: 'pedraVolta', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.22, 0.3], cor: '#8f8a83' }, pos: [0.3, 0, 2.6], anim: { gira: 25, eixo: 'y' } }],
  personagens: [SERV([-0.4, 0, 2.8], 80, { acoes: [{ clip: 'crouch', de: a, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0.3, 0.15, 2.6], null, { taxa: 8, tamanho: 0.03, subida: 0.4 })],
  camera: { tipo: 'fixa', pos: [0.9, 0.9, 3.7], olha: [0.3, 0.1, 2.6], fov: 34 },
  elementos: [{ tipo: 'seta', direcao: 'baixo', ancora: 'pedraVolta', alturaRel: 2.4, tamanho: 0.12, pulsa: true, de: a + 0.3, ate: b }],
  textos: [{ texto: 'A PEDRA ESTAVA SECA', de: a + 0.2, ate: b - 0.1, estilo: 'destaque' }],
}));
// 19  mesmo assim, continuam investigando
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco(), { id: 'caixa', asset: 'caixa_madeira', pos: [5, 0, 4], movimentos: [{ de: a, ate: b, para: [1.6, 2.6] }] }],
  personagens: [HOM([5.4, 0, 4.6], -110, { movimentos: [{ de: a, ate: b, para: [2, 3.2], clip: 'carry' }] }),
    OP([0, 0, 2.1], 0, { viraPara: [{ em: a, alvo: 'hom' }], acoes: [{ clip: 'nod', de: a + 0.5, ate: b }] })],
  fluxos: [fl('poeira', { ancora: 'hom', desloca: [0, 0.1, -0.4] }, null, { taxa: 8, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'geral', angulo: 40, elevacao: 12, deriva: -14 },
}));
// 20  amarra uma pequena câmera na corda
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...poco(),
    { id: 'camerinha', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.22, 0.16, 0.26], cor: '#1d1f22' }, pos: [1.1, 0, 2.4], aparece: r2(a + 0.4) },
    { id: 'luzRec', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.05, 0.05, 0.05], cor: '#ff2d2d', emissivo: true, apoiada: false }, pos: [1.1, 0.1, 2.53], aparece: r2(a + 1), anim: { pulsa: 0.5 } },
    { id: 'rolo', asset: 'forma', params: { tipo: 'toro', tamanho: [0.5, 0.5, 0.12], cor: '#d8c59a', apoiada: false }, pos: [1.75, 0.26, 2.6], anim: { gira: 90, eixo: 'z' } }],
  personagens: [OP([0.9, 0, 3.3], 160, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [1.3, 0.1, 2.5], null, { taxa: 5, tamanho: 0.03 })],
  camera: { tipo: 'fixa', pos: [2.6, 1.4, 0.9], olha: [1.1, 0.4, 2.6], fov: 42 },
}));
// 21  e começa a descer o equipamento
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco(), corda({ anim: { oscila: { eixo: 'x', amp: 0.03, freq: 0.7 } } }), tablet(), { id: 'caixa', asset: 'caixa_madeira', pos: [1.6, 0, 2.6] }],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'carry', de: a, ate: b, params: { walking: 0 } }] }),
    SERV([-2, 0, 1.3], 120, { acoes: [{ clip: 'crouch', de: a, ate: b }] }), HOM([2, 0, 1.3], -120, { acoes: [{ clip: 'point', de: a, ate: b, params: { dir: 'down' } }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], [0, -1, 0], { taxa: 8, tamanho: 0.05 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'medio', angulo: 140, elevacao: 20, deriva: 15 },
}));
// 22  a imagem: paredes antigas, cada vez mais escuras (visão da câmera descendo)
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.nublado,
  objetos: [...dentroDoPoco({ fundo: { anim: { pulsa: 0.06 } } })],
  fluxos: [fl('poeira', [0, 10.6, 0.2], [0, 2, 0], { taxa: 14, tamanho: 0.03 }), fl('terra', [0.6, 10.8, 0.6], [0, 2, 0], { taxa: 10, tamanho: 0.04 })],
  efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.15 }],
  camera: { tipo: 'travelling', de: { pos: [0, 12.6, 0.35], olha: [0, 0, 0] }, para: { pos: [0, 8.2, 0.3], olha: [0, 0, 0] }, fov: 70 },
  textos: [REC(a, b)],
}));
// 23  as paredes parecem desaparecer
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco({ boca: { some: 9999 } }).filter((o) => o.id !== 'pocoBoca' && o.id !== 'pocoParede'),
    ...dentroDoPoco({ anel: (k) => ({ some: r2(W.desaparecer + (11 - k) * 0.12) }), fundo: { some: r2(W.desaparecer + 1.5) } })],
  fluxos: [fl('poeira', [0, 6, 0.2], [0, 1, 0], { taxa: 16, tamanho: 0.03 })],
  camera: { tipo: 'travelling', de: { pos: [0, 8.2, 0.3], olha: [0, 0, 0] }, para: { pos: [0, 9.5, 0.3], olha: [0, 0, 0] }, fov: 70 },
  textos: [REC(a, b)],
}));
// 24  uma imagem do próprio terreno, vista de cima
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco(), ...ferramentas(), { id: 'esc', asset: 'escavadeira', pos: [-6, 0, -5], params: { ciclo: 3, fase: -a } }],
  personagens: [OP([0, 0, 2.1], 180), SERV([-2, 0, 1.3], 120), HOM([2, 0, 1.3], -120)],
  fluxos: [fl('poeira', [-6, 0.5, -2], null, { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [0, 24, 1], olha: [0, 0, 0] }, para: { pos: [0, 18, 0.8], olha: [0, 0, 0] }, fov: 55 },
  textos: [REC(a, b)],
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.04 }],
}));
// 25  mas havia um detalhe impossível
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...poco(), corda(), tablet({ anim: { pulsa: 0.1 } })],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'carry', de: a, ate: b, params: { walking: 0 }, expressao: 'worried' }] })],
  fluxos: [fl('luz', [0.25, 1.3, 1.7], null, { taxa: 4, tamanho: 0.03 })],
  camera: { tipo: 'fixa', pos: [0.8, 2.15, 3.1], olha: [0.2, 1.1, 1.4], fov: 46 },
  elementos: [{ tipo: 'icone', icone: 'alerta', pos: [0.5, 0.3], de: a + 0.4, ate: b, tamanho: 0.15, pulsa: true }],
}));
// 26  na gravação, todos estavam dentro do poço olhando para a câmera
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.nublado,
  objetos: [...[0, 1].flatMap((k) => Array.from({ length: 14 }, (_, i) => {
    const ang = (i / 14) * 360 + k * 13; const rad = (ang * Math.PI) / 180;
    return { id: `muroPoco${k}_${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.95, 0.8, 0.4], cor: k ? '#4a443c' : '#5b544a' }, pos: [r2(Math.sin(rad) * 2.1), k * 0.82, r2(Math.cos(rad) * 2.1)], giro: r2(ang) };
  })), { id: 'chaoPoco', asset: 'forma', params: { tipo: 'cilindro', tamanho: [4.2, 0.03, 4.2], cor: '#151310' }, pos: [0, 0, 0], anim: { pulsa: 0.01 } }],
  personagens: [OP([0, 0, 0.8], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'idle', de: a, ate: b, expressao: 'neutral' }] }),
    SERV([-0.9, 0, -0.4], 0, { viraPara: [{ em: a + 0.4, alvo: 'camera' }] }), HOM([0.9, 0, -0.4], 0, { viraPara: [{ em: a + 0.8, alvo: 'camera' }], movimentos: [{ de: a, ate: b, para: [0.8, -0.2], clip: 'walk' }] })],
  fluxos: [fl('poeira', [0, 3, 0], [0, 0, 0], { taxa: 10, tamanho: 0.04 })],
  camera: { tipo: 'travelling', de: { pos: [0, 7.5, 3.8], olha: [0, 1, 0] }, para: { pos: [0, 6.2, 3], olha: [0, 1, 0] }, fov: 50 },
  textos: [REC(a, b)],
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.1 }],
}));
// 27  o homem que segurava o equipamento ficou paralisado
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...poco(), corda(), tablet({ anim: { pulsa: 0.1 } })],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'surprised', de: a + 0.2, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 6 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'close', angulo: 10, elevacao: 6, aproxima: 0.75 },
}));
// 28  ele olha para os colegas ao lado
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco(), corda(), tablet()],
  personagens: [OP([0, 0, 2.1], 180, { viraPara: [{ em: a + 0.2, alvo: 'serv' }, { em: a + 1.3, alvo: 'hom' }], acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] }),
    SERV([-1.6, 0, 2.3], 90, { acoes: [{ clip: 'shrug', de: a + 0.4, ate: b }] }), HOM([1.6, 0, 2.3], -90, { acoes: [{ clip: 'think', de: a + 0.4, ate: b }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 6, tamanho: 0.05 })],
  camera: { tipo: 'fixa', pos: [0, 2, 6.4], olha: [0, 1.3, 2.1], fov: 44 },
}));
// 29  todos ainda estavam na superfície
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...poco(), corda({ anim: { oscila: { eixo: 'x', amp: 0.05, freq: 0.8 } } }), tablet(), ...ferramentas()],
  personagens: [OP([0, 0, 2.1], 180), SERV([-1.6, 0, 2.3], 90, { acoes: [{ clip: 'look_around', de: a, ate: b }] }), HOM([1.6, 0, 2.3], -90, { acoes: [{ clip: 'look_around', de: a + 0.3, ate: b }] })],
  fluxos: [fl('ar', [-4, 1.5, 0], [4, 1.5, 0], { taxa: 4 }), fl('poeira', [0, 0.9, 0], null, { taxa: 8, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [-7, 9, 10], olha: [0, 0.8, 1] }, para: { pos: [-4, 7, 9], olha: [0, 0.8, 1] }, fov: 46 },
}));
// 30  a corda começa a se mexer sozinha... devagar
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...poco(), corda({ anim: { oscila: { eixo: 'x', amp: 0.18, freq: 1.4 } } }), tablet()],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'carry', de: a, ate: b, params: { walking: 0 }, expressao: 'worried' }] })],
  fluxos: [fl('poeira', [0, 0.9, 0.4], null, { taxa: 12, tamanho: 0.05 })],
  camera: { tipo: 'fixa', pos: [1.6, 1.6, -0.6], olha: [0, 1, 1.2], fov: 46 },
}));
// 31  alguma coisa puxa a câmera para baixo (ele é arrastado até a borda)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...entorno(), ...poco(), corda({ anim: { oscila: { eixo: 'x', amp: 0.08, freq: 3 } } }), tablet()],
  personagens: [OP([0, 0, 3.4], 180, { movimentos: [{ de: a, ate: b, para: [0, 2.1], clip: 'push' }], acoes: [{ clip: 'push', de: a, ate: b, expressao: 'angry' }] }),
    SERV([-2.2, 0, 3.2], 90, { acoes: [{ clip: 'surprised', de: a + 0.5, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'op', desloca: [0, 0.1, 0.3] }, null, { taxa: 10, tamanho: 0.06 }), fl('poeira', [0, 0.9, 0], null, { taxa: 14 })],
  camera: { tipo: 'fixa', pos: [4.6, 2.2, 5], olha: [-0.4, 0.9, 2.2], fov: 46 },
  efeitos: [{ tipo: 'tremor', de: a + 0.5, ate: b, intensidade: 0.25 }],
}));
// 32  ele tenta puxar de volta
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...poco(), corda({ anim: { oscila: { eixo: 'x', amp: 0.1, freq: 2.5 } } }), tablet()],
  personagens: [OP([0, 0, 2.1], 180, { movimentos: [{ de: a, ate: b, para: [0, 3], clip: 'walk' }], acoes: [{ clip: 'push', de: a, ate: b, expressao: 'angry' }] })],
  fluxos: [fl('terra', { ancora: 'op', desloca: [0, 0.1, -0.3] }, null, { taxa: 10, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'medio', angulo: 40, elevacao: 8, deriva: -12 },
}));
// 33  mas ouve uma voz saindo do equipamento
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...poco(), corda(), tablet({ anim: { pulsa: 0.25 } })],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'carry', de: a, ate: b, params: { walking: 0 }, expressao: 'surprised' }] })],
  fluxos: [{ material: 'eletricidade', caminho: [[0, 0.9, 0], [0, 1.0, 0.4], [0, 1.15, 1.75]], velocidade: 1.5, taxa: 12, tamanho: 0.035 }],
  camera: { tipo: 'fixa', pos: [1.5, 1.9, 3.3], olha: [0.2, 1.15, 1.5], fov: 42 },
}));
// 34  era a própria voz dele
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...poco(), corda(), tablet({ anim: { pulsa: 0.3 } })],
  personagens: [OP([0, 0, 2.1], 180, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: [{ material: 'eletricidade', caminho: [[0, 0.9, 0], [0, 1.0, 0.4], [0, 1.15, 1.75]], velocidade: 1.5, taxa: 12, tamanho: 0.035 }],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'close', angulo: 0, elevacao: 4, aproxima: 0.7 },
}));
// 35  "Não deixem o último descer."
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.chuva,
  objetos: [...poco({ boca: { anim: { pulsa: 0.03 } } }), tablet({ pos: [0, 0.95, 0.9], anim: { pulsa: 0.35 } })],
  fluxos: [{ material: 'eletricidade', caminho: [[0, 0.5, 0], [0, 0.9, 0.5], [0, 1, 0.9]], velocidade: 1.2, taxa: 16, tamanho: 0.035 }, fl('poeira', [0, 0.9, 0], null, { taxa: 12, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.4, 3.2], olha: [0, 0.6, 0] }, para: { pos: [0, 1.8, 2.2], olha: [0, 0.6, 0] }, fov: 46 },
  textos: [{ texto: 'NÃO DEIXEM O ÚLTIMO DESCER', de: W.voz, ate: b - 0.05, estilo: 'destaque' }],
  efeitos: [{ tipo: 'pretoebranco', de: W.voz, ate: b, zoom: 1.12 }],
}));
// 36  a câmera cai no fundo (a corda some poço abaixo)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...entorno(), ...poco(), corda({ some: W.caiu }), tablet({ some: W.caiu })],
  personagens: [OP([0, 0, 2.1], 180, { acoes: [{ clip: 'carry', de: a, ate: W.caiu, params: { walking: 0 } }, { clip: 'surprised', de: W.caiu, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 40, de: W.caiu, ate: b, dispersao: 0.8 })],
  camera: { tipo: 'enquadrar', alvo: 'op', plano: 'geral', angulo: 120, elevacao: 14, aproxima: 0.9 },
  efeitos: [{ tipo: 'tremor', de: W.caiu, ate: W.caiu + 0.6, intensidade: 0.6 }],
}));
// 37  abandonam tudo e vão embora
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.chuva,
  objetos: [...entorno(), ...poco(), ...ferramentas(), { id: 'cam', asset: 'caminhao_cacamba', variante: 'amarelo', pos: [-9, 0, 6], giro: 90, movimentos: [{ de: a + 0.8, ate: b, para: [-22, 6] }] }],
  personagens: [OP([0, 0, 2.1], 0, { movimentos: [{ de: a, ate: b, para: [-3, 9.5], clip: 'run' }] }),
    SERV([-1.6, 0, 2.3], 0, { movimentos: [{ de: a, ate: b, para: [-5, 9], clip: 'run' }] }), HOM([1.6, 0, 2.3], 0, { movimentos: [{ de: a + 0.2, ate: b, para: [-1, 10], clip: 'run' }] })],
  fluxos: [fl('poeira', { ancora: 'cam', desloca: [0, 0.3, -4.5] }, null, { taxa: 12 })],
  camera: { tipo: 'travelling', de: { pos: [6, 4, -6], olha: [-1, 1, 4] }, para: { pos: [4, 4.5, -8], olha: [-3, 1, 6] }, fov: 50 },
}));
// 38  na manhã seguinte, o responsável volta sozinho
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.dia,
  objetos: [...entorno(), ...ferramentas(), { id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0] }],
  personagens: [ENG([-3, 0, 11], 160, { movimentos: [{ de: a, ate: b, para: [-1.2, 4.5], clip: 'walk' }] })],
  fluxos: [fl('vapor', [0, 0.5, 0], null, { taxa: 4, tamanho: 0.08 })],
  camera: { tipo: 'travelling', de: { pos: [-8, 3, 16], olha: [-2, 1, 6] }, para: { pos: [-6, 2.6, 13], olha: [-1, 1, 3] }, fov: 48 },
}));
// 39  o poço está coberto por uma camada de terra
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...entorno(), ...ferramentas(), { id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0], etapa: [[a, 0.85], [b, 0.9]] }],
  personagens: [ENG([-1.2, 0, 4.5], 160, { acoes: [{ clip: 'read_clipboard', de: a, ate: b }] })],
  fluxos: [fl('poeira', [0, 0.6, 0], null, { taxa: 6, tamanho: 0.05 })],
  camera: { tipo: 'fixa', pos: [3, 3.2, 8.5], olha: [-0.5, 0.6, 2.8], fov: 48 },
}));
// 40  ele pensa que alguém fechou o buraco à noite
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.dia,
  objetos: [...entorno(), ...ferramentas(), { id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0], etapa: [[a, 0.9], [b, 0.9]] }],
  personagens: [ENG([-1.2, 0, 4.5], 0, { acoes: [{ clip: 'think', de: a, ate: b - 1 }, { clip: 'shrug', de: b - 1, ate: b }] })],
  fluxos: [fl('ar', [-4, 1, 2], [4, 1, 2], { taxa: 3 })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'medio', angulo: 0, elevacao: 8, aproxima: 0.85 },
}));
// 41  quando se aproxima, ouve batidas debaixo do chão
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [...entorno(), ...ferramentas(), { id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0], etapa: [[a, 0.9], [b, 0.9]] }],
  personagens: [ENG([-1.2, 0, 4.5], 170, { movimentos: [{ de: a, ate: a + 1.8, para: [-0.4, 2.4], clip: 'walk' }], acoes: [{ clip: 'crouch', de: a + 1.9, ate: b }] })],
  fluxos: [fl('poeira', [0, 0.8, 0], null, { taxa: 8, tamanho: 0.05 })],
  camera: { tipo: 'fixa', pos: [3.2, 2.2, 7.8], olha: [-0.6, 0.7, 2.8], fov: 48 },
}));
// 42  toc... toc... toc... (a terra pulsa a cada batida)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.nublado,
  objetos: [{ id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0], etapa: W.toc2.flatMap((t) => [[t - 0.01, 0.9], [t + 0.08, 1], [t + 0.35, 0.9]]) }],
  personagens: [ENG([-0.4, 0, 2.4], 170, { acoes: [{ clip: 'crouch', de: a, ate: b, expressao: 'worried' }] })],
  fluxos: W.toc2.map((t) => fl('terra', [0, 1, 0], null, { taxa: 30, de: t, ate: t + 0.25, dispersao: 0.6, tamanho: 0.06 })),
  camera: { tipo: 'fixa', pos: [1.6, 1.6, 5.4], olha: [-0.3, 0.7, 1.6], fov: 46 },
  efeitos: W.toc2.map((t) => ({ tipo: 'tremor', de: t, ate: t + 0.3, intensidade: 0.5 })),
}));
// 43  "Agora é sua vez." (a terra explode para cima)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.chuva,
  objetos: [...entorno(), ...ferramentas(), { id: 'tampa', asset: 'monte', params: { material: 'terra', raio: 1.8 }, pos: [0, 0, 0], etapa: [[W.sua - 0.2, 0.9], [W.sua + 0.4, 0.3]] }],
  personagens: [ENG([-0.4, 0, 2.4], 170, { movimentos: [{ de: W.sua, ate: b, para: [-1.5, 5.5], clip: 'run' }], acoes: [{ clip: 'surprised', de: a, ate: W.sua, expressao: 'surprised' }] })],
  fluxos: [fl('terra', [0, 0.6, 0], [0, 4, 0], { taxa: 60, de: W.sua - 0.1, ate: b, dispersao: 1.2, espalha: 3 }), fl('poeira', [0, 0.8, 0], null, { taxa: 30, de: W.sua - 0.1, ate: b })],
  camera: { tipo: 'enquadrar', alvo: 'tampa', plano: 'geral', angulo: 0, elevacao: 10, aproxima: 1.15 },
  efeitos: [{ tipo: 'tremor', de: W.sua - 0.1, ate: b, intensidade: 0.7 }, { tipo: 'pretoebranco', de: W.sua - 0.1, ate: b, zoom: 1.1 }],
}));
// 44  você teria coragem de olhar lá dentro?
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco()],
  personagens: [OP([0, 0, 2.3], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'point', de: a + 0.3, ate: b, params: { dir: 'down' } }] }),
    SERV([-1.7, 0, 2.2], 20, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'shake_head', de: a + 0.6, ate: b }] }),
    HOM([1.7, 0, 2.2], -20, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'shrug', de: a + 0.9, ate: b }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 6, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.4, 10.5], olha: [0, 1.1, 1.5] }, para: { pos: [0, 2.2, 9.6], olha: [0, 1.1, 1.5] }, fov: 50 },
  textos: [{ texto: 'VOCÊ OLHARIA LÁ DENTRO?', de: a + 0.2, ate: b, estilo: 'pergunta' }],
}));
// 45  ...comenta aí
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.tarde,
  objetos: [...entorno(), ...poco({ boca: { anim: { pulsa: 0.02 } } })],
  personagens: [OP([0, 0, 2.3], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'wave', de: a + 0.2, ate: b }] }),
    SERV([-1.7, 0, 2.2], 20, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'nod', de: a, ate: b }] }),
    HOM([1.7, 0, 2.2], -20, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'point', de: a + 0.4, ate: b, params: { dir: 'forward' } }] })],
  fluxos: [fl('poeira', [0, 0.9, 0], null, { taxa: 6, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.2, 9.6], olha: [0, 1.1, 1.5] }, para: { pos: [0, 3.6, 12], olha: [0, 0.6, 0] }, fov: 50 },
  textos: [{ texto: 'VOCÊ OLHARIA LÁ DENTRO?', de: a, ate: b - 0.1, estilo: 'pergunta' }],
}));

if (n !== M.length - 1) throw new Error(`Cenas (${n}) não batem com as marcas (${M.length - 1}).`);

const sb = {
  versao: 1,
  titulo: 'O Poço Que Devolvia Tudo',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: voz.audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.dia,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 1));

const frases = JSON.parse(fs.readFileSync(path.join(pasta, 'frases.json'), 'utf8'));
const linhas = S.map((c, i) => {
  const txt = palavras.filter((p) => p.inicio >= c.inicio - 0.01 && p.inicio < c.fim - 0.01).map((p) => p.palavra).join(' ');
  const mov = [...(c.objetos || []).filter((o) => o.movimentos || o.anim || o.etapa || o.aparece !== undefined || o.some !== undefined).map((o) => o.id).filter((id, k, arr) => arr.indexOf(id) === k && !/^(anel|pedraBorda|muroPoco)/.test(id)), ...(c.personagens || []).map((p) => `${p.id}:${[...(p.movimentos || []).map((m) => m.clip), ...(p.acoes || []).map((x) => x.clip)].join('/')}`)];
  const flu = (c.fluxos || []).map((f) => f.material).join(', ');
  return `| ${i + 1} | ${c.inicio.toFixed(1)}–${c.fim.toFixed(1)} | ${txt} | ${mov.join(', ')} | ${flu} | ${c.ambiente?.fundo || ''} / ${c.camera?.tipo || ''} ${c.camera?.plano || ''} |`;
});
fs.writeFileSync(path.join(pasta, 'plano-animacao.md'), `# Plano de animação — ${sb.titulo}\n\n${frases.length} frases, ${S.length} cenas, ${DUR}s.\n\n| Cena | Tempo | Narração | O que se move / transforma / quem age | O que flui | Cenário / câmera |\n|---|---|---|---|---|---|\n${linhas.join('\n')}\n`);
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s. plano-animacao.md gerado.`);
