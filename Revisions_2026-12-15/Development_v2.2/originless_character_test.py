"""Standalone character-construction and reaction harness; not full army engine."""
from dataclasses import dataclass, field
import random, json, math
from pathlib import Path
C=(0,1,2,4,7,10,14); R={0:0,3:1,6:2,12:4,18:7,24:10,36:14}; M={3:1,6:2,9:4,12:7,15:10,18:14}
@dataclass(frozen=True)
class Attack:
 name:str; accuracy:int; damage:int; range:int=0; piercing:int=0; mental:bool=False; uses:int|None=None
 def cost(self):return C[self.accuracy]+C[self.damage]+R[self.range]+{0:0,1:4,2:7}[self.piercing] # mental pricing not established
@dataclass(frozen=True)
class Profile:
 name:str; hp:int; defense:int; resolve:int; move:int; attacks:tuple; dodge:int=0; substitution:int=0; subrange:int=3; hero:bool=True; scale:int=2
 def cost(self):
  assert self.hp in (1,2,3,4,5,6) or self.hp%6==0
  assert 0<=self.defense<=5 and 0<=self.resolve<=5 and 0<=self.dodge<=3
  costs={3:(4,6,10),6:(7,10),12:(10,),18:(14,)}[self.subrange];assert 0<=self.substitution<=len(costs)
  return 1+(1 if self.hp<=3 else 2*math.ceil(self.hp/6))+C[self.defense]+C[self.resolve]+M[self.move]+sum(a.cost() for a in self.attacks)+sum((2,3,5)[:self.dodge])+sum(costs[:self.substitution])
@dataclass
class Unit:
 p:Profile; pos:tuple; hp:int=field(init=False); charges:int=field(init=False); dodges:int=field(init=False); uses:dict=field(init=False)
 def __post_init__(self):self.hp=self.p.hp;self.charges=self.p.substitution;self.dodges=self.p.dodge;self.uses={a.name:a.uses for a in self.p.attacks}
@dataclass
class Decoy:
 pos:tuple; hp:int=6

def roll(r):
 first=r.randint(1,6);total=first;v=first
 while v==6:v=r.randint(1,6);total+=v
 return first,total

def attack(r,a,b,w,decoys=(),policy='substitute'):
 if a.hp<=0 or b.hp<=0 or math.dist(a.pos,b.pos)>max(3,w.range) or a.uses[w.name]==0:return 'ineligible',0
 if a.uses[w.name] is not None:a.uses[w.name]-=1
 first,total=roll(r);d=b.p.resolve if w.mental else b.p.defense;distance=math.dist(a.pos,b.pos);pen=0 if not w.range or distance<=w.range/2 else 1 if distance<=w.range*.75 else 2
 score=total+w.accuracy-pen
 if first!=6 and score<4+max(0,d-w.piercing):return 'miss',0
 choices=[x for x in decoys if x.hp>0 and math.dist(b.pos,x.pos)<=b.p.subrange and x.pos!=a.pos and x.pos!=b.pos]
 if not w.mental and policy=='substitute' and first!=6 and b.charges and choices:
  x=min(choices,key=lambda x:math.dist(b.pos,x.pos));b.charges-=1;b.pos,x.pos=x.pos,b.pos;damage=roll(r)[1]+w.damage;x.hp-=damage;return 'redirect',damage
 if not w.mental and b.dodges:
  b.dodges-=1
  if roll(r)[1]+b.p.defense>score:return 'dodge',0
 damage=roll(r)[1]+w.damage;b.hp-=damage;return 'critical' if first==6 else 'hit',damage

def experiment():
 out=[]
 for acc in (1,3,5):
  for mode in ('none','dodge','substitute'):
   counts={};damage=0;hp_lost=0
   w=Attack('strike',acc,3);ap=Profile('attacker',12,2,2,6,(w,));bp=Profile('defender',12,2,2,6,(),dodge=int(mode=='dodge'),substitution=int(mode=='substitute'))
   for i in range(10000):
    a=Unit(ap,(0,0));b=Unit(bp,(3,0));x=Decoy((3,3));k,n=attack(random.Random(20261215+i),a,b,w,[x],mode);counts[k]=counts.get(k,0)+1;hp_lost+=min(12,12-b.hp);damage+=max(0,6-x.hp)
   out.append(dict(accuracy=acc,mode=mode,counts=counts,mean_hp_lost=hp_lost/10000,mean_decoy_hp_lost=damage/10000))
 return out
class Fixed:
 def __init__(self,*v):self.v=iter(v)
 def randint(self,*_):return next(self.v)
def checks():
 w=Attack('sword',3,3);r=Attack('fireball',2,3,18,uses=1);p=Profile('shinobi',12,2,3,9,(w,r),substitution=2);a=Unit(p,(0,0));b=Unit(p,(3,0));x=Decoy((3,3))
 assert attack(Fixed(4,5),a,b,w,[x])==('redirect',8) and b.hp==12 and x.hp==-2 and b.pos==(3,3) and b.charges==1
 b.pos=(3,0);x=Decoy((3,3));assert attack(Fixed(6,1,4),a,b,w,[x])==('critical',7) and b.charges==1 and x.hp==6
 b=Unit(p,(3,0));assert attack(Fixed(4,2),a,b,w,[])==('hit',5) and b.charges==2
 b=Unit(p,(12,0));assert attack(Fixed(),a,b,w)==('ineligible',0);assert attack(Fixed(5,2),a,b,r)==('hit',5);assert attack(Fixed(),a,b,r)==('ineligible',0)
 assert Profile('tiny',1,0,0,3,()).cost()==3
 return 7
if __name__=='__main__':
 n=checks();out=experiment();path=Path(__file__).with_name('originless_character_results.json');path.write_text(json.dumps({'checks':n,'trials_per_case':10000,'results':out},indent=2));print(n,'checks passed');print(*out,sep='\n')
