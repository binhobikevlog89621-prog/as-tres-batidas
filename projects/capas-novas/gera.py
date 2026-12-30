import re,os,sys
exec(open('capas.py').read())
K=[x for x in re.findall(r"export (?:const|let|async function|function) ([A-Za-z_$][\w$]*)",open('kit.js').read())]
extra=re.search(r"export\{(T,s.*?)\};",open('kit.js').read()).group(1).split(',')
# nomes adicionais declarados em listas "export const a=..,b=.."
extra+=['EX','GR','PI','sin','cos','abs','max','min','rnd','RO','TD','S','amor','CG','CM','cors','brilha','zeraB','jato']
N=sorted(set(K+extra)-{'filmeVelho'})
for k,(base,cp,ex) in CAPAS.items():
    s=''
    if base:
        s=open(f'orig_src/{base}.js').read();s=re.sub(r"\nfilme\(\{id:.*?\]\}\);?[ ]*(?=\n|$)","\n",s,count=1,flags=re.S)
    if k=='danca':s=s.replace("avental:'#fff4e0'",'').replace(",avental:'#ffe8c0'",'')
    if k=='emu':s='const ns0=o=>{o.castShadow=false;return o};\n'+s.split('\nconst A=av')[0];s=s.replace("'#f4c4b0'","'#7f93ad'")
    s+=f"\n{ex}\nfilme({{capa:{{{cp}}}}});\n"
    u=[n for n in N if re.search(r"(?<![\w$.])"+re.escape(n)+r"(?![\w$])|\.\.\."+re.escape(n)+r"(?![\w$])",s) and not re.search(r"(?:^|\n|;)(?:const|function|let) "+re.escape(n)+r"\b",s) and not re.search(r"\n(?:const )[^\n]*?[,;]"+re.escape(n)+r"=(?=\(|bicho|pal|fla|pessoa|passaro|feito|\[)",s)]
    open('v/'+k+'.js','w').write("import*as K from'../kit.js';const{"+','.join(u)+"}=K;\n"+s)
