"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='minimax'
PAL=dict(hair='#AB2549',hair_d='#5A1232',hair_hi='#F77683',mid='#821939',tip='#D94261',
         skin='#FFE4D6',eye='#741B36',white='#FAFAFF',shoe='#493043',sole='#271E32',
         navy='#282535',fold='#433E51',tie='#EE302B',canvas='#FFF1DA')
H,D,L,M,T=(PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
W,N,F,B,C=(PAL[k] for k in ('white','navy','fold','tie','canvas'))

def _crown(m, small):
    p = v.head(m, H, bangs=(-3, -1, 0, 2), shine=False)
    p.box(-4, 4, -3, 4, 12, 14, H).chamfer(-4, 4, -3, 4, 12, 14)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    p.box(-2, -1, -1, 0, 15, 17, H).box(-1, 1, -1, 0, 16, 17, T)
    p.slab(0.6, 1.4, -1, 0, 15.55, 16.8, M)
    for x, z in zip(range(-3, 3), (10, 11, 10, 10, 11, 11)):
        p.box(x, x + 1, -4, -3, z, 13, H).put(x, -4, z, M)
        p.face(x, -4, 12 if x < 0 else 11, v.FRONT, L if x in (-2, 0) else T)
    p.slab(-0.65, 0.52, -4.08, -3.6, 9.6, 11, H)
    p.slab(0.12, 0.91, -4.12, -3.78, 9.55, 10.04, T)
    p.slab(-2.96, -2.55, -4.04, -2.9, 8.55, 10.4, H)
    for x, y in ((-3, 0), (-2, -1), (-1, -1), (0, -2), (1, -2), (2, -1), (2, 0)):
        p.face(x, y, 14, v.TOP, L if x == 1 else T)
    for sg in (-1, 1):

        def lock(a, b, y, y1, z, t, c):
            lo, hi = (a, b) if sg == 1 else (-b, -a)
            p.box(lo, hi, y, y1, z, t, c)
        lock(4, 5, -2, 3, 8, 12, H)
        lock(4, 5, -1, 2, 12, 13, T)
        lock(4, 5, -2, 0, 8, 9, M)
        lock(5, 6, 0, 2, 9, 10, T)
        lock(5, 6, 1, 3, 11, 12, H)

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
        '................................',
        '................................',
        '.............ww.....ww..........',
        '...........wwwwww.wwwwww........',
        '..........wwwxxwwwwwxxwww.......',
        '..........wwxxxxxwwxxxxww.......',
        '..........wwxxwxxwxxwwxwww......',
        '..........wwxxwxxwxxwwxxww......',
        '.......ww.wwxxwxxwxxwwxxwwwww...',
        '.....wwwwwwwxxwxxwxxwwxxwwwwwww.',
        '....wwwxxwwwxxwxxwxxwwxxwwxxxwww',
        '...wwwxxxxwwxxwxxwxxwwxxwxxxxxww',
        '...wwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        '..wwwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwwwwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwxxwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwxxwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwxxwxxwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwxxxxwwwxwwxxwxxwxxwwxxwxxwxxww',
        'wwwwwwwwwxwwxxwxxwxxwwxxwxxwxxww',
        '..wwww.wwxwwxxwxxwxxwwxwwxxwxxww',
        '.......wwxwwxxwwwwxxwwxxwxxwwwww',
        '.......wwxwwxxwxxwxxwwxxxxwwww..',
        '.......wwxwwxwwxxwxxwwwxxwww....',
        '.......wwxxxxwwxxwxxwwwwwww.....',
        '.......wwwwwwwwxxwxxww.ww.......',
        '.........wwwwwwwxxxxww..........',
        '..............wwwxxwww..........',
        '...............wwwwww...........',
        '.................ww.............',
        '................................',
        '................................',
    )
    n=len(rows);step=width/n
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c=='.':continue
            ink=('#E81C79','#F32A62','#FA414A','#FF6038')[i*4//n]
            q.slab(x+(i-n/2)*step,x+(i+1-n/2)*step,front,back,z+(n/2-j-1)*step,z+(n/2-j)*step,ink if c=='x' else '#FFFCF0')

def winter():
    m,p,arms,legs=base('#323345',N,F,C,'#764134','#4A3A4C');smile(m,'#AB4D18');_crown(m,False);q=m.parts['head']
    q.box(2,4,-4,-2,11,13,H)
    enamel(q,2.54,12.16,3.02,-4.34,-3.62)
    # Side-swept high ponytail, anchored by a two-loop black satin bow.
    q.box(1,5,2,4,12,14,INK).box(2,4,1,3,14,15,INK);q.box(4,6,1,3,12,14,INK).put(5,1,13,'#59465C');q.box(4,5,1,3,11,13,INK)
    pony=m.part('tailL',(3.5,4,13));pony.box(2,5,4,6,11,15,H).box(3,5,4,6,15,16,T)
    for j,(l,r) in enumerate([(4,6),(4,7),(4,7),(5,8),(5,8),(4,7),(4,7),(5,8),(5,7),(5,6)]):
        z=13-j;pony.box(l,r,3 if l>=5 else 4,6,z,z+1,H if j%3 else M)
        pony.put(r-1,4,z,T);pony.face(r-1,4,z,v.PX,L if j in (1,5) else T);pony.face(l,5,z,v.BACK,T)
    pony.box(6,8,2,4,8,11,H);pony.put(7,2,10,T).put(6,2,9,L);pony.box(6,7,2,4,5,7,T)
    collar(p,INK,'#EFF2FF','#DE3138');dot(p,0,5.93,.45,.41,'#A51B29',1.34)
    for s,a,f in zip((1,-1),arms,legs):
        dot(p,1.44*s,5.5,1.12,3,C,1.32);dot(p,s*1.22,6.54,.88,.85,'#FFDAAC',1.41)
        dot(p,s*1.44,4.6,1,.12,'#CBA184',1.38)
        for z in (5,5.87):
            dot(p,s*1.16,z,.55,.19,'#93513A',1.46);dot(p,s*1.37,z,.22,.31,'#774334',1.53)
        dot(a,s*2.56,4.82,1.1,.17,'#DDAF8D',.36,-1.04);dot(a,s*2.6,4.82,.21,.24,'#8C5341',.4,-.32)
        dot(f,s*1.5,1.39,1.12,.78,MILK,.1,-1.1)
    for x,z,c in ((1.57,4.37,'#52ADC2'),(1.36,4.16,'#F8B523'),(-1.56,4.31,'#F65B51'),(-1.31,4.52,'#FEB047')):dot(p,x,z,.22,.21,c,1.47)
    p.box(-2,2,2,3,5,7,C).box(-1,1,2,3,5,6,'#E5BA94')
    for x in (-1.5,-.51,.51,1.5):dot(p,x,3.5,.11,.99,'#87717A',2.05,1.91)
    for z in (3.24,3.71):dot(p,0,z,4,.074,'#AC8790',2.07,1.94)
    return m

