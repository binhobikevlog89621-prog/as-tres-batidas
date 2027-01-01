"""Gera as falas com o Edge TTS (voz da própria skill) em render/vozes/NN.wav."""
import asyncio,json,os,subprocess
from pathlib import Path
import edge_tts
aqui=Path(__file__).resolve().parent; d=aqui/'render'/'vozes'; d.mkdir(parents=True,exist_ok=True)
A,F='pt-BR-AntonioNeural','pt-BR-FranciscaNeural'
V={'alex':(A,'+6%','-4Hz'),'radio':(A,'-8%','-14Hz'),'porta':(F,'-18%','-8Hz'),'fone':(F,'+6%','+0Hz')}
async def fala(i,tx,v,vez):
    voz,r,p=V[v]; m=d/f'{i:02d}.mp3'
    async with vez:
        for t in range(4):
            try: await edge_tts.Communicate(tx,voz,rate=r,pitch=p,proxy=os.environ.get('HTTPS_PROXY')).save(str(m)); break
            except Exception:
                if t==3: raise
                await asyncio.sleep(2*(t+1))
    subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-ar','48000','-ac','1',m.with_suffix('.wav')],check=True); m.unlink()
async def main():
    vez=asyncio.Semaphore(4)
    await asyncio.gather(*(fala(i,tx,v,vez) for i,(_,tx,v,_) in enumerate(json.loads((aqui/'cenas.json').read_text()))))
asyncio.run(main()); print('falas prontas')
