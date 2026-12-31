"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='kimi'
PAL = dict(hair='#E0E4FA', hair_d='#8188B3', hair_hi='#FAFCFF', mid='#BDC4E4', tip='#A7B1D8',
           skin='#FFE4D6', eye='#202048', navy='#151A30', fold='#39496E', white='#FAFAFF',
           trim='#BFC8DC', tie='#1646AC', blue='#44C4FC', shoe='#202032', sole='#211D30')
H,D,L,M,T = (PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
N,F,W,S,B,I = (PAL[k] for k in ('navy','fold','white','trim','tie','blue'))

def _crown(m, small):
    p = v.head(m, H, bangs=(-3, -1, 0, 2), shine=False)
    p.box(-4, 4, -3, 4, 12, 14, H).chamfer(-4, 4, -3, 4, 12, 14)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    p.box(-2, -1, -1, 0, 15, 17, M).box(-1, 1, -1, 0, 16, 17, H)
    p.face(-2, -1, 16, v.FRONT, L).face(0, -1, 16, v.FRONT, T)
    p.slab(0.55, 1, -0.95, -0.05, 15.5, 16.1, M)
    for x, z in zip(range(-3, 3), (10, 11, 10, 10, 11, 11)):
        p.box(x, x + 1, -4, -3, z, 13, H).put(x, -4, z, M)
        p.face(x, -4, 12, v.FRONT, L if x in (-3, -1, 0) else H)
    p.slab(-0.6, 0.45, -4.05, -3.5, 9.5, 10.4, M)
    for x, y in ((-3, 0), (-2, -1), (-1, -1), (0, -2), (1, -1), (2, 0)):
        p.face(x, y, 14, v.TOP, L)
    for x in range(-3, 3):
        p.face(x, 3, 12 + (x % 3 == 0), v.BACK, M)
    for x in (-4, 3):
        for y, z in ((-1, 12), (0, 12), (1, 11), (2, 10)):
            p.face(x, y, z, v.NX if x < 0 else v.PX, L)
    p.boxm(4, 5, -2, 1, 8, 12, H)
    p.boxm(4, 5, -1, 1, 7, 9, T)

    def plate(a, b, z, h, c, depth=4.38):
        p.slab(a, b, -depth, -3.72, z, h, c)
    plate(1.25, 1.85, 11.65, 13.85, '#12172D')
    plate(1.65, 2.4, 12.45, 13, '#12172D')
    for a, z in ((2.15, 12.9), (2.55, 13.3), (2.15, 12.05), (2.55, 11.65)):
        plate(a, a + 0.62, z, z + 0.55, '#12172D')
    plate(1, 3.5, 11.08, 11.48, D, 4.43)
    plate(1.35, 3.25, 11.3, 11.62, '#9BC8EF', 4.49)
    for a in (0.75, 3.25):
        plate(a, a + 0.5, 11.42, 11.95, '#9BC8EF', 4.49)
    plate(3, 3.65, 13.3, 14.55, '#058AE3', 4.48)
    plate(2.72, 3.95, 13.65, 14.2, '#058AE3', 4.48)
    plate(3.1, 3.55, 13.65, 14.2, I, 4.55)

def _locks(m, small):
    back = m.part('hairback', (0, 3.5, 9))
    for x in range(-4, 4):
        z = 3 + (0, 1, 0, 1, 0, 0, 1, 0)[x + 4]
        back.box(x, x + 1, 4, 5, z, 12, M if x % 3 else H)
        back.put(x, 4, z, T).face(x, 4, 9 + (x % 3 == 0), v.BACK, H if x % 2 else L)
    for sign, label in ((1, 'tailL'), (-1, 'tailR')):

        def span(a, b):
            return (a, b) if sign > 0 else (-b, -a)
        back.box(*span(4, 5), 2, 5, 3, 11, H)
        back.box(*span(4, 5), 1, 3, 7, 10, M)
        back.box(*span(5, 6), 2, 4, 4, 8, M)
        back.box(*span(5, 6), 1, 3, 4, 6, L)
        back.box(*span(4, 5), 1, 3, 3, 5, T)
        strand = m.part(label, (sign * 3.5, -2.5, 9))
        end = 6
        strand.box(*span(3, 4), -3, -2, end, 11, M)
        for i, z in enumerate(range(end, 11)):
            a = 3.15 if i % 2 else 3
            strand.slab(*span(a, a + 0.85), -3.22, -2.75, z + 0.1, z + 0.9, H if i % 2 else L)
        strand.slab(*span(3, 4), -3.26, -2.74, end + 0.7, end + 0.95, D)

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
    m,p,arms,legs=base('#202D4D',N,F,'#243456','#242538','#3F3F55');smile(m,'#2353AC','calm');_crown(m,False);_locks(m,False)
    h=m.parts['head'];h.box(4,6,-1,1,10,13,'#213C86');h.put(5,-1,11,'#3F65CB');h.box(5,6,0,1,8,10,'#182F60')
    dot(p,0,4.95,4,1.9,'#202D4D',1.035)
    for s,a,f in zip((1,-1),arms,legs):
        for z in (4.38,5):dot(p,s*.81,z,.23,.23,'#E1D8C6',1.16)
        dot(p,s*1.92,5.32,.1,2.59,S,1.1)
        dot(a,s*2.6,4.93,1.16,.13,S,.32,-.35)
        dot(f,s*1.5,1.61,1.04,1.15,'#262131',.12,-1.1)
        dot(f,s*1.5,2.24,1.08,.2,S,.13,-1.13)
        for z in (1.27,1.58,1.88):dot(f,s*1.5,z,.58,.09,'#8F8296',.19,-.1)
    for j in range(5):
        for k in range(2):dot(p,-1.6+j*.8,6.14+.56*k,.8,.56,('#1F3778','#3056A7','#5477C1','#1C3069')[2*k+j%2],1.42,.92)
    for x in (-1.52,-.7,.94,1.66):dot(p,x,6.42,.078,1.12,'#A6CCEE',1.45,.98)
    dot(p,0,6.27,4,.085,'#B8D4EB',1.46)
    for j in range(3):
        w=.29+.31*j;dot(p,1.39,5.65-j*.21,w,.22,W,1.49,.94)
        if j:dot(p,1.39,5.65-j*.21,w-.26,.15,N,1.51,.93)
    for j,c in enumerate(('#F6303B','#FFB23E','#21CDAA','#70A2F5')):dot(p,1.78,5.55-j*.09,.42,.087,c,1.54)
    dot(p,-.63,3.47,2.74,.94,'#1C2A49',2.055,1.91)
    for j in range(4):dot(p,.82+.33*j,3.49,.33,.98,('#164FB6','#3476EB')[j%2],2.09,1.92)
    dot(p,-.69,3.14,2.61,.082,'#D4DCF1',2.14,1.94)
    for j in range(4):dot(p,.47+.068*j,3.14+j*.24,.115,.25,'#CFDDF6',2.13,1.91)
    return m

