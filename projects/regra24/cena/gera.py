import re,json,os
nomes=set()
for f in('eng.js','cen.js','cen2.js','cen3.js','kit.js','ext.js'):
    s=open(f).read();nomes|=set(re.findall(r'(?:^|[;}\s])export (?:const|let|async function|function) ([A-Za-z0-9_]+)',s))
    for m in re.findall(r'export const ([^;]*?)(?=;)',s):nomes|=set()
extra={'H','L','cl','ss','pop','alfa','mix','P','E','B','G','RG','seed','mao','memb','cabeca','pessoa','txt','c','F','LN','W','CAIO','MAE','VIZ','IRM','velho','brilho','luz','elev','nevoa','M','IR','ABIA','FBIA','D','I','t','bo','alvo','c0','C','PROF','SOM','DAVI','GEN','tela','cam','lz','foto','porta','janela','relogio','batida','cama','rua','sala','papel','vulto','linhas','fant','abajur','mesa','prato','bola','voz'}
K='maoVelha pano espelho cv roda dados'.split()
nomes=(nomes|extra)-set(K)
ex=set(re.findall(r'export (?:const|function) ([A-Za-z0-9_]+)',open('ext.js').read()))|set(re.findall(r'(?<=[,}])\s*([A-Z]{3,5})=\{',''))
for k in json.load(open('../ids.json')):
    p=f'js/{k}.js'
    if not os.path.exists(p):continue
    s=open(p).read();u=lambda st:','.join(sorted(n for n in st if re.search(r'(?<![\w$.])'+re.escape(n)+r'(?![\w$])|\.\.\.'+re.escape(n)+r'(?![\w$])',s) and not re.search(r'(?:const|let) '+re.escape(n)+r'\b',s)))
    open(k+'.html','w').write('<!doctype html><meta charset=utf8><body><script type=module>\nimport{roda,'+u((nomes-ex)|{'t'})+"}from'./kit.js';import{"+u(ex)+"}from'./ext.js';let CP;const fim=o=>CP=o;\n"+s+f"\nroda('{k}',CP).catch(e=>console.error(String(e.stack||e)))</script>")
