"""Winter Campus — Leader. Uses the supplied Flash rig; credits in CREDITS.md."""
from pathlib import Path
import sys
try: import voxkit as v
except ModuleNotFoundError:
    import importlib.util
    spec=importlib.util.spec_from_file_location('voxkit',Path(__file__).with_name('voxkit.py'))
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
KEY='astra'
ROLE='Astra'
PAL=dict(hair='#CCE8DE',hair_d='#52796E',hair_hi='#FAFFF6',mid='#93B9AB',tip='#B7D7C9',skin='#FFE4D6',eye='#103732',navy='#153E3A',fold='#305B51',white='#FFFCFA',shade='#CEE0DD',tie='#138967',ice='#FFD879',shoe='#623F38',sole='#352B32')
H,D,L,M,T = (PAL[k] for k in ('hair','hair_d','hair_hi','mid','tip'))
N,F,W,S,B,I = (PAL[k] for k in ('navy','fold','white','shade','tie','ice'))

_HAIR = ('........................................', '..................WWWWWWW...............', '................WWWGGGGGWWWW............', '..........WWWWWWWGGGGGGGGGGWWW..........', '.........WWGGGWWGGGGGGGGGGGGGWW.........', '.......WWWGGGGGGGGGGGWWGGGGGGGWW........', '......WWGGGGGGGGGGWWWWWWWGGGGGGW........', '.....WWGGGGGGWGGGGWWWWWWWWWGGGWW........', '....WWGGGGGWWWGGGWWWWWWWWWWWGGGWWWW.....', '...WWGGGGGWWWGGGGWWWWWWWWGGGGGGGGGWW....', '...WGGGGWWWWWGGGGWWWWWWWGGGGGGGGGGGWW...', '...WGGGGWWWWWGGGGWWWWWGGGGGGGGGGGGGGWW..', '...WGGGWWWWWWGGGGWWWGGGGGGGWWWWWGGGGGW..', '...WGGGWWWWWWGGGGWGGGGGGGWWWWWWWWGGGGWW.', '...WGGGWWWWWWGGGGGGGGGGGWWWWWWWWWWGGGGW.', '...WGGGWWWWWWGGGGGGGGGGGGWWWWWWWWWGGGGW.', '..WWGGGGWWWWWGGGGGGGGGGGGGGWWWWWWWWGGGW.', '.WWGGGGGGWWWWGGGGGWWWWGGGGGGGWWWWWWGGGW.', '.WGGGGGGGGGWWGGGGWWWWWWGGGGGGGGWWWWGGGW.', '.WGGGWWGGGGGGGGGGWWWWWWGGGGGGGGGWWWGGGW.', '.WGGGWWWGGGGGGGGGWWWWWWGGGGGGGGGGWWGGGW.', '.WGGGWWWWGGGGGGGGWWWWWWGGGGWWGGGGGGGGGW.', '.WGGGWWWWWWGGGGGGGWWWWGGGGGWWWWGGGGGGWW.', '.WGGGWWWWWWWWGGGGGGGGGGGGGGWWWWWGGGGWW..', '.WGGGGWWWWWWWWWGGGGGGGGGGGGWWWWWWGGGW...', '.WGGGGWWWWWWWWWWGGGGGGGGGGGWWWWWWGGGW...', '.WWGGGGWWWWWWWWGGGGGGGWGGGGWWWWWWGGGW...', '..WGGGGGWWWWWGGGGGGGWWWGGGGWWWWWWGGGW...', '..WWGGGGGGGGGGGGGGWWWWWGGGGWWWWWGGGGW...', '...WWGGGGGGGGGGGWWWWWWWGGGGWWWWWGGGGW...', '....WWGGGGGGGGGWWWWWWWWGGGGWWWGGGGGWW...', '.....WWWWGGGWWWWWWWWWWWGGGWWWGGGGGWW....', '........WWGGGWWWWWWWWWGGGGWGGGGGGWW.....', '........WGGGGGGWWWWWWWGGGGGGGGGGWW......', '........WWGGGGGGGWWGGGGGGGGGGGWWW.......', '.........WWGGGGGGGGGGGGGWWGGGWW.........', '..........WWWGGGGGGGGGGWWWWWWW..........', '............WWWWGGGGGWWW................', '...............WWWWWWW..................', '........................................')
_PIN = ('................................', '.............WWWWWWWW...........', '.........WWWWWGGGGGGWWW.........', '.......WWWGWWGGGGGGGGGWWW.......', '.....WWWGGGGGGGGGWGGGGGGW.......', '....WWGGGGGGGGGWWWWWGGGGW.......', '...WWGGGGGWGGGWWWWWWWWGGWWWW....', '...WGGGGWWWGGWWWWWWWGGGGGGGWW...', '..WWGGGWWWWGGWWWWWWGGGGGGGGGWW..', '..WGGGWWWWWGGWWWWGGGGGGWGGGGGWW.', '..WGGGWWWWWGGWWGGGGGWWWWWWGGGGW.', '..WGGGWWWWWGGGGGGGGWWWWWWWWGGGW.', '..WGGGWWWWWGGGGGGGGGWWWWWWWGGGW.', '.WWWGGGWWWWGGGGWWGGGGGWWWWWWGGW.', '.WGGGGGGWWWGGGWWWWGGGGGGWWWWGGW.', '.WGGWGGGGGGGGWWWWWWGGGGGGGWWGGW.', '.WGGWWGGGGGGGWWWWWWGGGGGGGGWGGW.', '.WGGWWWWGGGGGGWWWWGGGWWWGGGGGGW.', '.WGGWWWWWWGGGGGWWGGGGWWWWGGGWWW.', '.WGGGWWWWWWWGGGGGGGGGWWWWWGGGW..', '.WGGGWWWWWWWWGGGGGGGGWWWWWGGGW..', '.WGGGGWWWWWWGGGGGWWGGWWWWWGGGW..', '.WWGGGGGWGGGGGGWWWWGGWWWWWGGGW..', '..WWGGGGGGGGGWWWWWWGGWWWWGGGWW..', '...WWGGGGGGGWWWWWWWGGWWWGGGGW...', '....WWWWGGWWWWWWWWGGGWGGGGGWW...', '.......WGGGGWWWWWGGGGGGGGGWW....', '.......WGGGGGGWGGGGGGGGGWWW.....', '.......WWWGGGGGGGGGWWGWWW.......', '.........WWWGGGGGGWWWWW.........', '...........WWWWWWWW.............', '................................')

def _knot(part, x, z, front, back, size, rows):
    n = len(rows)
    xs = [x + size * (i / n - 0.5) for i in range(n + 1)]
    zs = [z - size * (i / n - 0.5) for i in range(n + 1)]
    active = {}
    for j, row in enumerate(rows + ('',)):
        runs = {}
        l = 0
        while l < len(row):
            r = l + 1
            while r < n and row[r] == row[l]:
                r += 1
            if row[l] != '.':
                key = (l, r, row[l])
                runs[key] = active.pop(key, j)
            l = r
        for (l, r, c), top in active.items():
            part.slab(xs[l], xs[r], front - 0.018, back, zs[j], zs[top], '#087E59' if c == 'G' else '#FFFFFF')
        active = runs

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
    if ROLE != 'Astra':
        p.box(-1, 0, -1, 0, 15, 17, H).box(0, 2, -1, 0, 16, 17, T)
    x = -2.65 if ROLE == 'Astra' else 2.52
    _knot(p, x, 12.15, -4.26, -2.84, 2.44, _HAIR)
    if ROLE == 'Astra':
        p.box(-5, -3, -3, -2, 10, 12, B).box(-5, -4, -3, -2, 9, 10, N)
    if ROLE == 'Sol':
        p.boxm(5, 6, 0, 2, 9, 11, B).boxm(6, 7, 0, 2, 8, 10, H).boxm(5, 7, 0, 2, 7, 8, T)
        p.boxm(5, 6, -1, 0, 9, 10, N)

def _locks(m, small):
    back = m.part('hairback', (0, 3.5, 9))
    for x in range(-4, 4):
        z = 4 + (0, 1, 0, 2, 1, 0, 1, 0)[x + 4]
        y = 3 if x in (-4, 3) else 4
        back.box(x, x + 1, y, 5, z, 11, M if x % 3 else H)
        back.box(x, x + 1, y, 5, z, z + 1, T)
        back.face(x, 4, z + 2, v.BACK, H if x % 2 else T)
        back.face(x, 4, 9 + (x % 3 == 0), v.BACK, T if x % 3 else L)
        if x in (-3, 0, 3):
            back.face(x, 4, z + 1, v.BACK, D)
    back.box(-3, 3, 3, 4, 7, 8, D)
    for side, tag in [(1, 'tailL'), (-1, 'tailR')]:
        curl = m.part(tag, (side * 4.5, 0.5, 9))
        for z in range(3, 9):
            x = 4 + int(z in (4, 5, 7))
            a = x if side == 1 else -x - 2
            curl.box(a, a + 2, 0, 3, z, z + 1, H if z % 2 else T)
            curl.put(a + z % 2, 0, z, M)
        curl.put(4 if side == 1 else -5, 0, 7, H)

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
    m,p,arms,legs=base('#FFF6E0',N,F,'#FFF6E0','#764337','#473540')
    smile(m,'#408547');_crown(m,False);_locks(m,False)
    q=m.parts['head'];q.box(0,1,-1,0,15,17,H).box(-2,0,-1,0,16,17,T);q.slab(-2,-1.5,-1,0,15.61,16.4,H)
    q.box(-6,-4,-2,0,10,13,N).box(-6,-5,-2,-1,11,13,B);q.put(-5,-2,9,B)
    for s,a,f in zip((-1,1),arms[::-1],legs[::-1]):
        dot(a,2.58*s,4.9,1.16,.13,'#D9BB9B',.32,-.36)
        for z in (4.43,5.23):dot(p,1.06*s,z,.24,.24,'#B97C38',1.25)
        for z in (1.18,1.5):dot(f,s*1.5,z,1.04,.25,'#7C4B39',.13,-1)
        f.slab(s*1.5-.53,s*1.5+.53,-.09,1.06,1,1.74,'#694039')
    dot(p,0,4.58,4,1.15,'#FFF6E0',1.06);dot(p,0,6.61,1.44,.78,'#DEBB98',1.1);collar(p,N,'#D5F4E6',B);star(p,0,5.95,.86,GOLD,1.34,.94)
    for x in (-1.06,1.06):dot(p,x,4.43,.22,.22,'#BE843C',1.23)
    for z in (3.12,3.34):dot(p,0,z,4,.085,'#9DDBCD',2.075,1.89)
    for x,z in ((-1.7,3.8),(-1.29,3.59),(-.87,3.75),(-.73,3.42)):
        star(p,x,z,.31,GOLD,2.12,1.88)
    return m

