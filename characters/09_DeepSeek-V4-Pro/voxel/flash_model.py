"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='deepseek'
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
    sea, ice, deep = ('#689BDC', '#A6D5FF', '#4267AE')
    p.boxm(5, 6, -1, 1, 9, 10, S)
    p.box(-5, 5, -4, 5, 13, 15, sea).chamfer(-5, 5, -4, 5, 13, 15)
    p.box(-4, 4, -3, 4, 15, 16, sea).chamfer(-4, 4, -3, 4, 15, 16)
    p.box(-3, 3, -2, 3, 16, 17, sea).chamfer(-3, 3, -2, 3, 16, 17)
    p.box(-3, 3, -4, -3, 13, 14, W).boxm(4, 5, -3, 2, 12, 13, deep)
    p.boxm(5, 6, -2, 1, 11, 13, sea)
    for x in (-2, -1, 0, 1, 2):
        p.slab(x - 0.05, x + 0.05, -4.04, -3.9, 13, 14, '#C3DAFB')
    for x in (-3.34, 3.34):
        p.slab(x - 0.38, x + 0.38, -4.12, -3.8, 14, 14.78, '#162747')
        p.slab(x - 0.24, x - 0.02, -4.16, -4, 14.46, 14.68, W)
    p.box(-1, 1, 5, 6, 13, 14, deep).box(-3, 3, 5, 6, 14, 15, sea).boxm(1, 3, 5, 6, 15, 16, ice)
    p.box(-2, -1, -5, -4, 14, 17, H).box(-1, 1, -5, -4, 16, 17, T)
    p.slab(0.55, 1, -4.95, -4.05, 15.46, 16.2, M)

def _fluke(m, small):
    p = m.part('tail', (-1, 2, 3.5))
    cx = -6
    p.box(-2, 0, 2, 3, 2, 3, M).box(cx, -1, 2, 3, 2, 3, H)
    p.box(cx - 1, cx + 1, 2, 3, 2, 5, H)
    for x in range(cx, 0):
        p.face(x, 2, 2, v.FRONT, L).face(x, 2, 2, v.BACK, T)
    for s in (-1, 1):
        for i in range(3):
            x = cx + i if s > 0 else cx - 1 - i
            z = 4 + min(i, 1)
            p.box(x, x + 1, 2, 3, z, 6 + i, H).put(x, 2, z, L)
            p.face(x, 2, 5 + i, v.TOP, T)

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

def winter():
    m,p,arms,legs=base(N,N,F,MILK,'#66414A',hand=MILK);smile(m,'#244DA2')
    _crown(m,False);back=locks(m,4);_fluke(m,False)
    for sign,arm in zip((1,-1),arms):
        dot(p,sign*1.59,5.56,.82,2.87,MILK,1.14)
        dot(p,sign*1.2,5.37,.12,2.44,'#E7CBB3',1.21)
        for z in (4.52,5.24):dot(p,sign*1.55,z,.22,.22,'#BC9171',1.25)
        dot(arm,sign*2.65,4.51,1.30,.94,MILK,.35,-1.3)
        for x in (2.25,2.57,2.89):dot(arm,sign*x,4.47,.085,.7,'#F5DABF',.38,-.3)
        back.box(4 if sign==1 else -5,5 if sign==1 else -4,3,4,5,10,H)
    collar(p,'#172750','#E2EAFF','#4AAFF9');dot(p,0,5.98,.6,.5,I,1.36)
    for x in (-1.6,-.55,.55,1.6):dot(p,x,3.5,.105,.97,'#526EA8',2.07,1.97)
    dot(p,0,3.2,4,.1,'#91AEED',2.1,1.98)
    return m

