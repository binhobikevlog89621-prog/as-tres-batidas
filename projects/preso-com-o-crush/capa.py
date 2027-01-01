"""Capa: o casal em cima, o tubarão embaixo."""
import sys
from PIL import Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]
a,b=(Image.open(f'{w}/capa_{x}.png').convert('RGB') for x in 'ab'); im=Image.new('RGB',(1080,1920),'#3b2430')
im.paste(a.crop((0,260,1080,1050)),(0,370)); im.paste(b.crop((0,400,1080,1160)),(0,1160)); d=ImageDraw.Draw(im)
for y in (370,1160): d.rectangle((0,y-8,1080,y+8),fill='#1b1116')
for y,t,s,c in((105,'PRESO COM',150,'#ffffff'),(262,'O CRUSH',170,'#ff7f8e'),(1810,'E UM TUBARÃO',112,'#ffd34d')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=14,stroke_fill='#1b1116')
im.save('render/capa.png')
