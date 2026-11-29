"""Generate the two signed plane-product views from the actual order-15 example."""
import json
import math
from pathlib import Path
import runpy
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPLAY = runpy.run_path(str(HERE.parent / 'verification' / 'independent.py'))


def contributions(a,b):
    left,right = [REPLAY['parse'](sq,15) for sq in REPLAY['filled_fifteen']()]
    return [(i,j,v) for i in range(15) for j in range(15)
            if (v := left[i][j][a-1]*right[i][j][b-1])]


SCENES = [(a,b,contributions(a,b)) for a,b in [(1,2),(1,6)]]
TEAL, RED, INK = '#16695f','#b74b37','#192f38'


def frame(k):
    second = k >= 36
    a,b,points = SCENES[second]
    t = (k % 36)/35
    angle = .55+.15*math.sin(2*math.pi*t)
    im=Image.new('RGB',(900,480),'#f8f6ed')
    d=ImageDraw.Draw(im)
    def label(x,y,txt,size,color=INK):
        d.text((x,y),txt,fill=color,font=ImageFont.load_default(size=size))
    def pos(i,j,height=0):
        i,j=i-7,j-7
        return (631+19*(i*math.cos(angle)-j*math.sin(angle)),240+10*(i*math.sin(angle)+j*math.cos(angle))-height)
    def corners(i,j,size):
        return [pos(i+x,j+y) for x,y in [(0,0),(size,0),(size,size),(0,size)]]
    d.polygon(corners(-.5,-.5,15),fill='#e2e6de')
    d.polygon(corners(-.5,-.5,5),fill='#aacebe')
    for s in range(16):
        for u,v in [((s-.5,-.5),(s-.5,14.5)),((-.5,s-.5),(14.5,s-.5))]:
            d.line([pos(*u),pos(*v)],fill='#b4c0b6',width=1)
    d.line(corners(-.5,-.5,5)+[pos(-.5,-.5)],fill=TEAL,width=3)
    for i,j,v in points:
        color=TEAL if v==1 else RED
        x,y=pos(i,j,0); xx,yy=pos(i,j,(33+6*math.sin(math.pi*t))*v)
        d.ellipse((x-4,y-3,x+4,y+3),fill=color)
        d.line((x,y,xx,yy),fill=color,width=3)
        d.ellipse((xx-9,yy-9,xx+9,yy+9),fill=color)
        d.text((xx-4,yy-8),'+' if v==1 else '-',font=ImageFont.load_default(size=15),fill='white')
    label(28,32,'Filling the common hole',29)
    label(29,99,'Order 15  /  hole order 5',18)
    label(29,151,f'Intersect planes {a} and {b}.',23)
    message=(['Both symbols belong to the hole.','Three cells give signed products','+1, -1 and +1. Their sum is 1.']
             if not second else ['Symbol 6 is outside the hole.','A single exterior cell contributes','+1. The filling contributes zero.'])
    for k,line in enumerate(message):label(29,203+k*26,line,16)
    label(29,350,'Shaded cells: signed filling',15,TEAL)
    label(29,378,'Height: signed contribution',15)
    label(526,438,'Row and column coordinates',15)
    return im


if __name__=='__main__':
    images=[frame(i) for i in range(72)]
    images[0].save(HERE/'guide.gif',save_all=True,append_images=images[1:],duration=130,loop=0,disposal=2)
    (HERE/'scenes.json').write_text(json.dumps(SCENES,indent=2)+'\n')
