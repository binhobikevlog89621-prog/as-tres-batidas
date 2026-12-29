import glob,os
P="import*as K from'../kit.js';const{CP,CZ,ENV,EX,GR,L,PI,RO,S,SP,T,TD,X,abs,add,amor,anda,at,balao,bas,bicho,brilha,cai,caixa,cam,cil,cilios,cl,coiote,coracao,cors,cos,cx,explode,fac,faixa,feito,filme,garg,gente,inst,jato,jorra,laco,luz,mat,max,min,passaro,peixe,placa,pop,pov,rabo,reset,rnd,rosto,s,seed,sin,ss,texto,usa,zeraB,zeraP}=K;\n"
for f in glob.glob("src/*.js"):open("v/"+os.path.basename(f),"w").write(P+open(f).read())
