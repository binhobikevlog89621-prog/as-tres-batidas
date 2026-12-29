import json,sys,subprocess,os
idx=json.load(open('st/idx.json'));P='/home/claude/as-tres-batidas/projects/'
for k,v in idx.items():
    d=P+v['lote']
    if not os.path.exists(d+'/frases.json'):continue
    F=json.load(open(d+'/frases.json'));W=json.load(open(d+'/palavras.json'));V=json.load(open(d+'/voz.json'))
    a=v['de']-1;b=a+v['n'];assert len(F)>=b,(k,len(F),b)
    t0=max(0,F[a]['inicio']-.04);t1=(F[b]['inicio']-.08) if b<len(F) else V['duracao'];t1=min(t1,F[b-1]['fim']+.35)
    os.makedirs(k,exist_ok=True)
    fr=[{**f,'n':i+1,'inicio':round(f['inicio']-t0,3) if i else 0,'fim':round(f['fim']-t0,3)} for i,f in enumerate(F[a:b])]
    pl=[{**w,'inicio':round(w['inicio']-t0,3),'fim':round(w['fim']-t0,3)} for w in W if F[a]['inicio']-.02<=w['inicio']<F[b-1]['fim']+.02]
    json.dump(fr,open(k+'/frases.json','w'));json.dump(pl,open(k+'/palavras.json','w'));json.dump({'frases':[q for q,_ in v['frases']]},open(k+'/vozes.json','w'));json.dump({'duracao':round(t1-t0,3),'provedor':V.get('provedor')},open(k+'/voz.json','w'))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',d+'/narracao.mp3','-ss',str(t0),'-t',str(t1-t0),'-c:a','libmp3lame','-b:a','160k',k+'/narracao.mp3'],check=True)
    open(k+'/som_cfg.py','w').write("exec(open('som15.py').read())")
    esp=' '.join(s for _,s in v['frases']).split();print(k,V.get('provedor'),round(t1-t0,1),len(pl),len(esp),[(f['n'],f.get('texto','')[:12]) for f in fr][:1],[f.get('texto','')[:20] for f in fr][-1:])
