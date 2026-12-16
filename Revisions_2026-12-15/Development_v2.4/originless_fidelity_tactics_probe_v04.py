"""Controlled test of combat-policy fidelity, preserving all canonical reference stats.
The early RX-78-2 should attempt to use its beam saber, rather than endlessly kiting with
its defensive vulcans. Generalizable doctrine 'close_assault' is not a new root effect."""
import json,collections,math
from pathlib import Path
import originless_modular_battle_v2 as m
import originless_sim as b
ROOT=Path(__file__).parent
class Game(m.Game):
 def __init__(self,*a,doctrine=False,**kw):
  super().__init__(*a,**kw);self.doctrine=doctrine
 def activate(self,u):
  if not self.doctrine or u.p.name!='RX-78-2 early':return super().activate(u)
  if u.hp<=0:return
  self.sync(u)
  n=1 if u.sup else 2;u.sup=False;u.aimed=0
  for _ in range(n):
   if u.hp<=0 or not self.live(1-u.s):return
   opponents=self.live(1-u.s)
   melee=self.best(u,opponents,melee=True)
   if melee:
    self.hit(u,melee[1],melee[2]);self.stat['saber_policy_attacks']+=1;continue
   opts=self.options(u)
   if opts:
    goal=min(opponents,key=lambda v:b.dist(u.pos,v.pos))
    # Move to closest legally reachable available landing (including jump); no teleport or free moves.
    q=min(opts,key=lambda q:(b.dist(q,goal.pos),b.dist(q,u.pos)))
    if q!=u.pos:
     u.pos=q;self.stat['saber_policy_moves']+=1
     continue
   best=self.best(u,opponents)
   if best:self.hit(u,best[1],best[2])
def trials(n=240,doctrine=False,mode='open_group'):
 win=[0,0,0];rounds=0;total=collections.Counter()
 for i in range(n):
  flip=i%2
  aa=['RX-78-2 early'];bb=['Zaku II','Zaku II']
  g=Game(bb if flip else aa,aa if flip else bb,mode,110726+i//2,doctrine=doctrine)
  outcome,rd=g.run();rounds+=rd;total.update(g.stat)
  if outcome==2:win[2]+=1
  else:win[outcome^int(flip)]+=1
 return {'win':win,'mean_rounds':round(rounds/n,2),
         'saber_use':total.get('weapon:beam saber',0),
         'vulcan_use':total.get('weapon:vulcans',0),
         'policy_moves':total.get('saber_policy_moves',0),
         'attacks':total.get('attacks',0)}
if __name__=='__main__':
 rows=[]
 for mode in ('open_group','strategic_group'):
  for doctrine in (False,True):
   result=trials(240,doctrine,mode)
   rows.append({'mode':mode,'close_assault':doctrine,**result})
   print(mode,doctrine,result,flush=True)
 (ROOT/'originless_fidelity_tactics_probe_v04_results.json').write_text(json.dumps(rows,indent=2))
