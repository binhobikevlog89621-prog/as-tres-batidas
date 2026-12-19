// Storyboard de "A Construção Que Nunca Deveria Ter Sido Terminada", alinhado aos tempos REAIS da narração.
// Só usa assets, presets, animações, fluxos e efeitos do catálogo do kit (nada de código de render próprio).
// Rode: node projects/a-construcao/gerar-storyboard.mjs projects/a-construcao
// Lê: palavras.json, voz.json. Escreve: storyboard.json e plano-animacao.md

import fs from 'node:fs';
import path from 'node:path';

const pasta = path.resolve(process.argv[2] || 'projects/a-construcao');
const palavras = JSON.parse(fs.readFileSync(path.join(pasta, 'palavras.json'), 'utf8'));
const voz = JSON.parse(fs.readFileSync(path.join(pasta, 'voz.json'), 'utf8'));
const DUR = +(voz.duracao + 0.5).toFixed(2);

// ---------- âncoras: tempo real do início de cada trecho falado ----------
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

// ordem da narração (cada marca = início de uma cena)
const M = [
  0,
  T('e que alguém enterrou'),
  T('Tudo começou quando'),
  T('A obra parecia comum'),
  T('caminhões transportavam'),
  T('e os operários preparavam'),
  T('Até que a escavadeira'),
  T('Não era uma pedra'),
  T('porta metálica enterrada'),
  T('O engenheiro responsável'),
  T('Depois de removerem'),
  T('encontraram uma estrutura'),
  T('O mais estranho era'),
  T('Mesmo assustados'),
  T('Os dias passaram'),
  T('as paredes começaram'),
  T('Mas coisas inexplicáveis'),
  T('Todas as manhãs'),
  T('marcas nas paredes'),
  T('O engenheiro decidiu voltar'),
  T('e finalmente conseguiu'),
  T('Lá dentro havia'),
  T('com documentos espalhados'),
  T('Ele encontrou plantas'),
  T('Quando abriu uma delas'),
  T('O desenho mostrava'),
  T('Cada parede cada corredor'),
  T('Mas havia um detalhe'),
  T('A planta tinha'),
  T('No verso do documento'),
  T('Se vocês estão construindo'),
  T('significa que não conseguiram'),
  T('Naquele instante'),
  T('Era o som de máquinas'),
  T('Mas todos os trabalhadores'),
  T('Ele saiu correndo'),
  T('Uma das janelas'),
  T('E havia alguém parado'),
  T('O engenheiro pegou'),
  T('e percebeu que aquela'),
  T('Ela estava sendo reconstruída'),
  T('E agora a pergunta'),
  T('se você encontrasse'),
  T('Comenta sua resposta'),
  DUR,
];
// tempos de palavras específicas (para sincronizar golpes, aparições e efeitos)
cursor = 0;
const W = {
  atingiu: T('atingiu'),
  abrir: T('abrir a porta metálica'),
  gelar: T('sangue gelar'),
  andar: T('cada andar'),
  decadas: T('décadas atrás'),
  enterrado: T('aquilo enterrado'),
  barulho: T('um barulho'),
  vidro: T('atrás do vidro'),
};

const S = [];
let n = 0;
const cena = (c) => { const ini = M[n], fim = M[n + 1]; n++; S.push({ inicio: ini, fim, ...c(ini, fim) }); };
const r2 = (x) => +x.toFixed(2);
const meio = (a, b, f = 0.5) => r2(a + (b - a) * f);

// ---------- elenco (mesmo preset e aparência o vídeo inteiro) ----------
const ENG = (pos, giro, o = {}) => ({ id: 'eng', preset: 'engenheiro', pos, giro, ...o }); // engenheiro (prancheta)
const OP = (pos, giro, o = {}) => ({ id: 'op', preset: 'construtor', pos, giro, ...o }); // operário / mestre de obras
const SERV = (pos, giro, o = {}) => ({ id: 'serv', preset: 'servente', pos, giro, ...o }); // servente (pá)

// ---------- cenários reutilizados (mesma posição em todas as cenas = continuidade) ----------
const AMB = {
  obra: { fundo: 'cidade', chao: 'terra', horario: 'dia' },
  obraTarde: { fundo: 'cidade', chao: 'terra', horario: 'tarde' },
  obraNublada: { fundo: 'cidade', chao: 'terra', horario: 'nublado' },
  obraChuva: { fundo: 'cidade', chao: 'terra', horario: 'nublado', clima: 'chuva' },
  buraco: { fundo: 'cidade', chao: 'terra', horario: 'nublado', decoracao: false },
  sala: { fundo: 'interior', chao: 'concreto', horario: 'tarde', decoracao: false },
};
const PREDIO = [0, 0, -9];
const GUINDASTE = [15, 0, -12];
const entorno = () => [
  { id: 'arv1', asset: 'arvore_redonda', pos: [-17, 0, 4], params: { seed: 2 } },
  { id: 'arv2', asset: 'arvore_redonda', variante: 'escura', pos: [18, 0, 6], params: { seed: 4 } },
  { id: 'arv3', asset: 'arvore_pinheiro', pos: [-19, 0, -10] },
  { id: 'poste', asset: 'poste_luz', pos: [10, 0, 11] },
  { id: 'cerca1', asset: 'cerca', pos: [-8, 0, 12], params: { length: 4 } },
  { id: 'cerca2', asset: 'cerca', pos: [-4, 0, 12], params: { length: 4 } },
  { id: 'barr', asset: 'barreira', pos: [2, 0, 12], params: { length: 3 } },
  { id: 'cone1', asset: 'cone', pos: [5.5, 0, 11.5] },
  { id: 'cone2', asset: 'cone', pos: [7, 0, 11.5] },
];
const materiais = () => [
  { id: 'tij', asset: 'pilha_tijolos', pos: [8, 0, 3] },
  { id: 'tij2', asset: 'pilha_tijolos', variante: 'baixa', pos: [9.5, 0, 3.2] },
  { id: 'cim', asset: 'saco_cimento', variante: 'muitos', pos: [-9, 0, 3] },
];
const predio = (etapa, o = {}) => ({ id: 'predio', asset: 'predio_estrutura', pos: PREDIO, params: { floors: 8 }, etapa, ...o });
const guindaste = (ini, fim, de = 0.1, ate = 0.25) => ({ id: 'grua', asset: 'guindaste', pos: GUINDASTE, giro: -90, params: { height: 32, jib: 16 }, etapa: [[ini, de], [fim, ate]] });
const paredesTerreo = (ini, passo = 0.35) => [-6, -2, 2, 6].map((x, i) => ({ id: `par${i}`, asset: 'muro', variante: 'tijolo', pos: [x, 0, PREDIO[2] + 5.3], params: { length: 4, height: 2.9 }, aparece: r2(ini + i * passo) }));
// janela iluminada do último andar (forma emissiva) e a silhueta atrás do vidro
const JANELA = [3.8, 23.1, PREDIO[2] + 5.5];
const janela = (o = {}) => ({ id: 'janela', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.4, 1.9, 0.12], cor: '#ffb648', emissivo: true }, pos: JANELA, opacidade: 0.8, ...o });
const silhueta = (o = {}) => ({ id: 'vulto', asset: 'forma', params: { tipo: 'capsula', tamanho: [0.6, 1.7, 0.4], cor: '#000000' }, pos: [JANELA[0], JANELA[1] + 0.05, JANELA[2] + 0.5], ...o });

// buraco da obra: paredes de terra, moldura de concreto antigo e a porta metálica
const buraco = (o = {}) => [
  { id: 'paredeFundo', asset: 'forma', params: { tipo: 'caixa', tamanho: [16, 5.5, 1.5], cor: '#7a5230' }, pos: [0, 0, -3.2] },
  { id: 'paredeEsq', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.5, 5.5, 12], cor: '#6f4a2b' }, pos: [-7, 0, 2] },
  { id: 'paredeDir', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.5, 5.5, 12], cor: '#6f4a2b' }, pos: [7, 0, 2] },
  { id: 'pilarVelho1', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.6, 4.2, 0.6], cor: '#a39e90' }, pos: [-2.6, 0, -2.2] },
  { id: 'pilarVelho2', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.6, 4.2, 0.6], cor: '#a39e90' }, pos: [2.6, 0, -2.2] },
  { id: 'vigaVelha', asset: 'forma', params: { tipo: 'caixa', tamanho: [6.4, 0.6, 0.7], cor: '#9d9a8f' }, pos: [0, 4.0, -2.2] },
  { id: 'moldura', asset: 'forma', params: { tipo: 'caixa', tamanho: [3, 3.4, 0.3], cor: '#8f8b80' }, pos: [0, 0, -2.35] },
  { id: 'vao', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 2.8, 0.05], cor: '#0d0d10' }, pos: [0, 0.1, -2.17] },
  { id: 'porta', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 2.8, 0.14], cor: '#5b6672', brilho: true }, pos: [0, 0.1, -2.08], ...(o.porta || {}) },
  { id: 'roda', asset: 'forma', params: { tipo: 'toro', tamanho: [0.9, 0.9, 0.18], cor: '#3d454e', brilho: true, apoiada: false }, pos: [0, 1.6, -1.95], ...(o.roda || {}) },
  { id: 'lampiao', asset: 'forma', variante: 'lampada', params: { tipo: 'esfera', tamanho: [0.35, 0.35, 0.35], cor: '#ffe08a', emissivo: true, apoiada: false }, pos: [3.6, 3.6, -1.9], anim: { oscila: { eixo: 'x', amp: 0.08, freq: 0.6 } } },
  ...(o.semEscada ? [] : [{ id: 'escadaBuraco', asset: 'escada', variante: 'alta', pos: [-5.6, 0, 1], giro: 90 }]),
];
// a sala antiga (dentro da porta): paredes velhas, mesa, caixotes, lâmpada balançando e papéis no chão
const PAPEIS = [[-1.6, 0.6, 20], [-0.8, 1.4, -35], [0.4, 0.9, 60], [1.2, 1.8, -10], [-2.3, 1.9, 45], [2.1, 0.4, -50], [-0.2, 2.4, 15], [0.9, -0.3, 80]];
const sala = (o = {}) => [
  { id: 'paredeSala', asset: 'forma', params: { tipo: 'caixa', tamanho: [9, 3.6, 0.3], cor: '#8d877a' }, pos: [0, 0, -3.5] },
  { id: 'paredeSalaE', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3.6, 8], cor: '#857f72' }, pos: [-4.5, 0, 0.5] },
  { id: 'paredeSalaD', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 3.6, 8], cor: '#857f72' }, pos: [4.5, 0, 0.5] },
  { id: 'mesa', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.4, 0.9, 1.2], cor: '#6b4a2e' }, pos: [2, 0, -2.3] },
  { id: 'cx1', asset: 'caixa_madeira', pos: [-3.3, 0, -2.6] },
  { id: 'cx2', asset: 'caixa_madeira', variante: 'grande', pos: [-3.1, 0, -1.4], giro: 20 },
  { id: 'fio', asset: 'tubo', params: { pontos: [[0, 3.6, 0], [0, 2.9, 0]], raio: 0.02, cor: '#222' }, pos: [0, 0, -0.5] },
  { id: 'lampada', asset: 'forma', variante: 'lampada', params: { tipo: 'esfera', tamanho: [0.3, 0.3, 0.3], cor: '#ffe7a0', emissivo: true, apoiada: false }, pos: [0, 2.8, -0.5], anim: { oscila: { eixo: 'x', amp: 0.12, freq: 0.45 } } },
  ...PAPEIS.filter(([x, z]) => !o.livre || Math.hypot(x - 0.3, z - 0.6) > 1.1).map(([x, z, g], i) => ({ id: `papel${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.42, 0.012, 0.3], cor: i % 3 ? '#efe6cc' : '#d9cfb4' }, pos: [x, 0.01, z], giro: g, ...(o.voam && i % 2 ? { anim: { oscila: { eixo: 'y', amp: 0.05, freq: 1.2 } } } : {}) })),
  { id: 'rolo1', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.16, 0.9, 0.16], cor: '#2f5f9e' }, pos: [-1.2, 0.08, 1.1], anim: { giro: [[0, 90]], eixo: 'z' } },
  { id: 'rolo2', asset: 'forma', params: { tipo: 'cilindro', tamanho: [0.16, 0.9, 0.16], cor: '#35679f' }, pos: [1.6, 0.98, -2.1], anim: { giro: [[0, 90]], eixo: 'x' } },
];
// a planta azul aberta (folha + linhas brancas do desenho)
const planta = (pos, o = {}) => {
  const [x, y, z] = pos;
  const linha = (id, dx, dz, w, d) => ({ id, asset: 'forma', params: { tipo: 'caixa', tamanho: [w, 0.004, d], cor: '#eaf2ff' }, pos: [x + dx, y + 0.012, z + dz], ...(o.linhas || {}) });
  return [
    { id: 'planta', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.01, 0.95], cor: '#2f5f9e' }, pos: [x, y, z], ...(o.folha || {}) },
    linha('l1', 0, -0.3, 1.0, 0.02), linha('l2', 0, 0.3, 1.0, 0.02), linha('l3', -0.5, 0, 0.02, 0.62),
    linha('l4', 0.5, 0, 0.02, 0.62), linha('l5', 0, 0, 1.0, 0.015), linha('l6', -0.17, 0, 0.015, 0.62), linha('l7', 0.17, 0, 0.015, 0.62),
  ];
};
const talkCam = (de, ate) => ({ clip: 'talk', de, ate, fala: true, camada: 1, mascara: ['head', 'face', 'armL'] });
const fl = (material, origem, destino, extra = {}) => ({ material, origem, ...(destino ? { destino } : {}), ...extra });

// ======================= CENAS =======================
// 1  gancho: o prédio subindo + a pergunta na tela
cena((a, b) => ({
  ambiente: AMB.obraTarde,
  objetos: [...entorno(), predio([[a, 0.55], [b, 0.8]]), guindaste(a, b, 0.05, 0.2), { id: 'bet', asset: 'betoneira', pos: [-11, 0, -2], giro: 90 }],
  personagens: [ENG([2.5, 0, 7], 180, { viraPara: [{ em: a + 2.2, alvo: 'camera' }], acoes: [{ clip: 'look_around', de: a, ate: a + 2.2 }, { clip: 'surprised', de: a + 2.4, ate: b, expressao: 'worried' }] })],
  fluxos: [fl('concreto', { ancora: 'bet', desloca: [0, 1.7, -4.9] }, [-6.5, 3.2, -4], { taxa: 30, de: a, ate: b })],
  camera: { tipo: 'travelling', de: { pos: [8, 1.6, 17], olha: [0, 4, -6] }, para: { pos: [6, 3.5, 14], olha: [0, 14, -9] }, fov: 46 },
  textos: [{ texto: 'ESSE PRÉDIO JÁ EXISTIA?', de: 0.1, ate: b - 0.1, estilo: 'titulo' }],
}));
// 2  alguém enterrou tudo: a terra cai e cobre a porta
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.buraco,
  objetos: [...buraco(), { id: 'monteCobre', asset: 'monte', params: { material: 'terra', raio: 2.6 }, pos: [0, 0, -0.9], etapa: [[a, 0.1], [b, 1]] }],
  personagens: [SERV([-3.6, 0, 1.5], 40, { acoes: [{ clip: 'dig', de: a, ate: b }] })],
  fluxos: [fl('terra', [0, 5.6, -1], [0, 1.2, -1], { taxa: 70, dispersao: 1.4, espalha: 1.8 })],
  camera: { tipo: 'enquadrar', alvo: 'porta', plano: 'medio', angulo: 0, elevacao: 18, aproxima: 1.25 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.08 }],
}));
// 3  terreno abandonado: a equipe chega e a escavadeira entra
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.obra,
  objetos: [...entorno(), { id: 'arb1', asset: 'arbusto', pos: [-4, 0, -6] }, { id: 'arb2', asset: 'arbusto', variante: 'claro', pos: [5, 0, -9] }, { id: 'arb3', asset: 'arbusto', pos: [1, 0, -13] },
    { id: 'esc', asset: 'escavadeira', pos: [-14, 0, -2], giro: 90, params: { fase: -a }, movimentos: [{ de: a, ate: b, para: [-4, -3] }] }],
  personagens: [
    ENG([7, 0, 13], 0, { movimentos: [{ de: a, ate: b - 0.8, para: [4, 6], clip: 'walk' }] }),
    OP([8.5, 0, 14], 0, { movimentos: [{ de: a + 0.3, ate: b - 0.5, para: [6, 7], clip: 'walk' }] }),
    SERV([10, 0, 13.5], 0, { movimentos: [{ de: a + 0.5, ate: b, para: [8, 6.5], clip: 'walk' }] }),
  ],
  fluxos: [fl('poeira', { ancora: 'esc', desloca: [0, 0.3, -4] }, null, { taxa: 14 })],
  camera: { tipo: 'travelling', de: { pos: [16, 9, 22], olha: [0, 0, -2] }, para: { pos: [12, 6, 18], olha: [0, 0, -2] }, fov: 44 },
}));
// 4  a escavadeira remove a terra (monte crescendo)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obra,
  objetos: [...entorno(), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -4], params: { ciclo: 3, fase: -a } },
    { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -4], params: { raio: 2 }, etapa: [[a, 0.2], [b, 0.75]] }],
  personagens: [SERV([4.5, 0, 1], -20, { acoes: [{ clip: 'dig', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-5.2, 1, -4], null, { taxa: 16 }), fl('terra', [-4.6, 3.2, -4], [-5.2, 0.8, -4], { taxa: 40, dispersao: 0.6 })],
  camera: { tipo: 'enquadrar', alvo: 'esc', plano: 'geral', angulo: 35, elevacao: 16, deriva: -18 },
}));
// 5  caminhões levam o entulho
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obra,
  objetos: [...entorno(), { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -4], params: { raio: 2 }, etapa: [[a, 0.75], [b, 0.5]] },
    { id: 'esc', asset: 'escavadeira', pos: [0, 0, -4], params: { ciclo: 3, fase: -a } },
    { id: 'cam1', asset: 'caminhao_cacamba', variante: 'amarelo', pos: [-9, 0, 2], giro: 90, movimentos: [{ de: a, ate: b, para: [-26, 2] }] },
    { id: 'cam2', asset: 'caminhao_cacamba', variante: 'azul', pos: [-20, 0, 6.5], giro: -90, movimentos: [{ de: a, ate: b, para: [-10, 6.5] }] }],
  personagens: [OP([-3, 0, 7], 90, { viraPara: [{ em: a, alvo: 'cam1' }], acoes: [{ clip: 'point', de: a + 0.3, ate: b, params: { dir: 'forward' } }] })],
  fluxos: [fl('poeira', { ancora: 'cam1', desloca: [0, 0.3, -4.5] }, null, { taxa: 18 }), fl('poeira', { ancora: 'cam2', desloca: [0, 0.3, -4.5] }, null, { taxa: 12 })],
  camera: { tipo: 'travelling', de: { pos: [-6, 7, 22], olha: [-12, 1, 3] }, para: { pos: [-10, 6, 20], olha: [-16, 1, 3] }, fov: 50 },
}));
// 6  operários preparam as fundações: sapatas aparecendo, carrinho e massa
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obra,
  objetos: [...entorno(), ...materiais(),
    ...[-6, -2, 2, 6].map((x, i) => ({ id: `sap${i}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.5, 1.4], cor: '#b9b9b4' }, pos: [x, 0, -4], aparece: r2(a + 0.4 + i * 0.9) })),
    { id: 'mix', asset: 'misturador', variante: 'concreto', pos: [-9, 0, -0.5] },
    { id: 'carr', asset: 'carrinho_mao', pos: [3, 0, 3.5], giro: -90, movimentos: [{ de: a, ate: b, para: [-3, 3.5] }] }],
  personagens: [
    OP([-4, 0, -2.4], 0, { acoes: [{ clip: 'hammer', de: a, ate: b }] }),
    SERV([4.4, 0, 3.5], -90, { movimentos: [{ de: a, ate: b, para: [-1.6, 3.5], clip: 'push' }] }),
    ENG([5, 0, -1], -40, { acoes: [{ clip: 'read_clipboard', de: a, ate: b }] }),
  ],
  fluxos: [fl('concreto', [-9, 2.6, -0.5], [-6, 0.5, -4], { taxa: 22, de: a + 0.5, ate: b })],
  camera: { tipo: 'travelling', de: { pos: [2, 4.5, 9], olha: [-1, 0.6, -1.5] }, para: { pos: [-1, 4, 8.5], olha: [-2, 0.6, -2] }, fov: 56 },
}));
// 7  a escavadeira bate em alguma coisa
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [...entorno(), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -4], params: { ciclo: 3, fase: -a } },
    { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -4], params: { raio: 2 }, etapa: [[a, 0.6], [b, 0.7]] }],
  personagens: [SERV([4, 0, 2], -30, { viraPara: [{ em: W.atingiu, alvo: 'esc' }], acoes: [{ clip: 'dig', de: a, ate: W.atingiu }, { clip: 'surprised', de: W.atingiu, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('fagulha', [0, 0.4, 0.8], null, { taxa: 60, de: W.atingiu, ate: W.atingiu + 0.9 }), fl('poeira', [0, 0.3, 0.8], null, { taxa: 30, de: W.atingiu, ate: b })],
  camera: { tipo: 'enquadrar', alvo: 'esc', plano: 'medio', angulo: 50, elevacao: 10, aproxima: 0.85 },
  elementos: [{ tipo: 'icone', icone: 'exclamacao', ancora: 'serv', alturaRel: 1.25, de: W.atingiu, ate: b, tamanho: 0.16, pulsa: true }],
  efeitos: [{ tipo: 'tremor', de: W.atingiu, ate: W.atingiu + 0.6, intensidade: 0.6 }],
}));
// 8  não era uma pedra: a terra escorre e revela metal
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.buraco,
  objetos: [...buraco(), { id: 'pedra', asset: 'monte', params: { material: 'pedra', raio: 0.9 }, pos: [2.6, 0, 1.2], etapa: [[a, 0.6], [b, 0.3]] },
    { id: 'cobertura', asset: 'monte', params: { material: 'terra', raio: 2.6 }, pos: [0, 0, -0.9], etapa: [[a, 1], [b, 0.15]] }],
  personagens: [SERV([-2.4, 0, 1.8], 30, { acoes: [{ clip: 'dig', de: a, ate: b }] })],
  fluxos: [fl('terra', [0, 3, -1.2], [0, 0, 0.8], { taxa: 50, dispersao: 1.2, espalha: 1.5 })],
  camera: { tipo: 'enquadrar', alvo: 'porta', plano: 'medio', angulo: 10, elevacao: 12, aproxima: 0.85 },
  elementos: [{ tipo: 'icone', icone: 'x', ancora: 'pedra', alturaRel: 1.6, de: a + 0.2, ate: b, tamanho: 0.16 }],
}));
// 9  porta metálica vários metros abaixo do solo (terreno em corte)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [{ id: 'corte', asset: 'corte_terreno', pos: [0, 0, 0], escala: 2.2, etapa: [[a, 0.4], [b, 1]] },
    { id: 'portaCorte', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 1.9, 0.12], cor: '#5b6672', brilho: true }, pos: [0, 0.35, 6.66], aparece: a + 0.6 },
    { id: 'rodaCorte', asset: 'forma', params: { tipo: 'toro', tamanho: [0.6, 0.6, 0.12], cor: '#3d454e', brilho: true, apoiada: false }, pos: [0, 1.35, 6.74], aparece: a + 0.6, anim: { gira: 40, eixo: 'z' } },
    { id: 'esc', asset: 'escavadeira', pos: [-3, 5.28, -2], params: { ciclo: 3, fase: -a } }],
  fluxos: [fl('terra', [-3, 6.8, 1.6], [-7, 5.3, -2], { taxa: 30 }), fl('poeira', [-3, 5.4, 1.4], null, { taxa: 10 })],
  camera: { tipo: 'travelling', de: { pos: [7, 9, 22], olha: [0, 4, 0] }, para: { pos: [3, 2.4, 15], olha: [0, 1.4, 6.6] }, fov: 40 },
  elementos: [{ tipo: 'seta', direcao: 'baixo', ancora: 'portaCorte', alturaRel: 1.9, tamanho: 0.14, pulsa: true, de: a + 0.8, ate: b }],
  textos: [{ texto: 'UMA PORTA ENTERRADA', de: a + 0.6, ate: b - 0.1, estilo: 'destaque' }],
}));
// 10  o engenheiro decide investigar
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), { id: 'esc', asset: 'escavadeira', pos: [0, 0, -4], params: { ciclo: 3, fase: -a } },
    { id: 'monte', asset: 'monte', variante: 'terra', pos: [-5.2, 0, -4], params: { raio: 2 }, etapa: [[a, 0.7], [b, 0.8]] }],
  personagens: [
    ENG([6, 0, 7], -120, { movimentos: [{ de: a, ate: a + 2, para: [3.5, 4], clip: 'walk' }], viraPara: [{ em: a + 2.1, alvo: 'esc' }], acoes: [{ clip: 'read_clipboard', de: a + 2.1, ate: b - 0.6 }, { clip: 'point', de: b - 0.6, ate: b, params: { dir: 'forward' } }] }),
    OP([1, 0, 5], 160, { acoes: [{ clip: 'nod', de: a + 1, ate: b }] }),
  ],
  fluxos: [fl('poeira', [-5.2, 1, -4], null, { taxa: 10 })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'medio', angulo: 30, elevacao: 8, deriva: -15 },
}));
// 11  removem a terra ao redor
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.buraco,
  objetos: [...buraco(), { id: 'cobertura', asset: 'monte', params: { material: 'terra', raio: 2.6 }, pos: [0, 0, -0.9], etapa: [[a, 0.35], [b, 0]] },
    { id: 'monteLado', asset: 'monte', variante: 'terra', pos: [4.6, 0, 2.5], params: { raio: 1.3 }, etapa: [[a, 0.2], [b, 0.8]] }],
  personagens: [SERV([-1.3, 0, 1.4], 30, { acoes: [{ clip: 'dig', de: a, ate: b }] }), OP([1.4, 0, 1.7], -30, { acoes: [{ clip: 'dig', de: a + 0.3, ate: b }] })],
  fluxos: [fl('terra', { ancora: 'serv', desloca: [0.4, 1, 0.6] }, [4.6, 1, 2.5], { taxa: 22, arco: 1.4 }), fl('terra', { ancora: 'op', desloca: [0.4, 1, 0.6] }, [4.6, 1, 2.5], { taxa: 22, arco: 1.4 })],
  camera: { tipo: 'travelling', de: { pos: [0, 6, 12], olha: [0, 1.2, -0.5] }, para: { pos: [1.2, 4.2, 10], olha: [0, 1.3, -0.8] }, fov: 50 },
}));
// 12  uma estrutura subterrânea antiga
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.buraco,
  objetos: [...buraco()],
  personagens: [ENG([-1.6, 0, 2.2], 200, { acoes: [{ clip: 'crouch', de: a + 0.5, ate: b - 1.5 }, { clip: 'look_around', de: b - 1.5, ate: b }] })],
  fluxos: [fl('poeira', [0, 4.3, -2.1], [0, 0, -1.4], { taxa: 26, dispersao: 2.6 }), fl('terra', [-2.6, 4.5, -2.1], [-2.6, 0, -1.6], { taxa: 12 })],
  camera: { tipo: 'travelling', de: { pos: [-4, 7, 9], olha: [0, 2.5, -2] }, para: { pos: [-2.5, 2.2, 5.6], olha: [0, 2, -2.2] }, fov: 44 },
}));
// 13  nenhum registro em nenhum documento
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [...entorno(), { id: 'mesaObra', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 0.95, 1.1], cor: '#a9743f' }, pos: [0, 0, 0.3] },
    ...planta([0, 0.96, 0.3], { folha: { anim: { oscila: { eixo: 'y', amp: 0.015, freq: 1.5 } } } }),
    { id: 'folha2', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.42, 0.012, 0.3], cor: '#efe6cc' }, pos: [0.8, 1.2, 0.2], anim: { gira: 220, eixo: 'y', oscila: { eixo: 'y', amp: 0.12, freq: 0.8 } } }],
  personagens: [ENG([0, 0, 1.6], 0, { acoes: [{ clip: 'read_clipboard', de: a, ate: a + 2.5 }, { clip: 'shake_head', de: a + 2.6, ate: b, expressao: 'worried' }] }),
    OP([1.7, 0, 2], -30, { acoes: [{ clip: 'shrug', de: a + 1, ate: b }] })],
  fluxos: [fl('poeira', [-2, 0.4, 1], null, { taxa: 8, vento: [1.2, 0], tamanho: 0.08 })],
  camera: { tipo: 'fixa', pos: [0.6, 2.6, 7.5], olha: [0.5, 1.2, 1], fov: 44 },
  elementos: [{ tipo: 'icone', icone: 'x', ancora: 'mesaObra', alturaRel: 2.4, dx: 0.22, de: a + 2.6, ate: b, tamanho: 0.15 }],
  textos: [{ texto: 'NENHUM REGISTRO', de: a + 0.3, ate: b - 0.1, estilo: 'destaque' }],
}));
// 14  ordens para continuar a construção
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), ...materiais(), { id: 'bet', asset: 'betoneira', variante: 'azul', pos: [-20, 0, 6], giro: 90, movimentos: [{ de: a, ate: b, para: [-9, 6] }] }],
  personagens: [
    ENG([0, 0, 3], 0, { viraPara: [{ em: a, alvo: 'op' }], acoes: [{ clip: 'point', de: a + 0.3, ate: b - 1, params: { dir: 'forward' }, expressao: 'angry' }] }),
    OP([1.5, 0, 4.4], 120, { acoes: [{ clip: 'shrug', de: a, ate: a + 2, expressao: 'worried' }], movimentos: [{ de: a + 2.2, ate: b, para: [4, 1], clip: 'walk' }] }),
    SERV([-1.5, 0, 4.4], 220, { acoes: [{ clip: 'shake_head', de: a, ate: a + 2, expressao: 'worried' }], movimentos: [{ de: a + 2.2, ate: b, para: [-4, 1], clip: 'walk' }] }),
  ],
  fluxos: [fl('fumaca', { ancora: 'bet', desloca: [0.9, 3, 3.6] }, null, { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.8, 11.5], olha: [0, 1.2, 3.5] }, para: { pos: [0.8, 3.2, 12.5], olha: [0, 1.2, 3] }, fov: 52 },
}));
// 15  os dias passam: pilares e lajes sobem (time-lapse)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obra,
  objetos: [...entorno(), ...materiais(), predio([[a, 0.02], [b, 0.4]]), guindaste(a, b, 0, 0.35),
    { id: 'bet', asset: 'betoneira', variante: 'azul', pos: [-12, 0, -3], giro: 90 }],
  personagens: [OP([5, 0, 1], -30, { acoes: [{ clip: 'hammer', de: a, ate: b }] })],
  fluxos: [fl('concreto', { ancora: 'bet', desloca: [0, 1.7, -4.9] }, [-6.5, 2, -5], { taxa: 32 })],
  camera: { tipo: 'travelling', de: { pos: [20, 6, 20], olha: [0, 5, -9] }, para: { pos: [16, 10, 18], olha: [0, 8, -9] }, fov: 50 },
}));
// 16  as paredes tomam forma e o prédio cresce
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obra,
  objetos: [...entorno(), ...materiais(), predio([[a, 0.4], [b, 0.7]]), guindaste(a, b, 0.35, 0.55), ...paredesTerreo(a + 0.3, 0.6)],
  personagens: [
    SERV([9, 0, 4], 90, { movimentos: [{ de: a, ate: b, para: [3, 0], clip: 'carry' }] }),
    OP([-3, 0, -2.6], 0, { acoes: [{ clip: 'hammer', de: a, ate: b }] }),
  ],
  fluxos: [fl('poeira', [-3, 0.4, -3.3], null, { taxa: 10 })],
  camera: { tipo: 'travelling', de: { pos: [-6, 1.6, 12], olha: [0, 4, -8] }, para: { pos: [-9, 2, 16], olha: [0, 12, -9] }, fov: 52 },
}));
// 17  coisas inexplicáveis começam a acontecer
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.obraChuva,
  objetos: [...entorno(), ...materiais(), predio([[a, 0.7], [b, 0.7]]), guindaste(a, b, 0.55, 0.8), ...paredesTerreo(a - 10),
    { id: 'lamp', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.3, 0.3, 0.3], cor: '#ffe08a', emissivo: true, apoiada: false }, pos: [4, 3, -3.5], anim: { pulsa: 0.6, oscila: { eixo: 'x', amp: 0.4, freq: 0.9 } } }],
  personagens: [SERV([2, 0, 3], 0, { acoes: [{ clip: 'look_around', de: a, ate: b - 1.2, expressao: 'worried' }, { clip: 'surprised', de: b - 1.2, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [-1, 0.3, -1.5], null, { taxa: 14, vento: [1.5, 0], dispersao: 3, tamanho: 0.1 })],
  camera: { tipo: 'enquadrar', alvo: 'serv', plano: 'medio', angulo: 15, elevacao: 6, aproxima: 0.8 },
}));
// 18  todas as manhãs os trabalhadores chegam
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obra,
  objetos: [...entorno(), ...materiais(), predio([[a, 0.75], [b, 0.75]]), guindaste(a, b, 0.8, 0.85), ...paredesTerreo(a - 10)],
  personagens: [
    OP([-2, 0, 11], 180, { movimentos: [{ de: a, ate: b, para: [-2, 0], clip: 'walk' }] }),
    SERV([1, 0, 12], 180, { movimentos: [{ de: a + 0.3, ate: b, para: [1.5, 1.2], clip: 'carry' }] }),
  ],
  fluxos: [fl('vapor', [-9, 1.1, 3], null, { taxa: 6 })],
  camera: { tipo: 'travelling', de: { pos: [-5, 2.4, 19], olha: [0, 1.8, -4] }, para: { pos: [-4, 2, 14], olha: [0, 1.8, -4] }, fov: 46 },
}));
// 19  marcas nas paredes (arranhões aparecendo)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), predio([[a, 0.75], [b, 0.75]]), ...paredesTerreo(a - 10),
    ...[0, 1, 2, 3].map((k) => ({ id: `marca${k}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 1.3, 0.03], cor: '#2a1d14' }, pos: [-2.6 + k * 0.32, 0.6 + k * 0.05, PREDIO[2] + 5.47], aparece: r2(a + 0.3 + k * 0.35), anim: { giro: [[0, 0]], escala: [[a, 1], [b, 1.15]] } })),
    ...[0, 1, 2].map((k) => ({ id: `marcaB${k}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.08, 1.0, 0.03], cor: '#2a1d14' }, pos: [1.8 + k * 0.32, 1.0, PREDIO[2] + 5.47], aparece: r2(a + 1.8 + k * 0.3) }))],
  personagens: [OP([-0.4, 0, -1.2], 0, { viraPara: [{ em: a + 0.2, alvo: [-2, -4] }], acoes: [{ clip: 'surprised', de: a + 0.4, ate: b, expressao: 'surprised' }] }),
    SERV([2.4, 0, -0.5], -30, { acoes: [{ clip: 'point', de: a + 0.4, ate: b, params: { dir: 'forward' }, expressao: 'worried' }] })],
  fluxos: [fl('poeira', [-3.5, 0.1, -2.6], null, { taxa: 6, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'par1', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 0.85 },
  elementos: [{ tipo: 'icone', icone: 'alerta', pos: [0.5, 0.3], de: a + 0.6, ate: b, tamanho: 0.16, pulsa: true }],
  efeitos: [{ tipo: 'pretoebranco', de: a + 0.4, ate: b, zoom: 1.08 }],
}));
// 20  o engenheiro volta à estrutura subterrânea
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.buraco,
  objetos: [...buraco()],
  personagens: [ENG([-4.4, 0, 5], 160, { movimentos: [{ de: a, ate: b, para: [-0.8, 0.4], clip: 'walk' }] })],
  fluxos: [fl('poeira', [0, 4.5, -2.1], [0, 0, -1.4], { taxa: 16, dispersao: 2.4 })],
  camera: { tipo: 'travelling', de: { pos: [-6, 5, 10], olha: [-3, 1.4, 3] }, para: { pos: [-3, 2.4, 7], olha: [-0.5, 1.4, -1] }, fov: 46 },
}));
// 21  e consegue abrir a porta metálica (a fechada some, a aberta aparece girada na dobradiça)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.buraco,
  objetos: [...buraco({
    porta: { some: r2(W.abrir + 0.9) },
    roda: { anim: { gira: 160, eixo: 'z' }, some: r2(W.abrir + 0.9) },
  }),
    { id: 'portaAberta', asset: 'forma', params: { tipo: 'caixa', tamanho: [2.2, 2.8, 0.14], cor: '#5b6672', brilho: true }, pos: [-2.0, 0.1, -1.1], giro: 80, aparece: r2(W.abrir + 0.9) }],
  personagens: [ENG([0.3, 0, 0.2], 180, { acoes: [{ clip: 'push', de: a, ate: W.abrir + 0.9 }, { clip: 'surprised', de: W.abrir + 0.9, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 1.3, -1.9], null, { taxa: 40, de: W.abrir + 0.6, ate: b, dispersao: 1.2 })],
  camera: { tipo: 'enquadrar', alvo: 'moldura', plano: 'medio', angulo: 25, elevacao: 6, aproxima: 0.9 },
  efeitos: [{ tipo: 'tremor', de: W.abrir + 0.8, ate: W.abrir + 1.3, intensidade: 0.35 }],
}));
// 22  a sala antiga coberta de poeira
cena((a, b) => ({
  transicao: 'fade', ambiente: AMB.sala,
  objetos: [...sala()],
  personagens: [ENG([0, 0, 3.5], 180, { movimentos: [{ de: a, ate: b - 0.6, para: [0, 1.2], clip: 'walk' }], acoes: [{ clip: 'look_around', de: b - 0.6, ate: b }] })],
  fluxos: [fl('poeira', [0, 2.6, -0.5], [0, 0, -0.5], { taxa: 35, dispersao: 3.5 })],
  camera: { tipo: 'travelling', de: { pos: [0, 1.7, 6.5], olha: [0, 1.4, -2] }, para: { pos: [0.5, 2, 4.2], olha: [0, 1, -2] }, fov: 52 },
}));
// 23  documentos espalhados pelo chão (vista de cima)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ voam: true })],
  personagens: [ENG([0.5, 0, 2.2], 200, { acoes: [{ clip: 'crouch', de: a + 0.3, ate: b }] })],
  fluxos: [fl('ar', [-3, 0.3, 1], [3, 0.3, 1], { taxa: 10 }), fl('poeira', [0, 0.2, 1], null, { taxa: 10, dispersao: 2.5, tamanho: 0.06 })],
  camera: { tipo: 'travelling', de: { pos: [0, 5.5, 4.5], olha: [0, 0, 0.8] }, para: { pos: [1, 4.8, 4], olha: [0.2, 0, 0.8] }, fov: 50 },
}));
// 24  plantas arquitetônicas: a folha azul se abre
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }), ...planta([0.3, 0.012, 0.6], { folha: { anim: { escala: [[a, 0.1], [a + 1.6, 1]] } }, linhas: { aparece: r2(a + 1.6) } })],
  personagens: [ENG([0.3, 0, 1.9], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-3, 0.1, -2.2], null, { taxa: 10, tamanho: 0.05 })],
  camera: { tipo: 'enquadrar', alvo: 'planta', plano: 'close', angulo: 0, elevacao: 55, aproxima: 0.9 },
}));
// 25  o sangue gela
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }), ...planta([0.3, 0.012, 0.6])],
  personagens: [ENG([0.3, 0, 1.9], 180, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'crouch', de: a, ate: W.gelar - 0.3 }, { clip: 'surprised', de: W.gelar - 0.3, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 2.6, -0.5], [0, 0, -0.5], { taxa: 20, dispersao: 3 })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'close', angulo: 10, elevacao: 5, aproxima: 0.75 },
  efeitos: [{ tipo: 'pretoebranco', de: W.gelar - 0.2, ate: b, zoom: 1.12 }],
}));
// 26  o desenho mostra exatamente o prédio (maquete azul subindo do papel)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.sala,
  objetos: [...sala(), ...planta([2, 0.92, -2.3]),
    { id: 'maquete', asset: 'predio_estrutura', pos: [2, 0.93, -2.3], escala: 0.06, opacidade: 0.75, params: { floors: 8, concrete: '#9cc4ff' }, etapa: [[a, 0], [b - 0.3, 1]] }],
  personagens: [ENG([0.6, 0, -1.2], -60, { acoes: [{ clip: 'point', de: a + 0.3, ate: b, params: { dir: 'forward' } }] })],
  fluxos: [fl('luz', [2, 0.95, -2.3], null, { taxa: 5, dispersao: 0.5, tamanho: 0.04 })],
  camera: { tipo: 'travelling', de: { pos: [3.6, 2.2, 0.4], olha: [2, 1.3, -2.3] }, para: { pos: [2.9, 1.8, -0.4], olha: [2, 1.4, -2.3] }, fov: 46 },
}));
// 27  cada parede, cada corredor e cada andar: o prédio real, andar por andar
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraTarde,
  objetos: [...entorno(), predio([[a, 0.3], [W.andar + 0.8, 1]]), guindaste(a, b, 0.2, 0.45), ...paredesTerreo(a + 0.2, 0.4)],
  personagens: [],
  fluxos: [fl('poeira', [0, 0.3, -3.5], null, { taxa: 12, dispersao: 4 })],
  camera: { tipo: 'travelling', de: { pos: [14, 2, 14], olha: [0, 3, -9] }, para: { pos: [12, 12, 17], olha: [0, 15, -9] }, fov: 54 },
}));
// 28  um detalhe ainda mais assustador
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }), ...planta([0.3, 0.012, 0.6])],
  personagens: [ENG([0.3, 0, 1.9], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-3, 0.1, -2.2], null, { taxa: 10, tamanho: 0.05 })],
  camera: { tipo: 'enquadrar', alvo: 'planta', plano: 'close', angulo: 160, elevacao: 40, aproxima: 0.7 },
}));
// 29  a planta tinha uma data de décadas atrás
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }), ...planta([0.3, 0.012, 0.6]),
    { id: 'carimbo', asset: 'forma', params: { tipo: 'caixa', tamanho: [0.3, 0.006, 0.12], cor: '#b33a2b' }, pos: [0.75, 0.025, 0.95], aparece: W.decadas }],
  personagens: [ENG([0.3, 0, 1.9], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-3, 0.1, -2.2], null, { taxa: 10, tamanho: 0.05 })],
  camera: { tipo: 'enquadrar', alvo: 'planta', plano: 'close', angulo: 20, elevacao: 62, aproxima: 0.8 },
  elementos: [{ tipo: 'icone', icone: 'relogio', pos: [0.78, 0.3], de: W.decadas, ate: b, tamanho: 0.14 }],
  textos: [{ texto: 'DÉCADAS ATRÁS', de: W.decadas, ate: b - 0.05, estilo: 'destaque' }],
}));
// 30  no verso do documento (a folha vira)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }),
    { id: 'verso', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.012, 0.95], cor: '#2f5f9e' }, pos: [0.3, 0.3, 0.6], anim: { giro: [[a, 0], [a + 1.4, 180]], eixo: 'z' } },
    { id: 'versoBranco', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.006, 0.95], cor: '#e9e1c9' }, pos: [0.3, 0.012, 0.6], aparece: r2(a + 1.4) }],
  personagens: [ENG([0.3, 0, 1.9], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [-3, 0.1, -2.2], null, { taxa: 10, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [0.3, 2.4, -0.9], olha: [0.3, 0.1, 0.7] }, para: { pos: [0.3, 2.1, -0.6], olha: [0.3, 0.1, 0.7] }, fov: 46 },
}));
// 31  "Se vocês estão construindo novamente..." (a frase aparece escrita à mão)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }),
    { id: 'versoBranco', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 0.006, 0.95], cor: '#e9e1c9' }, pos: [0.3, 0.012, 0.6] },
    ...[0, 1, 2, 3, 4].map((k) => ({ id: `escrita${k}`, asset: 'forma', params: { tipo: 'caixa', tamanho: [0.9 - (k % 2) * 0.25, 0.004, 0.035], cor: '#1d1a17' }, pos: [0.3 - (k % 2) * 0.12, 0.02, 0.35 + k * 0.12], aparece: r2(a + 0.4 + k * ((b - a - 0.8) / 5)) }))],
  personagens: [ENG([0.3, 0, 1.9], 180, { acoes: [{ clip: 'crouch', de: a, ate: b }] })],
  fluxos: [fl('poeira', [0, 2.6, -0.5], [0, 0, 0.5], { taxa: 10, dispersao: 3, tamanho: 0.05 })],
  camera: { tipo: 'travelling', de: { pos: [0.3, 2.2, -0.6], olha: [0.3, 0, 0.6] }, para: { pos: [0.3, 1.9, -0.3], olha: [0.3, 0, 0.6] }, fov: 44 },
}));
// 32  "...não conseguiram manter aquilo enterrado" (a porta lá embaixo treme)
cena((a, b) => ({
  transicao: 'flash', ambiente: { ...AMB.buraco, clima: 'chuva' },
  objetos: [...buraco({ porta: { anim: { oscila: { eixo: 'x', amp: 0.04, freq: 6 } } }, roda: { anim: { gira: -300, eixo: 'z' } } }),
    { id: 'cobertura', asset: 'monte', params: { material: 'terra', raio: 2.6 }, pos: [0, 0, -0.9], etapa: [[a, 0.2], [b, 0.6]] }],
  personagens: [],
  fluxos: [fl('terra', [0, 5.6, -2], [0, 1, -1], { taxa: 40, dispersao: 2 }), fl('poeira', [0, 1, -1.8], null, { taxa: 25 })],
  camera: { tipo: 'enquadrar', alvo: 'porta', plano: 'medio', angulo: 0, elevacao: 4, aproxima: 0.8 },
  efeitos: [{ tipo: 'tremor', de: W.enterrado, ate: b, intensidade: 0.5 }, { tipo: 'pretoebranco', de: a, ate: b, zoom: 1.1 }],
}));
// 33  um barulho vindo de cima (poeira caindo do teto)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.sala,
  objetos: [...sala({ livre: true }), ...planta([0.3, 0.012, 0.6])],
  personagens: [ENG([0.3, 0, 1.9], 180, { viraPara: [{ em: W.barulho, alvo: 'camera' }], acoes: [{ clip: 'crouch', de: a, ate: W.barulho }, { clip: 'surprised', de: W.barulho, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 3.5, 0.5], [0, 0, 1], { taxa: 45, dispersao: 3, de: W.barulho, ate: b }), fl('terra', [1, 3.5, 1.5], [1, 0, 1.5], { taxa: 12, de: W.barulho, ate: b })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'medio', angulo: 15, elevacao: 4, aproxima: 0.85 },
  elementos: [{ tipo: 'seta', direcao: 'cima', ancora: 'eng', alturaRel: 1.35, tamanho: 0.12, pulsa: true, de: W.barulho, ate: b }],
  efeitos: [{ tipo: 'tremor', de: W.barulho, ate: W.barulho + 0.8, intensidade: 0.45 }],
}));
// 34  o som de máquinas trabalhando (sem ninguém)
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.3, 0.5), ...paredesTerreo(a - 10),
    { id: 'bet', asset: 'betoneira', variante: 'azul', pos: [-12, 0, -3], giro: 90 },
    { id: 'esc', asset: 'escavadeira', pos: [9, 0, 2], giro: -60, params: { ciclo: 2.5, fase: -a } }],
  fluxos: [fl('fumaca', { ancora: 'bet', desloca: [0.9, 3, 3.6] }, null, { taxa: 12 }), fl('fumaca', { ancora: 'esc', desloca: [0.8, 3.8, -2] }, null, { taxa: 10 })],
  camera: { tipo: 'travelling', de: { pos: [-4, 3, 16], olha: [-8, 2, -2] }, para: { pos: [4, 4, 16], olha: [6, 3, 0] }, fov: 50 },
}));
// 35  mas todos já tinham ido embora (carrinho andando sozinho)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.5, 0.6), ...paredesTerreo(a - 10),
    { id: 'carr', asset: 'carrinho_mao', pos: [-4, 0, 6], giro: 90, movimentos: [{ de: a, ate: b, para: [3, 6] }] },
    { id: 'capacete', asset: 'forma', params: { tipo: 'esfera', tamanho: [0.35, 0.2, 0.35], cor: '#f2c94c' }, pos: [1, 0, 8], anim: { oscila: { eixo: 'y', amp: 0.02, freq: 1 } } }],
  fluxos: [fl('poeira', { ancora: 'carr', desloca: [0, 0.1, -0.8] }, null, { taxa: 8, tamanho: 0.06 })],
  camera: { tipo: 'enquadrar', alvo: 'carr', plano: 'geral', angulo: 0, elevacao: 14, deriva: -12 },
  efeitos: [{ tipo: 'pretoebranco', de: a, ate: b, zoom: 1.08 }],
}));
// 36  ele sai correndo da sala subterrânea e olha o prédio
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.6, 0.65), ...paredesTerreo(a - 10), janela()],
  personagens: [ENG([-6, 0, 12], 0, { movimentos: [{ de: a, ate: b - 1, para: [-1, 5], clip: 'run' }], viraPara: [{ em: b - 0.9, alvo: 'predio' }], acoes: [{ clip: 'surprised', de: b - 0.8, ate: b }] })],
  fluxos: [fl('poeira', { ancora: 'eng', desloca: [0, 0.1, -0.4] }, null, { taxa: 10, tamanho: 0.06 })],
  camera: { tipo: 'travelling', de: { pos: [-10, 1.7, 20], olha: [-4, 1.4, 9] }, para: { pos: [-1, 1.2, 14], olha: [0, 8, -9] }, fov: 52 },
}));
// 37  uma janela do último andar está iluminada
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.65, 0.7), ...paredesTerreo(a - 10), janela({ aparece: a + 0.4, anim: { pulsa: 0.15 } })],
  personagens: [ENG([-1, 0, 5], 180)],
  fluxos: [fl('luz', [JANELA[0], JANELA[1] + 0.9, JANELA[2] + 0.2], null, { taxa: 8, dispersao: 1 })],
  camera: { tipo: 'travelling', de: { pos: [-2, 1.6, 18], olha: [JANELA[0], JANELA[1] - 8, JANELA[2]] }, para: { pos: [-1, 2.2, 16], olha: [JANELA[0], JANELA[1], JANELA[2]] }, fov: 44 },
  elementos: [{ tipo: 'seta', direcao: 'direita', ancora: 'janela', dx: -0.18, tamanho: 0.12, pulsa: true, de: a + 0.8, ate: b }],
}));
// 38  e havia alguém parado atrás do vidro
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [predio([[a, 1], [b, 1]]), janela({ anim: { pulsa: 0.15 } }), silhueta({ aparece: W.vidro - 0.3, anim: { oscila: { eixo: 'x', amp: 0.04, freq: 0.4 } } })],
  fluxos: [fl('neve', [JANELA[0], JANELA[1] + 3, JANELA[2] + 2], [JANELA[0], JANELA[1] - 3, JANELA[2] + 2], { taxa: 14, dispersao: 3, tamanho: 0.04 })],
  camera: { tipo: 'fixa', pos: [JANELA[0] + 0.5, JANELA[1] + 0.9, JANELA[2] + 7.5], olha: [JANELA[0], JANELA[1] + 0.9, JANELA[2]], fov: 34 },
  efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.25 }],
}));
// 39  o engenheiro pega o documento
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [...entorno(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.7, 0.75), ...paredesTerreo(a - 10), janela({ anim: { pulsa: 0.15 } })],
  personagens: [ENG([-1, 0, 5], 0, { acoes: [{ clip: 'read_clipboard', de: a, ate: b, expressao: 'worried' }] }), OP([8, 0, 14], 180, { movimentos: [{ de: a, ate: b, para: [5, 9], clip: 'run' }] })],
  fluxos: [fl('poeira', { ancora: 'op', desloca: [0, 0.1, -0.4] }, null, { taxa: 10 })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 0.85 },
}));
// 40  não era a primeira vez: o prédio "fantasma" antigo no mesmo lugar
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraNublada,
  objetos: [...entorno(), predio([[a, 1], [b, 1]]), janela(),
    { id: 'fantasma', asset: 'predio_estrutura', pos: [PREDIO[0], 0, PREDIO[2]], escala: 1.04, opacidade: 0.35, params: { floors: 8, concrete: '#6c7a89' }, etapa: [[a, 0], [b - 0.5, 1]] }],
  personagens: [ENG([-1, 0, 5], 180, { acoes: [{ clip: 'surprised', de: a + 0.3, ate: b, expressao: 'surprised' }] })],
  fluxos: [fl('poeira', [0, 0.3, -3.6], null, { taxa: 16, dispersao: 5 })],
  camera: { tipo: 'travelling', de: { pos: [-12, 3, 22], olha: [0, 9, -9] }, para: { pos: [-8, 5, 26], olha: [0, 12, -9] }, fov: 56 },
  efeitos: [{ tipo: 'pretoebranco', de: a + 0.3, ate: b, zoom: 1.06 }],
}));
// 41  reconstruída exatamente sobre o que foi enterrado (corte: prédio em cima, porta embaixo)
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraNublada,
  objetos: [{ id: 'corte', asset: 'corte_terreno', pos: [0, 0, 0], escala: 2.2 },
    { id: 'portaCorte', asset: 'forma', params: { tipo: 'caixa', tamanho: [1.4, 1.9, 0.12], cor: '#5b6672', brilho: true }, pos: [0, 0.35, 6.66], anim: { oscila: { eixo: 'x', amp: 0.02, freq: 5 } } },
    { id: 'rodaCorte', asset: 'forma', params: { tipo: 'toro', tamanho: [0.6, 0.6, 0.12], cor: '#3d454e', brilho: true, apoiada: false }, pos: [0, 1.35, 6.74], anim: { gira: -90, eixo: 'z' } },
    { id: 'predioTopo', asset: 'predio_estrutura', pos: [0, 5.28, -0.5], escala: 0.42, params: { floors: 8 }, etapa: [[a, 0.3], [b, 1]] }],
  fluxos: [fl('terra', [0, 5.2, 6.7], [0, 2.4, 6.9], { taxa: 16 }), fl('poeira', [0, 0.5, 6.9], null, { taxa: 12 })],
  camera: { tipo: 'travelling', de: { pos: [4, 13, 22], olha: [0, 9, 0] }, para: { pos: [3, 3, 17], olha: [0, 1.4, 6.6] }, fov: 46 },
  elementos: [{ tipo: 'seta', direcao: 'baixo', ancora: 'portaCorte', alturaRel: 1.9, tamanho: 0.13, pulsa: true, de: a + 1, ate: b }],
}));
// 42  e agora a pergunta é...
cena((a, b) => ({
  transicao: 'flash', ambiente: AMB.obraTarde,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.75, 0.8), ...paredesTerreo(a - 10), janela({ anim: { pulsa: 0.15 } })],
  personagens: [ENG([-1, 0, 6], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'point', de: a + 0.2, ate: b, params: { dir: 'forward' } }, talkCam(a, b)] })],
  fluxos: [fl('poeira', [0, 0.3, 0], null, { taxa: 10, dispersao: 4 })],
  camera: { tipo: 'enquadrar', alvo: 'eng', plano: 'medio', angulo: 0, elevacao: 6, aproxima: 0.85 },
}));
// 43  ...você teria coragem de continuar trabalhando?
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraTarde,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.8, 0.9), ...paredesTerreo(a - 10), janela({ anim: { pulsa: 0.15 } }),
    { id: 'bet', asset: 'betoneira', variante: 'azul', pos: [-12, 0, -3], giro: 90 }],
  personagens: [
    ENG([-1, 0, 6], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'think', de: a, ate: b }] }),
    OP([0.6, 0, 7], -10, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'shrug', de: a + 0.5, ate: b }] }),
    SERV([-2.6, 0, 7], 10, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'shake_head', de: a + 0.8, ate: b, expressao: 'worried' }] }),
  ],
  fluxos: [fl('fumaca', { ancora: 'bet', desloca: [0.9, 3, 3.6] }, null, { taxa: 8 })],
  camera: { tipo: 'travelling', de: { pos: [-1, 2.2, 15], olha: [-1, 2.4, 6.5] }, para: { pos: [-0.6, 2, 13.5], olha: [-1, 2.2, 6.5] }, fov: 50 },
  textos: [{ texto: 'VOCÊ CONTINUARIA TRABALHANDO?', de: a + 0.2, ate: b, estilo: 'pergunta' }],
}));
// 44  comenta sua resposta
cena((a, b) => ({
  transicao: 'corte', ambiente: AMB.obraTarde,
  objetos: [...entorno(), ...materiais(), predio([[a, 1], [b, 1]]), guindaste(a, b, 0.9, 1), ...paredesTerreo(a - 10), janela({ anim: { pulsa: 0.2 } }), silhueta()],
  personagens: [
    ENG([-1, 0, 6], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'nod', de: a, ate: b }, talkCam(a, b)] }),
    OP([1.4, 0, 6.5], -10, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'wave', de: a + 0.4, ate: b }] }),
    SERV([-3.3, 0, 6.4], 10, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'point', de: a + 0.6, ate: b, params: { dir: 'forward' } }] }),
  ],
  fluxos: [fl('luz', [JANELA[0], JANELA[1] + 0.9, JANELA[2] + 0.2], null, { taxa: 6, dispersao: 1 })],
  camera: { tipo: 'travelling', de: { pos: [0, 2.4, 15], olha: [-1, 2, 6] }, para: { pos: [0, 4, 19], olha: [0, 8, -4] }, fov: 52 },
  textos: [{ texto: 'VOCÊ CONTINUARIA TRABALHANDO?', de: a, ate: b - 0.1, estilo: 'pergunta' }],
}));

if (n !== M.length - 1) throw new Error(`Cenas (${n}) não batem com as marcas (${M.length - 1}).`);

const sb = {
  versao: 1,
  titulo: 'A Construção Que Nunca Deveria Ter Sido Terminada',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao: DUR,
  audio: voz.audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1 },
  ambiente: AMB.obra,
  cenas: S,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 1));

// plano de animação: uma linha por cena, com a frase e o que acontece
const frases = JSON.parse(fs.readFileSync(path.join(pasta, 'frases.json'), 'utf8'));
const linhas = S.map((c, i) => {
  const txt = palavras.filter((p) => p.inicio >= c.inicio - 0.01 && p.inicio < c.fim - 0.01).map((p) => p.palavra).join(' ');
  const mov = [...(c.objetos || []).filter((o) => o.movimentos || o.anim || o.etapa || o.aparece !== undefined).map((o) => o.id), ...(c.personagens || []).map((p) => `${p.id}:${[...(p.movimentos || []).map((m) => m.clip), ...(p.acoes || []).map((x) => x.clip)].join('/')}`)];
  const flu = (c.fluxos || []).map((f) => f.material).join(', ');
  return `| ${i + 1} | ${c.inicio.toFixed(1)}–${c.fim.toFixed(1)} | ${txt} | ${mov.join(', ')} | ${flu} | ${c.ambiente?.fundo || ''} / ${c.camera?.tipo || ''} ${c.camera?.plano || ''} |`;
});
fs.writeFileSync(path.join(pasta, 'plano-animacao.md'), `# Plano de animação — ${sb.titulo}\n\n${frases.length} frases, ${S.length} cenas, ${DUR}s.\n\n| Cena | Tempo | Narração | O que se move / transforma / quem age | O que flui | Cenário / câmera |\n|---|---|---|---|---|---|\n${linhas.join('\n')}\n`);
console.log(`storyboard.json: ${S.length} cenas, ${DUR}s. plano-animacao.md gerado.`);
