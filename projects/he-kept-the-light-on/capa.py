"""Capa: o velho no mar + NO LIGHT ONLY ROCKS."""
import sys
from PIL import Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]; im=Image.open(f'{w}/capa_a.png').convert('RGB'); d=ImageDraw.Draw(im)
for y,t,s,c in((1370,'THE LIGHT',150,'#ffd34d'),(1550,'WENT OUT',170,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=18,stroke_fill='#1b1116')
im.save('render/capa.png')
