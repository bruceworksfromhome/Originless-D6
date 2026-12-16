import originless_formation_test as f
import originless_sim as b
import collections,json,itertools,math,concurrent.futures
P=b.P
profiles={p.name:p for p in [P('Marine',hp=12,a=3,d=3,dmg=3,rng=18),P('Assault Marine',hp=12,a=3,d=3,dmg=3,jump=1,parry=1),P('Captain',hp=18,a=4,d=4,dmg=4,counter=1,extra=1),P('Security',a=2,d=1,dmg=3,rng=18,suppress=1),P('Vulcan officer',hp=12,a=3,d=2,dmg=3,rng=18,dodge=1),P('Medical officer',a=1,d=1,dmg=1,rng=18),P('Warrior',hp=12,a=2,d=3,dmg=3,block=1,counter=1),P('Mage',a=3,d=1,dmg=4,rng=18),P('Priest',a=1,d=1,dmg=2,rng=18),P('Paladin',hp=18,a=3,d=3,dmg=3,parry=1,block=1),P('Moon',hp=12,a=4,d=3,dmg=4,rng=24,dodge=1),P('Mercury',hp=6,a=3,d=2,dmg=2,rng=18,suppress=1),P('Mars',hp=6,a=3,d=2,dmg=4,rng=18),P('Jupiter',hp=12,a=3,d=3,dmg=3,rng=18),P('Venus',hp=6,a=3,d=2,dmg=3,rng=18)]}
b.profiles.update(profiles)
healers={'Priest':(3,2),'Medical officer':(3,2),'Paladin':(3,2)}
heroes={'Captain','Vulcan officer','Medical officer','Warrior','Mage','Priest','Paladin','Moon','Mercury','Mars','Jupiter','Venus'}
def cost(n):return profiles[n].cost()+healers.get(n,(0,0))[1]
armies={'40K':['Marine']*3+['Assault Marine']*2+['Captain'],'Trek':['Security']*7+['Vulcan officer','Medical officer'],'WoW':['Warrior']*2+['Mage']*2+['Priest','Paladin'],'Moon':['Moon','Mercury','Mars','Jupiter','Venus']}
# Match budget by adding appropriate units only to conventional forces; named Guardians unique.
budget=sum(map(cost,armies['Moon']))
for k,a in armies.items():
 if k=='Moon':continue
 while sum(map(cost,a))>budget:
  counts=collections.Counter(a); n=max((n for n in a if counts[n]>1),key=cost);a.remove(n)
 filler={'40K':'Marine','Trek':'Security','WoW':'Warrior'}[k]
 while sum(map(cost,a))+cost(filler)<=budget:a.append(filler)
# Near equal budgets: one extra security officer and one extra priest.
armies['Trek'].append('Security');armies['WoW'].append('Priest')
class Game(f.Game):
 def __init__(self,a,t,mode,seed):
  super().__init__(a,t,'open' if mode.startswith('open') else 'war',seed,variant='all');self.auto_six=True;self.elevation=True;self.kind=mode
 def activate(self,u):
  if u.hp<=0:return
  if u.p.name in healers and not u.sup:
   allies=[v for v in self.live(u.s) if v.hp<v.p.hp and b.dist(u.pos,v.pos)<=6 and self.los(u.pos,v.pos)]
   if allies:
    v=max(allies,key=lambda v:v.p.hp-v.hp);v.hp=min(v.p.hp,v.hp+3);self.stat['heals']+=1;u.sup=True
  super().activate(u)
 def shared(self,g):
  # Formation translation: each member must have a legal destination with same horizontal offset.
  if len(g)==1:self.activate(g[0]);return
  for u in g:u.c['extra']=u.p.extra;u.moved=u.fired=False;u.aimed=0
  actions={u:1 if u.sup else 2 for u in g}
  for u in g:u.sup=False
  for step in range(2):
   g=[u for u in g if u.hp>0]; es=self.live(1-g[0].s) if g else []
   if not g or not es:return
   active=[u for u in g if actions[u]>step]
   if not active:return
   if any(self.reach(u,v) for u in active for v in es):
    for u in active:
     ts=[v for v in self.live(1-u.s) if self.reach(u,v)]
     if ts:self.attack(u,min(ts,key=lambda v:v.hp))
    continue
   if len(active)!=len(g):continue
   old={u:u.pos for u in g}; opts=[]
   # allow moving into positions vacated by fellow members, but no crossing hostile occupied cells
   all_units=self.u
   for u in g:
    self.u=[v for v in all_units if v not in g or v is u]
    opts.append({(q[0]-u.pos[0],q[1]-u.pos[1]):q for q in self.options(u) if q[2]==u.pos[2] or not u.p.fly})
   self.u=all_units
   common=set.intersection(*(set(o) for o in opts));common={d for d in common if len({o[d] for o in opts})==len(g) and all(b.dist(o[d],old[u])<=min(v.p.mov for v in g) for o,u in zip(opts,g))}
   if not common:continue
   def value(d):
    ps=[o[d] for o in opts];goal=min(self.obj,key=lambda q:sum(b.dist(p,q) for p in ps)) if self.mode=='war' else None
    return sum(10*any(b.dist(p,v.pos)<=max(3,u.p.rng) and self.los(p,v.pos) for v in es)-min(b.dist(p,v.pos) for v in es) -(b.dist(p,goal) if goal else 0) for p,u in zip(ps,g))
   d=max(sorted(common),key=value)
   if d!=(0,0):
    self.stat['group_moves']+=1
    for u,o in zip(g,opts):
     for v in es:
      if v.hp>0 and not v.p.rng and v.c['counter'] and b.dist(v.pos,u.pos)<=3 and b.dist(v.pos,o[d])>3:
       v.c['counter']-=1;self.stat['opportunity']+=1;self.attack(v,u)
     if u.hp>0:u.pos=o[d];self.stat['moves']+=1
    for u in g:
     for v in es:
      if u.hp>0 and v.hp>0 and v.watch and self.reach(v,u):v.watch=False;self.stat['overwatch']+=1;self.attack(v,u)
 def run(self):
  groups=[[],[]]
  for side in (0,1):
   us=self.live(side)
   for name in dict.fromkeys(u.p.name for u in us):
    members=[u for u in us if u.p.name==name];cap=1 if self.kind!='strategic_war' or name in heroes else 5
    groups[side].extend(members[i:i+cap] for i in range(0,len(members),cap))
  for rd in range(1,7):
   for u in self.u:u.reset();u.moved=u.fired=False;u.aimed=0
   sides=[[ [u for u in g if u.hp>0] for g in gs if any(u.hp>0 for u in g)] for gs in groups]
   for gs in sides:self.r.shuffle(gs)
   lim=12 if self.kind=='strategic_war' else 6
   first=self.r.randrange(2)
   for i in range(lim):
    for side in (first,1-first):
     if i<len(sides[side]):self.stat['commands']+=1;self.shared([u for u in sides[side][i] if u.hp>0]) if any(u.hp>0 for u in sides[side][i]) else None
   a,t=self.live(0),self.live(1)
   if not a or not t:return (0 if a else 1 if t else 2),rd
   if self.mode=='war':
    for o in self.obj:
     x,y=self.control(0,o),self.control(1,o)
     if x!=y:self.score[int(y>x)]+=1
  return (int(self.score[1]>self.score[0]) if self.score[0]!=self.score[1] else 2),6

def job(task):
 x,y,mode=task;w=[0,0,0];s=collections.Counter()
 for i in range(24):
  flip=i%2;g=Game(armies[y] if flip else armies[x],armies[x] if flip else armies[y],mode,20261215+i);r,_=g.run();w[1-r if flip and r<2 else r]+=1;s.update(g.stat)
 return dict(a=x,b=y,mode=mode,wins=w,stats=dict(s))
if __name__=='__main__':
 print(budget,[(k,a,sum(map(cost,a))) for k,a in armies.items()],flush=True)
 jobs=[(x,y,m) for x,y in itertools.combinations(armies,2) for m in ('open_group','strategic_group','strategic_war')]
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
  out=list(ex.map(job,jobs))
 print(*[(r['a'],r['b'],r['mode'],r['wins']) for r in out],sep='\n');json.dump({'armies':armies,'profiles':{n:{**vars(p),'cost':cost(n)} for n,p in profiles.items()},'results':out},open('/mnt/data/originless_crossover_results.json','w'),indent=2)
