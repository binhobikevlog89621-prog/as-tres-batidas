import json,re,sys
nomes=set(re.findall(r'export (?:const|let|async function|function) ([A-Za-z0-9_]+)',open('kit.js').read()))|{'D','I','t','bo'}
for f in('eng.js','cen.js','cen2.js','cen3.js'):
    s=open(f).read();nomes|=set(re.findall(r'export (?:const|let|async function|function) ([A-Za-z0-9_]+)',s))
nomes|={'H','L','cl','ss','pop','alfa','mix','P','E','B','G','RG','seed','mao','memb','cabeca','pessoa','txt','c','F','LN','W','CAIO','MAE','VIZ','IRM','velho','brilho','luz','elev','nevoa'}
nomes|={'M','IR','ABIA','FBIA'}
nomes-={'maoVelha','pano','espelho','cv','roda','dados'}
idx=json.load(open('st/idx.json'))
for k in idx:
    open(k+'.html','w').write('<!doctype html><meta charset=utf8><body><script type=module>\nimport{roda,'+','.join(sorted(nomes))+"}from'./kit.js';let CP;const fim=o=>CP=o;\n"+open(f'js/{k}.js').read()+f"\nroda('{k}',CP)</script>")
