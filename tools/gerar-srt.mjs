// Gera legendas .srt (3 palavras por bloco) a partir de palavras.json. Uso: node tools/gerar-srt.mjs projects/<nome>
import fs from 'node:fs';
import path from 'node:path';
const pasta = path.resolve(process.argv[2] || 'projects/as-tres-batidas');
const pal = JSON.parse(fs.readFileSync(path.join(pasta, 'palavras.json'), 'utf8'));
const ts = (t) => { const ms = Math.round(t * 1000); const p = (n, l = 2) => String(n).padStart(l, '0'); return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
const out = []; let n = 0;
for (let i = 0; i < pal.length; i += 3) {
  const g = pal.slice(i, i + 3);
  out.push(`${++n}\n${ts(g[0].inicio)} --> ${ts(g[g.length - 1].fim)}\n${g.map((w) => w.palavra).join(' ')}\n`);
}
fs.writeFileSync(path.join(pasta, 'legendas.srt'), out.join('\n'));
console.log(`legendas.srt: ${n} blocos`);
