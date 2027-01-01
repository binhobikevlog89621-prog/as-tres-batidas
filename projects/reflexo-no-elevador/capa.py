"""Capa: o reflexo sorrindo."""
import sys
from PIL import ImageEnhance,Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]; im=Image.open(f'{w}/capa_a.png').convert('RGB'); im=ImageEnhance.Brightness(im).enhance(1.25); d=ImageDraw.Draw(im)
for y,t,s,c in((1475,'SEU REFLEXO',120,'#ffd34d'),(1655,'PISCOU',200,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=18,stroke_fill='#1b1116')
im.save('render/capa.png')
