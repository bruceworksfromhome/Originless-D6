import random, math, collections, json
from dataclasses import dataclass
from functools import lru_cache
C=[0,1,2,4,7,10,14]
@dataclass(frozen=True)
class P:
 name:str; hp:int=6; mov:int=6; a:int=1; d:int=1; dmg:int=1; rng:int=0; fly:int=0; jump:int=0; dodge:int=0; parry:int=0; block:int=0; counter:int=0; extra:int=0; regen:int=0; watch:int=0; suppress:int=0; pierce:int=0; breach:int=0
 def cost(self):return 1+2*math.ceil(self.hp/6)+C[self.mov//3]+C[self.a]+C[self.d]+C[self.dmg]+{0:0,18:7,24:10}[self.rng]+4*self.fly+2*self.jump+sum([2,3,5][:self.dodge])+sum([1,2,3][:self.parry])+sum([2,3,5][:self.block])+sum([4,6,10][:self.counter])+sum([4,6,10][:self.extra])+{0:0,2:7,6:20}[self.regen]+7*self.watch+4*self.suppress+{0:0,2:7}[self.pierce]+4*self.breach
profiles={p.name:p for p in [P('inf'),P('rifle',rng=18),P('guard',hp=12,a=2,d=2,dmg=2),P('jump',jump=1),P('wing',fly=1),P('sky',fly=1,rng=18),P('duel',hp=12,a=3,d=2,dmg=3,dodge=1,parry=1,counter=1,extra=1),P('titan',hp=36,a=4,d=5,dmg=4,rng=24,fly=1,regen=2,extra=2,dodge=1,breach=1),P('horror',hp=42,a=4,d=5,dmg=5,regen=6,extra=3,counter=2,dodge=2),P('hunter',hp=12,a=2,d=2,dmg=2,rng=18,pierce=2,suppress=1,breach=1),P('sentinel',rng=18,watch=1,block=1)]}
@lru_cache(None)
def dist(a,b):return math.dist(a,b)*3
class U:
 def __init__(self,n,s,pos):self.p=profiles[n];self.s=s;self.pos=pos;self.hp=self.p.hp;self.sup=False;self.reset()
 def reset(self):self.c={k:getattr(self.p,k) for k in ('dodge','parry','block','counter','extra')};self.watch=False
class Game:
 def __init__(self,a,b,mode,seed,fort=False,res=None):
  self.r=random.Random(seed);self.mode=mode;self.res=res;self.arrived=False;self.streak=0;self.stat=collections.Counter();self.score=[0,0];self.w={};self.h={};self.u=[]
  if mode!='open':
   self.w={(4,y):[12,2,1,0] for y in (0,1,3,4,5)}
   self.h={(x,y):1 if x==6 else 2 for x in (6,7,8) for y in (0,1)}
  if mode in ('group','war'):
   for side in (0,1,0,1):
    q=self.r.choice([(x,y) for x in ([2,3] if side==0 else [6,7]) for y in range(6) if (x,y) not in self.w and (x,y) not in self.h and (x,y) not in [(3,2),(6,2),(2,5)]]);self.w[q]=[6,1,0,0]
  if mode=='war':self.h.update({(x,y):1 for x in (2,3) for y in (4,5)})
  if fort:
   for y in (1,3,5):self.w[7,y]=[12,2,1,1]
  self.obj=[(4,2,0),(7,0,self.h.get((7,0),0)),(2,5,self.h.get((2,5),0))]
  for s,army in enumerate((a,b)):
   for i,n in enumerate(army):
    x=i//6 if s==0 else 9-i//6;y=i%6;self.u.append(U(n,s,(x,y,self.h.get((x,y),0))))
 def live(self,s):return [u for u in self.u if u.hp>0 and u.s==s]
 def roll(self):
  n=0
  while True:
   d=self.r.randint(1,6);n+=d;self.stat['dice']+=1
   if d!=6:return n
 def los(self,a,b):
  for i in range(1,10):
   t=i/10;q=(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t));z=a[2]+(b[2]-a[2])*t+.5
   if q in (a[:2],b[:2]):continue
   if self.h.get(q,0)>z or (q in self.w and self.h.get(q,0)+self.w[q][1]>=z):return False
  return True
 def reach(self,a,b):return dist(a.pos,b.pos)<=max(3,a.p.rng) and self.los(a.pos,b.pos)
 def attack(self,a,b):
  if a.hp<=0 or b.hp<=0 or not self.reach(a,b):return
  self.stat['attacks']+=1;acc=self.roll()+a.p.a;x,y,z=b.pos
  cover=int(a.p.rng>0 and any(q in self.w and self.h.get(q,0)+self.w[q][1]>z for q in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]));hit=acc>=4+max(0,min(5,b.p.d+cover)-a.p.pierce)
  if hit:
   k='parry' if not a.p.rng and b.c['parry'] else 'dodge'
   if b.c[k]:b.c[k]-=1;self.stat[k]+=1;hit=self.roll()+b.p.d<=acc
  if hit:
   dmg=self.roll()+a.p.dmg
   if b.c['block']:
    b.c['block']-=1;self.stat['block']+=1
    if self.roll()+b.p.d>dmg:dmg=(dmg+1)//2
   b.hp-=dmg
   if b.hp>0 and a.p.suppress:
    self.stat['suppression']+=1
    if self.roll()<acc:b.sup=True
  if b.hp>0 and a.hp>0 and b.c['counter'] and self.reach(b,a):b.c['counter']-=1;self.stat['counter']+=1;self.attack(b,a)
 def options(self,u):
  start=u.pos;seen={start};front=[start]
  for _ in range(u.p.mov//3):
   nxt=[]
   for x,y,z in front:
    for dx,dy,dz in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)]+([(0,0,1),(0,0,-1)] if u.p.fly else []):
     q=(x+dx,y+dy);h=self.h.get(q,0);zz=z+dz if u.p.fly else h;p=(*q,zz)
     if not(0<=q[0]<10 and 0<=q[1]<6 and h<=zz<=4):continue
     if q in self.w and (not u.p.fly or zz<h+self.w[q][1]):continue
     if not u.p.fly and abs(zz-z)>1:continue
     if p not in seen:seen.add(p);nxt.append(p)
   front=nxt
  if u.p.jump:
   seen.update((x,y,self.h.get((x,y),0)) for x in range(10) for y in range(6) if (x,y) not in self.w and dist(start,(x,y,self.h.get((x,y),0)))<=u.p.mov)
  return sorted(seen-{v.pos for v in self.u if v.hp>0 and v is not u})
 def control(self,s,o):return sum(dist(u.pos,o)<=3 and u.pos[2]==o[2] for u in self.live(s))
 def move(self,u,enemy):
  old=u.pos;opts=self.options(u);o=None
  if self.res and not self.arrived and u.s==0 and self.res=='beacon':o=self.obj[0]
  elif self.mode in ('group','war'):
   os=[p for p in self.obj if self.control(u.s,p)<=self.control(1-u.s,p)]
   if os:o=min(os,key=lambda p:dist(old,p))
  def val(q):
   d=min(dist(q,v.pos) for v in enemy);fire=any(dist(q,v.pos)<=max(3,u.p.rng) and self.los(q,v.pos) for v in enemy)
   if o is not None:return -2*dist(q,o)+5*fire
   return (20*fire-abs(d-(12 if fire else 0))*.6+q[2]*u.p.fly*2) if u.p.rng else -d+10*fire
  q=max(opts,key=lambda q:(val(q),-dist(old,q)),default=old)
  if q==old:return False
  for v in enemy:
   if not v.p.rng and v.c['counter'] and dist(v.pos,old)<=3 and dist(v.pos,q)>3:v.c['counter']-=1;self.stat['opportunity']+=1;self.attack(v,u)
  if u.hp<=0:return True
  u.pos=q;self.stat['moves']+=1
  for v in enemy:
   if v.watch and v.hp>0 and self.reach(v,u):v.watch=False;self.stat['overwatch']+=1;self.attack(v,u)
  return True
 def activate(self,u):
  if u.hp<=0:return
  u.hp=min(u.p.hp,u.hp+u.p.regen);u.c['extra']=u.p.extra;n=1 if u.sup else 2;u.sup=False
  for _ in range(n):
   if u.hp<=0:return
   es=self.live(1-u.s)
   if not es:return
   ts=[v for v in es if self.reach(u,v)]
   if self.res=='beacon' and not self.arrived and u.s==0 and dist(u.pos,self.obj[0])>3 and self.move(u,es):continue
   if ts:
    self.attack(u,min(ts,key=lambda v:v.hp))
    while u.hp>0 and u.c['extra']:
     ts=[v for v in self.live(1-u.s) if self.reach(u,v)]
     if not ts:break
     u.c['extra']-=1;self.stat['extra']+=1;self.attack(u,min(ts,key=lambda v:v.hp))
   elif u.p.watch and any(dist(u.pos,v.pos)<=u.p.rng+6 for v in es):u.watch=True
   elif self.move(u,es):continue
   else:
    ws=[q for q,w in self.w.items() if u.p.breach>=w[3] and dist(u.pos,(*q,self.h.get(q,0)))<=max(3,u.p.rng) and self.los(u.pos,(*q,self.h.get(q,0)))]
    if ws:
     q=min(ws,key=lambda q:dist(u.pos,(*q,0)));w=self.w[q];self.stat['wall_attacks']+=1
     if self.roll()+u.p.a>=4+w[2]:
      w[0]-=self.roll()+u.p.dmg
      if w[0]<=0:del self.w[q];self.stat['walls']+=1
 def run(self):
  for rd in range(1,9):
   for u in self.u:u.reset()
   sides=[self.live(0),self.live(1)];first=self.r.randrange(2)
   for s in sides:self.r.shuffle(s)
   for i in range(max(map(len,sides))):
    for s in (first,1-first):
     if i<len(sides[s]):self.activate(sides[s][i])
   if self.res and not self.arrived:
    o=self.obj[0];self.streak=self.streak+1 if self.control(0,o)>self.control(1,o) else 0
    if self.live(0) and ((self.res=='beacon' and self.streak>=2) or (self.res=='time' and rd>=3)):
     occupied={u.pos for u in self.u if u.hp>0};pos=next(((0,y,0) for y in range(6) if (0,y,0) not in occupied),None)
     if pos:self.u.append(U('titan',0,pos));self.arrived=True
   a,b=self.live(0),self.live(1)
   if not a or not b:return (0 if a else 1 if b else 2),rd
   if self.mode in ('group','war'):
    for o in self.obj:
     x,y=self.control(0,o),self.control(1,o)
     if x!=y:self.score[int(y>x)]+=1
  return (int(self.score[1]>self.score[0]) if self.score[0]!=self.score[1] else 2),8

def cost(a):return sum(profiles[x].cost() for x in a)
def fill(n,b=120):return [n]*(b//profiles[n].cost())
if __name__=='__main__':
 print('costs',[(n,p.cost()) for n,p in profiles.items()],flush=True)
 mixed=['rifle']*4+['guard']*4+['inf'];titan=['titan']+fill('guard',120-profiles['titan'].cost());horror=['horror']+fill('inf',120-profiles['horror'].cost());reserve=fill('inf',120-profiles['titan'].cost()-14)
 cases=[(m+' infantry',m,fill('inf'),fill('rifle'),False,None) for m in ('open','adventure','group','war')]+[(f'group {n}','group',fill(n),fill('rifle') if n in ('jump','wing') else mixed,False,None) for n in ('jump','wing','sky','duel')]+[('fortified','war',fill('inf'),fill('rifle',114),True,None),('titan','war',titan,mixed,False,None),('horror','war',horror,mixed,False,None),('hunters','war',fill('hunter'),titan,False,None),('beacon','war',reserve,mixed,False,'beacon'),('scheduled','war',reserve,mixed,False,'time'),('sentinel','group',fill('duel'),fill('sentinel'),False,None)]
 out=[]
 for label,mode,a,b,fort,res in cases:
  wins=[0,0,0];stats=collections.Counter();rounds=arr=0
  for i in range(30):
   g=Game(a,b,mode,61215+i,fort,res);w,r=g.run();wins[w]+=1;rounds+=r;arr+=g.arrived;stats.update(g.stat)
  rec=dict(label=label,army=a,enemy=b,cost=[cost(a)+(profiles['titan'].cost()+14 if res else 0),cost(b)+6*fort],wins=wins,rounds=rounds/30,arrivals=arr,stats=dict(stats));out.append(rec);print(label,rec['cost'],wins,arr,flush=True)
  with open('/mnt/data/originless_results.json','w') as f:json.dump(out,f,indent=2)
