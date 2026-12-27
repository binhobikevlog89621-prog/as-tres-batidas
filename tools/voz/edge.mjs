// Voz PADRÃO: Microsoft Edge TTS (Antônio, pt-BR). Grátis, sem chave, mas precisa de internet.
// Instala sozinha a biblioteca (poucos MB) em .voz-edge/. Para desinstalar: apague essa pasta.

import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { acharPython } from './diagnostico.mjs';

const aqui = path.dirname(fileURLToPath(import.meta.url));

// Ritmo de suspense/sobrevivência: um pouco mais lento, um pouco mais grave e com pausas que respiram.
export const EDGE_PADRAO = {
  voz: 'pt-BR-AntonioNeural',
  velocidade: 0.95,
  tom: '-4Hz',
  pausas: { ponto: 0.35, exclamacao: 0.3, pergunta: 0.5, reticencias: 0.7 },
};

const ultimasLinhas = (r, n = 8) => `${r.error?.message || r.stderr || r.stdout || 'sem mensagem'}`.trim().split('\n').slice(-n).join('\n');

export function garantirEdge(raiz) {
  const venv = path.join(raiz, '.voz-edge');
  const py = process.platform === 'win32' ? path.join(venv, 'Scripts', 'python.exe') : path.join(venv, 'bin', 'python');
  const req = path.join(aqui, 'requirements-edge.txt');
  const marca = path.join(venv, 'instalado.txt');
  const versao = fs.readFileSync(req, 'utf8');
  if (fs.existsSync(py) && fs.existsSync(marca) && fs.readFileSync(marca, 'utf8') === versao) return py;
  const python = acharPython();
  if (!python) throw new Error('Python 3 não encontrado.');
  console.log('Instalando a voz Antônio (edge-tts) em .voz-edge/…');
  const [cmd, ...rest] = python.cmd;
  const v = spawnSync(cmd, [...rest, '-m', 'venv', venv], { encoding: 'utf8' });
  if (v.status !== 0) throw new Error(`Não consegui criar o ambiente Python: ${ultimasLinhas(v)}`);
  const p = spawnSync(py, ['-m', 'pip', 'install', '-q', '--disable-pip-version-check', '-r', req], { encoding: 'utf8' });
  if (p.status !== 0) throw new Error(`Falha ao instalar o edge-tts: ${ultimasLinhas(p)}`);
  fs.writeFileSync(marca, versao);
  return py;
}

export function gerarEdge(raiz, { texto, saida, palavras, voz, velocidade, tom, pausas }) {
  if (process.env.EDGE_SIMULAR_FALHA === '1') throw new Error('falha simulada para testar a reserva');
  const py = garantirEdge(raiz);
  const r = spawnSync(py, [
    path.join(aqui, 'py', 'edge_narrar.py'), '--texto', texto, '--saida', saida, '--palavras', palavras,
    '--voz', voz, '--velocidade', String(velocidade), `--tom=${tom}`, '--pausas', JSON.stringify(pausas),
  ], { encoding: 'utf8', env: { ...process.env, PYTHONUTF8: '1', PYTHONIOENCODING: 'utf-8' }, maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error(ultimasLinhas(r, 3));
  return JSON.parse(r.stdout.trim().split('\n').pop());
}
