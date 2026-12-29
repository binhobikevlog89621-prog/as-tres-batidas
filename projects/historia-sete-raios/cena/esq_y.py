a=open('a.html').read().split('\n');k=open('k.html').read()
i=[n for n,l in enumerate(a) if l.startswith('// ---- pedra irregular')][0];j=[n for n,l in enumerate(a) if l.startswith('const samam=')][0]
base='\n'.join(a[i:j+1]);m0=[n for n,l in enumerate(a) if 'const MA=S();' in l][0];m1=[n for n,l in enumerate(a) if l.startswith('const olhos=')][0]
r0=k.index('// rosto reutilizável');r1=k.index('// ============ PREDADOR')
ro=k[r0:r1].replace('g.F=(','g.bo=bo;g.sm=sm;g.F=(')
open('y.html','w').write('\n'.join(a[:2])+"\nconst D=await dados('y/',{r:'#ffd23c',a:'#ffb0d8'});const rnd=seed(4242);const S=n=>{const g=new T.Group();g.visible=false;s.add(g);return g};\n"+base+'\n'+'\n'.join(a[m0:m1])+'\n'+ro+'\n'+open('y_novo.js').read()+'\n</script>\n')
