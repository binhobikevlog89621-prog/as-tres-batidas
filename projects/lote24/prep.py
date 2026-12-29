import re,json,os
V={'F+':('pt-BR-FranciscaNeural','+32Hz',1.14),'F0':('pt-BR-FranciscaNeural','+6Hz',1.12),'M+':('pt-BR-AntonioNeural','+22Hz',1.15),'Mg':('pt-BR-AntonioNeural','-30Hz',1.08)}
ids=[]
for b in open('projects/lote24/roteiros.txt').read().split('## ')[1:]:
    h,*ls=[l for l in b.strip().split('\n') if l];k,vs=h.split('|');ids.append(k);d=f'projects/l24-{k}';os.makedirs(d,exist_ok=True)
    fr=[l[0] for l in ls];tx=[l[2:] for l in ls]
    for t in tx: assert len(re.findall(r'[.!?]+',t))==1,t
    open(d+'/narracao.txt','w').write('\n'.join(tx)+'\n')
    voz={a:dict(zip(('voz','tom','velocidade'),V[c])) for a,c in (x.split('=') for x in vs.split())}
    assert set(fr)<=set(voz)|{'n'},k
    json.dump({'frases':fr,'vozes':voz,'pausas':{'ponto':.2,'exclamacao':.2,'pergunta':.25,'reticencias':.3}},open(d+'/vozes.json','w'),ensure_ascii=False)
json.dump(ids,open('projects/lote24/ids.json','w'));print(len(ids),ids)
