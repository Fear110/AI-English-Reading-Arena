"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='gemini'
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

H,D,L,M,T='#4144B3','#2E246B','#93B9FF','#4E3189','#646EE7'
PAL.update(hair=H,hair_d=D,hair_hi=L,mid=M,tip=T,eye='#471140')
def winter():
    coat='#CEB8EE';skirt='#402858';red='#EE478A';violet='#8D49C3'
    m,p,arms,legs=base(coat,skirt,'#55366B',coat,'#713C32','#393247');smile(m,('#C77214','#D91C79'),'cat')
    _crown(m,False);q=m.parts['head']
    # Pearl-lined ears with navy outer tips, two layered round side knots.
    for sign in (1,-1):
        def span(a,b):return (a,b) if sign>0 else (-b,-a)
        q.box(*span(2,5),-2,1,13,15,H).box(*span(3,5),-2,1,15,16,T).box(*span(4,5),-2,0,16,17,H)
        for a,b,z,t,col in [(2.68,4.75,13.97,14.84,'#FFF2FE'),(3.23,4.75,14.78,15.65,'#FDADDC'),(4.05,4.75,15.54,16.39,'#FA77BB')]:
            q.slab(*span(a,b),-2.25,-1.97,z,t,col)
        q.box(*span(4,6),0,3,10,13,M).box(*span(5,7),0,2,10,13,violet).box(*span(5,6),0,2,13,14,T)
        q.box(*span(6,7),0,2,11,12,red).box(*span(5,6),-1,0,10,12,'#6C36A9')
        q.slab(*span(5,6),-1.19,-.85,10.43,10.89,'#F7519A')
        q.slab(*span(3.14,3.56),-3.17,-2.67,8.23,11.62,'#BB61CF' if sign==1 else '#7DE6F0')
        q.slab(*span(3.58,3.88),-3.16,-2.53,8.92,11.35,'#F2B58C' if sign==1 else '#FE669C')
    dot(q,4.9,13.5,.78,.91,GOLD,2.41,1.86);dot(q,4.9,13.37,.52,.14,'#8D4C24',2.49,1.85)
    star(q,2.46,12.34,3.06,'#FFFEFC',4.21,2.88)
    for j,(c,r) in enumerate([('#FE79A4',.19),('#ED7CBC',.38),('#B687F2',.51),('#8988F6',1.07),('#66BBFF',.53),('#72DFDE',.37),('#F2CC66',.17)]):
        dot(q,2.46,11.32+j*.34,2.02*r,.35,c,4.26,4.12)
    # Cascading colour bands continue across the back; leave the tail root clear.
    back=locks(m,5);grad={11:H,10:H,9:'#5542B6',8:'#6E3EB8',7:violet,6:'#B644A0',5:'#D04388',4:red,3:'#FA70AF'}
    for pt in list(back.vox):back.vox[pt]=grad[pt[2]]
    for z in range(4,10):
        xo={4:5,5:4,6:5,7:5,8:4,9:4}[z];back.boxm(3,xo+1,3,5,z,z+1,grad[z]);back.boxm(4,xo+1,2,3,z,z+1,tuplelight(grad[z]))
    for s,nm in [(1,'tailL'),(-1,'tailR')]:
        w=m.part(nm,(4.5*s,.5,9))
        for j,(l,r) in enumerate([(4,6),(4,6),(5,7),(4,6),(4,6),(5,7),(4,6)]):
            z=8-j;lo,hi=(l,r) if s==1 else (-r,-l);c=grad[max(3,z)]
            w.box(lo,hi,0,2,z,z+1,c);w.face(lo+(j%2),0,z,v.FRONT,tuplelight(c))
    tail=m.part('tail',(1.5,2.5,3.5));tail.box(1,3,3,5,3,4,H).box(2,9,4,6,2,4,H)
    tail.box(7,10,4,6,3,5,'#5146C1').box(8,10,4,6,5,7,violet).box(8,10,4,6,7,9,'#C03FA6')
    tail.box(7,10,4,6,9,10,red).box(7,9,4,6,10,11,'#FC6BA9').put(7,4,8,red).put(8,4,9,'#FF91BB')
    tail.face(9,4,6,v.FRONT,'#A459CF').face(9,4,8,v.FRONT,'#F459A6')
    dot(p,0,5.4,4,2.65,coat,1.05);dot(p,0,5.66,2.3,2.55,W,1.12);collar(p,W,'#75518C','#51256A');dot(p,0,5.94,.5,.52,GOLD,1.34)
    for s,a,f in zip((1,-1),arms,legs):
        dot(a,2.6*s,4.82,1.15,.14,'#9C81C0',.33,-.38);dot(f,1.5*s,1.42,1.14,.83,'#FFF2D7',.14,-1.1)
        dot(p,s*1.3,5.08,.12,1.94,'#9070B0',1.136)
    for z in (3.19,3.44):dot(p,0,z,4,.09,'#C59BE6',2.1,1.9)
    star(p,1.3,3.8,.55,GOLD,2.16,1.88)
    return m

