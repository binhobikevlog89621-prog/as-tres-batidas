import json,datetime as D
R='https://github.com/binhobikevlog89621-prog/as-tres-batidas/releases/download/regra24/'
P='''espantalho|NÃO dê boa noite pro espantalho! 😨🌽|O espantalho do sítio tá usando a minha roupa! E o vovô só tem uma regra: nunca dê boa noite pra ele. Mas eu esqueci...|Você dava boa noite pra ele? 👇|terror,suspense
vidas|Todo mundo nasce com 3 VIDAS. Eu já gastei 2! ❤️|Quando sobra uma só, a regra é ficar em casa. Mas eu subi na árvore, e o galho quebrou...|Quem você precisa abraçar hoje? ❤️👇|emocionante,mae
tv|A minha TV passa o jornal de AMANHÃ! 📺😱|Eu sabia o placar do jogo, a chuva, tudo! Mas tinha um aviso atrás: nunca assista até o final...|Você assistia até o final? 👇|terror,misterio
metro|NUNCA entre no ÚLTIMO vagão! 🚇😨|O último vagão desse metrô não para em nenhuma estação. Eu tava com pressa, e entrei...|Você ia entrar nesse vagão? 👇|suspense,emocionante
dente|A fada do dente me avisou: ESSE DENTE NÃO É SEU! 🦷😱|Eu achei ele debaixo da minha cama. E o dono quer de volta...|Você tem coragem de olhar embaixo da cama? 👀👇|terror,engracado
chuva|Aqui a CHUVA apaga a MEMÓRIA das pessoas! 🌧️|A regra é nunca sair sem guarda-chuva. E ontem a minha mãe foi lá pra fora, de braços abertos...|Tem algum dia que você apagaria? 👇|emocionante,mae
neblina|De quem era a MÃO que eu segurei? 😨🌫️|Quando a neblina chega, a regra é dar as mãos e não soltar até a sirene tocar. Só que a minha mãe já tava dentro de casa...|Você soltava ou segurava? 👇|terror,suspense
robo|Minha MÃE foi trocada por um ROBÔ! 🤖😳|Ela não piscava, não dormia, e ficava ligada na tomada. Aí eu perguntei...|Fala a verdade: você já piscou hoje? 👀👇|misterio,mae
borracha|Essa BORRACHA apaga até GENTE! 😱|A regra é não apagar quem tem nome. Mas o Davi riu de mim na frente da sala inteira...|Você já quis apagar alguém? 👇|escola,misterio
nome|Fale o nome 3 VEZES e a pessoa VOLTA por 1 minuto! 🥺|Só pode usar uma vez na vida. Eu tenho dez anos, e já sei quem eu quero...|Quem você ia chamar? 👇|emocionante,avo
mapa|O X desse mapa tá se MEXENDO, e tá vindo pra MIM! 🗺️😱|Segunda ele tava do outro lado da cidade. Quarta, no meu portão...|O que você fazia com esse mapa? 👇|suspense,misterio
segredo|Na minha escola, cada SEGREDO vira um BICHO! 👾|A regra é nunca mostrar o seu. O meu começou pequenininho, mas todo dia ele crescia...|O seu segredo tá de que tamanho? 👇|escola,emocionante
lua|A LUA piscou pra MIM! 🌕👁️|Em noite de lua cheia, ninguém pode olhar pra cima. Se ela perceber que você viu, ela procura você...|Se a lua é um olho, cadê o outro? 👀👇|misterio,suspense
irmao|Meu IRMÃO chegou pelo CORREIO! 📦😳|Na caixa tava escrito: não leia a etiqueta dele. Eu li. E aí a minha nuca coçou...|Já olhou a sua nuca hoje? 👀👇|misterio,irmaos
contrario|Aqui todo mundo NASCE VELHO. Minha mãe tem 6 ANOS! 🥺|Ela me ensinou a amarrar o sapato. E hoje, sou eu que amarro o dela...|Você já cuidou de quem cuidou de você? 👇|emocionante,mae
esconde|Ele brinca de ESCONDE-ESCONDE há 30 ANOS! 👻|Eu achei ele dentro do meu armário. A regra é: só sai quando te acharem...|Você tá devendo uma brincadeira pra quem? 👇|emocionante,irmaos
jaqueta|Esse BOLSO sabe do que você vai PRECISAR! 🧥|Apareceu um guarda-chuva, e choveu. Apareceu um curativo, e eu caí. Aí apareceu um apito, e eu ignorei...|O que ia aparecer no seu bolso? 👇|misterio,irmaos
parede|Meu cachorro abana o rabo pra uma PAREDE! 🐶😨|A dona da casa avisou: não mexa nela. Aí eu ouvi um latido lá dentro...|O seu bicho já olhou pro nada hoje? 👀👇|cachorro,emocionante
fio|Eu vejo o FIO VERMELHO que liga quem se AMA! ❤️🧵|A regra é nunca seguir o fio de ninguém. Mas o da minha mãe subia pro céu...|Quem tá do outro lado do seu fio? 👇|emocionante,mae
chorar|Nessa cidade é PROIBIDO chorar! 😢🚫|Quem chora perde o sorriso pra sempre. Mas hoje o meu cachorro foi embora, e eu não aguentei...|Quando foi a última vez que você chorou? 👇|emocionante,cachorro
poco|Esse POÇO devolve TUDO que você já perdeu! 😳|Só que ele sempre leva alguma coisa em troca. E eu pedi o meu cachorro...|O que você pediria pro poço? 👇|emocionante,cachorro
fila|NÃO entre nessa FILA! Ninguém sabe pra que ela serve 😳|Quem sair, perde o lugar. Eu entrei com seis anos. Hoje, tenho dez...|Você tá esperando o quê? 👇|misterio,reflexao
sonhos|Eles vendem os SONHOS que as pessoas LARGARAM! 🫙✨|A regra é não abrir o pote dos outros. Mas eu conhecia aquela voz...|Qual sonho você deixou pra trás? 👇|emocionante,mae
livro|Achei um LIVRO com a minha VIDA inteira escrita! 📖😱|A regra da biblioteca é nunca ler a última página. Eu li, claro...|O que você escreveria na próxima página? 👇|emocionante,mae'''
o=[];t0=D.datetime(2026,12,30,9)
for i,l in enumerate(P.split('\n')):
    k,t,d,c,g=l.split('|');g=g.split(',')
    tt=t+' #shorts';assert len(tt)<=100,tt
    q=t0+D.timedelta(hours=i)
    hs=' '.join('#'+x for x in g)
    o.append(dict(id=k,canal='A Regra Proibida',conta='youtube_porus-repump',title=tt,description=f"{d}\n\n{c}\n\nHistória de ficção em animação. Todo dia uma regra nova, e alguém que quebrou ela.\n\n#shorts #historia {hs} #animacao #aregraproibida",tags=['a regra proibida','história','história animada','animação','ficção','caio','shorts']+g,categoryId='24',publishAt=q.strftime('%Y-%m-%dT%H:%M:%SZ'),br=(q-D.timedelta(hours=3)).strftime('%d/%m %Hh'),comentario=c,video=R+k+'.mp4',capa=R+k+'.jpg',tiktok=f"{t}\n{d}\n{c}\n\nHistória de ficção.\n#historia {hs} #animacao #aregraproibida"))
assert {x['id'] for x in o}==set(json.load(open('ids.json'))) and len(o)==24
json.dump(o,open('postagem.json','w'),ensure_ascii=False,indent=1);print(o[0]['br'],o[-1]['br'],max(len(x['title']) for x in o))
