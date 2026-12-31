"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='doubao'
PAL = dict(hair='#714A42', hair_d='#392129', hair_hi='#BE8971', mid='#563438', tip='#916054',
           skin='#FFE4D6', eye='#38212A', iris='#61312A', white='#FAFAFF', blue='#234895',
           navy='#142959', trim='#4369C0', silver='#99ACCA', sole='#D0D6E4', shade='#E4EAF7')
H,D,L,M,T=(PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
W,B,N,R,S,Q=(PAL[k] for k in ('white','blue','navy','trim','silver','shade'))

def _bob(m, small):
    p = v.head(m, H, shine=False)
    p.box(-3, 3, -3, -1, 11, 12, m.skin)
    p.box(-3, 3, -2, 3, 14, 15, H).chamfer(-3, 3, -2, 3, 14, 15)
    p.box(-3, -2, -3, -2, 9, 13, M).box(-2, -1, -3, -2, 11, 13, H)
    p.box(2, 3, -3, -2, 11, 13, M)
    p.box(-4, -3, -3, -2, 7, 12, H).box(-3, -2, -4, -3, 9, 12, H)
    p.box(-2, -1, -4, -3, 11, 13, T).box(-1, 0, -4, -3, 12, 13, H)
    p.box(2, 3, -4, -3, 11, 13, H)
    p.put(3, -2, 9, m.skin).put(3, -2, 8, '#F2B497')
    p.slab(3.05, 3.83, -2.52, -1.91, 8.35, 9.75, m.skin)
    p.slab(3.19, 3.59, -2.58, -2.4, 8.66, 9.32, '#EDA697')
    p.slab(-2.75, -2.31, -3.65, -2.89, 8.42, 9.4, T)
    p.slab(-1.28, -0.5, -3.42, -2.91, 11.6, 12.3, H)
    p.slab(1.61, 2.33, -3.32, -2.91, 11.48, 12.22, H)
    p.box(-4, 4, 2, 3, 7, 9, M).box(-3, 3, 3, 4, 7, 9, D)
    for side in (-1, 1):
        x = -5 if side < 0 else 4
        p.box(x, x + 1, -1, 3, 8, 12, H)
        p.box(x, x + 1, 0, 3, 7, 8, M)
        p.box(x, x + 1, 0, 2, 12, 13, T)
        p.face(x, -1, 8, v.FRONT, M).face(x, -1, 11, v.FRONT, T)
        d = v.NX if side < 0 else v.PX
        for y in range(-1, 3):
            p.face(x, y, 10 + int(y in (0, 1)), d, T)
            p.face(x, y, 8, d, M if y % 2 else H)
    for y in range(-2, 3):
        p.face(0, y, 14, v.TOP, M if y < 2 else H)
        p.face(-1, y, 14, v.TOP, T if y <= 0 else H)
    for x, y in ((-3, 0), (-2, -1), (-1, -2), (1, -2), (2, -1), (2, 0)):
        p.face(x, y, 14, v.TOP, L if x in (-2, 1) else T)
    for x in range(-3, 3):
        p.face(x, 3, 11 + (x in (-2, -1, 0)), v.BACK, T)
        p.face(x, 3, 8, v.BACK, M if x % 2 else H)
    p.face(-3, -4, 10, v.FRONT, T).face(2, -4, 11, v.FRONT, M)
    p.slab(-2.91, -2.52, -4.06, -3.91, 10.34, 11.42, L)
    p.slab(-1.87, -1.51, -4.06, -3.91, 11.74, 12.26, L)
    p.slab(0.34, 0.61, -3.06, -2.91, 12.07, 12.95, D)
    p.slab(-4.16, -3.8, -2.51, -1.85, 8.26, 10.7, T)
    p.slab(-3.82, -3.51, -3.12, -2.91, 7.39, 9.18, M)

def _tracksuit(m, small):
    body = m.part('body', (0, 0.5, 3))
    body.box(-2, 2, -1, 2, 3, 7, W).box(-2, 2, -1, 2, 3, 4, B)
    body.box(-2, 2, -1, 2, 6, 7, B).box(-1, 1, -1, 1, 6, 7, W)
    body.slab(-2, 2, -1.03, 2.03, 3.56, 4.28, W)
    body.slab(-2, 2, -1.06, 2.06, 3.34, 3.61, N)
    body.slab(-0.58, 0.58, -1.08, -0.96, 3.47, 6.98, Q)
    arms = v.arms(m, B, n=3, cuff=B)
    legs = v.legs(m, W, leg=B, h=3, sole=PAL['sole'])
    for sign, arm, leg in zip((1, -1), arms, legs):

        def band(p, a, b, y0, y1, z0, z1, c):
            x0, x1 = (a, b) if sign > 0 else (-b, -a)
            p.slab(x0, x1, y0, y1, z0, z1, c)
        band(body, 0.54, 0.67, -1.135, -0.96, 3.37, 6.48, S)
        band(body, 0.67, 1.42, -1.17, -0.94, 6.19, 6.95, R)
        band(body, 0.82, 1.7, -1.13, -0.94, 5.97, 6.31, B)
        band(body, 1.4, 1.93, -1.1, -0.94, 4.24, 4.46, B)
        band(body, 1.67, 1.93, -1.11, -0.96, 4.4, 4.79, B)
        band(body, 1.69, 2, -1.06, 2.06, 5.66, 6.55, B)
        band(leg, 0.29, 1.33, -0.11, 1.11, 1, 3, B)
        band(leg, 0.42, 2.02, -0.16, 1.16, 1, 1.29, N)
        band(leg, 0.52, 1.48, -0.98, 0.93, 0.02, 0.94, W)
        band(leg, 0.45, 1.45, -1.07, 1.07, 0, 0.28, PAL['sole'])
        band(arm, 2, 3.06, -0.08, 1.08, 4.6, 5.21, N)
        band(arm, 2, 3.02, -0.02, 1.02, 5.18, 5.59, B)
        for y in (0.12, 0.55) if not False else (0.31,):
            w = 0.19 if not False else 0.35
            band(arm, 2.94, 3.08, y, y + w, 5.19, 6.99, W)
            band(leg, 1.95, 2.08, y, y + w, 1.15, 3, W)
        band(arm, 2.69, 2.92, -0.07, 0.14, 5.27, 6.94, W)
        band(leg, 1.72, 1.91, -0.08, 0.14, 1.33, 2.97, W)
        for y in (-0.78, -0.47):
            band(leg, 1.11, 1.8, y, y + 0.14, 0.97, 1.06, S)
        band(arm, 2.1, 2.9, -0.12, 0.13, 4.94, 5.07, R)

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
    m=v.Model(KEY,hz=7,skin=PAL['skin']);m.pal=PAL.copy();smile(m,'#66322B','calm')
    _tracksuit(m,False);_bob(m,False)
    for k in ('face_open','face_happy','face_tight'):
        a=m.parts[k];a.slabs=[(max(lo,-1.94) if Z>9 else lo,hi,y,Y,z,Z,c) for lo,hi,y,Y,z,Z,c in a.slabs]
    dot(m.parts['body'],.58,5.92,.15,.41,'#E4F2FF',1.19)
    return m

