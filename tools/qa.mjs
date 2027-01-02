// QA do vídeo final de um curto (ver docs/qualidade-curtos.md).
//   node tools/qa.mjs <video.mp4> [--humor] [--roteiro falas.txt] [--transcricao ouvido.txt] [--voz voz.wav] [--json]
// --voz: faixa só de voz; sem ela, as pausas são medidas na mistura (música esconde pausa).

import fs from 'node:fs';
import { spawnSync } from 'node:child_process';

const args = process.argv.slice(2);
const valor = (n) => { const i = args.indexOf(`--${n}`); return i >= 0 ? args[i + 1] : undefined; };
const comValor = ['roteiro', 'transcricao', 'voz'];
const video = args.find((a, i) => !a.startsWith('--') && !comValor.includes((args[i - 1] || '').slice(2)));
if (!video || !fs.existsSync(video)) { console.error('Uso: node tools/qa.mjs <video.mp4> [--humor] [--roteiro t.txt] [--transcricao t.txt] [--voz voz.wav]'); process.exit(1); }
for (const n of comValor) if (args.includes(`--${n}`) && !fs.existsSync(valor(n) || '')) { console.error(`Não achei o arquivo de --${n}`); process.exit(1); }

const erros = []; const avisos = []; const ok = [];
const roda = (cmd, a) => { const r = spawnSync(cmd, a, { encoding: 'utf8', maxBuffer: 1 << 28 }); if (r.error || r.status !== 0) { console.error(`${cmd} falhou: ${r.error?.message || r.stderr.slice(-400)}`); process.exit(1); } return r; };
const info = JSON.parse(roda('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', video]).stdout);
const v = info.streams.find((s) => s.codec_type === 'video');
const a = info.streams.find((s) => s.codec_type === 'audio');
if (!v || !a) { console.error('O arquivo precisa ter vídeo e áudio.'); process.exit(1); }
const dur = parseFloat(v.duration || info.format.duration);

// duração e formato
if (args.includes('--humor')) (dur < 29.5 || dur > 42.5 ? erros : ok).push(`Duração ${dur.toFixed(1)}s (alvo do humor: 30–42s)`);
else ok.push(`Duração ${dur.toFixed(1)}s`);
(v.width === 1080 && v.height === 1920 ? ok : erros).push(`Formato ${v.width}×${v.height}`);
const dif = Math.abs(dur - parseFloat(a.duration || dur));
(dif > 0.15 ? erros : ok).push(`Diferença entre vídeo e áudio: ${dif.toFixed(2)}s`);

// silêncios
const silencios = (arq, db, min) => {
  const s = roda('ffmpeg', ['-hide_banner', '-nostats', '-i', arq, '-vn', '-af', `silencedetect=n=${db}dB:d=${min}`, '-f', 'null', '-']).stderr;
  const ini = [...s.matchAll(/silence_start: (-?[\d.]+)/g)].map((m) => Math.max(0, +m[1]));
  const fim = [...s.matchAll(/silence_end: ([\d.]+)/g)].map((m) => +m[1]);
  return ini.map((t, i) => [t, fim[i] ?? dur]);
};
const mudo = silencios(video, -50, 0.3).filter(([, f]) => f >= dur - 0.05);
(mudo.length ? erros : ok).push(mudo.length ? `Sobra de silêncio no fim: ${(dur - mudo[0][0]).toFixed(2)}s` : 'Sem silêncio sobrando no fim');
if (valor('voz')) {
  const p = silencios(valor('voz'), -42, 0.1);
  const meio = p.filter(([i, f]) => i > 0.05 && f < dur - 0.4);
  const longas = meio.filter(([i, f]) => f - i > 0.6);
  const medias = meio.filter(([i, f]) => f - i > 0.35 && f - i <= 0.6);
  (longas.length ? erros : ok).push(longas.length ? `Pausa morta na voz: ${longas.map(([i, f]) => `${i.toFixed(1)}s (${(f - i).toFixed(2)}s)`).join(', ')}` : 'Nenhuma pausa acima de 0,6s na voz');
  if (medias.length) avisos.push(`Pausas de 0,35 a 0,6s, confirme que fazem parte da piada: ${medias.map(([i]) => `${i.toFixed(1)}s`).join(', ')}`);
  const ult = p[p.length - 1];
  const sobra = ult && ult[1] >= Math.min(dur, parseFloat(JSON.parse(roda('ffprobe', ['-v', 'error', '-show_format', '-of', 'json', valor('voz')]).stdout).format.duration)) - 0.05 ? dur - ult[0] : 0;
  (sobra > 0.45 ? erros : ok).push(`Tempo depois da última palavra: ${sobra.toFixed(2)}s (ideal até 0,35s)`);
} else avisos.push('Sem --voz: pausas entre falas não foram medidas.');

// volume e imagem
const s = roda('ffmpeg', ['-hide_banner', '-nostats', '-i', video, '-vf', 'scale=270:-2,blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0003:d=0.6', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-']).stderr;
const lufs = +(s.match(/I:\s+(-?[\d.]+) LUFS/g)?.pop()?.match(/-?[\d.]+/)[0] ?? NaN);
const pico = +(s.match(/Peak:\s+(-?[\d.]+) dBFS/g)?.pop()?.match(/-?[\d.]+/)[0] ?? NaN);
(lufs > -17 && lufs < -12 ? ok : erros).push(`Volume ${lufs} LUFS (entre -17 e -12)`);
(pico <= -1 ? ok : erros).push(`Pico ${pico} dBFS (até -1)`);
const pretos = [...s.matchAll(/black_start:([\d.]+)/g)].map((m) => m[1]);
const parados = [...s.matchAll(/freeze_start: ([\d.]+)/g)].map((m) => m[1]);
(pretos.length ? erros : ok).push(pretos.length ? `Tela preta em ${pretos.join(', ')}s` : 'Sem tela preta');
(parados.length ? erros : ok).push(parados.length ? `Imagem congelada em ${parados.join(', ')}s` : 'Sem imagem congelada');

// roteiro × o que foi ouvido
if (valor('roteiro') && valor('transcricao')) {
  const limpa = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^\p{L}\p{N}\s]/gu, ' ').split(/\s+/).filter(Boolean);
  const R = limpa(fs.readFileSync(valor('roteiro'), 'utf8')); const T = limpa(fs.readFileSync(valor('transcricao'), 'utf8'));
  const m = Array.from({ length: R.length + 1 }, () => new Int32Array(T.length + 1));
  for (let i = R.length - 1; i >= 0; i--) for (let j = T.length - 1; j >= 0; j--) m[i][j] = R[i] === T[j] ? m[i + 1][j + 1] + 1 : Math.max(m[i + 1][j], m[i][j + 1]);
  const falta = []; const extra = [];
  for (let i = 0, j = 0; i < R.length || j < T.length;) {
    if (i < R.length && j < T.length && R[i] === T[j]) { i++; j++; } else if (j >= T.length || (i < R.length && m[i + 1][j] >= m[i][j + 1])) falta.push(R[i++]); else extra.push(T[j++]);
  }
  const acerto = R.length ? m[0][0] / R.length : 0;
  (acerto < 0.85 ? erros : ok).push(`Fala × roteiro: ${(acerto * 100).toFixed(0)}% das palavras reconhecidas`);
  if (falta.length || extra.length) avisos.push(`Confira uma a uma (erro da voz ou do reconhecimento?) — faltou: ${falta.join(', ') || 'nada'} | ouvido a mais: ${extra.join(', ') || 'nada'}`);
} else erros.push('Falta conferir a fala: passe --roteiro e --transcricao.');

if (args.includes('--json')) console.log(JSON.stringify({ ok: !erros.length, erros, avisos, passou: ok }, null, 2));
else { for (const x of ok) console.log(`  ✓ ${x}`); for (const x of avisos) console.log(`  ! ${x}`); for (const x of erros) console.log(`  ✗ ${x}`); console.log(erros.length ? `\nREPROVADO: ${erros.length} erro(s).` : '\nAPROVADO nas medições. Falta olhar os quadros e ouvir uma vez.'); }
process.exit(erros.length ? 1 : 0);
