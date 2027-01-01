"""Finalização da skill (voz + efeitos + legenda) com legenda branca grossa, boa para celular."""
import os,sys
from pathlib import Path
s=Path(os.environ.get('SKILL',Path.home()/'.claude/skills/directing-stickman-videos'))/'scripts/b-finish.py'
src=s.read_text()
for a,b in (("'B14':('ComicNeue-Bold',68,'#221a27','#fff3f3',6)","'B14':('ArchivoBlack',66,'#ffffff','#17100f',11)"),
            ("st=min(end,max(ts+1,z/R+.16))","st=end-.04")):
    assert a in src,'a skill mudou'; src=src.replace(a,b)
exec(compile(src,str(s),'exec'),{'__file__':str(s),'__name__':'__main__'})
