// Monta projects/<nome>/storyboard.json do projeto "As Três Batidas" a partir dos tempos REAIS da narração.
// Só usa assets, presets e animações do catálogo do kit. Nada de código de render próprio.
//   node tools/montar-tres-batidas.mjs projects/as-tres-batidas
// Lê: palavras.json, voz.json (duração do áudio).  Escreve: storyboard.json, plano-animacao.md

import fs from 'node:fs';
import path from 'node:path';

const projeto = process.argv[2] || 'projects/as-tres-batidas';
const pasta = path.resolve(projeto);
const palavras = JSON.parse(fs.readFileSync(path.join(pasta, 'palavras.json'), 'utf8'));
const voz = JSON.parse(fs.readFileSync(path.join(pasta, 'voz.json'), 'utf8'));
const audio = voz.audio || 'narracao.mp3';
const duracao = +(voz.duracao + 0.5).toFixed(2);

// ---------- âncoras: acha cada trecho da narração e devolve o tempo real ----------
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
const tok = palavras.map((p) => norm(p.palavra));
let cursor = 0;
function achar(frase) {
  const seq = frase.split(/\s+/).map(norm).filter(Boolean);
  for (let i = cursor; i <= tok.length - seq.length; i++) {
    if (seq.every((t, k) => tok[i + k] === t)) { cursor = i + 1; return { i, n: seq.length }; }
  }
  throw new Error(`Não achei na narração o trecho: "${frase}" (depois da palavra ${cursor}).`);
}
const ini = (frase) => { const { i } = achar(frase); return palavras[i].inicio; };
// tempos de início de cada palavra de um trecho
const iniciosPalavras = (frase) => { const { i, n } = achar(frase); return palavras.slice(i, i + n).map((p) => p.inicio); };
const fim = (frase) => { const { i, n } = achar(frase); return palavras[i + n - 1].fim; };
const r2 = (x) => +x.toFixed(2);

const A = {};
A.s2 = ini('Toda noite');
A.s3 = ini('onze e treze');
A.pulsos = iniciosPalavras('batia três vezes'); // 3 pulsos de luz, um por palavra
A.s4 = ini('O estranho era');
A.s5 = ini('E naquela hora');
A.s5b = ini('Na segunda');
A.s6 = ini('Na terceira viu');
A.s7 = ini('No banco em frente');
A.s8 = ini('Quando Daniel perguntou');
A.pergDentro = ini('quem estava lá dentro');
A.s9 = ini('o homem respondeu');
A.s10a = ini('Daniel riu');
A.s10b = ini('Se ouvir sua');
A.s11 = ini('Na noite seguinte');
A.s12 = ini('Esperou as três');
A.s13 = ini('e abriu a porta');
A.s14 = ini('No meio da sala');
A.s14b = ini('Mas parecia apavorado');
A.s15 = ini('O outro apontou');
A.s16 = ini('Daniel se virou');
A.s17 = ini('O velhinho estava parado');
A.s18 = ini('o velhinho usava');
A.s19a = ini('Eu tentei avisar');
A.s19b = ini('Mas toda vez');
A.s20 = ini('Daniel tentou fugir');
A.s21 = ini('A casa ficou escura');
A.s22 = ini('As três batidas soaram');
A.s23a = ini('Na manhã seguinte');
A.s23b = ini('esperando um homem');
A.s24a = ini('E se fosse você');
A.s24b = ini('Conta nos comentários');

// ---------- elenco (presets do catálogo; só cores via overrides) ----------
const AZUL = '#1b2f66';
const DANIEL_OV = { top: { color: AZUL, sleeves: 'short' }, bottom: { color: '#23262e', type: 'pants' }, hair: { style: 'short', color: '#1a1a1a' } };
const VELHO_OV = { top: { color: AZUL, sleeves: 'long' }, hair: { color: '#bdbdbd' } };
const daniel = (id, pos, giro, extra = {}) => ({ id, preset: 'homem', pos, giro, overrides: DANIEL_OV, ...extra });
const velho = (id, pos, giro, extra = {}) => ({ id, preset: 'velhinho', pos, giro, overrides: VELHO_OV, ...extra });

// ---------- ambientes ----------
// O kit não tem horário "noite": a noite usa o clima mais escuro disponível (chuva = céu escuro, pouca luz).
const NOITE = { horario: 'nublado', clima: 'chuva', fundo: 'cidade', chao: 'concreto' };
const DIA = { horario: 'dia', clima: 'limpo', fundo: 'cidade', chao: 'concreto' };
const INTERIOR = { horario: 'nublado', clima: 'limpo', fundo: 'interior', chao: 'madeira' };

// ---------- cenário da rua (rua ao longo de Z; casa do lado -X, de frente para a rua) ----------
const CASA = [-13, 0, -4];
const FRENTE_X = -9.5; // fachada da casa (casa_simples: frente a 3,5 m do centro; janelas a ±1,8 m, altura 2,0 m)
const BANCO = [-4.8, 0.2, -4];
const JANELAS = [[FRENTE_X + 0.07, 2.0, -4 - 1.8], [FRENTE_X + 0.07, 2.0, -4 + 1.8]];
const rua = () => [
  { id: 'rua', asset: 'rua_reta', pos: [0, 0, 0], params: { length: 70 } },
  { id: 'casa', asset: 'casa_simples', pos: CASA, giro: 90 },
  { id: 'poste1', asset: 'poste_luz', pos: [-5.2, 0.2, -15] },
  { id: 'poste2', asset: 'poste_luz', pos: [-5.2, 0.2, 9] },
  { id: 'banco', asset: 'banco', pos: BANCO, giro: -90 },
  { id: 'arv1', asset: 'arvore_redonda', pos: [-9, 0, -11], params: { seed: 2 } },
  { id: 'arv2', asset: 'arvore_redonda', pos: [-9.5, 0, 4], params: { seed: 5 } },
  { id: 'arb1', asset: 'arbusto', pos: [-8.2, 0, -8.2] },
];
// luz da janela: peça simples emissiva (forma) que aparece/some
const luz = (id, j, de, ate, extra = {}) => ({
  id, asset: 'forma', pos: JANELAS[j],
  params: { tipo: 'caixa', tamanho: [0.06, 1.0, 1.1], cor: '#ffd36b', emissivo: true, brilho: true, apoiada: false },
  aparece: de, ...(ate ? { some: ate } : {}), ...extra,
});
const luzesAmbas = (de, ate, extra = {}) => [luz('luzA', 0, de, ate, extra), luz('luzB', 1, de, ate, extra)];
const neblina = (de, ate, taxa = 8) => ({ material: 'fumaca', origem: [-6, 0.1, -9], destino: [-4, 1.2, -1], taxa, dispersao: 2.5, subida: 0.2, de, ate });
const lampada = () => ({
  id: 'lamp', asset: 'forma', pos: [2.6, 2.4, -1.8],
  params: { tipo: 'esfera', tamanho: [0.35, 0.35, 0.35], cor: '#ffe9a8', emissivo: true, brilho: true, apoiada: false },
  anim: { oscila: { eixo: 'y', amp: 0.08, freq: 0.7 }, pulsa: 0.12 },
});
const carro = (de, ate) => ({ id: 'carro', asset: 'carro_sedan', variante: 'azul', pos: [0.2, 0.06, 26], giro: 180, movimentos: [{ de, ate, para: [0.2, -34] }] });

const cenas = [];
const plano = [];
function cena(chave, a, b, def, descricao) {
  cenas.push({ inicio: r2(a), fim: r2(b), ...def });
  plano.push({ chave, a: r2(a), b: r2(b), descricao });
}
const T = { ...A };
const ordem = ['s2', 's3', 's4', 's5', 's5b', 's6', 's7', 's8', 's9', 's10a', 's10b', 's11', 's12', 's13', 's14', 's14b', 's15', 's16', 's17', 's18', 's19a', 's19b', 's20', 's21', 's22', 's23a', 's23b', 's24a', 's24b'];
for (let k = 1; k < ordem.length; k++) if (T[ordem[k]] <= T[ordem[k - 1]]) throw new Error(`Âncoras fora de ordem: ${ordem[k - 1]} → ${ordem[k]}`);
const fimDe = (k) => (ordem[ordem.indexOf(k) + 1] ? T[ordem[ordem.indexOf(k) + 1]] : duracao);

// 1 — GANCHO: close no rosto de Daniel, assustado, diante da casa
{
  const a = 0; const b = T.s2;
  cena('s1', a, b, {
    ambiente: NOITE, transicao: 'fade',
    objetos: rua(),
    personagens: [daniel('dan', [-6.4, 0, -4], 90, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'surprised', de: a + 0.3, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'close', angulo: 0, elevacao: 3, aproxima: 0.85 },
    fluxos: [neblina(a, b, 10)],
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
    textos: [{ texto: 'ELE OUVIU A PRÓPRIA VOZ', de: 0.2, ate: r2(b - 0.1), estilo: 'titulo' }],
  }, 'Close no rosto de Daniel, assustado, diante da casa; névoa e zoom lento; título na tela.');
}
// 2 — plano geral da casa à noite, Daniel sozinho do lado de fora
{
  const a = T.s2; const b = T.s3;
  cena('s2', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), carro(a, b)],
    personagens: [daniel('dan', [-6.8, 0, -4], -90, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'casa', plano: 'geral', angulo: 10, elevacao: 12, deriva: -12, aproxima: 0.92 },
    fluxos: [neblina(a, b)],
  }, 'Plano geral da casa à noite; Daniel sozinho na frente, olhando ao redor; névoa.');
}
// 3 — 23:13 + casa pulsando três vezes
{
  const a = T.s3; const b = T.s4;
  const luzes = [];
  A.pulsos.forEach((t, k) => { luzes.push(luz(`luzA${k}`, 0, t, t + 0.4), luz(`luzB${k}`, 1, t, t + 0.4)); });
  cena('s3', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzes, carro(a, b)],
    personagens: [daniel('dan', [-6.6, 0, -1.2], -75, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'casa', plano: 'geral', angulo: 20, elevacao: 8, aproxima: 0.92 },
    textos: [{ texto: '23:13', de: r2(a + 0.2), ate: r2(b - 0.1), estilo: 'destaque' }],
  }, 'Destaque "23:13"; as luzes da casa pulsam três vezes junto de "batia três vezes".');
}
// 4 — Daniel dentro da sala, olhando ao redor
{
  const a = T.s4; const b = T.s5;
  cena('s4', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [daniel('dan', [0, 0, 0], 0, { acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 25, elevacao: 6, deriva: 15, aproxima: 0.9 },
    fluxos: [{ material: 'luz', origem: { ancora: 'lamp', desloca: [0, 0, 0] }, destino: { ancora: 'lamp', desloca: [0, -1.5, 0.6] }, taxa: 8, de: a, ate: b }],
  }, 'Interior: Daniel na sala, olhando ao redor; lâmpada oscilando.');
}
// 5 — Daniel andando pela sala, desconfiado
{
  const a = T.s5; const b = T.s5b;
  cena('s5', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [daniel('dan', [-2.5, 0, 1], 0, { movimentos: [{ de: a, ate: r2(b - 0.2), para: [2, -1.5], clip: 'walk' }], acoes: [{ clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head', 'face'], expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 35, elevacao: 5, deriva: 22 },
  }, 'Daniel anda pela sala, desconfiado, virando a cabeça.');
}
// 5b — ouve alguém andar pela sala (close, escuta)
{
  const a = T.s5b; const b = T.s6;
  cena('s5b', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [daniel('dan', [0.5, 0, -0.5], 0, { viraPara: [{ em: a, alvo: 'camera' }], acoes: [{ clip: 'look_around', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'close', angulo: 10, elevacao: 2, aproxima: 0.85 },
    fluxos: [{ material: 'luz', origem: { ancora: 'lamp', desloca: [0, 0, 0] }, destino: { ancora: 'lamp', desloca: [0, -1.5, 0.6] }, taxa: 8, de: a, ate: b }],
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.15 }],
  }, 'Close em Daniel parado, escutando; zoom lento.');
}
// 6 — luz acende na janela, Daniel assustado
{
  const a = T.s6; const b = T.s7;
  cena('s6', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzesAmbas(r2(a + 0.4), null, { anim: { pulsa: 0.08 } })],
    personagens: [daniel('dan', [-7.0, 0, -3.0], -70, { acoes: [{ clip: 'surprised', de: r2(a + 0.5), ate: b, expressao: 'surprised' }] })],
    camera: { tipo: 'fixa', pos: [-3.4, 1.7, 2.0], olha: [-8.0, 1.6, -3.2], fov: 40 },
    efeitos: [{ tipo: 'tremor', de: r2(a + 0.4), ate: r2(a + 0.8), intensidade: 0.4 }],
  }, 'A luz acende na janela; Daniel (na frente) recua assustado; leve tremor.');
}
// 7 — velhinho no banco, observando a casa
{
  const a = T.s7; const b = T.s8;
  cena('s7', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzesAmbas(a, null, { anim: { pulsa: 0.08 } })],
    personagens: [velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b }, { clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'] }] })],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'medio', angulo: 50, elevacao: 4, aproxima: 0.9 },
    fluxos: [neblina(a, b, 6)],
  }, 'Velhinho sentado no banco, observando a casa (cabeça se mexe); janela acesa ao fundo.');
}
// 8 — Daniel caminha até o velhinho e pergunta
{
  const a = T.s8; const b = T.s9;
  cena('s8', a, b, {
    ambiente: NOITE,
    objetos: rua(),
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b }] }),
      daniel('dan', [-8.0, 0, -2.6], 90, {
        movimentos: [{ de: a, ate: r2(Math.min(a + 2.2, b - 0.3)), para: [-6.3, -3.4], clip: 'walk' }],
        viraPara: [{ em: r2(Math.min(a + 2.2, b - 0.3)), alvo: 'velho' }],
        acoes: [{ clip: 'talk', de: A.pergDentro, ate: r2(b - 0.1), fala: true, camada: 1, mascara: ['head', 'face', 'armL'] }],
      }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 70, elevacao: 3, aproxima: 0.9 },
  }, 'Daniel caminha até o banco e pergunta ao velhinho (boca sincronizada).');
}
// 9 — velhinho responde e aponta para a porta
{
  const a = T.s9; const b = T.s10a;
  cena('s9', a, b, {
    ambiente: NOITE,
    objetos: rua(),
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b }, { clip: 'point', de: r2(a + 1.0), ate: b, params: { side: 'R', dir: 'forward' }, camada: 1, mascara: ['armR'] }, { clip: 'talk', de: a, ate: r2(b - 0.1), fala: true, camada: 1, mascara: ['head', 'face', 'armL'] }] }),
      daniel('dan', [-6.3, 0, -3.4], 90, { viraPara: [{ em: r2(a + 1.2), alvo: 'casa' }], acoes: [{ clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'], expressao: 'worried' }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'medio', angulo: 85, elevacao: 3, aproxima: 0.92 },
  }, 'O velhinho responde (boca sincronizada) e aponta em direção à porta; Daniel olha para a casa.');
}
// 10a — Daniel ri, velhinho aponta para ele
{
  const a = T.s10a; const b = T.s10b;
  cena('s10a', a, b, {
    ambiente: NOITE,
    objetos: rua(),
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { viraPara: [{ em: a, alvo: 'dan' }], acoes: [{ clip: 'sit', de: a, ate: b }, { clip: 'point', de: r2(a + 1.3), ate: b, params: { side: 'R', dir: 'forward' }, camada: 1, mascara: ['armR'] }] }),
      daniel('dan', [-6.3, 0, -3.4], 90, { viraPara: [{ em: a, alvo: 'velho' }], acoes: [{ clip: 'shake_head', de: a, ate: r2(a + 1.4), expressao: 'laugh' }, { clip: 'idle', de: r2(a + 1.4), ate: b, expressao: 'worried' }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'medio', angulo: 65, elevacao: 3, deriva: -8 },
    fluxos: [neblina(a, b, 6)],
  }, 'Daniel ri; o velhinho se vira e aponta para ele.');
}
// 10b — close no velhinho dando o aviso, Daniel surpreso
{
  const a = T.s10b; const b = T.s11;
  cena('s10b', a, b, {
    ambiente: NOITE,
    objetos: rua(),
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { viraPara: [{ em: a, alvo: 'dan' }], acoes: [{ clip: 'sit', de: a, ate: b }, { clip: 'talk', de: a, ate: r2(b - 0.1), fala: true, camada: 1, mascara: ['head', 'face', 'armR', 'armL'], expressao: 'worried' }] }),
      daniel('dan', [-6.0, 0, -3.0], 90, { viraPara: [{ em: a, alvo: 'velho' }], acoes: [{ clip: 'surprised', de: r2(a + 0.4), ate: b, expressao: 'surprised' }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'close', angulo: 40, elevacao: 2, aproxima: 0.85 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.1 }],
  }, 'Close no velhinho dando o aviso (boca sincronizada); Daniel ao lado demonstra surpresa.');
}
// 11 — nova noite, Daniel volta decidido
{
  const a = T.s11; const b = T.s12;
  cena('s11', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzesAmbas(a, null, { anim: { pulsa: 0.08 } })],
    personagens: [daniel('dan', [-4.0, 0.06, -1.0], 90, { movimentos: [{ de: a, ate: r2(b - 0.2), para: [-7.9, -4.0], clip: 'walk' }], acoes: [{ clip: 'nod', de: r2(a + 0.2), ate: r2(a + 0.9), expressao: 'angry' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 25, elevacao: 4, deriva: 15 },
    fluxos: [neblina(a, b, 6)],
  }, 'Nova noite: Daniel caminha de volta à casa, decidido (expressão firme); janela acesa ao fundo.');
}
// 12 — espera diante da porta; três batidas em texto e luz
{
  const a = T.s12; const b = T.s13;
  const d = (b - a) / 3.3;
  const batidas = [0, 1, 2].map((k) => r2(a + 0.15 + k * d));
  const luzes = []; batidas.forEach((t, k) => { luzes.push(luz(`luzA${k}`, 0, t, r2(t + 0.35)), luz(`luzB${k}`, 1, t, r2(t + 0.35))); });
  cena('s12', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzes],
    personagens: [daniel('dan', [-7.9, 0, -4], -90, { acoes: [{ clip: 'think', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'fixa', pos: [-3.6, 1.7, -1.4], olha: [-9, 1.4, -4], fov: 40 },
    textos: batidas.map((t, k) => ({ texto: ['TOC!', 'TOC! TOC!', 'TOC! TOC! TOC!'][k], de: t, ate: r2(Math.min(t + 0.5, b)), estilo: 'destaque' })),
    efeitos: batidas.map((t) => ({ tipo: 'tremor', de: t, ate: r2(t + 0.2), intensidade: 0.3 })),
  }, 'Daniel espera diante da porta; "TOC!" aparece três vezes com a luz pulsando e tremor leve.');
}
// 13 — empurra a porta (corte para o interior na cena seguinte)
{
  const a = T.s13; const b = T.s14;
  cena('s13', a, b, {
    ambiente: NOITE,
    objetos: [...rua(), ...luzesAmbas(a, null)],
    personagens: [daniel('dan', [-7.9, 0, -4], -90, { movimentos: [{ de: a, ate: r2(b - 0.05), para: [-8.6, -4], clip: 'push' }], acoes: [{ clip: 'push', de: a, ate: b, expressao: 'angry' }] })],
    camera: { tipo: 'fixa', pos: [-4.8, 1.6, -2.0], olha: [-9, 1.3, -4], fov: 34 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.2 }],
  }, 'Daniel empurra em direção à entrada (zoom); a cena seguinte corta para o interior.');
}
// 14 — revela o segundo Daniel (plano aberto)
{
  const a = T.s14; const b = T.s14b;
  cena('s14', a, b, {
    ambiente: INTERIOR, transicao: 'flash',
    objetos: [lampada()],
    personagens: [
      daniel('dan', [0, 0, 6], 180, { movimentos: [{ de: a, ate: r2(Math.min(a + 1.8, b - 0.2)), para: [0, 3.6], clip: 'walk' }] }),
      daniel('dani2', [0, 0, -1.5], 0, { aparece: r2(a + 0.5), acoes: [{ clip: 'surprised', de: r2(a + 0.6), ate: b, expressao: 'worried' }] }),
    ],
    camera: { tipo: 'fixa', pos: [0, 1.9, 9.0], olha: [0, 1.1, 0], fov: 40 },
  }, 'Corte para o interior: Daniel (de costas) entra e o segundo Daniel, idêntico, aparece no meio da sala.');
}
// 14b — close no duplicado, apavorado
{
  const a = T.s14b; const b = T.s15;
  cena('s14b', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [daniel('dani2', [0, 0, -1.5], 0, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dani2', plano: 'close', angulo: 0, elevacao: 2, aproxima: 0.85 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
  }, 'Close no Daniel duplicado, apavorado; zoom lento.');
}
// 15 — duplicado aponta para a rua e grita
{
  const a = T.s15; const b = T.s16;
  cena('s15', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [daniel('dani2', [0, 0, -1.5], 0, { acoes: [{ clip: 'point', de: r2(a + 0.2), ate: b, params: { side: 'R', dir: 'forward' } }, { clip: 'talk', de: a, ate: r2(b - 0.05), fala: true, camada: 1, mascara: ['head', 'face', 'armL'], expressao: 'surprised' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dani2', plano: 'medio', angulo: 90, elevacao: 3, aproxima: 0.9 },
    efeitos: [{ tipo: 'tremor', de: r2(a + 1.6), ate: r2(a + 2.2), intensidade: 0.4 }],
  }, 'O duplicado aponta para a rua e grita (boca sincronizada); tremor no grito.');
}
// 16 — Daniel original vira rapidamente para trás
{
  const a = T.s16; const b = T.s17;
  cena('s16', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [
      daniel('dan', [0, 0, 1.8], 180, { viraPara: [{ em: r2(a + 0.25), alvo: 0 }], acoes: [{ clip: 'surprised', de: r2(a + 0.5), ate: b, expressao: 'surprised' }] }),
      daniel('dani2', [0, 0, -1.5], 0, { acoes: [{ clip: 'point', de: a, ate: b, params: { side: 'R', dir: 'forward' }, expressao: 'worried' }] }),
    ],
    camera: { tipo: 'fixa', pos: [0.7, 1.6, 5.2], olha: [0, 1.2, 0.8], fov: 40 },
  }, 'Daniel gira rápido para trás e fica em choque; o duplicado segue apontando ao fundo.');
}
// 17 — revela o velhinho atrás dele, sorrindo
{
  const a = T.s17; const b = T.s18;
  cena('s17', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [
      daniel('dan', [0, 0, 1.8], 0, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }] }),
      velho('velho', [0, 0, 4.6], 180, { aparece: r2(a + 0.2), movimentos: [{ de: r2(a + 0.5), ate: b, para: [0, 3.6], clip: 'walk' }], acoes: [{ clip: 'nod', de: r2(a + 0.4), ate: b, expressao: 'happy' }] }),
    ],
    camera: { tipo: 'fixa', pos: [-2.8, 1.6, -0.5], olha: [0.2, 1.2, 3.6], fov: 40 },
  }, 'Plano reverso: o velhinho aparece atrás de Daniel, sorrindo e se aproximando.');
}
// 18 — mesma camisa azul
{
  const a = T.s18; const b = T.s19a;
  cena('s18', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [
      daniel('dan', [-0.85, 0, 0.5], 0, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }] }),
      velho('velho', [0.85, 0, 0.5], 0, { acoes: [{ clip: 'nod', de: a, ate: b, expressao: 'happy' }] }),
    ],
    camera: { tipo: 'fixa', pos: [0, 1.3, 5.2], olha: [0, 1.2, 0.5], fov: 32 },
    elementos: [
      { tipo: 'seta', direcao: 'baixo', ancora: 'dan', alturaRel: 0.92, tamanho: 0.14, pulsa: true, de: r2(a + 0.3), ate: b },
      { tipo: 'seta', direcao: 'baixo', ancora: 'velho', alturaRel: 0.92, tamanho: 0.14, pulsa: true, de: r2(a + 0.3), ate: b },
    ],
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.1 }],
  }, 'Os dois lado a lado de frente: camisas do mesmo azul, com setas apontando para cada uma.');
}
// 19a — velhinho fala, Daniel recua
{
  const a = T.s19a; const b = T.s19b;
  cena('s19a', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [
      velho('velho', [0.6, 0, 2.4], 180, { acoes: [{ clip: 'talk', de: a, ate: r2(b - 0.05), fala: true, expressao: 'happy' }] }),
      daniel('dan', [-0.6, 0, 0.6], 0, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }] }),
    ],
    camera: { tipo: 'fixa', pos: [-4.6, 1.4, 1.5], olha: [0, 1.2, 1.5], fov: 38 },
  }, 'O velhinho fala (boca sincronizada); Daniel recua com o corpo, assustado.');
}
// 19b — close no velhinho
{
  const a = T.s19b; const b = T.s20;
  cena('s19b', a, b, {
    ambiente: INTERIOR,
    objetos: [lampada()],
    personagens: [
      velho('velho', [0.6, 0, 2.4], 180, { acoes: [{ clip: 'talk', de: a, ate: r2(b - 0.05), fala: true, expressao: 'sad' }] }),
      daniel('dan', [-0.6, 0, 0.6], 0, { movimentos: [{ de: a, ate: r2(b - 0.3), para: [-0.6, -1.8], clip: 'walk' }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'close', angulo: 15, elevacao: 2, aproxima: 0.88 },
    efeitos: [{ tipo: 'zoom', de: a, ate: b, para: 1.12 }],
  }, 'Close no velhinho falando; Daniel se afasta ao fundo.');
}
// 20 — Daniel corre pela rua
{
  const a = T.s20; const b = T.s21;
  cena('s20', a, b, {
    ambiente: NOITE, transicao: 'flash',
    objetos: rua(),
    personagens: [daniel('dan', [-3.2, 0.06, -9.5], 0, { movimentos: [{ de: a, ate: b, para: [-3.2, -9.5 + 2.78 * (b - a)], clip: 'run' }], acoes: [{ clip: 'run', de: a, ate: b, expressao: 'worried' }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 20, elevacao: 5 },
    fluxos: [{ material: 'poeira', origem: { ancora: 'dan', desloca: [0, 0.05, -0.2] }, destino: { ancora: 'dan', desloca: [0, 0.4, -1.2] }, taxa: 25, de: a, ate: b }],
  }, 'Daniel começa a correr pela rua; poeira nos pés.');
}
// 21 — a luz da casa desaparece (fade + enquadramento dramático)
{
  const a = T.s21; const b = T.s22;
  cena('s21', a, b, {
    ambiente: NOITE, transicao: 'fade',
    objetos: [...rua(), ...luzesAmbas(a, r2(a + 0.9))],
    personagens: [daniel('dan', [-2.5, 0.06, 0], 90, { movimentos: [{ de: a, ate: b, para: [-2.5, 5], clip: 'run' }] })],
    camera: { tipo: 'enquadrar', alvo: 'casa', plano: 'geral', angulo: 25, elevacao: 3, aproxima: 0.88 },
    efeitos: [{ tipo: 'tremor', de: r2(a + 0.8), ate: r2(a + 1.2), intensidade: 0.5 }, { tipo: 'pretoebranco', de: r2(a + 0.9), ate: b, zoom: 1.1 }],
    fluxos: [neblina(a, b, 10)],
  }, 'Fade para a casa em plano dramático: as luzes se apagam, tremor e preto e branco; Daniel corre ao longe.');
}
// 22 — Daniel olha para trás; as batidas recomeçam
{
  const a = T.s22; const b = T.s23a;
  const d = (b - a) / 3.2;
  const batidas = [0, 1, 2].map((k) => r2(a + 0.2 + k * d));
  cena('s22', a, b, {
    ambiente: NOITE,
    objetos: rua(),
    personagens: [daniel('dan', [-2.8, 0.06, -3], -90, { acoes: [{ clip: 'surprised', de: a, ate: b, expressao: 'worried' }, { clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'] }] })],
    camera: { tipo: 'enquadrar', alvo: 'dan', plano: 'medio', angulo: 0, elevacao: 3, aproxima: 0.9 },
    textos: batidas.map((t, k) => ({ texto: ['TOC!', 'TOC! TOC!', 'TOC! TOC! TOC!'][k], de: t, ate: r2(Math.min(t + 0.5, b)), estilo: 'destaque' })),
    efeitos: batidas.map((t) => ({ tipo: 'tremor', de: t, ate: r2(t + 0.2), intensidade: 0.3 })),
    fluxos: [neblina(a, b, 8)],
  }, 'Daniel olha para trás, aterrorizado; "TOC!" volta três vezes com tremor.');
}
// 23a — manhã seguinte: velhinho esperando no banco
{
  const a = T.s23a; const b = T.s23b;
  cena('s23a', a, b, {
    ambiente: DIA, transicao: 'fade',
    objetos: [...rua(), carro(a, b)],
    personagens: [velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b, expressao: 'happy' }, { clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'] }] })],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'medio', angulo: 55, elevacao: 4, aproxima: 0.92 },
  }, 'Manhã clara: o velhinho sentado no banco, esperando; um carro passa na rua.');
}
// 23b — outro Daniel se aproxima
{
  const a = T.s23b; const b = T.s24a;
  cena('s23b', a, b, {
    ambiente: DIA,
    objetos: rua(),
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b, expressao: 'happy' }] }),
      daniel('dan2', [-3.9, 0.2, -8.8], 0, { movimentos: [{ de: a, ate: r2(b - 0.2), para: [-3.9, -5.6], clip: 'walk' }], acoes: [{ clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'] }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'velho', plano: 'geral', angulo: 100, elevacao: 6, aproxima: 0.9 },
  }, 'Outro Daniel (mesmo visual) se aproxima do banco pela calçada.');
}
// 24a — E se fosse você...
{
  const a = T.s24a; const b = T.s24b;
  cena('s24a', a, b, {
    ambiente: DIA,
    objetos: [...rua(), carro(a, b)],
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { viraPara: [{ em: a, alvo: 'dan2' }], acoes: [{ clip: 'sit', de: a, ate: b, expressao: 'happy' }] }),
      daniel('dan2', [-3.6, 0.2, -5.6], 0, { viraPara: [{ em: a, alvo: 'velho' }], acoes: [{ clip: 'think', de: a, ate: b }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'banco', plano: 'geral', angulo: 95, elevacao: 8, deriva: 8 },
    textos: [{ texto: 'VOCÊ ABRIRIA A PORTA?', de: r2(a + 0.1), ate: b, estilo: 'pergunta' }],
  }, 'A pergunta aparece na tela; Daniel (outro) pensa diante do velhinho.');
}
// 24b — cena final com os personagens e a pergunta
{
  const a = T.s24b; const b = duracao;
  cena('s24b', a, b, {
    ambiente: DIA,
    objetos: [...rua(), carro(a, b)],
    personagens: [
      velho('velho', [BANCO[0] - 0.1, 0.2, BANCO[2]], -90, { acoes: [{ clip: 'sit', de: a, ate: b, expressao: 'happy' }] }),
      daniel('dan2', [-3.6, 0.2, -5.6], 0, { viraPara: [{ em: a, alvo: 'casa' }], acoes: [{ clip: 'look_around', de: a, ate: b, camada: 1, mascara: ['head'], expressao: 'worried' }] }),
    ],
    camera: { tipo: 'enquadrar', alvo: 'casa', plano: 'geral', angulo: 25, elevacao: 14, aproxima: 1.15 },
    textos: [{ texto: 'VOCÊ ABRIRIA A PORTA?', de: a, ate: b, estilo: 'pergunta' }],
  }, 'Cena final: os dois olham para a casa em plano aberto, câmera se afastando; pergunta na tela.');
}

const sb = {
  versao: 1,
  titulo: 'As Três Batidas',
  formato: { largura: 1080, altura: 1920, fps: 30 },
  duracao,
  audio,
  palavras: 'palavras.json',
  legendas: { ativo: true, palavrasPorBloco: 1, corDestaque: '#ffd60a' },
  ambiente: NOITE,
  cenas,
};
fs.writeFileSync(path.join(pasta, 'storyboard.json'), JSON.stringify(sb, null, 1));

const md = ['# Plano de animação — As Três Batidas', '', `Duração do áudio: ${voz.duracao}s · vídeo: ${duracao}s · cenas: ${plano.length}`, '', '| Cena | Tempo | O que acontece (movimento, luz, ação) |', '|---|---|---|',
  ...plano.map((p) => `| ${p.chave} | ${p.a}–${p.b}s | ${p.descricao} |`), '',
  'Observação: o kit não tem horário "noite"; as cenas noturnas usam o clima mais escuro disponível (chuva).'];
fs.writeFileSync(path.join(pasta, 'plano-animacao.md'), md.join('\n'));
console.log(`storyboard.json: ${cenas.length} cenas, ${duracao}s. plano-animacao.md gerado.`);
