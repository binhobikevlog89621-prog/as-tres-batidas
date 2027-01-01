"""Capa: ele segurando a entrada com os zumbis do outro lado do vidro."""
import sys
from PIL import Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]; im=Image.open(f'{w}/capa_a.png').convert('RGB'); d=ImageDraw.Draw(im)
d.rectangle((0,0,1080,400),fill='#1b1116')
for y,t,s,c in((120,'PRESO NO',150,'#ffffff'),(290,'MERCADO',190,'#ffd34d'),(1690,'7 DIAS',200,'#ffd34d'),(1830,'COM ZUMBIS',118,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=14,stroke_fill='#1b1116')
im.save('render/capa.png')
