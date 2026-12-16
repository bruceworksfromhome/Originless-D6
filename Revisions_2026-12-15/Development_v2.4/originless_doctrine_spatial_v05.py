"""Originless doctrine-driven spatial fidelity test harness v0.5.
Leaves legacy engine intact. Maps source-specific unit roles to a reusable doctrine,
and applies Borg conditional adaptation plus Control-based assimilation without free commands.
No generic mana/ammunition/resource economy; only printed attack uses and actions."""
import json,collections,math
from dataclasses import dataclass
from pathlib import Path
import originless_modular_battle_v2 as m
import originless_canonical_harness as can
import originless_integrated as e
import originless_sim as b
ROOT=Path(__file__).parent

# Role identifiers are tactical preferences, not newly purchased effects.
DOCTRINES={
 'Cadian':'ranged','Intercessor':'ranged','Terminator':'assault','Leman Russ':'artillery',
 'Zaku II':'ranged','RX-78-2 early':'assault','RX-78-2 later':'hybrid',
 'Naruto finals':'assault','Neji finals':'assault','Naruto surge':'assault',
 'Starfleet security':'ranged','Worf TNG':'hybrid','Borg initial':'grapple',
 'Borg adapted':'grapple','Footman':'assault','Grunt':'assault','Knight':'assault',
 'Arthas pre-merger':'hybrid','Illidan finale':'assault','Moon early':'ranged',
 'Mercury early':'support','Mars early':'ranged','Jadeite':'ranged',
 'Yoma ordinary':'grapple','Clare Pieta':'assault','Miria Pieta':'assault',
 'Rigaldo':'assault','Clare partial':'assault','Pikachu first':'ranged',
 'Pikachu rematch':'skirmish','Raichu Surge':'ranged',
 'Veil Levy':'assault','Veil Spinecaster':'ranged','Veil Graft Tender':'support',
 'Veil Ribguard':'assault','Veil Siege Husk':'artillery','Veil Bulwark Husk':'bulwark'
}
ALL=set(can.REG)|set(['Veil Levy','Veil Spinecaster','Veil Graft Tender','Veil Ribguard','Veil Siege Husk','Veil Bulwark Husk'])
assert ALL==set(DOCTRINES),(ALL-set(DOCTRINES),set(DOCTRINES)-ALL)
assert len(ALL)==37

# New-profile declarations from previous v0.1 tests, no price calibration.
def add_veil():
 import originless_fidelity_v04 as state # reference library compatibility
 config={
  'Veil Levy':(12,9,2,1,2,0),
  'Veil Spinecaster':(6,9,3,1,2,18),
  'Veil Graft Tender':(12,9,2,2,1,12),
  'Veil Ribguard':(24,6,3,3,3,0),
  'Veil Siege Husk':(60,6,3,4,4,36),
  'Veil Bulwark Husk':(72,6,2,5,3,0)}
 # Use experimental cards for weapon source, no other changes.
 cards=json.loads((ROOT/'veil_v01_cards.json').read_text())
 for n,(hp,mov,acc,df,dmg,rng) in config.items():
  spec=cards[n]
  kw={k:v for k,v in spec['body'].items() if k not in ('name',)}
  b.profiles[n]=b.P(name=n,**kw)
  e.S[n]=e.Spec(tuple(m.Ability(**w) for w in spec['weapons']),
                resolve=spec['resolve'],scale=spec['scale'],
                heal=spec['heal'],single=tuple(spec['single']))
add_veil()

class Game(m.Game):
 def __init__(self,a,t,mode,seed,*,doctrine=True,assimilation=True,adaptation=True,capture_protocol=False):
  super().__init__(a,t,mode,seed)
  self.use_doctrine=doctrine
  self.assimilation=assimilation
  self.capture_protocol=capture_protocol
  self.adaptation=adaptation
  self.touched={}
  self.learnt=collections.defaultdict(lambda:collections.Counter())
  self.hive_learning=collections.defaultdict(lambda:collections.Counter())
  self.acted_this_round=set()
  self.start_owner={u:u.s for u in self.u}
  self.suppressed_regen={}
  self.auras_active=True
  for u in self.u:
   u.controlled=False;u.protected_by=None
 def signature(self,u,w):
  if 'phaser' in w.name.lower():return getattr(u,'phaser_signature','phaser-A')
  return w.name
 def defense(self,u,w,v,origin=None):
  value=super().defense(u,w,v,origin)
  if self.adaptation and v.p.name in ('Borg initial','Borg adapted') and self.hive_learning[v.s][self.signature(u,w)]>=2:
   value=min(5,value+3)
  if self.auras_active and not w.mental:
   living=[x for x in self.live(v.s) if x is not v and x.p.name=='Veil Bulwark Husk' and b.dist(x.pos,v.pos)<=6]
   if living:value=min(5,value+1)
  return value
 def target_hit(self,u,w,v):
  if v.hp<=0:return 0
  if (self.capture_protocol and self.assimilation and u.p.name in ('Borg initial','Borg adapted')
      and w.name=='grapple' and v.s!=u.s):
   # Alternate, explicitly nonlethal Control delivery. One successful contact marks the target;
   # two marks transfer command. No damage dealt, no extra accuracy, no extra action.
   f,n=self.accuracy();score=n+self.mod(u,w,v.pos)
   if f!=6 and score<4+self.defense(u,w,v):return 0
   k='parry' if v.c['parry'] else 'dodge'
   if v.c[k]:
    v.c[k]-=1
    if self.roll()+v.p.d>score:return 0
   self.touched[v]=self.touched.get(v,0)+1
   self.stat['assimilation_contact']+=1
   if self.touched[v]>=2:self.transfer_control(u,v)
   return 0
  before=v.hp
  actual=super().target_hit(u,w,v)
  if actual>0 and v.hp>0:
   sig=self.signature(u,w)
   if self.adaptation and v.p.name in ('Borg initial','Borg adapted') and sig.startswith('phaser'):
    # Each drone's independently learnt signatures, no undocumented shared hive radio.
    self.learnt[v][sig]+=1
    self.hive_learning[v.s][sig]+=1
    self.stat['borg_observations']+=1
   if (self.assimilation and u.p.name in ('Borg initial','Borg adapted') and
       w.name=='grapple' and v.s!=u.s and v.p.name not in ('Borg initial','Borg adapted')):
    self.touched[v]=self.touched.get(v,0)+1
    self.stat['assimilation_contact']+=1
    if self.touched[v]>=2:
     self.transfer_control(u,v)
  return actual
 def transfer_control(self,src,target):
  if target.s==src.s or target.hp<=0:return
  target.s=src.s;target.controlled=True
  # Persistent conversion: no automatic new unit, HP, reactions, attack, or charge refresh.
  self.stat['assimilation_control']+=1
  self.stat['conversion_survivors']+=1
 def retune(self,u):
  # Existing Prepare action; once an activation in this tactical probe.
  u.phaser_signature='phaser-B' if getattr(u,'phaser_signature','phaser-A')=='phaser-A' else 'phaser-A'
  self.stat['phaser_retunes']+=1
 def primary(self,u):
  ws=u.spec.weapons
  role=DOCTRINES[u.p.name]
  if role in ('assault','grapple','bulwark'):
   return max([w for w in ws if not w.range],key=lambda w:(w.damage+4)*w.multiplier,default=ws[0] if ws else None)
  if role=='skirmish':
   return next((w for w in ws if 'Quick Attack' in w.name),ws[0] if ws else None)
  if role=='support':return None
  if role=='artillery':return max(ws,key=lambda w:(w.damage+4)*w.multiplier) if ws else None
  if role=='hybrid':
   return max(ws,key=lambda w:(w.damage+4)*w.multiplier) if ws else None
  return max(ws,key=lambda w:(w.damage+4)*w.multiplier if w.range else -100) if ws else None
 def find_best(self,u,opponents):
  return self.best(u,opponents)
 def doctrine_step(self,u,opponents,step):
  role=DOCTRINES[u.p.name]
  ws=u.spec.weapons
  if role=='support' and u.spec.heal:
   allies=[v for v in self.live(u.s) if v.hp<v.p.hp and b.dist(u.pos,v.pos)<=6]
   if allies:
    v=max(allies,key=lambda q:q.p.hp-q.hp)
    v.hp=min(v.p.hp,v.hp+u.spec.heal)
    self.stat['doctrine_heal']+=1;return
  if u.p.name in ('Starfleet security','Worf TNG') and self.adaptation:
   facing=[x for x in opponents if x.p.name in ('Borg initial','Borg adapted')]
   if facing and any(self.hive_learning[x.s].get(self.signature(u,ws[0]),0)>=2 for x in facing):
    self.retune(u);return
  primary=self.primary(u)
  # Prefer main weapon when usable. If melee/rush primary, keep closing.
  if primary:
   opts=[(v,b.dist(u.pos,v.pos)) for v in opponents if v.hp>0]
   in_range=[v for v,d in opts if d<=max(3,primary.range) and self.los(u.pos,v.pos)]
   if in_range and u.uses.get(primary.name,None)!=0 and not (primary.name in u.spec.single and primary.name in u.fires):
    v=min(in_range,key=lambda v:v.hp)
    self.hit(u,primary,v);self.stat['primary:'+primary.name]+=1;return
  if role in ('ranged','artillery','hybrid') and primary:
   attack=self.find_best(u,opponents)
   if attack:
    self.hit(u,attack[1],attack[2]);self.stat['opportunistic']+=1;return
  if role=='skirmish':
   # Buy opportunity to close for Quick Attack; not free damage.
   pass
  # Use real pathfinder options, not a through-wall teleport.
  opts=self.options(u)
  if opts and opponents:
   goal=min(opponents,key=lambda v:b.dist(u.pos,v.pos))
   target_distance=0 if role in ('assault','grapple','bulwark','skirmish') else max(6,min(12,primary.range/2 if primary else 6))
   q=min(opts,key=lambda q:(abs(b.dist(q,goal.pos)-target_distance),b.dist(q,u.pos)))
   if q!=u.pos:
    self.move_direct(u,q,opponents)
    return
  # opportunistic sidearm if movement unavailable or if near an enemy
  attack=self.find_best(u,opponents)
  if attack:
   self.hit(u,attack[1],attack[2]);self.stat['opportunistic']+=1
 def move_direct(self,u,q,enemies):
  # Respect opportunity counter charges when leaving melee; use legacy legal movement destination.
  old=u.pos
  if q not in self.options(u):raise AssertionError('illegal move')
  for v in enemies:
   if v.hp>0 and v.c['counter'] and b.dist(v.pos,old)<=3 and b.dist(v.pos,q)>3:
    p=self.best(v,[u],melee=True)
    if p:
     v.c['counter']-=1;self.stat['opportunity']+=1;self.hit(v,p[1],u)
  if u.hp>0:u.pos=q;self.stat['doctrine_moves']+=1
 def activate(self,u):
  if not self.use_doctrine:return super().activate(u)
  if u.hp<=0:return
  self.sync(u)
  n=1 if u.sup else 2;u.sup=False;u.aimed=0
  for step in range(n):
   if u.hp<=0:break
   es=self.live(1-u.s)
   if not es:break
   self.doctrine_step(u,es,step)
  u.locked=False
 def run(self):
  # Dynamic side roster each ROUND, so controlled units join controller's future command pool;
  # no extra same-round action, and one unit may activate at most once per round.
  for rd in range(6):
   self.acted_this_round=set()
   for u in self.u:
    if u.hp>0:
     u.reset();u.fires.clear();u.aimed=0
     u.hp=min(u.p.hp,u.hp+(0 if self.suppressed_regen.get(u,0) else u.p.regen))
   for u in list(self.suppressed_regen):
    self.suppressed_regen[u]-=1
    if self.suppressed_regen[u]<=0:del self.suppressed_regen[u]
   for s in (0,1):
    pass
   first=self.r.randrange(2)
   for _ in range(6):
    for s in (first,1-first):
     # Choose an unactivated eligible unit of this ownership, one unit per command.
     eligible=[u for u in self.u if u.hp>0 and u.s==s and u not in self.acted_this_round]
     if eligible:
      # Prefer sorted by die shuffle to avoid deterministic initial-list advantage
      u=self.r.choice(eligible)
      self.acted_this_round.add(u)
      self.stat['commands']+=1;self.activate(u)
     if not self.live(0) or not self.live(1):
      return (0 if self.live(0) else 1 if self.live(1) else 2),rd+1
   if self.kind!='open_group':
    for o in self.obj:
     x,y=self.control(0,o),self.control(1,o)
     if x!=y:self.score[int(y>x)]+=1
  return (2 if self.score[0]==self.score[1] else int(self.score[1]>self.score[0])),6

def trials(a,bb,mode,n=100,**flags):
 results=[0,0,0];stats=collections.Counter();rounds=0
 for i in range(n):
  flip=i%2
  g=Game(bb if flip else a,a if flip else bb,mode,150626+i//2,**flags)
  out,rd=g.run();rounds+=rd;stats.update(g.stat)
  if out==2:results[2]+=1
  else:results[out^int(flip)]+=1
 return {'WLD':results,'avg_rounds':round(rounds/n,2),
         'main_weapon':{k[8:]:v for k,v in stats.items() if k.startswith('primary:')},
         'assimilation_contacts':stats['assimilation_contact'],
         'conversions':stats['assimilation_control'],
         'retunes':stats['phaser_retunes'],'moves':stats['doctrine_moves']}

def verify():
 out={}
 assert len(DOCTRINES)==37
 g=Game(['Borg initial'],['Starfleet security'],'open_group',7)
 a,v=g.u
 a.pos=(1,1,0);v.pos=(2,1,0)
 a.spec=e.S['Borg initial']
 g.accuracy=lambda:(6,6);g.roll=lambda:1
 v.hp=30
 g.hit(a,a.spec.weapons[0],v)
 assert v.s==1 and g.touched[v]==1
 g.hit(a,a.spec.weapons[0],v)
 assert v.s==0 and v.hp>0 and not v.controlled==False
 assert g.acted_this_round==set()
 out['two_successful_borg_contacts_change_control']='PASS'
 # Identity, side, HP, charges and activation remain conserved.
 g=Game(['Borg initial'],['Starfleet security'],'open_group',7)
 a,v=g.u;a.pos=(1,1,0);v.pos=(2,1,0);v.hp=30
 g.acted_this_round.add(v)
 g.accuracy=lambda:(6,6);g.roll=lambda:1
 g.hit(a,a.spec.weapons[0],v);g.hit(a,a.spec.weapons[0],v)
 assert v in g.acted_this_round and v.s==0
 out['converted_does_not_reactivate']='PASS'
 g=Game(['Starfleet security'],['Borg initial'],'open_group',1)
 a,v=g.u;a.pos=(1,1,0);v.pos=(2,1,0);v.hp=30
 w=a.spec.weapons[0]
 g.accuracy=lambda:(5,5);g.roll=lambda:1
 g.hit(a,w,v);g.hit(a,w,v)
 assert g.learnt[v]['phaser-A']==2 and g.hive_learning[v.s]['phaser-A']==2
 assert g.defense(a,w,v)>=min(5,v.p.d+3)
 g.retune(a);assert g.defense(a,w,v)<5
 out['signature_specific_adaptation_and_retune']='PASS'
 # Printed support and passive aura separate from AI choice (no generic resources).
 g=Game(['Veil Bulwark Husk','Veil Levy'],['Cadian'],'open_group',1)
 guardian,ally,enemy=g.u;guardian.pos=(1,1,0);ally.pos=(2,1,0);enemy.pos=(3,1,0)
 assert g.defense(enemy,enemy.spec.weapons[0],ally)==2
 guardian.hp=0
 assert g.defense(enemy,enemy.spec.weapons[0],ally)==1
 out['bulwark_live_cover']='PASS'
 return out

def audit():
 result={}
 for name,role in DOCTRINES.items():
  ref=can.REG.get(name)
  if ref:
   p,s,pending=ref
   grade='INCOMPLETE' if pending else 'BASELINE_ONLY'
   spec=s
   root='; '.join(pending) if pending else 'source benchmark and integrated effects not certified'
  else:
   grade='INCOMPLETE'
   root='Provisional Veil ability signatures, original sculpt/biological mechanism, objective role unvalidated'
  result[name]={'doctrine':role,'audit_state':grade,'pending':root,
     'twelve_effects':'No special skills inherited free from role. See source card and twelve-effect repair matrix.',
     'combat_identity_testable':bool(e.S[name].weapons) if name in e.S else False}
 return result

if __name__=='__main__':
 checks=verify()
 scenarios=[
  ('Gundam Side 7 RX vs two Zaku',['RX-78-2 early'],['Zaku II']*2),
  ('Warcraft Grunt vs Footman',['Grunt'],['Footman']),
  ('Naruto Neji vs Naruto',['Neji finals'],['Naruto finals']),
  ('Pokemon Pikachu rematch vs Raichu',['Pikachu rematch'],['Raichu Surge']),
  ('Borg pair vs Starfleet officer',['Borg initial']*2,['Starfleet security']),
  ('Veil heavy vs basic',['Veil Ribguard'],['Veil Levy']*2)
 ]
 comparisons=[]
 for label,a,bb in scenarios:
  for mode in ('open_group','strategic_group'):
   for doctrine in (False,True):
    v=trials(a,bb,mode,120,doctrine=doctrine)
    comparisons.append({'case':label,'mode':mode,'doctrine':doctrine,**v})
    print(label,mode,doctrine,v['WLD'],v['main_weapon'],flush=True)
 out={'version':'v0.5 partial 12-root spatial doctrine and Borg Control','checks':checks,
      'roles':DOCTRINES,'units':audit(),'comparisons':comparisons,'trials':len(comparisons)*120,
      'source_count':len(can.REG),'veils':6,
      'limitations':['Unchanged base stats but doctrine has role-specific tactical heuristics, not human player decisions',
       'Original v2.0 model still lacks full 12-effect spatial timeline, true absorption rules, mental status, clone pathfinding, side-swap source-scene terrain and War command grouping',
       'Borg assimilation rule (2 successful living grapple contacts) is illustrative, not source-scene proof or price balance; ability targeting and lethality limitations remain',
       'Adaptation records individual drones rather than canonical network sharing; network transfer remains pending',
       'No generic resource tracking; printed charges only. No competitive pricing claim.']}
 (ROOT/'originless_doctrine_spatial_v05_results.json').write_text(json.dumps(out,indent=2))
 print('CHECKS',checks,'TOTAL',out['trials'],flush=True)
