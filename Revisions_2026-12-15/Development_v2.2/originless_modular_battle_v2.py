"""v2.0 experimental spatial battle harness (single-roll accuracy). Inherits legacy terrain/activation AI; not a complete rules engine."""
import json, math, collections, itertools, random
from dataclasses import dataclass, replace
from pathlib import Path
import originless_canonical_harness as h
import originless_integrated as e
import originless_sim as b
P=Path(__file__).parent
@dataclass(frozen=True)
class Ability(h.Weapon):
 area:int=0; leech:int=0; push:int=0; pool:str=''; heal:int=0; signature:str=''; lock:bool=False
 def cost(self):
  # Experimental linked magnitude: area scales all simultaneous effects; approximate 2/3 eligible targets.
  base=self.base_cost()+self.effect_cost()+[0,0,4,7,10,14,20][self.multiplier]
  link=math.ceil((4.2+self.damage)*self.multiplier*self.leech/100/3)*2 if self.leech else 0
  return base+link+ (4+math.ceil((base+link)/2) if self.area else 0)+ (2 if self.push else 0)+ (4 if self.lock else 0)
 def scaled(self,roll):return (roll+self.damage)*self.multiplier
h.register()
for n,(p,s,pending) in h.REG.items():
 e.S[n]=replace(s,weapons=tuple(Ability(**vars(w)) for w in s.weapons))
# Correct previous registry discrepancies; illustrative synthetic abilities not asserted as canon.
for n,weapon in [('Leman Russ','battle cannon'),('Mars early','Fire Soul')]:
 s=e.S[n];e.S[n]=replace(s,weapons=tuple(replace(w,area=3) if w.name==weapon else w for w in s.weapons))
s=e.S['Raichu Surge'];e.S['Raichu Surge']=replace(s,weapons=tuple(replace(w,push=3) if w.name=='Body Slam' else w for w in s.weapons))
s=e.S['Neji finals'];e.S['Neji finals']=replace(s,weapons=tuple(replace(w,lock=True) if w.name=='64 Palms' else w for w in s.weapons))
s=e.S['Arthas pre-merger'];e.S['Arthas pre-merger']=replace(s,weapons=tuple(replace(w,heal=6) if w.name=='Death Coil' else w for w in s.weapons))
# Synthetic stress profiles: same body, unlimited fallback, shared limited signature aliases.
for name,area,leech,uses,aliases in [('Test basic',0,0,None,0),('Test burst',3,0,2,1),('Test leech',3,50,2,1),('Test aliases',3,50,2,3),('Test unlimited',3,50,None,1)]:
 b.profiles[name]=b.P(name,hp=24,mov=9,d=3,a=3,dmg=3,rng=18)
 e.S[name]=e.Spec((Ability('fallback',3,3,18),)+tuple(Ability('nova'+str(i),3,4,18,2,uses=uses,area=area,leech=leech,pool='nova') for i in range(aliases)),resolve=3,hero=True)
class Game(h.CanonicalGame):
 def __init__(self,a,t,mode,seed,*,shared=True,modular=True):
  super().__init__(a,t,mode,seed);self.decoys=[];self.shared_pools=shared;self.modular=modular
  for u in self.u:
   u.pools={};u.locked=False
   for w in u.spec.weapons:
    k=self.key(w)
    if k in u.pools and u.pools[k]!=w.uses:raise ValueError('inconsistent shared capacity')
    u.pools[k]=w.uses
 def key(self,w):return (w.pool or w.name) if getattr(self,'shared_pools',True) else w.name
 def sync(self,u):
  for w in u.spec.weapons:u.uses[w.name]=u.pools[self.key(w)]
 def best(self,u,es,origin=None,melee=False,extra=False):
  if hasattr(u,'pools'):self.sync(u)
  origin=u.pos if origin is None else origin;opts=[]
  for w in u.spec.weapons:
   if (melee and w.range) or (w.name in u.spec.single and (w.name in u.fires or extra)) or u.uses[w.name]==0:continue
   if getattr(u,'locked',False) and (w.area or w.leech or w.lock or w.uses is not None or w.heal or w.push):continue
   for v in es:
    if v.hp<=0 or b.dist(origin,v.pos)>max(3,w.range) or not self.los(origin,v.pos):continue
    targets=[v]
    if self.modular and w.area:targets += [x for x in self.u if x is not v and x.hp>0 and b.dist(v.pos,x.pos)<=w.area and self.los(v.pos,x.pos)]
    value=0;enemy=0
    for x in targets:
     t=4+self.defense(u,w,x,origin)-self.mod(u,w,x.pos,origin);p=(1+sum(i>=t for i in range(1,6)))/6
     q=p*min(x.hp,w.scaled(4.2));value+=q if x.s!=u.s else -1.5*q;enemy+=q if x.s!=u.s else 0
    if self.modular:value+=min(u.p.hp-u.hp,enemy*w.leech/100)+int(w.lock)+int(bool(w.push))
    # Prefer ordinary fallback if special adds no expected benefit.
    if w.uses is not None:value-=.15
    opts.append((value,w,v))
  return max(opts,key=lambda a:a[0],default=None)
 def destinations(self,v):
  occupied={x.pos for x in self.u if x.hp>0}
  return [(x,y,self.h.get((x,y),0)) for x in range(10) for y in range(6) if (x,y) not in self.w and (x,y,self.h.get((x,y),0)) not in occupied and b.dist(v.pos,(x,y,self.h.get((x,y),0)))<=v.spec.subrange]
 def accuracy(self):
  f=self.r.randint(1,6);self.stat["dice"]+=1;return f,f
 def target_hit(self,u,w,v):
  if not v.hp>0:return 0
  f,n=self.accuracy();score=n+self.mod(u,w,v.pos);self.stat['critical']+=f==6
  if f!=6 and score<4+self.defense(u,w,v):return 0
  if v.sub and f==6:self.stat['sub_critical_blocked']+=1
  if v.sub and f!=6 and not w.mental and not v.locked:
   opts=self.destinations(v)
   if opts:
    v.sub-=1;v.pos=max(opts,key=lambda q:(b.dist(q,u.pos),q));self.stat['substitution']+=1;self.stat['dummy_damage']+=w.scaled(self.roll());return 0
  k='parry' if not w.range and v.c['parry'] else 'dodge'
  if not w.mental and v.c[k]:
   v.c[k]-=1;self.stat[k]+=1
   if self.roll()+v.p.d>score:return 0
  dmg=w.scaled(self.roll())
  if not w.mental and v.c['block']:
   v.c['block']-=1;self.stat['block']+=1
   if self.roll()+v.p.d>dmg:dmg=(dmg+1)//2
  actual=min(v.hp,dmg);v.hp-=actual;self.stat['hp_removed']+=actual
  if v.hp>0:
   if w.name in u.spec.suppress and self.roll()+v.spec.resolve<=score:v.sup=True;self.stat['suppression']+=1
   if self.modular and w.lock:v.locked=True;self.stat['locks']+=1
   if self.modular and w.push:
    opts=[q for q in self.destinations_for(v,w.push) if b.dist(q,u.pos)>b.dist(v.pos,u.pos)]
    if opts:v.pos=max(opts,key=lambda q:(b.dist(q,u.pos),q));self.stat['push']+=1
  return actual
 def destinations_for(self,v,r):
  # One grid step, legal landing, no crossing walls; experimental push approximation.
  x,y,z=v.pos;occ={a.pos for a in self.u if a.hp>0}
  return [(i,j,z) for i,j in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)] if 0<=i<10 and 0<=j<6 and (i,j) not in self.w and self.h.get((i,j),0)==z and (i,j,z) not in occ and b.dist(v.pos,(i,j,z))<=r]
 def hit(self,u,w,v):
  if u.hp<=0 or v.hp<=0 or u.pools[self.key(w)]==0:return
  u.fires.add(w.name);self.stat['attacks']+=1;self.stat['weapon:'+w.name]+=1
  if u.pools[self.key(w)] is not None:u.pools[self.key(w)]-=1
  self.sync(u)
  center=v.pos;targets=[v]
  if self.modular and w.area:
   # Snapshot all eligible models; friendly fire enabled; walls occlude from blast center.
   targets += [x for x in self.u if x is not v and x.hp>0 and b.dist(center,x.pos)<=w.area and self.los(center,x.pos)]
   self.stat['area_attacks']+=1;self.stat['area_targets']+=len(targets)
  total=0
  for x in targets:
   a=self.target_hit(u,w,x)
   if x.s!=u.s:total+=a
  u.aimed=0
  if self.modular and w.leech and u.hp>0:
   gain=min(u.p.hp-u.hp,total*w.leech//100);u.hp+=gain;self.stat['leech_hp']+=gain
  for x in targets:
   if x.s!=u.s and x.hp>0 and u.hp>0 and x.c['counter']:
    p=self.best(x,[u],melee=True)
    if p:x.c['counter']-=1;self.stat['counter']+=1;self.hit(x,p[1],u)
 def activate(self,u):
  # inherited action AI; no separate Death Coil healing branch in battle yet
  super().activate(u);u.locked=False
 def run(self):return super().run()

# Reuse existing action flow, but charge wall shots through the same pool.
import inspect
_src=inspect.getsource(e.Game.activate).lstrip().replace('def activate(self,u):','def _activate(self,u):',1)
# inspect source has one leading space per class indentation; dedent first.
import textwrap
_src=textwrap.dedent(inspect.getsource(e.Game.activate)).replace('def activate(self,u):','def _activate(self,u):',1).replace('if u.uses[w.name] is not None:u.uses[w.name]-=1','if u.pools[self.key(w)] is not None:u.pools[self.key(w)]-=1;self.sync(u)').replace('wall[0]-=self.roll()+w.damage','wall[0]-=w.scaled(self.roll())').replace('f,n=self.dice();wall=self.w[q]','f,n=self.accuracy();wall=self.w[q]')
_ns=dict(vars(e));exec(_src,_ns)
def _activate(self,u):
 self.sync(u);_ns['_activate'](self,u);u.locked=False
Game.activate=_activate

def trials(a,t,mode,n,**kw):
 wins=[0,0,0];stats=collections.Counter()
 for i in range(n):
  flip=i%2;g=Game(t if flip else a,a if flip else t,mode,181226+i,**kw);r,_=g.run();wins[1-r if flip and r<2 else r]+=1;stats.update(g.stat)
 return {'wins':wins,'stats':dict(stats),'n':n}
def verify():
 g=Game(['Naruto finals'],['Cadian'],'open_group',1);u,v=g.u;u.pos=(1,1,0);v.pos=(2,1,0);v.hp=6
 # controlled roll ordinary hit then damage; attacker v, defender u
 w=v.spec.weapons[0];g.accuracy=lambda:(5,5);g.roll=lambda:4;before=u.hp;g.hit(v,w,u);assert u.hp==before and u.sub==0 and u.pos!=(1,1,0) and g.stat['dummy_damage']==5
 g=Game(['Naruto finals'],['Cadian'],'open_group',2);u,v=g.u;u.pos=(1,1,0);v.pos=(2,1,0);g.accuracy=lambda:(6,6);g.roll=lambda:1;g.hit(v,v.spec.weapons[0],u);assert u.sub==1 and u.hp<12
 g=Game(['Test aliases'],['Cadian']*3,'open_group',3);u=g.u[0];u.hp=4;u.pos=(1,1,0)
 for v,q in zip(g.u[1:],[(3,1,0),(3,2,0),(4,1,0)]):v.pos=q
 g.accuracy=lambda:(6,6);g.roll=lambda:6;g.hit(u,u.spec.weapons[1],g.u[1]);assert u.hp==13 and g.stat['hp_removed']==18 and g.stat['leech_hp']==9 and u.uses['nova1']==1
 assert len(u.pools)==2
 assert Ability('x',3,4,18,2,leech=50,area=3).cost()>Ability('x',3,4,18,2,leech=50).cost()
 g=Game(['Raichu Surge'],['Cadian'],'open_group',4);u,v=g.u;u.pos=(1,1,0);v.pos=(2,1,0);v.hp=20;g.accuracy=lambda:(6,6);g.roll=lambda:1;g.hit(u,next(w for w in u.spec.weapons if w.name=='Body Slam'),v);assert v.pos==(3,1,0) and g.stat['push']==1
 # Independent check: raw six consumes exactly one random draw; damage still explodes.
 g=Game(["Cadian"],["Cadian"],"open_group",17)
 class FakeRNG:
  def __init__(self,values):self.values=iter(values);self.calls=0
  def randint(self,a,b):self.calls+=1;return next(self.values)
 g.r=FakeRNG([6,6,6,4]);assert g.accuracy()==(6,6) and g.r.calls==1
 assert g.roll()==16 and g.r.calls==4
 # Verify all possible die faces and wall uses the new accuracy routine.
 for face in range(1,7):
  g.r=FakeRNG([face]);assert g.accuracy()==(face,face) and g.r.calls==1
 assert 'self.accuracy();wall=' in _src and 'self.dice();wall=' not in _src
 return 10
if __name__=='__main__':
 checks=verify();out=[]
 cases=[('basic vs guard',['Test basic'],['Cadian']*4),('burst vs guard',['Test burst'],['Cadian']*4),('leech vs guard',['Test leech'],['Cadian']*4),('aliases vs guard',['Test aliases'],['Cadian']*4),('unlimited vs guard',['Test unlimited'],['Cadian']*4),('marine vs guard',['Intercessor'],['Cadian']*5),('tank vs guard',['Leman Russ'],['Cadian']*6),('Naruto vs Neji',['Naruto finals'],['Neji finals']),('Gundam vs Zaku',['RX-78-2 early'],['Zaku II']*2),('Guardians vs Jadeite',['Moon early','Mercury early','Mars early'],['Jadeite']),('Pikachu vs Raichu',['Pikachu rematch'],['Raichu Surge'])]
 for label,a,t in cases:
  for mode in ('open_group','strategic_group'):
   for modular in (False,True):
    out.append(dict(case=label,mode=mode,modular=modular,**trials(a,t,mode,40,modular=modular)))
  print(label,flush=True)
 for mode in ('open_group','strategic_group'):
  out.append(dict(case='aliases independent exploit',mode=mode,modular=True,**trials(['Test aliases'],['Cadian']*4,mode,40,shared=False)))
 # Cost comparison for explicitly limited synthetic abilities; no unsupported canonical tariffs asserted.
 prices={}
 for name in ('Test basic','Test burst','Test leech','Test aliases','Test unlimited'):
  ws=e.S[name].weapons;body=1+8+4+4+4
  row={}
  for label,table in [('aggressive',{1:.25,2:.5,3:.75,None:1}),('conservative',{1:.4,2:.6,3:.8,None:1})]:
   internal=body+max(math.ceil(w.cost()*table[w.uses]) for w in ws);row[label]={'internal':internal,'half':math.ceil(internal/2),'third':math.ceil(internal/3),'fifth':math.ceil(internal/5)}
  prices[name]=row
 (P/'originless_modular_battle_results_v2.0.json').write_text(json.dumps({'rules':'v2.0 single accuracy; legacy pricing control; partial spatial model','checks':checks,'trials':sum(x['n'] for x in out),'results':out,'prices':prices},indent=2));print('done',sum(x['n'] for x in out))
