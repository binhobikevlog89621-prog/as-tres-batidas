"""Gera as falas com o Edge TTS. Cada frase é gravada inteira e depois dividida nas cenas, no intervalo entre as palavras."""
import asyncio,json,os,subprocess
from pathlib import Path
import edge_tts,numpy as np,soundfile as sf
aqui=Path(__file__).resolve().parent; d=aqui/'render'/'vozes'; d.mkdir(parents=True,exist_ok=True)
A='en-US-AndrewNeural'   # narrador; o herói é a mesma voz com mais energia; a menina tem voz de criança
V={'alex':(A,'+4%','+0Hz'),'susp':(A,'-5%','-3Hz'),'velho':('en-US-RogerNeural','+8%','-6Hz'),'heroi':(A,'+12%','+9Hz'),'heroi2':(A,'-2%','+6Hz'),'anagrito':('en-US-AnaNeural','-12%','+22Hz'),'ana':('en-US-AnaNeural','-4%','+0Hz')}

cenas=json.loads((aqui/'cenas.json').read_text())
grupos=[]
for i,c in enumerate(cenas):
    if i and not cenas[i-1][3]: grupos[-1].append(i)   # pausa 0 = a frase continua na próxima cena
    else: grupos.append([i])
async def frase(g,vez):
    voz,r,p=V[cenas[g[0]][2]]; m=d/f'{g[0]:02d}.mp3'; tx=' '.join(cenas[i][1] for i in g)
    async with vez:
        for t in range(9):
            try:
                pal=[]
                with open(m,'wb') as f:
                    async for k in edge_tts.Communicate(tx,voz,rate=r,pitch=p,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
                        if k['type']=='audio': f.write(k['data'])
                        elif k['type']=='WordBoundary': pal+=[(k['offset']/1e7,(k['offset']+k['duration'])/1e7)]*len(k['text'].split())   # "438 dias" vem como uma palavra só
                break
            except Exception:
                if t==8: raise
                await asyncio.sleep(1+t)
    w=m.with_suffix('.tmp.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-ar','48000','-ac','1',w],check=True); m.unlink()
    a,sr=sf.read(w); w.unlink(); a=a*.8/max(abs(a)); n=0; ant=0
    assert len(pal)==len(tx.split()),(tx,len(pal))
    for i in g:
        n+=len(cenas[i][1].split()); fim=len(a)
        if i!=g[-1]:
            lo,hi=int((pal[n-1][1]-.05)*sr),int((pal[n][0]+.03)*sr); e=np.convolve(a[lo:hi]**2,np.ones(480)/480,'same'); fim=lo+int(np.argmin(e))
        sf.write(d/f'{i:02d}.wav',a[ant:fim],sr); ant=fim
grupos=[g for g in grupos if not all((d/f'{i:02d}.wav').exists() for i in g)]   # só grava o que falta
async def main():
    vez=asyncio.Semaphore(3); await asyncio.gather(*(frase(g,vez) for g in grupos))
asyncio.run(main()); print('falas prontas')
