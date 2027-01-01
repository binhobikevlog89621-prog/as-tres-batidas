"""Capa: o rosto dele segurando a porta + ONLY ONE TURNED BACK."""
import sys
from PIL import Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]; im=Image.open(f'{w}/capa_a.png').convert('RGB'); d=ImageDraw.Draw(im)
for y,t,s,c in((1370,'ONLY ONE',168,'#ffd34d'),(1550,'TURNED BACK',122,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=18,stroke_fill='#1b1116')
im.save('render/capa.png')
