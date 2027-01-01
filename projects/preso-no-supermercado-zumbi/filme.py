"""Roda o motor B14 da skill com os letreiros em português (sem alterar a skill)."""
import sys,runpy,os
from pathlib import Path
b14=Path(os.environ.get('B14',Path.home()/'.claude/skills/directing-stickman-videos/scripts/b14'))
sys.path[:0]=[str(b14/'engine'),str(b14)]
import story42,movie42
sys.path.insert(0,str(Path(__file__).resolve().parent)); sys.dont_write_bytecode=True
import cenas_zumbi
story42.direct=cenas_zumbi.direcao
import run,cast40,outside42
PT={'CLOSED':'FECHADO','ENTRY':'ENTRADA','TIME LEFT':'TEMPO','ON':'LIGADO','OFF':'SEM LUZ','RESERVE':'ESTOQUE','EXIT':'SAÍDA','EXIT >':'SAÍDA >','NO SIGNAL':'SEM SINAL','MARKET':'MERCADO'}
outside42.SITES['market']=('MERCADO',)+outside42.SITES['market'][1:]
txt0=cast40.txt
def txt(x,y,s,*a,**k):
    s=PT.get(s,s)
    if isinstance(s,str) and s.startswith('DAY '): s='DIA '+s[4:]
    a=list(a)
    if len(a)>2 and a[2] and a[2]>150 and abs(x-240)<25: a[2]=128  # cabe no quadro vertical
    return txt0(x,y,s,*a,**k)
for m in list(sys.modules.values()):
    if getattr(m,'txt',None) is txt0: m.txt=txt
# FAIXA=i/n renderiza só um pedaço (para rodar em paralelo)
if os.environ.get('FAIXA'):
    i,n=map(int,os.environ['FAIXA'].split('/')); orig=run.render
    def parte(movie,output):
        a,b=movie.end*i//n,movie.end*(i+1)//n; f=movie.frame
        class M: end=b-a; frame=staticmethod(lambda k:f(a+k))
        orig(M,output)
    run.render=parte
run.main()
