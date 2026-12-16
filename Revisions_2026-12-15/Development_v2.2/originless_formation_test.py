import originless_critical_test as c
import originless_sim as b
import collections,json,concurrent.futures,inspect
# Extend the existing integrated engine; retain its combat and movement methods.
s=c.s.replace('class Game(b.Game):','class Game(b.Game):')
s=s.replace('max(0,math.ceil(3*d/u.p.rng-1e-9)-1)', '(0 if d<=u.p.rng/2 else 1 if d<=u.p.rng*.75 else 2)')
s=s.replace("acc=self.roll()+a.p.a-self.penalty(a,dist(a.pos,b.pos))+getattr(a,'aimed',0)","acc=self.roll()+min(6,a.p.a-self.penalty(a,dist(a.pos,b.pos))+getattr(a,'aimed',0)+(int(a.pos[2]>b.pos[2])-int(a.pos[2]<b.pos[2]) if self.elevation and a.p.rng else 0))")
s=s.replace(';hit=(self.auto_six', ';cover=0 if self.elevation and a.pos[2]>b.pos[2] else cover;hit=(self.auto_six')
s=s[:s.index(' def run(self):')]+''' def run(self):
  groups=[]
  for side in (0,1):
   for name in profiles:
    us=[u for u in self.u if u.s==side and u.p.name==name];cap=1 if name in ('titan','horror','duel') else 4 if name=='guard' else 5
    groups.extend([us[i:i+cap] for i in range(0,len(us),cap)])
  for rd in range(1,7):
   for u in self.u:
    u.reset();u.moved=u.fired=False;u.aimed=0
   sides=[]
   for side in (0,1):
    gs=[[u for u in g if u.hp>0] for g in groups if g[0].s==side] if self.limited else [[u] for u in self.live(side)]
    gs=[g for g in gs if g];self.r.shuffle(gs);sides.append(gs[:(12 if self.mode=='war' else 6)] if self.limited else gs)
   first=self.r.randrange(2)
   for i in range(max(map(len,sides))):
    for side in (first,1-first):
     if i<len(sides[side]):
      self.stat['commands']+=1
      for u in sides[side][i]:
       if u.hp>0:self.stat['unit_activations']+=1;self.activate(u)
   a,t=self.live(0),self.live(1)
   if not a or not t:return (0 if a else 1 if t else 2),rd
   if self.mode!='open':
    for o in self.obj:
     x,y=self.control(0,o),self.control(1,o)
     if x!=y:self.score[int(y>x)]+=1
  return (int(self.score[1]>self.score[0]) if self.score[0]!=self.score[1] else 2),6
'''
ns=dict(c.ns);exec(s,ns);Game=ns['Game']
def run(job):
 name,a,t,mode,limited,elev=job;wins=[0,0,0];stat=collections.Counter()
 for i in range(12):
  g=Game(a,t,mode,61215+i,variant='all');g.auto_six=True;g.limited=limited;g.elevation=elev;w,r=g.run();wins[w]+=1;stat.update(g.stat)
 return dict(case=name,mode=mode,formations=limited,elevation=elev,costs=[b.cost(a),b.cost(t)],wins=wins,stats=dict(stat))
if __name__=='__main__':
 mixed=['rifle']*4+['guard']*4+['inf'];titan=['titan']+b.fill('guard',120-b.profiles['titan'].cost())
 cases=[('infantry/rifles',b.fill('inf'),b.fill('rifle')),('wing/rifles',b.fill('wing'),b.fill('rifle')),('sky/mixed',b.fill('sky'),mixed),('titan/mixed',titan,mixed),('duel/mixed',b.fill('duel'),mixed)]
 jobs=[(*case,mode,lim,elev) for case in cases for mode in ('open','war') for lim,elev in [(False,False),(True,False),(True,True)]]
 out=[]
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
  for x in ex.map(run,jobs):out.append(x);print(x['case'],x['mode'],x['formations'],x['elevation'],x['wins'],flush=True)
 with open('/mnt/data/originless_formation_results.json','w') as f:json.dump(out,f,indent=2)
