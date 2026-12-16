import originless_sim as b
import math,json,collections,inspect
# Generate a subclass from the existing methods, preserving the original engine.
s=inspect.getsource(b.Game)
s=s.replace('class Game:', 'class Game(b.Game):')
start=s.index(' def __init__'); end=s.index(' def live',start)
s=s[:start]+''' def __init__(self,*args,variant='control',**kw):
  super().__init__(*args,**kw);self.variant=variant;self.bands=variant!='control';self.aim=variant in ('aim','all');self.restrict=variant in ('restrictions','all')
 def penalty(self,u,d):return max(0,math.ceil(3*d/u.p.rng-1e-9)-1) if self.bands and u.p.rng else 0
 def eligible(self,u,d):
  if not self.restrict:return True
  if u.p.name=='titan' and (getattr(u,'moved',False) or getattr(u,'fired',False)):return False
  return not(u.p.name=='hunter' and d<=3)
'''+s[end:]
s=s.replace('and self.los(a.pos,b.pos)\n def attack','and self.los(a.pos,b.pos) and self.eligible(a,dist(a.pos,b.pos))\n def attack')
s=s.replace("self.stat['attacks']+=1;acc=self.roll()+a.p.a;x,y,z=b.pos", "self.stat['attacks']+=1;acc=self.roll()+a.p.a-self.penalty(a,dist(a.pos,b.pos))+getattr(a,'aimed',0);a.aimed=0;a.fired=True;x,y,z=b.pos")
s=s.replace('  old=u.pos;opts=',"  if self.restrict and u.p.name=='titan' and getattr(u,'fired',False):return False\n  old=u.pos;opts=")
s=s.replace('u.pos=q;self.stat', 'u.pos=q;u.moved=True;self.stat')
s=s.replace("  u.hp=min(u.p.hp,u.hp+u.p.regen);", "  u.moved=u.fired=False;u.aimed=0;u.hp=min(u.p.hp,u.hp+u.p.regen);")
s=s.replace('  for _ in range(n):','  for i in range(n):')
s=s.replace('   if ts:\n    self.attack', '''   if ts:
    target=min(ts,key=lambda v:v.hp)
    threshold=4+target.p.d-u.p.a+self.penalty(u,dist(u.pos,target.pos))-u.p.pierce
    if self.aim and u.p.rng and i==0 and n==2 and (threshold>=6 or (self.restrict and u.p.name=='titan')):
     u.aimed=1;self.stat['aims']+=1;continue
    self.attack''')
s=s.replace("while u.hp>0 and u.c['extra']:","while u.hp>0 and u.c['extra'] and not(self.restrict and u.p.name=='titan'):")
s=s.replace('and self.los(u.pos,(*q,self.h.get(q,0)))]','and self.los(u.pos,(*q,self.h.get(q,0))) and self.eligible(u,dist(u.pos,(*q,self.h.get(q,0))))]')
s=s.replace("self.stat['wall_attacks']+=1", "self.stat['wall_attacks']+=1;u.fired=True")
s=s.replace('if self.roll()+u.p.a>=4+w[2]:','if self.roll()+u.p.a-self.penalty(u,dist(u.pos,(*q,self.h.get(q,0))))+u.aimed>=4+w[2]:')
s=s.replace(" def run(self):","  u.aimed=0\n def run(self):")
ns=dict(vars(b));ns['b']=b;exec(s,ns);Game=ns['Game']
def main():
 mixed=['rifle']*4+['guard']*4+['inf']; titan=['titan']+b.fill('guard',120-b.profiles['titan'].cost())
 cases=[('open infantry','open',b.fill('inf'),b.fill('rifle')),('group infantry','group',b.fill('inf'),b.fill('rifle')),('group wing','group',b.fill('wing'),b.fill('rifle')),('group sky','group',b.fill('sky'),mixed),('war titan','war',titan,mixed),('war hunters','war',b.fill('hunter'),titan)]
 out=[]
 for name,mode,a,c in cases:
  for v in ('control','range','aim','restrictions','all'):
   wins=[0,0,0];stats=collections.Counter();rounds=0
   for i in range(20):
    g=Game(a,c,mode,61215+i,variant=v);w,r=g.run();wins[w]+=1;stats.update(g.stat);rounds+=r
   rec=dict(case=name,variant=v,wins=wins,costs=[b.cost(a),b.cost(c)],stats=dict(stats),rounds=rounds/20);out.append(rec);print(name,v,wins,stats['aims'],flush=True)
   with open('/mnt/data/originless_range_results.json','w') as f:json.dump(out,f,indent=2)
if __name__=='__main__':main()
