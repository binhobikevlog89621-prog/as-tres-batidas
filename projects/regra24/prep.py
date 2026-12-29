import re,json,os
V={"c":("pt-BR-AntonioNeural","+14Hz",1.16),"g":("pt-BR-FranciscaNeural","+38Hz",1.12),"i":("pt-BR-FranciscaNeural","+48Hz",1.12),"m":("pt-BR-FranciscaNeural","-6Hz",1.08),"p":("pt-BR-FranciscaNeural","-16Hz",1.02),"s":("pt-BR-AntonioNeural","-30Hz",.95),"v":("pt-BR-AntonioNeural","-18Hz",.96)}
ids=[]
for b in open('projects/regra24/roteiros.txt').read().split('## ')[1:]:
    k,*ls=[l for l in b.strip().split('\n') if l];ids.append(k);d=f'projects/r24-{k}';os.makedirs(d,exist_ok=True)
    fr=[l[0] for l in ls];tx=[l[2:] for l in ls]
    for t in tx: assert len(re.findall(r'[.!?…]+',t))==1 and t[-1] in '.!?…',(k,t)
    assert set(fr)<=set(V);print(k,len(ls),len(' '.join(tx).split()))
    open(d+'/narracao.txt','w').write('\n'.join(tx)+'\n')
    json.dump({'frases':fr,'vozes':{a:dict(zip(('voz','tom','velocidade'),V[a])) for a in sorted(set(fr))},'pausas':{'ponto':.2,'exclamacao':.2,'pergunta':.25,'reticencias':.3}},open(d+'/vozes.json','w'),ensure_ascii=False)
json.dump(ids,open('projects/regra24/ids.json','w'));print(len(ids))
