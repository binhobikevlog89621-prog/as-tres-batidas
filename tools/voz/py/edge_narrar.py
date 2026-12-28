"""Gera a narração com o Microsoft Edge TTS (voz grátis, precisa de internet). Uso interno de tools/voz.mjs.

Fala uma frase por vez, tira o silêncio das pontas e coloca pausas no ritmo de suspense/sobrevivência.
O próprio Edge devolve o tempo de cada palavra, então as legendas não precisam do Whisper.
Sai com erro se o áudio não prestar; aí o gerar.mjs usa a voz reserva (Kokoro).
"""
import argparse
import array
import asyncio
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import wave

import edge_tts

SR = 24000
FOLGA = 0.03  # respiro mantido antes e depois de cada frase (s)


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if c.isalnum() and not unicodedata.combining(c))


def pausa_depois(frase, pausas):
    f = frase.rstrip("\"”')]")
    if f.endswith(("…", "...")):
        return pausas["reticencias"]
    if f.endswith("?"):
        return pausas["pergunta"]
    if f.endswith("!"):
        return pausas["exclamacao"]
    return pausas["ponto"]


async def falar(frase, a, rate, voz=None, tom=None):
    """Devolve (mp3, [(palavra, inicio, fim)]) de uma frase, com novas tentativas se a rede falhar."""
    erro = None
    for tentativa in range(a.tentativas):
        try:
            mp3, marcas = bytearray(), []
            com = edge_tts.Communicate(frase, voz or a.voz, rate=rate, pitch=tom or a.tom, boundary="WordBoundary")
            async for c in com.stream():
                if c["type"] == "audio":
                    mp3 += c["data"]
                elif c["type"] == "WordBoundary":
                    ini = c["offset"] / 1e7
                    marcas.append((c["text"], ini, ini + c["duration"] / 1e7))
            if not mp3 or not marcas:
                raise RuntimeError("o Edge TTS respondeu sem áudio ou sem tempos")
            return bytes(mp3), marcas
        except Exception as e:  # noqa: BLE001 - qualquer falha de rede/serviço vale nova tentativa
            erro = e
            if tentativa + 1 < a.tentativas:
                await asyncio.sleep(1.5 * 2 ** tentativa)
    raise RuntimeError(f"Edge TTS falhou depois de {a.tentativas} tentativas: {type(erro).__name__}: {erro}")


def decodificar(mp3):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "s16le", "-ac", "1", "-ar", str(SR), "pipe:1"],
        input=mp3, capture_output=True, check=True)
    pcm = array.array("h")
    pcm.frombytes(r.stdout[: len(r.stdout) // 2 * 2])
    return pcm


def aparar(pcm):
    """Tira o silêncio das pontas. Devolve (amostras, segundos cortados no início)."""
    jan = SR // 100
    alto = [i for i in range(0, len(pcm), jan) if max(map(abs, pcm[i:i + jan])) > 250]
    if not alto:
        raise RuntimeError("frase saiu muda")
    folga = int(FOLGA * SR)
    ini = max(0, alto[0] - folga)
    fim = min(len(pcm), alto[-1] + jan + folga)
    return pcm[ini:fim], ini / SR


def tempos(tokens, marcas, dur):
    """Casa as palavras do roteiro (com pontuação) com os tempos do Edge, letra por letra."""
    alvo = [(c, k) for k, t in enumerate(tokens) for c in norm(t)]
    fala = []
    for texto, ini, fim in marcas:
        letras = norm(texto)
        for j, c in enumerate(letras):
            passo = (fim - ini) / len(letras)
            fala.append((c, ini + j * passo, ini + (j + 1) * passo))
    ini_, fim_ = [None] * len(tokens), [None] * len(tokens)
    sm = difflib.SequenceMatcher(None, [x[0] for x in alvo], [x[0] for x in fala], autojunk=False)
    for b in sm.get_matching_blocks():
        for j in range(b.size):
            k = alvo[b.a + j][1]
            _, i0, f0 = fala[b.b + j]
            ini_[k] = i0 if ini_[k] is None else ini_[k]
            fim_[k] = f0
    casadas = sum(x is not None for x in ini_)
    i = 0
    while i < len(tokens):  # sem par: reparte o espaço entre as vizinhas
        if ini_[i] is not None:
            i += 1
            continue
        j = i
        while j < len(tokens) and ini_[j] is None:
            j += 1
        t0 = fim_[i - 1] if i else 0.0
        t1 = max(ini_[j] if j < len(tokens) else dur, t0 + 0.05 * (j - i))
        for k in range(i, j):
            ini_[k] = t0 + (t1 - t0) * (k - i) / (j - i)
            fim_[k] = t0 + (t1 - t0) * (k - i + 1) / (j - i)
        i = j
    return ini_, fim_, casadas


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--texto", required=True)
    ap.add_argument("--saida", required=True, help="arquivo .mp3 de saída")
    ap.add_argument("--palavras", required=True, help="palavras.json de saída")
    ap.add_argument("--voz", default="pt-BR-AntonioNeural")
    ap.add_argument("--velocidade", type=float, default=0.95)
    ap.add_argument("--tom", default="-4Hz")
    ap.add_argument("--pausas", default="{}", help="JSON com ponto, exclamacao, pergunta, reticencias (s)")
    ap.add_argument("--tentativas", type=int, default=4)
    a = ap.parse_args()

    pausas = {"ponto": 0.35, "exclamacao": 0.3, "pergunta": 0.5, "reticencias": 0.7, **json.loads(a.pausas)}
    rate = f"{round((a.velocidade - 1) * 100):+d}%"
    texto = open(a.texto, encoding="utf-8").read().strip()
    frases = [f.strip() for f in re.split(r"(?<=[.!?…])\s+", texto) if norm(f)]
    if not frases:
        raise RuntimeError("texto vazio")

    # Diálogo (opcional): vozes.json ao lado do texto diz quem fala cada frase.
    elenco = {}
    arq = os.path.join(os.path.dirname(os.path.abspath(a.texto)), "vozes.json")
    if os.path.exists(arq):
        elenco = json.load(open(arq, encoding="utf-8"))
        if len(elenco["frases"]) != len(frases):
            raise RuntimeError(f"vozes.json tem {len(elenco['frases'])} falas, o texto tem {len(frases)}")
        pausas.update(elenco.get("pausas", {}))

    inicio = time.time()
    audio, palavras, casadas = array.array("h"), [], 0
    vagas = asyncio.Semaphore(6)  # várias frases ao mesmo tempo: o Edge demora alguns segundos por frase

    async def uma(n, frase):
        v = elenco.get("vozes", {}).get(elenco["frases"][n], {}) if elenco else {}
        r = f"{round((v['velocidade'] - 1) * 100):+d}%" if "velocidade" in v else rate
        async with vagas:
            return await falar(frase, a, r, v.get("voz"), v.get("tom"))

    faladas = await asyncio.gather(*(uma(n, f) for n, f in enumerate(frases)))
    for n, frase in enumerate(frases):
        mp3, marcas = faladas[n]
        pcm, corte = aparar(decodificar(mp3))
        t0, dur = len(audio) / SR, len(pcm) / SR
        tokens = frase.split()
        ini, fim, ok = tempos(tokens, [(p, max(0, i - corte), max(0, f - corte)) for p, i, f in marcas], dur)
        casadas += ok
        for k, tok in enumerate(tokens):
            i = min(ini[k], dur - 0.03)
            palavras.append({"palavra": tok, "inicio": round(t0 + i, 3), "fim": round(t0 + max(i + 0.03, min(fim[k], dur)), 3)})
        audio.extend(pcm)
        if n + 1 < len(frases):
            audio.extend(array.array("h", bytes(2 * int(SR * pausa_depois(frase, pausas)))))
    for p, q in zip(palavras, palavras[1:]):  # uma palavra nunca volta no tempo nem invade a próxima
        q["inicio"] = max(q["inicio"], p["inicio"])
        p["fim"] = max(p["inicio"], min(p["fim"], q["inicio"]))

    dur = len(audio) / SR
    cobertura = casadas / len(palavras)
    if cobertura < 0.9:
        raise RuntimeError(f"tempos ruins: só {cobertura:.0%} das palavras casaram")
    if not 0.12 <= dur / len(palavras) <= 1.5:
        raise RuntimeError(f"duração estranha: {dur:.1f}s para {len(palavras)} palavras")

    parcial = a.saida + ".parcial.mp3"
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "n.wav")
        with wave.open(wav, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(audio.tobytes())
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "160k", parcial], check=True)
    os.replace(parcial, a.saida)
    with open(a.palavras, "w", encoding="utf-8") as f:
        json.dump(palavras, f, ensure_ascii=False, indent=1)
    print(json.dumps({"duracao": round(dur, 3), "cobertura": round(cobertura, 3), "tempoSintese": round(time.time() - inicio, 2)}))


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:  # noqa: BLE001 - mensagem curta para o gerar.mjs
        print(f"{e}", file=sys.stderr)
        sys.exit(1)
