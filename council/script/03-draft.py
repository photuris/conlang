import re,sys,math
B=8
# body path, start type, end type. v: at (0,-B) vertical; h: at (0,0) horizontal. extra: lifted strokes
def shapes(H=58):
  return {
  't':(0,f'M0 -8V{-H}V-8','v','v',''),
  'f':(16,f'M0 -8V{-H}V-14Q0 -8 0 -8','v','v',''), # replaced below
  'p':(38,f'M0 -8V{-H+19}A19 19 0 0 1 38 {-H+19}V-8','v','v',''),
  'k':(36,f'M0 -8V{-H}C2 -30 14 -3 36 0','v','h',''),
  'm':(42,f'M10 -8C10 -12 7 -14 4 -18A21 21 0 1 1 38 -18C35 -14 32 -12 32 -8','v','v',''),
  'n':(32,f'M0 -8V-18A16 15 0 0 1 32 -18V{-H}V-8','v','v',''),
  's':(44,f'M0 0C22 -2 8 {-H} 30 {-H}C48 {-H} 46 -34 33 -34C20 -34 24 0 44 0','h','h',''),
  'l':(38,f'M0 0C22 0 33 -30 31 -45C30 -62 9 -62 8 -45C6 -30 16 0 38 0','h','h',''),
  'r':(36,f'M0 -8V{-H}C2 -24 34 -24 36 {-H}V-8','v','v',''),
  'x':(38,f'M0 0Q3 0 6 -6L33 {-H}H5L32 -6Q35 0 38 0','h','h',''),
  'w':(48,'M0 0H48','h','h',f'M3 {-H+6}C3 -18 12 0 24 0S45 -18 45 {-H+6}'),
  'y':(0,f'M0 -8V{-H+20}A10 10 0 1 1 .1 {-H+20}M0 {-H+20}V-8','v','v',''),
  'h':(34,'M0 0H34','h','h','M17 -24A10 10 0 1 1 17.1 -24'),
  }
A=16
V={ # h to h
'e':(32,f'M0 0C10 0 8 -{A+3} 16 -{A+3}S22 0 32 0'),
'u':(32,f'M0 0C10 0 8 {A+3} 16 {A+3}S22 0 32 0'),
'i':(28,f'M0 0H28M14 -{A}V{A}'),
'o':(32,f'M0 0C20 0 27 -6 27 -13C27 -26 5 -26 5 -13C5 -6 12 0 32 0'),
}
AX={"M":"xy","L":"xy","H":"x","V":"y","C":"xyxyxy","S":"xyxy","Q":"xyxy","A":"rr0fgxy"}
FOREIGN={"b":("p",1),"d":("t",1),"g":("k",1),"q":("k",2),"v":("f",1),"z":("s",1),"c":("s",2),"j":("y",1)}
class Pen:
  def __init__(s,sh,H=58,hair=14):
    s.x=12;s.o=[];s.end=None;s.sh=sh;s.H=H;s.hair=hair
  def put(s,d,sy=1):
    ax='';i=0
    for t in re.findall(r'[A-Z]|-?\d+(?:\.\d+)?',d):
      if t.isalpha():ax=AX[t];i=0;s.o.append(t);continue
      k=ax[i%len(ax)];i+=1;v=float(t)
      if k=='x':v+=s.x
      if k=='y':v*=sy
      if k=='g' and sy<0:v=1-v
      s.o.append(f'{v:.5g}')
  def flat(s,w):
    s.tohoriz();s.put(f'M0 0H{w}');s.x+=w
  def tohoriz(s):
    if s.end and s.end[0]=='v':
      y=-8*s.end[1];s.o.append(f'M{s.x:.5g} {y}Q{s.x:.5g} 0 {s.x+8:.5g} 0');s.x+=8
    s.end=('h',0)
  def cons(s,c,side):
    w,d,a,b,ex=s.sh[c]
    if c=='f':
      s.cons('t',side);s.x+=0;s.end=('v',side);s.cons('t',side);return
    off=10 if c=='m' else 0
    if a=='v':
      if s.end is None or s.end[0]=='h':
        s.o.append(f'M{s.x:.5g} 0Q{s.x+8:.5g} 0 {s.x+8:.5g} {-8*side}');s.x+=8
      elif s.end[1]==side:
        h=s.hair+(8 if c=='y' else 0);s.o.append(f'M{s.x:.5g} {-8*side}C{s.x:.5g} {1*side} {s.x+h:.5g} {1*side} {s.x+h:.5g} {-8*side}');s.x+=h
      else:
        s.o.append(f'M{s.x:.5g} {-8*s.end[1]}V{-8*side}')
      s.x-=off
    else:s.tohoriz()
    s.put(d,side)
    if ex:s.put(ex,side)
    s.x+=w-off;s.end=(b,side)
  def vowel(s,v):
    s.tohoriz();w,d=V[v];s.put(d);s.x+=w
  def dot(s,x,y):s.o.append(f'M{x:.5g} {y-1}V{y+1}')
ON='[ptkmnslrf]'
RT=re.compile(f'({ON})([aeiou])(mp|n[tksy]|l[ptkmsy]|r[ptkmnsy]|s[ptk]|kw|[ptkmnslrfhwyx])([aeiou])(?=n{ON}|$)')
def word(p,t,lead=7,tail=9):
  p.end=None;p.flat(lead)
  if t[0].isupper():
    for i,ch in enumerate(t):
      c=ch.lower();x0=p.x
      if c=='a':p.flat(28)
      elif c in V:p.vowel(c)
      else:
        h,n=FOREIGN.get(c,(c,0));p.cons(h,1);m=(x0+p.x)/2+3
        for k in range(n):p.dot(m+(k-(n-1)/2)*15,-p.H-14)
      if ch.isupper():p.dot((x0+p.x)/2+3,24)
    p.flat(tail);return
  if len(t)==2 and t[0] in 'aeiou':
    if t[0]!='a':p.vowel(t[0])
    p.cons(t[1],-1);p.flat(tail);return
  if len(t)==2:
    p.cons(t[0],1)
    if t[1]!='a':p.vowel(t[1])
    p.flat(tail);return
  i=0
  while i<len(t):
    m=RT.match(t,i)
    if not m:raise ValueError(t)
    c,v1,md,v2=m.groups();p.cons(c,1)
    if v1!='a':p.vowel(v1)
    for q in md:p.cons(q,-1)
    if v2!='a':p.vowel(v2)
    i=m.end()+1
  p.flat(tail)
def draw(text,weight=6.5,H=58,slant=0,space=20,hair=14):
  p=Pen(shapes(H),H,hair)
  for t in re.findall(r'[A-Za-z]+|[.?!,]',text):
    if t.isalpha():word(p,t);p.x+=space;continue
    p.x-=space-14;x=p.x
    if t=='.':p.dot(x,0)
    elif t=='?':p.dot(x,-13);p.dot(x,13)
    elif t=='!':p.o.append(f'M{x} -24V24')
    else:p.o.append(f'M{x} 0V13')
    p.x+=30
  W=p.x+8;h=H+24
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-h} {W:.0f} {2*h}" height="{2*h}" width="{W:.0f}"><path transform="skewX({-slant})" d="{" ".join(p.o)}" fill="none" stroke="#000" stroke-width="{weight}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
if __name__=='__main__':open(sys.argv[2],'w').write(draw(sys.argv[1]))
