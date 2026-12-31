"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='opus'
PAL = dict(hair='#496FD2', hair_d='#283F91', hair_hi='#84B9FF', mid='#365AB7', tip='#678EE9',
           skin='#FFE4D6', eye='#202048', navy='#203469', fold='#354F93', white='#FAFAFF',
           shade='#C7D6F6', tie='#3187EC', ice='#A6E6FF', shoe='#493043', sole='#271E32')
H,D,L,M,T = (PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
N,F,W,S,B,I = (PAL[k] for k in ('navy','fold','white','shade','tie','ice'))

def _crown(m, small):
    p = v.head(m, H, bangs=(-3, -1, 2), shine=False)
    p.box(-4, 4, -3, 4, 12, 14, H).chamfer(-4, 4, -3, 4, 12, 14)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    p.boxm(3, 4, -3, -1, 8, 13, M).boxm(4, 5, -2, 2, 9, 13, H)
    p.boxm(4, 5, -2, 0, 8, 9, T).boxm(4, 5, 0, 2, 12, 13, M)
    for x, z in zip(range(-3, 3), (10, 11, 10, 11, 12, 11)):
        p.box(x, x + 1, -4, -3, z, 13, H).put(x, -4, z, M)
        p.put(x, -4, 12, T if x in (-3, -2, 0) else H)
    p.put(-3, -3, 13, T).put(-2, -3, 13, T).put(-1, -3, 13, H)
    p.face(-3, -4, 11, v.FRONT, T).face(-2, -4, 12, v.FRONT, L)
    p.face(0, -4, 11, v.FRONT, T).face(-1, -4, 10, v.FRONT, H)
    p.slab(-0.75, 0, -4.05, -3, 9.65, 10.5, M)
    p.slab(-3, -2.5, -4, -3, 9.5, 10.5, T)
    p.slab(-2.5, -1.5, -4.05, -3.9, 11.75, 12, L)
    for x, y in ((-3, 0), (-2, -1), (-1, -1), (0, -2), (1, -2), (2, -1), (2, 0)):
        p.face(x, y, 14, v.TOP, T if x != -2 else L)
    for x in (-4, 3):
        for y, z in ((-1, 12), (0, 12), (1, 11), (2, 10)):
            p.face(x, y, z, v.NX if x < 0 else v.PX, T)
    for x in range(-3, 3):
        p.face(x, 3, 12 + (x % 3 == 0), v.BACK, T)
        p.face(x, 3, 11, v.BACK, M if x % 2 else H)
    p.box(-2, -1, -1, 0, 15, 17, H).box(-1, 1, -1, 0, 16, 17, T)
    p.face(-2, -1, 16, v.TOP, L)
    p.slab(0.53, 1, -0.95, -0.05, 15.56, 16.05, H)

# Shared drawing vocabulary for rigid, articulated voxel portraits.
GOLD='#FFCA61';MILK='#FFF5DE';INK='#211D37';PINK='#F991A0'
def panel(p,x1,x2,z1,z2,col,depth=1.10,end=.94):
    p.slab(x1,x2,-depth,-end,z1,z2,col)
def dot(p,x,z,w,h,c,d=1.20,b=.95):
    panel(p,x-w/2,x+w/2,z-h/2,z+h/2,c,d,b)
def star(p,x,z,size,c,d,b):
    dot(p,x,z,size*.28,size,c,d,b);dot(p,x,z,size,size*.29,c,d,b);dot(p,x,z,size*.55,size*.55,c,d,b)
def smile(m,iris,style='bright'):
    for mode in ('open','tight','happy'):
        p=m.part('face_'+mode,(0,.5,7),outline=False)
        for j,x in enumerate((-1.5,1.5)):
            color=iris[j] if isinstance(iris,tuple) else iris
            if mode=='open':
                hi=9.49 if style=='sleepy' else 9.97
                panel(p,x-.5,x+.5,8.05,hi,color,3.11,3)
                dot(p,x,hi-.09,1.16,.22,PAL['eye'],3.12,3)
                dot(p,x+(.18 if j==0 else -.18),hi-.36,.36,.38,'#FFFFFF',3.14,3)
                dot(p,x,8.16,.72,.22,tuplelight(color),3.13,3)
            else:
                dot(p,x,9,1.32,.3,PAL['eye'],3.1,3)
                if mode=='happy':
                    for u in (-.52,.52):dot(p,x+u,8.7,.28,.49,PAL['eye'],3.1,3)
            dot(p,x*1.54,7.87,.87,.28,'#FF9BA9',3.1,3)
            dot(p,x*1.54-.15,7.87,.11,.22,'#FFD3CB',3.125,3)
        if mode=='tight' or (mode=='open' and style in ('calm','sleepy')):
            dot(p,0,7.67,.76,.18,'#A44063',3.1,3)
            if mode=='open':dot(p,.37,7.74,.21,.25,'#A44063',3.1,3)
        else:
            dot(p,0,7.82,1,.58,'#A83D57',3.1,3);dot(p,0,7.62,.68,.37,'#FF8190',3.12,3)
            if style=='cat':dot(p,-.25,8.02,.24,.26,'#FFFFFF',3.14,3)
def tuplelight(c):return '#'+''.join(f'{min(255,int(c[i:i+2],16)+52):02x}' for i in (1,3,5))
def base(top,skirt,fold,sleeve,shoe,sock='#403853',hand=None):
    m=v.Model(KEY,hz=7,skin=PAL['skin']);m.pal=PAL.copy()
    p=m.part('body',(0,.5,3));p.box(-2,2,-1,2,4,7,top).box(-3,3,-2,3,3,4,skirt).chamfer(-3,3,-2,3,3,4)
    p.box(-2,2,-1,2,4,5,skirt)
    for x in (-2,0):p.face(x,-2,3,v.FRONT,fold);p.face(x,2,3,v.BACK,fold)
    aa=v.arms(m,sleeve,n=3,hand=hand)
    legs=v.legs(m,shoe,leg=sock,h=3,sole='#231A30')
    for sign,a,f in zip((1,-1),aa,legs):
        x=f.pivot[0];f.slab(x-.43,x+.43,-.83,-.55,.98,1.09,tuplelight(shoe))
        xx=(2,3.16) if sign>0 else (-3.16,-2);a.slab(*xx,-.23,1.22,4.57,6.96,sleeve)
        a.slab(*xx,-.28,1.23,4.5,4.92,sleeve)
    return m,p,aa,legs
def collar(p,c,trim,tie):
    for s in (-1,1):
        dot(p,1.30*s,6.66,1.4,.68,c,1.12)
        dot(p,1.31*s,6.51,1.34,.11,trim,1.15)
        dot(p,.81*s,6.24,.92,.43,c,1.16)
        dot(p,.49*s,5.9,.88,.46,tie,1.2)
        dot(p,.37*s,5.47,.45,.69,tie,1.23)
    dot(p,0,5.92,.48,.48,trim,1.28)
def locks(m,low=4):
    p=m.part('hairback',(0,3.5,9))
    for x in range(-4,4):
        z=low+(1,0,0,1,0,1,0,1)[x+4];y=3 if x in (-4,3) else 4
        p.box(x,x+1,y,5,z,12,H if x%3 else M);p.put(x,4,z,T)
        p.face(x,4,9+(x%3==0),v.BACK,L if x==-2 else T)
    p.box(-3,3,3,4,low+1,8,M)
    return p
def build(tier='leader'):
    if tier!='leader':raise ValueError('This is a leader-only asset')
    m=winter()
    for k,p in m.parts.items():
        if k in ('armA','armB'):
            p.slabs=[(max(x,2) if k=='armA' else x,min(X,-2) if k=='armB' else X,y,Y,z,Z,c) for x,X,y,Y,z,Z,c in p.slabs]
    return m

def enamel(q,x,z,width,front,back):
    rows=(
        '.............................',
        '........ww......w............',
        '.......wxxw....wxw...........',
        '.......wxxxw...wxxw..........',
        '.......wxxxw..wxxxw..ww......',
        '........wxxxw.wxxw..wxxw.....',
        '....www.wxxxw.wxxw.wxxxxw....',
        '...wxxxw.wxxxwwxxwwxxxxw.....',
        '...wxxxxwwxxxwwxxwxxxxw......',
        '....wxxxxwwxxxwxxwxxxxw......',
        '.....wwxxxxxxxxxxxxxxw.......',
        '.......wxxxxxxxxxxxxw.wwwww..',
        '........wwxxxxxxxxxxwwxxxxxw.',
        '..wwwwwwwwwxxxxxxxxxxxxxxxw..',
        '.wxxxxxxxxxxxxxxxxxxxxwwww...',
        '..wwwwwwwxwxxxxxxxxxxwwwwww..',
        '.........wwxxxxxxxxxxxxxxxxw.',
        '.......wwxxxxxxxxxxwwwwxxxxw.',
        '......wxxxxwxxxxxxxxww.wwww..',
        '.....wxxxwwxxwxxxxxxxxw......',
        '....wxxxwwxxwwxxwxxwxxxw.....',
        '.....www.wxxwwxwwxxxwwxxw....',
        '........wxxw.wxw.wxxxwwxw....',
        '.......wxxw.wxxw..wxxw.w.....',
        '.......wxw..wxxw..wxxw.......',
        '........w...wxxw...ww........',
        '............wxxw.............',
        '.............ww..............',
        '.............................',
    )
    n=len(rows);step=width/n
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c=='.':continue
            ink='#E77342'
            q.slab(x+(i-n/2)*step,x+(i+1-n/2)*step,front,back,z+(n/2-j-1)*step,z+(n/2-j)*step,ink if c=='x' else '#FFFCF0')

H,D,L,M,T='#FC863D','#A63A2B','#FFDA87','#DD5726','#FFAA43'
PAL.update(hair=H,hair_d=D,hair_hi=L,mid=M,tip=T,eye='#713124')
def winter():
    c='#221E2D';vel='#373044';silk='#FFFCF5';edge='#E9AB52'
    m,p,arms,legs=base(silk,silk,'#DBD3D9',silk,c,'#353146',silk);smile(m,'#B05D1D','calm');_crown(m,False)
    q=m.parts['head'];q.box(2,4,-4,-2,11,13,H)
    for j in range(29):
        half=max(1,int((15**2-(j-14)**2)**.5))+.5
        q.slab(2.88-half*2.74/29,2.88+half*2.74/29,-4.33,-3.71,12.13+(j-14.5)*2.74/29,12.13+(j-13.5)*2.74/29,'#9E462C')
    enamel(q,2.88,12.13,2.74,-4.33,-3.71)
    q.box(4,6,0,2,10,13,c).put(5,0,11,vel);q.box(4,5,0,1,8,11,c)
    for s in (-1,1):
        dot(q,s*3.5,8.29,.26,.9,GOLD,3.25,2.74);dot(q,s*3.5,7.86,.49,.45,edge,3.31,2.73)
    for j in range(5):dot(q,3.64,9.53+j*.52,.66,.47,T if j%2 else L,3.25,2.75)
    h=locks(m,4);h.box(4,5,2,5,4,11,H).box(5,6,2,4,5,8,T).box(-5,-4,3,5,6,11,H)
    for x in (-4,-2,1,3):h.box(x,x+1,4,5,3,6,T)
    dot(p,0,5.39,4,2.73,silk,1.05);dot(p,0,5.35,.72,2.7,c,1.12);collar(p,c,GOLD,c);star(p,0,5.98,.84,GOLD,1.36,.9)
    for z in (4.44,4.96,5.44):dot(p,0,z,.2,.2,GOLD,1.29)
    for s,a in zip((1,-1),arms):
        dot(a,s*2.58,5.12,1.16,1.18,c,.32,-1.24)
        for j in range(4):dot(a,s*2.58,4.69+.27*j,1.16,.104,GOLD,.43,-1.26)
    # The cape is mounted to the right (viewer left) shoulder, its free lower edge behind the sleeve.
    a=arms[1];a.slab(-3.91,-2,-1.19,1.91,5.82,7,c);a.slab(-4.24,-2.64,-1.28,1.94,5.56,6.38,vel)
    a.slab(-4.23,-2.64,-1.31,1.95,5.59,5.74,GOLD);star(a,-2.61,6.51,.91,GOLD,1.32,.88)
    a.slab(-4.14,-3.13,1.36,2.92,3.75,6.58,c);a.slab(-4.69,-3.13,1.37,2.9,2.84,5.43,c);a.slab(-5.22,-3.33,1.39,2.91,1.62,4.21,vel)
    a.slab(-5.22,-5.07,1.33,2.95,1.61,4.21,GOLD);a.slab(-5.22,-3.33,1.35,2.94,1.61,1.76,GOLD)
    star(a,-4.22,2.61,1.22,edge,-1.28,-1.68);a.slab(-4.33,-4.13,2.83,3.06,2.01,3.24,edge);a.slab(-4.78,-3.67,2.83,3.06,2.51,2.73,edge)
    # Robe: ivory fluting beneath a rising scalloped black panel.
    p.slab(-2.43,2.43,-2.08,-.45,2.43,3.21,silk);p.slab(-2.43,2.43,1.42,2.91,2.43,3.21,silk)
    for x in (-1.81,-.91,0,.91,1.81):dot(p,x,3.09,.12,1.26,'#DBD3D9',2.11,1.87)
    for j in range(10):
        x=-1.79+.4*j;z=3.72-.115*j
        panel(p,x-.2,x+.2,z,4,c,2.14,1.79);dot(p,x,z+.04,.4,.1,GOLD,2.17,1.79)
        if j%3==1:dot(p,x,z+.24,.15,.15,edge,2.18,1.79)
    dot(p,0,4.12,4,.25,c,1.19);dot(p,0,4.12,.51,.24,edge,1.24)
    dot(p,1.64,3.67,.69,.71,edge,2.25,1.91);dot(p,1.64,3.67,.43,.46,MILK,2.3,1.93)
    return m

