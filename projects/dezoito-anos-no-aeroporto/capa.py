"""Capa: ele com a mala no portão de embarque com o título em cima."""
import sys
from PIL import Image,ImageDraw,ImageFont
w,fonte=sys.argv[1:]; im=Image.open(f'{w}/capa_a.png').convert('RGB'); d=ImageDraw.Draw(im)
for y,t,s,c in((110,'18 ANOS',200,'#ffd34d'),(290,'NO AEROPORTO',118,'#ffffff'),(1760,'E NÃO QUIS SAIR',108,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(fonte,s),anchor='mm',fill=c,stroke_width=14,stroke_fill='#1b1116')
im.save('render/capa.png')
