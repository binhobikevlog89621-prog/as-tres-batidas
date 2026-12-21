// Trilha do vídeo: narração + efeitos sonoros + música de fundo, tudo SINTETIZADO aqui (original, sem direitos autorais).
// O kit não traz arquivos de som; este script cria os sons por síntese e mistura com a narração usando o ffmpeg.
// Entrada: narracao.wav e sons.json (gerado por gerar-storyboard.mjs). Saída: trilha.wav
// Rode: node projects/<nome>/mixar-sons.mjs projects/<nome>

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const pasta = path.resolve(process.argv[2] || path.dirname(new URL(import.meta.url).pathname));
const SR = 44100;
const voz = JSON.parse(fs.readFileSync(path.join(pasta, 'voz.json'), 'utf8'));
const sons = JSON.parse(fs.readFileSync(path.join(pasta, 'sons.json'), 'utf8'));
const DUR = sons.duracao;
const N = Math.ceil(DUR * SR);

// ---------- narração (decodificada pelo ffmpeg para float32 mono 44.1k) ----------
const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', path.join(pasta, voz.audio), '-f', 'f32le', '-ac', '1', '-ar', String(SR), '-'], { maxBuffer: 1 << 30 });
const narr = new Float32Array(raw.buffer, raw.byteOffset, raw.length / 4);

// ---------- utilidades de síntese ----------
let seed = 12345;
const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff * 2 - 1; };
const buf = (seg) => new Float32Array(Math.ceil(seg * SR));
const add = (dst, src, t, ganho = 1) => { const o = Math.round(t * SR); for (let i = 0; i < src.length && o + i < dst.length; i++) if (o + i >= 0) dst[o + i] += src[i] * ganho; };
function lowpass(x, fc) { const a = 1 - Math.exp(-2 * Math.PI * fc / SR); let y = 0; for (let i = 0; i < x.length; i++) { y += a * (x[i] - y); x[i] = y; } return x; }
function highpass(x, fc) { const a = Math.exp(-2 * Math.PI * fc / SR); let px = 0, py = 0; for (let i = 0; i < x.length; i++) { const y = a * (py + x[i] - px); px = x[i]; py = y; x[i] = y; } return x; }
function pluck(freq, seg, brilho = 0.5) { // Karplus-Strong (corda dedilhada, som de violão/ukulele)
  const out = buf(seg); const L = Math.max(2, Math.round(SR / freq)); const linha = new Float32Array(L);
  for (let i = 0; i < L; i++) linha[i] = rnd();
  let idx = 0;
  for (let i = 0; i < out.length; i++) { const a = linha[idx], b = linha[(idx + 1) % L]; const v = (a * brilho + b * (1 - brilho)) * 0.996; out[i] = a; linha[idx] = v; idx = (idx + 1) % L; }
  return out;
}
const tom = (fn, seg) => { const o = buf(seg); let fase = 0; for (let i = 0; i < o.length; i++) { const t = i / SR; const [f, amp] = fn(t); fase += 2 * Math.PI * f / SR; o[i] = Math.sin(fase) * amp; } return o; };
const ruido = (seg, env) => { const o = buf(seg); for (let i = 0; i < o.length; i++) o[i] = rnd() * env(i / SR); return o; };

// ---------- efeitos ----------
const SFX = {
  moeda: () => { const o = buf(0.9);
    add(o, tom((t) => [2093, 0.5 * Math.exp(-14 * t)], 0.3), 0); add(o, tom((t) => [3136, 0.3 * Math.exp(-14 * t)], 0.3), 0);
    add(o, tom((t) => [2637, 0.5 * Math.exp(-5 * t)], 0.8), 0.09); add(o, tom((t) => [3951, 0.25 * Math.exp(-6 * t)], 0.8), 0.09);
    add(o, highpass(ruido(0.08, (t) => Math.exp(-50 * t)), 3000), 0, 0.4); return o; },
  caixa: () => { const o = buf(1.1); // caixa registradora: gaveta + sininho
    add(o, lowpass(ruido(0.25, (t) => Math.exp(-14 * t)), 1200), 0, 0.7);
    add(o, tom((t) => [1760, 0.45 * Math.exp(-4 * t)], 1), 0.18); add(o, tom((t) => [2637, 0.3 * Math.exp(-4 * t)], 1), 0.18); return o; },
  passos: () => { const o = buf(1.8); for (let k = 0; k < 4; k++) add(o, lowpass(ruido(0.12, (t) => Math.exp(-45 * t)), 700), k * 0.42, 0.9); return o; },
  porta: () => { const o = buf(1.0); // rangido + batida
    add(o, tom((t) => [220 + 60 * Math.sin(t * 23), 0.18 * Math.sin(Math.PI * Math.min(1, t / 0.6))], 0.6), 0);
    add(o, tom((t) => [70, 0.9 * Math.exp(-18 * t)], 0.35), 0.6); add(o, lowpass(ruido(0.2, (t) => Math.exp(-30 * t)), 900), 0.6, 0.6); return o; },
  batida: () => { const o = buf(0.7); for (const k of [0, 0.2, 0.4]) { add(o, tom((t) => [140, 0.8 * Math.exp(-30 * t)], 0.15), k); add(o, lowpass(ruido(0.08, (t) => Math.exp(-70 * t)), 1500), k, 0.6); } return o; },
  campainha: () => { const o = buf(1.6); add(o, tom((t) => [988, 0.5 * Math.exp(-3 * t)], 0.9), 0); add(o, tom((t) => [784, 0.5 * Math.exp(-3 * t)], 1.1), 0.45); return o; },
  apito_sobe: () => tom((t) => [500 + 1600 * t / 0.6, 0.35 * Math.sin(Math.PI * t / 0.6)], 0.6),
  apito_desce: () => tom((t) => [1900 - 1500 * t / 0.7, 0.35 * Math.sin(Math.PI * t / 0.7)], 0.7),
  boing: () => tom((t) => [160 + 90 * Math.sin(2 * Math.PI * 11 * t) * Math.exp(-2.5 * t) + 60 * t, 0.7 * Math.exp(-2.2 * t)], 1.2),
  whoosh: () => { const o = ruido(0.9, (t) => Math.sin(Math.PI * t / 0.9) ** 2 * 0.8); return highpass(lowpass(o, 2500), 300); },
  pancada: () => { const o = buf(0.5); add(o, tom((t) => [90 - 40 * t, 1 * Math.exp(-14 * t)], 0.5), 0); add(o, lowpass(ruido(0.25, (t) => Math.exp(-25 * t)), 1800), 0, 0.8); return o; },
  tv: () => { const o = buf(3); for (let k = 0; k < 7; k++) add(o, tom((t) => [300 + (k % 3) * 120, 0.08 * Math.exp(-6 * t)], 0.35), k * 0.4); return o; },
  risada: () => { const o = buf(1.3); for (let k = 0; k < 5; k++) add(o, tom((t) => [420 - k * 15 + 30 * Math.sin(t * 60), 0.25 * Math.sin(Math.PI * t / 0.18)], 0.18), k * 0.22); return lowpass(o, 3000); },
  escavadeira: () => { const o = lowpass(ruido(3, (t) => 0.6 * Math.min(1, t * 3) * Math.min(1, (3 - t) * 2)), 250); add(o, tom((t) => [38 + 6 * Math.sin(t * 9), 0.5], 3), 0); return o; },
  concreto: () => { const o = buf(0.6); add(o, lowpass(ruido(0.4, (t) => Math.exp(-12 * t)), 2500), 0, 0.9); add(o, tom((t) => [180, 0.6 * Math.exp(-25 * t)], 0.2), 0); return o; },
  trinco: () => { const o = buf(0.8); for (const k of [0, 0.15, 0.3]) add(o, highpass(ruido(0.05, (t) => Math.exp(-80 * t)), 2000), k, 0.8); add(o, tom((t) => [900, 0.2 * Math.exp(-30 * t)], 0.1), 0.32); return o; },
  arrombar: () => { const o = buf(1.2); add(o, tom((t) => [60, 1 * Math.exp(-8 * t)], 0.8), 0); add(o, lowpass(ruido(1, (t) => Math.exp(-5 * t)), 3000), 0, 0.8); return o; },
  rangido: () => tom((t) => [180 + 90 * Math.sin(t * 17) + 40 * t, 0.22 * Math.sin(Math.PI * Math.min(1, t / 1.6))], 1.6),
  chiado: () => { const o = highpass(ruido(2.5, (t) => 0.35 * Math.min(1, t * 6) * Math.min(1, (2.5 - t) * 4)), 1500); return o; },
  susto: () => { const o = buf(2); for (const f of [233, 247, 262, 466]) add(o, tom((t) => [f * (1 + 0.01 * Math.sin(t * 30)), 0.22 * Math.exp(-1.2 * t)], 2), 0); add(o, lowpass(ruido(0.4, (t) => Math.exp(-6 * t)), 1500), 0, 0.6); return o; },
  papel: () => { const o = buf(0.7); for (let k = 0; k < 6; k++) add(o, highpass(ruido(0.09, (t) => Math.exp(-30 * t)), 2500), k * 0.09 + rnd() * 0.02, 0.5); return o; },
  vento: () => { const o = ruido(4, (t) => 0.5 * Math.sin(Math.PI * t / 4) * (0.6 + 0.4 * Math.sin(t * 2.3))); return highpass(lowpass(o, 900), 150); },
  impacto: () => { const o = buf(2.5); add(o, tom((t) => [48 - 10 * t, 1 * Math.exp(-2.2 * t)], 2.5), 0); add(o, lowpass(ruido(0.6, (t) => Math.exp(-6 * t)), 400), 0, 0.9); return o; },
  clique: () => { const o = buf(0.4); add(o, highpass(ruido(0.03, (t) => Math.exp(-150 * t)), 3000), 0, 0.9); add(o, highpass(ruido(0.04, (t) => Math.exp(-120 * t)), 2000), 0.12, 0.7); add(o, tom((t) => [3200, 0.15 * Math.exp(-40 * t)], 0.1), 0.12); return o; },
  chuva: (e) => { const d = e.dur || 4; const o = ruido(d, (t) => 0.5 * Math.min(1, t / 0.8) * Math.min(1, (d - t) / 0.8)); highpass(lowpass(o, 5000), 700); for (let k = 0; k < d * 6; k++) add(o, highpass(ruido(0.02, (t) => Math.exp(-200 * t)), 3000), Math.abs(rnd()) * d, 0.25); return o; },
  motor: (e) => { const d = e.dur || 3; const o = lowpass(ruido(d, (t) => 0.5 * Math.min(1, t / 0.6) * Math.min(1, (d - t) / 0.6)), 180); add(o, tom((t) => [32 + 4 * Math.sin(t * 7), 0.45 * Math.min(1, t / 0.6) * Math.min(1, (d - t) / 0.6)], d), 0); return o; },
  freio: () => { const o = buf(1.4); add(o, tom((t) => [1900 - 300 * t, 0.12 * Math.sin(Math.PI * t / 1.2)], 1.2), 0); add(o, highpass(ruido(1.2, (t) => 0.3 * Math.sin(Math.PI * t / 1.2)), 2500), 0, 0.4); return o; },
  pneumatica: () => { const o = highpass(ruido(1.1, (t) => 0.7 * Math.exp(-2.5 * t) * Math.min(1, t * 40)), 1200); add(o, tom((t) => [90, 0.5 * Math.exp(-20 * t)], 0.3), 0.9); return o; },
  plim: () => { const o = buf(1.2); [1047, 1319, 1568, 2093].forEach((f, k) => add(o, tom((t) => [f, 0.3 * Math.exp(-4 * t)], 1), k * 0.08)); return o; },
};

const efeitos = new Float32Array(N);
for (const e of sons.efeitos) {
  if (!SFX[e.som]) throw new Error(`Som desconhecido: ${e.som}`);
  add(efeitos, SFX[e.som](e), e.t, e.ganho ?? 0.5);
}

// ---------- fundo sombrio (drone grave + pulsos lentos, suspense) ----------
const musica = new Float32Array(N);
{
  let f1 = 0, f2 = 0, f3 = 0;
  for (let i = 0; i < N; i++) {
    const t = i / SR;
    const tens = Math.min(1, t / DUR * 1.3); // a tensão cresce ao longo do vídeo
    f1 += 2 * Math.PI * 55 / SR; f2 += 2 * Math.PI * (55 * 1.498 + 0.3) / SR; f3 += 2 * Math.PI * (110 * 1.06) / SR; // quinta + semitom (dissonante)
    const lfo = 0.6 + 0.4 * Math.sin(2 * Math.PI * 0.07 * t);
    musica[i] = (0.5 * Math.sin(f1) + 0.3 * Math.sin(f2) + 0.12 * tens * Math.sin(f3)) * lfo + 0.05 * rnd();
  }
  lowpass(musica, 600);
  // batida de coração lenta, mais rápida no fim
  for (let t = 4; t < DUR - 3; ) { const bpm = 50 + 40 * (t / DUR); add(musica, tom((u) => [50, 0.9 * Math.exp(-18 * u)], 0.3), t); add(musica, tom((u) => [45, 0.6 * Math.exp(-18 * u)], 0.3), t + 0.22); t += 60 / bpm; }
}
// trechos de silêncio (a música some, com fade)
for (const [ini, fim] of sons.silencio || []) {
  const i0 = Math.max(0, Math.floor((ini - 0.6) * SR)), i1 = Math.min(N, Math.ceil((fim + 0.6) * SR));
  for (let i = i0; i < i1; i++) { const t = i / SR; const g = t < ini ? (ini - t) / 0.6 : t > fim ? (t - fim) / 0.6 : 0; musica[i] *= Math.min(1, Math.max(0, g)); }
}
// "ducking": a música abaixa quando a narração fala
const env = new Float32Array(N); let e = 0;
for (let i = 0; i < N; i++) { const v = Math.abs(narr[i] || 0); e = v > e ? e + (v - e) * 0.01 : e * 0.99993; env[i] = e; }
const fimMus = Math.round((DUR - 2.5) * SR);
for (let i = 0; i < N; i++) {
  const duck = env[i] > 0.02 ? 0.6 : 1;
  const fade = Math.min(1, i / (1.5 * SR)) * (i > fimMus ? Math.max(0, 1 - (i - fimMus) / (2.5 * SR)) : 1);
  musica[i] *= 0.2 * duck * fade;
}

// ---------- mistura ----------
const out = new Float32Array(N);
let pico = 0;
for (let i = 0; i < N; i++) { out[i] = (narr[i] || 0) + efeitos[i] * 0.55 + musica[i]; pico = Math.max(pico, Math.abs(out[i])); }
const norm = pico > 0.95 ? 0.95 / pico : 1;
const pcm = Buffer.alloc(N * 4);
for (let i = 0; i < N; i++) pcm.writeFloatLE(out[i] * norm, i * 4);
execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'f32le', '-ar', String(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', path.join(pasta, 'trilha.wav')], { input: pcm, maxBuffer: 1 << 30 });
console.log(`trilha.wav: ${DUR}s, ${sons.efeitos.length} efeitos, música de fundo com ducking.`);
