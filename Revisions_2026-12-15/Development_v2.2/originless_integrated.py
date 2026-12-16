import originless_crossover2 as old
import originless_crossover as c
import originless_sim as b
from originless_character_test import Attack, C, R
from dataclasses import dataclass,replace,asdict
import collections,itertools,json,math,concurrent.futures
ARM=old.armies
@dataclass(frozen=True)
class Spec:
 weapons:tuple; resolve:int=1; scale:int=2; hero:bool=False; teleport:bool=False; heal:int=0; sub:int=0; subrange:int=3; single:tuple=(); suppress:tuple=()
S={n:Spec((Attack('primary',p.a,p.dmg,p.rng,p.pierce),),hero=n in c.heroes,teleport=n in old.tele,heal=c.healers.get(n,(0,0))[0],suppress=('primary',) if p.suppress else ()) for n,p in c.profiles.items()}
def edit(n,**kw):S[n]=replace(S[n],**kw)
def secondary(n,w,**kw):edit(n,weapons=S[n].weapons+(w,),**kw)
secondary('Marine',Attack('knife',1,1));secondary('Assault Marine',Attack('pistol',1,1,6));secondary('Mobile suit',Attack('beam saber',3,3),scale=4,single=('primary',));edit('Beam saber suit',scale=4);edit('Awakened being',scale=4);edit('Vulcan officer',resolve=3);edit('Priest',resolve=3,weapons=(Attack('mind blast',1,2,18,mental=True),));edit('Mage',resolve=2);secondary('Moon',Attack('purification',3,3,12,mental=True,uses=2),resolve=3);secondary('Jupiter',Attack('strike',2,2));secondary('Ninja',Attack('kunai',2,1,12),sub=1);edit('Space-time ninja',weapons=(Attack('Rasengan',3,5),Attack('kunai',2,1,12)),sub=2,subrange=6,single=('Rasengan',),resolve=2);secondary('Ninjutsu specialist',Attack('genjutsu',2,0,12,mental=True),suppress=('primary','genjutsu'));edit('Electric creature',scale=1,hero=False);edit('Flame flyer',scale=3,hero=False);edit('Water guardian',hero=False);edit('Fighting creature',hero=False)
def cost(n):
 p=c.profiles[n];s=S[n];return old.cost(n)-C[p.a]-C[p.dmg]-R[p.rng]-{0:0,2:7}[p.pierce]+sum(w.cost()+4*w.mental for w in s.weapons)+C[s.resolve]+sum({3:(4,6,10),6:(7,10)}[s.subrange][:s.sub])+2*s.sub+4*sum(w!='primary' for w in s.suppress)
class Game(c.Game):
 def __init__(self,a,t,mode,seed):
  super().__init__(a,t,mode,seed);self.decoys=[]
  for u in self.u:
   u.spec=S[u.p.name];u.sub=u.spec.sub;u.uses={w.name:w.uses for w in u.spec.weapons};u.fires=set()
  for u in self.u:
   for _ in range(u.sub):
    opts=[q for q in self.options(u) if q!=u.pos and q[2]==self.h.get(q[:2],0) and b.dist(q,u.pos)<=u.spec.subrange and q not in {d[0] for d in self.decoys}]
    if opts:self.decoys.append([min(opts,key=lambda q:b.dist(q,u.pos)),6,u])
 def options(self,u):
  opts=b.Game.options(self,u)
  if u.spec.teleport:opts=[(x,y,self.h.get((x,y),0)) for x in range(10) for y in range(6) if (x,y) not in self.w and b.dist(u.pos,(x,y,self.h.get((x,y),0)))<=u.p.mov and (x,y,self.h.get((x,y),0)) not in {v.pos for v in self.u if v.hp>0 and v is not u}]
  return [q for q in opts if q not in {d[0] for d in self.decoys if d[1]>0}]
 def dice(self):
  f=self.r.randint(1,6);v=f;n=f;self.stat['dice']+=1
  while v==6:v=self.r.randint(1,6);n+=v;self.stat['dice']+=1
  return f,n
 def roll(self):return self.dice()[1]
 def mod(self,u,w,pos,origin=None):
  origin=u.pos if origin is None else origin;d=b.dist(origin,pos);pen=0 if not w.range or d<=w.range/2 else 1 if d<=w.range*.75 else 2
  return min(6,w.accuracy-pen+(max(-1,min(1,origin[2]-pos[2])) if w.range else 0)+getattr(u,'aimed',0))
 def defense(self,u,w,v,origin=None):
  origin=u.pos if origin is None else origin
  if w.mental:return v.spec.resolve
  x,y,z=v.pos;cover=0
  if w.range and origin[2]<=z:cover=max([0]+[min(2,self.w[q][1]) for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if q in self.w and (q[0]-x)*(origin[0]-x)+(q[1]-y)*(origin[1]-y)>0 and self.h.get(q,0)+self.w[q][1]>z])
  return max(0,min(5,v.p.d+cover)-w.piercing)
 def best(self,u,es,origin=None,melee=False,extra=False):
  origin=u.pos if origin is None else origin;opts=[]
  for w in u.spec.weapons:
   if (melee and w.range) or (w.name in u.spec.single and (w.name in u.fires or extra)) or u.uses[w.name]==0:continue
   for v in es:
    if v.hp<=0 or b.dist(origin,v.pos)>max(3,w.range) or not self.los(origin,v.pos):continue
    t=4+self.defense(u,w,v,origin)-self.mod(u,w,v.pos,origin);p=(1+sum(i>=t for i in range(1,6)))/6;opts.append((p*(min(v.hp,4.2+w.damage)+2*(w.name in u.spec.suppress)),w,v))
  return max(opts,key=lambda a:a[0],default=None)
 def hit(self,u,w,v):
  if u.hp<=0 or v.hp<=0:return
  self.stat['attacks']+=1;self.stat['weapon:'+w.name]+=1;u.fires.add(w.name)
  if u.uses[w.name] is not None:u.uses[w.name]-=1
  f,n=self.dice();score=n+self.mod(u,w,v.pos);u.aimed=0;hit=f==6 or score>=4+self.defense(u,w,v);self.stat['critical']+=f==6
  if hit:
   ds=[d for d in self.decoys if d[2] is v and d[1]>0 and b.dist(v.pos,d[0])<=v.spec.subrange and d[0][:2] not in self.w and d[0] not in {x.pos for x in self.u if x.hp>0}]
   if v.sub and ds and f!=6 and not w.mental:
    d=min(ds,key=lambda d:b.dist(v.pos,d[0]));v.sub-=1;v.pos,d[0]=d[0],v.pos;d[1]-=self.roll()+w.damage;self.stat['substitution']+=1;self.stat['decoys_destroyed']+=d[1]<=0;return
   if v.sub and f==6:self.stat['sub_critical_blocked']+=1
   k='parry' if not w.range and v.c['parry'] else 'dodge'
   if not w.mental and v.c[k]:v.c[k]-=1;self.stat[k]+=1;hit=self.roll()+v.p.d<=score
  if hit:
   dmg=self.roll()+w.damage
   if not w.mental and v.c['block']:
    v.c['block']-=1;self.stat['block']+=1
    if self.roll()+v.p.d>dmg:dmg=(dmg+1)//2
   v.hp-=dmg
   if v.hp>0 and w.name in u.spec.suppress:
    self.stat['suppression']+=1
    if self.roll()+v.spec.resolve<=score:v.sup=True
  if v.hp>0 and u.hp>0 and v.c['counter']:
   p=self.best(v,[u],melee=True)
   if p:v.c['counter']-=1;self.stat['counter']+=1;self.hit(v,p[1],u)
 def attack(self,u,v):
  p=self.best(u,[v]);
  if p:self.hit(u,p[1],v)
 def reach(self,u,v):return self.best(u,[v]) is not None
 def move(self,u,es):
  oldpos=u.pos;opts=self.options(u)
  def val(q):
   p=self.best(u,es,q);s=3*p[0] if p else -.35*min(b.dist(q,v.pos) for v in es)
   if self.kind!='open_group':s-=.8*min(b.dist(q,o) for o in self.obj)
   return s
  q=max(opts,key=lambda q:(val(q),-b.dist(oldpos,q)),default=oldpos)
  if q==oldpos:return False
  for v in es:
   if v.hp>0 and v.c['counter'] and b.dist(v.pos,oldpos)<=3 and b.dist(v.pos,q)>3:
    p=self.best(v,[u],melee=True)
    if p:v.c['counter']-=1;self.stat['opportunity']+=1;self.hit(v,p[1],u)
  if u.hp>0:u.pos=q;self.stat['moves']+=1;self.stat['teleports']+=u.spec.teleport
  return True
 def activate(self,u):
  if u.hp<=0:return
  n=1 if u.sup else 2;u.sup=False;u.aimed=0
  for i in range(n):
   if u.hp<=0:return
   es=self.live(1-u.s)
   if not es:return
   allies=[v for v in self.live(u.s) if v.hp<=v.p.hp-3 and b.dist(u.pos,v.pos)<=6 and self.los(u.pos,v.pos)]
   if u.spec.heal and allies:
    v=max(allies,key=lambda v:v.p.hp-v.hp);v.hp=min(v.p.hp,v.hp+u.spec.heal);self.stat['heals']+=1;continue
   p=self.best(u,es)
   if p:
    _,w,v=p
    if i==0 and n==2 and w.range and w.name in u.spec.single:u.aimed=1;self.stat['aims']+=1;continue
    self.hit(u,w,v)
    while u.hp>0 and u.c['extra']:
     p=self.best(u,self.live(1-u.s),extra=True)
     if not p:break
     u.c['extra']-=1;self.stat['extra']+=1;self.hit(u,p[1],p[2])
   elif not self.move(u,es):
    ws=[(w,q) for w in u.spec.weapons for q in self.w if not w.mental and u.uses[w.name]!=0 and not(w.name in u.spec.single and w.name in u.fires) and b.dist(u.pos,(*q,0))<=max(3,w.range) and self.los(u.pos,(*q,0))]
    if ws:
     w,q=min(ws,key=lambda a:b.dist(u.pos,(*a[1],0)));u.fires.add(w.name);self.stat['wall_attacks']+=1
     if u.uses[w.name] is not None:u.uses[w.name]-=1
     f,n=self.dice();wall=self.w[q]
     if f==6 or n+self.mod(u,w,(*q,0))>=4+wall[2]:
      wall[0]-=self.roll()+w.damage
      if wall[0]<=0:del self.w[q];self.stat['walls']+=1
 def run(self):
  groups=[[],[]]
  for s in (0,1):
   for name in dict.fromkeys(u.p.name for u in self.live(s)):
    us=[u for u in self.live(s) if u.p.name==name];sp=us[0].spec;cap=1 if self.kind!='strategic_war' or sp.hero or sp.scale>=4 else 7-sp.scale;groups[s].extend(us[i:i+cap] for i in range(0,len(us),cap))
  for rd in range(6):
   for u in self.u:
    if u.hp>0:u.reset();u.fires.clear();u.aimed=0;u.hp=min(u.p.hp,u.hp+u.p.regen)
   sides=[[g for g in gs if any(u.hp>0 for u in g)] for gs in groups]
   for gs in sides:self.r.shuffle(gs)
   first=self.r.randrange(2)
   for i in range(12 if self.kind=='strategic_war' else 6):
    for s in (first,1-first):
     if i<len(sides[s]):
      g=[u for u in sides[s][i] if u.hp>0]
      if g:self.stat['commands']+=1;self.shared(g)
     if not self.live(0) or not self.live(1):return (0 if self.live(0) else 1 if self.live(1) else 2),rd+1
   if self.kind!='open_group':
    for o in self.obj:
     x,y=self.control(0,o),self.control(1,o)
     if x!=y:self.score[int(y>x)]+=1
  return (2 if self.score[0]==self.score[1] else int(self.score[1]>self.score[0])),6
def job(task):
 a,t,m=task;wins=[0,0,0];stats=collections.Counter()
 for i in range(8):
  flip=i%2;g=Game(ARM[t] if flip else ARM[a],ARM[a] if flip else ARM[t],m,151226+i);r,_=g.run();wins[1-r if flip and r<2 else r]+=1;stats.update(g.stat)
 return dict(a=a,b=t,mode=m,wins=wins,stats=dict(stats))
if __name__=='__main__':
 print({k:sum(map(cost,a)) for k,a in ARM.items()},flush=True)
 jobs=[(a,t,m) for a,t in itertools.combinations(ARM,2) for m in ('open_group','strategic_group','strategic_war')]
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:out=list(ex.map(job,jobs))
 json.dump(dict(trials=8,armies=ARM,costs={k:sum(map(cost,a)) for k,a in ARM.items()},profiles={n:asdict(s)|{'cost':cost(n)} for n,s in S.items()},results=out),open('/mnt/data/originless_integrated_results.json','w'),indent=2);print('completed',len(out)*8,flush=True)
