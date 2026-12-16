import originless_crossover as c
import originless_sim as b
import itertools,collections,json,concurrent.futures
P=b.P
new=[P('Mobile suit',hp=30,a=4,d=4,dmg=4,rng=24,fly=1,breach=1),P('Beam saber suit',hp=24,a=4,d=4,dmg=4,jump=1,parry=1,counter=1),P('Claymore warrior',hp=12,a=3,d=3,dmg=3,regen=2,parry=1,counter=1),P('Awakened being',hp=36,a=4,d=4,dmg=5,regen=6,extra=2,dodge=1),P('Ninja',hp=6,a=3,d=2,dmg=2,jump=1,dodge=1,extra=1),P('Space-time ninja',hp=12,a=3,d=2,dmg=3,dodge=1),P('Ninjutsu specialist',hp=6,a=3,d=1,dmg=4,rng=18,suppress=1),P('Electric creature',hp=6,a=3,d=1,dmg=3,rng=18,suppress=1),P('Flame flyer',hp=12,a=3,d=2,dmg=4,rng=18,fly=1),P('Water guardian',hp=12,a=2,d=3,dmg=3,rng=18,block=1),P('Fighting creature',hp=12,a=3,d=2,dmg=3,counter=1,extra=1)]
c.profiles.update({p.name:p for p in new});b.profiles.update(c.profiles)
c.heroes.update(p.name for p in new)
tele={'Space-time ninja':7}
def cost(n):return c.cost(n)+tele.get(n,0)
armies=dict(c.armies)
armies.update({'Gundam':['Mobile suit','Beam saber suit','Beam saber suit'], 'Claymore':['Claymore warrior']*2+['Awakened being'], 'Naruto':['Ninja']*4+['Space-time ninja','Ninjutsu specialist'], 'Pokemon':['Electric creature','Flame flyer','Water guardian','Fighting creature','Electric creature']})
# add compatible members if affordable, then report budget mismatch rather than alter lore stats
for k,a in armies.items():
 if k not in ('Gundam','Claymore','Naruto','Pokemon'):continue
 print(k,sum(map(cost,a)),[(n,cost(n)) for n in a])
class Game(c.Game):
 def options(self,u):
  if u.p.name not in tele:return super().options(u)
  # 6-inch relocation, no intervening terrain check, legal vacant landing.
  return sorted({(x,y,self.h.get((x,y),0)) for x in range(10) for y in range(6) if (x,y) not in self.w and b.dist(u.pos,(x,y,self.h.get((x,y),0)))<=u.p.mov}-{v.pos for v in self.u if v.hp>0 and v is not u})
 def move(self,u,enemy):
  moved=super().move(u,enemy)
  if moved and u.p.name in tele:self.stat['teleports']+=1
  return moved
 def eligible(self,u,d):
  if u.p.name=='Mobile suit' and getattr(u,'fired',False):return False
  return super().eligible(u,d)
def job(task):
 x,y,mode=task;w=[0,0,0];s=collections.Counter()
 for i in range(24):
  flip=i%2;g=Game(armies[y] if flip else armies[x],armies[x] if flip else armies[y],mode,20261216+i);r,_=g.run();w[1-r if flip and r<2 else r]+=1;s.update(g.stat)
 return dict(a=x,b=y,mode=mode,wins=w,stats=dict(s))
if __name__=='__main__':
 print([(k,sum(map(cost,a))) for k,a in armies.items()],flush=True)
 jobs=[(x,y,m) for x,y in itertools.combinations(armies,2) if x in ('Gundam','Claymore','Naruto','Pokemon') or y in ('Gundam','Claymore','Naruto','Pokemon') for m in ('open_group','strategic_group','strategic_war')]
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:out=list(ex.map(job,jobs))
 print(*[(r['a'],r['b'],r['mode'],r['wins']) for r in out],sep='\n');json.dump({'armies':armies,'profiles':{n:{**vars(p),'cost':cost(n)} for n,p in c.profiles.items()},'results':out},open('/mnt/data/originless_crossover2_results.json','w'),indent=2)
