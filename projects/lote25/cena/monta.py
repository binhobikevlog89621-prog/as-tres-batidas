import glob,os,re
os.makedirs("v",exist_ok=True)
N=["ondas","zzz","linhas","mk2","grito","ns0","nota","NOT","ENV","vidro","setaH",'CG', 'CM', 'CP', 'CZ', 'ENV', 'EX', 'GR', 'L', 'PI', 'RO', 'S', 'SP', 'T', 'TD', 'X', 'abs', 'add', 'amor', 'anda', 'at', 'balao', 'bas', 'bicho', 'brilha', 'cai', 'caixa', 'cam', 'cil', 'cilios', 'cl', 'coiote', 'coracao', 'cors', 'cos', 'cx', 'danca', 'explode', 'fac', 'faixa', 'fala', 'feito', 'filme', 'garg', 'gente', 'gp', 'inst', 'jato', 'jorra', 'laco', 'luz', 'mat', 'max', 'min', 'passaro', 'peixe', 'pessoa', 'placa', 'pop', 'pov', 'rabo', 'reset', 'rnd', 'rosto', 's', 'seed', 'sin', 'ss', 'texto', 'usa', 'zeraB', 'zeraP']
for f in glob.glob("src/*.js"):
    s=open(f).read();dd=set(re.findall(r"(?:const |,|function )([A-Za-z_$]+)(?==|\()",s));dd={d for d in dd if re.search(r"(?:^|[;\n}]) *(?:const|function) [^\n]*?\b"+re.escape(d)+r"\b *[=(]",s)}
    u=[n for n in N if re.search(r"(?<![\w$])(?<!(?<!\.\.)\.)"+re.escape(n)+r"(?![\w$])",s) and not re.search(r"(?:^|\n|;)(?:const|function) "+re.escape(n)+r"\b",s) and not re.search(r"\n(?:const )[^\n]*?[,;]"+re.escape(n)+r"=(?=\(|bicho|pal|fla|pessoa|passaro|feito|\[)",s)]
    open("v/"+os.path.basename(f),"w").write("import*as K from'../kit.js';const{"+",".join(u)+"}=K;\n"+s)
