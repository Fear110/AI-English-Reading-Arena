"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='qwen'
PAL = dict(hair='#8663CB',hair_d='#4B358C',hair_hi='#D7B7FF',mid='#684CB2',tip='#AB91F5',
           skin='#FFE4D6',eye='#54288F',white='#FFFAFF',cape='#35213F',lining='#774F88',
           gold='#F9CE72',spark='#FFF3B3',skirt='#554379',pleat='#8871B1',violet='#8950CA',
           shoe='#493043',sole='#271E32')
H,D,L,M,T=(PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
W,C,R,G,S,K,P,B=(PAL[k] for k in ('white','cape','lining','gold','spark','skirt','pleat','violet'))

def _crown(m, unused):
    p = v.head(m, H, bangs=(-3, -1, 0, 2), shine=False)
    p.box(-4, 4, -3, 4, 12, 14, H).chamfer(-4, 4, -3, 4, 12, 14)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    for x, z in zip(range(-3, 3), (10, 11, 10, 10, 11, 10)):
        p.box(x, x + 1, -4, -3, z, 13, H).put(x, -4, z, M)
        p.face(x, -4, 11 + (x in (-3, 2)), v.FRONT, L if x in (-1, 2) else T)
    p.boxm(3, 4, -3, -1, 8, 13, M).boxm(3, 4, -3, -2, 10, 12, H)
    p.boxm(4, 5, 0, 2, 9, 12, H).boxm(4, 5, 0, 1, 9, 10, T)
    for x in range(-3, 3):
        p.face(x, -1 if abs(x) < 2 else 0, 14, v.TOP, L if x in (-2, 1) else T)
        p.face(x, 3, 12 + x % 2, v.BACK, T)
    p.box(-2, -1, -1, 0, 15, 17, H).box(-1, 1, -1, 0, 16, 17, T)
    p.face(-2, -1, 16, v.TOP, L)
    p.slab(0.5, 1, -1, 0, 15.5, 16.2, M)
    p.slab(-0.55, 0.55, -4.05, -3, 9.62, 10.27, M)
    _qwen_pin(p, False)

def _qwen_pin(p, unused):
    poly = ((-10, 11), (-6, 19), (0, 19), (4, 14), (12, 14), (14, 10), (12, 7), (-8, 7))

    def ribbon(x, y):
        for _ in range(3):
            inside = False
            for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
                if (b > y) != (d > y) and x < a + (c - a) * (y - b) / (d - b):
                    inside = not inside
            if inside:
                return True
            x, y = (-0.5 * x - 0.8660254 * y, 0.8660254 * x - 0.5 * y)
        return False

    def pixel(x, y):
        r = x * x + y * y
        if r > 29 ** 2:
            return None
        if r > 26.8 ** 2:
            return '#A36223'
        if r > 23.7 ** 2:
            return '#FFE58B' if y > x else '#F7B440'
        if r > 22 ** 2:
            return '#382273'
        if ribbon(x, y):
            return '#FFFFFF'
        return '#5034CE'
    size = 3.25
    for j in range(32):
        row = [pixel((i - 15.5) * 1.82, (j - 15.5) * 1.82) for i in range(32)]
        i = 0
        while i < 32:
            k = i + 1
            while k < 32 and row[k] == row[i]:
                k += 1
            if row[i]:
                p.slab(-2.55 + (i - 16) * size / 32, -2.55 + (k - 16) * size / 32, -4.37, -3.86, 12.65 + (j - 16) * size / 32, 12.65 + (j - 15) * size / 32, row[i])
            i = k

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
    coat='#492264';sk='#50487E';silk='#FFF7E9';jade='#78CEA7';hem='#D3BDEB'
    m,p,aa,legs=base(silk,sk,'#695E96',silk,'#35283D','#53435F');smile(m,'#733CB1','calm');_crown(m,False)
    q=m.parts['head'];q.box(-4,4,2,3,7,10,M);q.box(-3,3,3,4,7,10,H)
    # Low coiled bun and a jade stick capped in white magnolia petals.
    q.box(2,5,2,5,8,12,M);q.box(3,6,2,5,8,11,H).chamfer(3,6,2,5,8,11);q.box(2,5,2,5,8,11,H)
    q.box(3,5,4,6,9,11,T);q.box(2,4,4,5,8,10,M);q.put(5,3,9,T)
    q.slab(4.22,6.1,.87,1.52,11.02,11.41,'#3C8F78');q.slab(5.34,6.43,.33,1.65,11.22,12.38,'#F1DCAD')
    q.slab(4.98,5.74,.19,1.55,11.54,12.73,W);q.slab(5.7,6.38,.12,1.45,11.36,13.16,'#FFFAF0');q.slab(6.29,6.83,.2,1.51,11.62,12.64,W)
    q.slab(5.72,5.95,.71,1.31,9.03,11.25,GOLD);q.slab(5.53,6.14,.55,1.45,9.23,9.91,jade)
    dot(p,0,5.41,4,2.71,silk,1.08);dot(p,0,5.21,.13,2.29,sk,1.12)
    for z in (4.53,4.98,5.43):
        dot(p,0,z,1.03,.12,'#8658AF',1.2)
        for s in (-1,1):dot(p,.46*s,z,.21,.24,'#80549F',1.24)
    for s,a in zip((1,-1),aa):
        dot(p,1.62*s,6.18,.76,1.56,coat,1.21);dot(p,s*.72,6.22,1.14,.61,'#673382',1.28)
        dot(p,s*1.35,6.76,1.3,.48,'#F4E8FF',1.31)
        def span(l,r):return (l,r) if s==1 else (-r,-l)
        a.slab(*span(2,3.39),-1.05,1.7,5.49,6.98,coat);a.slab(*span(2.65,3.83),-1.09,1.82,5.01,5.77,coat)
        a.slab(*span(2.66,3.83),-1.17,1.85,5.09,5.22,G);a.slab(*span(2,3.42),-1.14,1.75,6.53,6.99,W)
        dot(a,2.59*s,4.61,1.17,.1,sk,.37,-.3)
    p.box(-2,2,2,3,5,7,coat);p.slab(-2,2,2.15,3.05,5.01,5.14,G)
    dot(p,0,6.2,.55,.66,jade,1.36);dot(p,-.09,6.32,.14,.15,W,1.41)
    p.slab(-2.38,2.38,-2.04,-.36,2.38,3.94,sk);p.slab(-2.38,2.38,1.31,2.72,2.38,3.86,sk)
    for s in (-1,1):
        dot(p,1.65*s,3.16,.32,1.53,'#A48BC4',2.11,1.89);dot(p,2.13*s,3.16,.15,1.53,'#756298',2.1,1.9)
    dot(p,0,2.53,4.74,.09,hem,2.13,1.9)
    for j in range(9):
        x=(j-4)*.27;z=2.78+.33*(1-((j-4)/4)**2)
        dot(p,x,z,.27,.15,hem,2.17,1.88)
        if j%2==0:dot(p,x,z+.13,.08,.26,hem,2.16,1.88)
    for x,z,w in ((-.82,3.47,.67),(-.53,3.62,.49),(.64,3.63,.63),(.87,3.49,.56)):
        dot(p,x,z,w,.09,'#9F8AC2',2.11,1.94)
    return m

