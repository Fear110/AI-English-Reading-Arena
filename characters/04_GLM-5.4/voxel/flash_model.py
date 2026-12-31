"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='glm'
PAL=dict(hair='#393647',hair_d='#201F30',hair_hi='#736B82',mid='#4A465C',tip='#57536D',skin='#FFE4D6',eye='#202048',navy='#282636',fold='#424053',white='#FAFAFF',shade='#CBCDE3',tie='#607FA6',ice='#B4CEFD',shoe='#272536',sole='#161526')
H,D,L,M,T=(PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
N,F,W,S,B,I=(PAL[k] for k in ('navy','fold','white','shade','tie','ice'))

def _hair(m, small):
    p = v.head(m, H, bangs=(-3, -1, 0, 2), shine=False)
    p.box(-4, 4, -3, 4, 12, 14, H).chamfer(-4, 4, -3, 4, 12, 14)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    p.boxm(3, 4, -3, -1, 8, 13, M).boxm(4, 5, -2, 2, 9, 13, H)
    for x, z in enumerate((10, 11, 10, 10, 11, 10), -3):
        p.box(x, x + 1, -4, -3, z, 13, H).put(x, -4, z, T)
        p.face(x, -4, 11, v.FRONT, L if x in (-2, 0) else M)
    p.slab(-0.5, 0.5, -4.04, -3.8, 9.58, 10.18, T)
    for x, y in ((-3, 0), (-2, -1), (-1, -1), (0, -2), (1, -2), (2, -1), (2, 0)):
        p.face(x, y, 14, v.TOP, L if x in (-2, 1) else T)
    p.box(-2, -1, -1, 0, 15, 17, M).box(-1, 1, -1, 0, 16, 17, H)
    p.slab(0.5, 1, -0.95, -0.05, 15.55, 16.1, T)
    for sign in (-1, 1):
        for y, z in ((-2, 11), (-1, 12), (0, 12), (1, 11)):
            p.face(4 if sign > 0 else -5, y, z, v.PX if sign > 0 else v.NX, T)
    back = m.part('hairback', (0, 3.5, 9))
    z0 = 2
    back.box(-4, 4, 4, 5, z0 + 1, 12, H).box(-3, 3, 3, 4, z0 + 1, 8, D)
    for x in range(-4, 4):
        start = z0 + (0, 1, 0, 1, 1, 0, 1, 0)[x + 4]
        back.box(x, x + 1, 4, 5, start, 10, M if x in (-3, 0, 2) else H)
        back.put(x, 4, start, T).face(x, 4, 9 + (x % 3 == 0), v.BACK, T)
    for s in (-1, 1):

        def lock(a, b, y, y2, z, t, c):
            back.box(a if s > 0 else -b, b if s > 0 else -a, y, y2, z, t, c)
        lock(3, 4, 3, 4, z0 + 1, 11, D)
        lock(4, 5, 2, 5, z0 + 1, 10, H)
        lock(4, 5, 1, 3, z0 + 1, 8, M)
        lock(5, 6, 2, 4, 4, 7, M)
        lock(5, 6, 2, 4, 3, 4, T)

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
    lilac='#BEAECF';m,p,arms,legs=base(lilac,N,F,lilac,'#292338','#3B3445');smile(m,'#7345A6','sleepy');_hair(m,False)
    q=m.parts['head'];panel(q,1.42,3.61,11.24,13.47,'#232033',4.28,2.79)
    for z in (11.65,13.08):dot(q,2.52,z,1.53,.28,W,4.37,4.13)
    for j in range(5):dot(q,1.96+.27*j,11.8+.28*j,.44,.33,W,4.37,4.13)
    h=m.parts['hairback'];h.box(-2,2,5,6,9,11,INK).box(-1,1,5,6,9,10,'#574568')
    h.boxm(1,2,5,6,8,10,INK);h.boxm(2,3,5,6,9,11,'#382A42')
    dot(p,0,5.38,4,2.75,lilac,1.06);dot(p,0,6.33,1.46,1.34,MILK,1.14)
    for s,a in zip((1,-1),arms):
        dot(p,s*.96,6.41,.42,1.14,'#927DAB',1.15);dot(p,s*.72,5.84,.5,.39,'#907AA8',1.15)
        dot(p,s*.42,6.56,.8,.29,'#472957',1.19);dot(p,s*.27,6.08,.24,.85,'#472957',1.22)
        dot(p,s*1.37,4.63,.81,.13,'#8E7BA3',1.12);dot(a,s*2.66,4.75,.19,.22,'#7C668E',.36,-.4)
    for z in (4.38,5.06):dot(p,0,z,.23,.24,'#614E80',1.22)
    # Pocket doll: snow hair, blue plaid scarf, eyes, paws.
    dot(p,1.34,5.79,1.13,1.26,'#DBE3FF',1.32);dot(p,1.31,6.49,.27,.4,W,1.31)
    dot(p,1.34,5.88,.88,.62,'#FFE1CB',1.37);dot(p,1.34,5.47,1.16,.28,'#2754AF',1.41)
    for x in (1.1,1.58):dot(p,x,5.93,.15,.21,'#294772',1.45)
    dot(p,1.34,5.21,1.28,.17,'#9782B2',1.44)
    for x in (.94,1.73):dot(p,x,5.35,.19,.22,W,1.45)
    for x in (-1.48,-.5,.5,1.48):dot(p,x,3.5,.13,1,'#70627D',2.05,1.93)
    for z in (3.23,3.78):dot(p,0,z,4,.095,'#83758D',2.085,1.94)
    return m

