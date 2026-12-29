import json,arte
L={'cat':'cat','puppy':'dog','diver':'scuba'}
for_=lambda n:'an' if n[0] in 'AEIOU' else 'a'
fr=dict(cat=("is way too cute to break","Would you save him?"),puppy=("did NOT deserve this","Would you save him?"),bunny=("had no chance","Too cute to break?"),lion=("lost his crown","Who wins: ball or lion?"),monkey=("got destroyed","Rate this one 1-10!"),frog=("never saw it coming","Would you save him?"),bee=("lost its sting","Did you see the ending?"),koala=("was just sleeping","Would you save him?"),fox=("could not outsmart 1 ball","Who saw the ending coming?"),penguin=("got cooked","Would you save him?"),cow=("said MOO for the last time","Rate this one 1-10!"),pig=("is way too cute to break","Would you save him?"),dino=("went extinct... again","Which dino is next?"),octopus=("got completely melted","Did you wait for the end?"),owl=("saw everything","Did you see the ending?"),angel=("is coming back","Good or evil alien?"),ghost=("is haunting this game","Scary or cute?"),werewolf=("woke up at full moon","Scary or cool?"),witch=("lost her magic","Good or evil?"),punk=("loves the chaos","Cool or weird?"),nerd=("did not calculate this","Would you save him?"),baby=("is too cute to break","Would you save him?"),bandit=("just got caught","Did he deserve it?"),diver=("ran out of air","Would you save him?"),pilot=("crashed hard","Rate this one 1-10!"),lava=("melted in 5 seconds","Lava or ice?"),electric=("got shocked","Did you see the ending?"),watermelon=("got sliced","What fruit is next?"),donut=("looks delicious","Would you eat it?"),pizza=("got eaten in 75 seconds","Pineapple: yes or no?"))
ordem="cat lava dino puppy ghost donut lion electric frog werewolf bunny pizza baby owl diver fox witch monkey watermelon penguin punk koala bandit octopus cow angel pilot bee nerd pig".split()
assert sorted(ordem)==sorted(arte.T)==sorted(fr)
B="https://github.com/binhobikevlog89621-prog/as-tres-batidas/releases/download/aliens75/"
J=[]
for k in ordem:
    n,tag,e,_=arte.T[k]; a,p=fr[k]
    J.append(dict(id=k,conta="tiktok @criandoiav",text=f"The {n} alien {a} {e}👽\n1 ball has no mercy... Wait for the end! ⭐\n{p} 👇\n\n❤️ Like & follow for more aliens!\n#satisfying #brickbreaker #alien #{tag}",video=B+k+'.mp4',capa=B+k+'.jpg',thumbnailOffset=74900))
json.dump(J,open('postagem.json','w'),ensure_ascii=False,indent=1); print(len(J)); print(J[0]['text'])
