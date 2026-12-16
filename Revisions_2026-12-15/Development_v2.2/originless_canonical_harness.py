"""Canonical profile test registry. Partial battle implementation, not full fidelity engine."""
from dataclasses import dataclass, asdict
from pathlib import Path
import json, inspect
import originless_integrated as e
from originless_character_test import C,R,M
from originless_sim import P
@dataclass(frozen=True)
class Weapon:
 name:str; accuracy:int; damage:int; range:int=0; multiplier:int=1; piercing:int=0; mental:bool=False; uses:int|None=None
 def base_cost(self):return C[self.accuracy]+C[self.damage]+R[self.range]
 def effect_cost(self):return {0:0,1:4,2:7}[self.piercing]+4*self.mental
 def scaled(self,roll):return (roll+self.damage)*self.multiplier

def price_options(ws):
 return {'highest_base':max((w.base_cost() for w in ws),default=0),'full_base':sum(w.base_cost() for w in ws),'known_effects':sum(w.effect_cost() for w in ws),'unpriced_multiplier':any(w.multiplier!=1 for w in ws)}
REG={}
def add(name,hp,mov,d,res,scale,hero,weapons,*,pending=(),single=(),suppress=(),sub=0,**skills):
 assert hp>0 and (hp<=6 or hp%6==0) and mov in M and 0<=d<=5 and 0<=res<=6 and 1<=scale<=6
 ws=tuple(Weapon(*w) for w in weapons)
 assert all(0<=w.accuracy<=6 and 0<=w.damage<=6 and w.range in R and 1<=w.multiplier<=6 for w in ws)
 # Placeholder legacy primary used only for inherited behavior; no attacks for utility-only profiles.
 p=P(name,hp=hp,mov=mov,d=d,a=ws[0].accuracy if ws else 0,dmg=ws[0].damage if ws else 0,rng=ws[0].range if ws else 0,**skills)
 REG[name]=(p,e.Spec(ws,resolve=res,scale=scale,hero=hero,sub=sub,single=single,suppress=suppress),tuple(pending))
# batch 1
add('Cadian',6,6,1,2,2,False,[('lasgun',2,1,24),('bayonet',1,0)])
add('Intercessor',24,9,3,5,2,False,[('bolt rifle',4,4,24),('bolt pistol',3,3,12),('knife',4,3)],dodge=1,parry=1,counter=1)
add('Terminator',36,6,5,6,3,False,[('storm bolter',4,4,24),('power fist',3,5,0,2,2)],block=1,counter=1,pending=('weapon-specific Extra Attack','deployment teleport'))
add('Leman Russ',90,9,5,3,4,False,[('battle cannon',3,5,36,3),('heavy bolter',3,4,24,2)],single=('battle cannon',),suppress=('heavy bolter',),pending=('area','independent weapons'))
add('Zaku II',72,12,3,3,5,False,[('machine gun',3,4,36,2),('heat hawk',3,4,0,3,2)],jump=1,block=1,suppress=('machine gun',),pending=('space propulsion',))
add('RX-78-2 early',96,12,5,2,5,False,[('beam saber',2,6,0,4,2),('vulcans',2,3,18,2)],jump=1,suppress=('vulcans',))
add('RX-78-2 later',96,12,5,4,5,False,[('beam saber',5,6,0,4,2),('vulcans',4,3,18,2),('beam rifle',4,6,36,4,2)],jump=1,dodge=1,parry=1,suppress=('vulcans',))
add('Naruto finals',12,12,2,5,2,True,[('taijutsu',2,2),('kunai',2,1,12)],jump=1,dodge=1,sub=1,pending=('clones','surge trigger'))
add('Neji finals',12,12,3,4,2,True,[('Gentle Fist',4,2,0,1,2),('64 Palms',5,3)],jump=1,dodge=1,parry=2,counter=1,single=('64 Palms',),pending=('ability lock','Rotation','Byakugan'))
add('Naruto surge',18,15,3,6,2,True,[('taijutsu',4,3)],jump=1,dodge=1,pending=('alternate form only; no separate deployment',))
# batch 2
add('Starfleet security',6,6,1,3,2,False,[('phaser',3,4,24),('unarmed',2,0)],dodge=1,pending=('stun','retune'))
add('Worf TNG',12,6,2,4,2,True,[('phaser',4,4,24),('unarmed',4,2)],parry=1,counter=1,pending=('stun','retune'))
add('Borg initial',12,6,2,5,2,False,[('grapple',2,3)],pending=('adaptation','assimilation'))
add('Borg adapted',12,6,2,5,2,False,[('grapple',2,3)],pending=('conditional DEF 5 vs learned signature; not active',))
add('Footman',12,6,2,2,2,False,[('sword',2,2)],block=1,pending=('Defend toggle',))
add('Grunt',18,6,2,3,2,False,[('axe',2,3)],counter=1)
add('Knight',24,9,3,3,3,False,[('sword',3,4)],block=1)
add('Arthas pre-merger',36,9,4,5,2,True,[('Frostmourne',5,5,0,2,2),('Death Coil',4,4,18)],parry=1,counter=1,pending=('Death Coil target polarity','aura','Death Pact','finale spell availability'))
add('Illidan finale',36,12,3,5,2,True,[('warglaives',5,4,0,2)],dodge=2,parry=1,extra=1,pending=('Mana Burn','Metamorphosis','finale spell availability'))
add('Moon early',12,9,2,4,2,True,[('Tiara',3,4,18,2)],dodge=1)
add('Mercury early',12,9,2,4,2,True,[],dodge=1,pending=('Shabon Spray; utility only, no damage'))
add('Mars early',12,9,2,4,2,True,[('Fire Soul',3,4,18,2)],dodge=1,pending=('area','Akuryo Taisan'))
add('Jadeite',24,9,4,4,2,True,[('energy attack',3,4,18,2)],dodge=1,pending=('aircraft control','scene loadout verification'))
add('Yoma ordinary',12,9,2,2,2,False,[('claws',2,2)],regen=2)
add('Clare Pieta',18,12,3,4,2,True,[('sword',3,3),('Quick Sword',4,4)],dodge=1,parry=1,regen=2,pending=('weapon-specific extra attack','partial awakening'))
add('Miria Pieta',24,15,3,5,2,True,[('sword',4,4)],dodge=2,parry=1,regen=2,pending=('Phantom burst fatigue',))
add('Rigaldo',60,15,4,4,3,True,[('claws',5,5,0,2)],dodge=2,counter=1,extra=2,regen=6)
add('Clare partial',18,18,4,4,2,True,[('sword',5,5,0,2)],dodge=2,parry=1,regen=2,pending=('alternate form only; no separate deployment',))
add('Pikachu first',12,9,2,4,1,True,[('Thunder Shock',3,3,18)],dodge=1,pending=('electric resistance',))
add('Pikachu rematch',12,12,2,4,1,True,[('Thunder Shock',3,3,18),('Quick Attack',4,2)],dodge=2,pending=('electric resistance','Agility','rapid approach'))
add('Raichu Surge',18,9,3,3,1,True,[('Thunder Shock',3,5,18),('Thunderbolt',3,5,18,2),('Body Slam',3,4)],block=1,single=('Thunderbolt',),pending=('electric resistance','displacement'))
# Generic scaling at every damage site; historical engine unchanged. No new battle fidelity claims.
source=inspect.getsource(e.Game).replace('class Game(c.Game):','class CanonicalGame(c.Game):').replace('min(v.hp,4.2+w.damage)','min(v.hp,w.scaled(4.2))').replace('d[1]-=self.roll()+w.damage','d[1]-=w.scaled(self.roll())').replace('dmg=self.roll()+w.damage','dmg=w.scaled(self.roll())').replace('wall[0]-=self.roll()+w.damage','wall[0]-=w.scaled(self.roll())')
ns=dict(vars(e));exec(source,ns);CanonicalGame=ns['CanonicalGame']
def register():
 for n,(p,s,_) in REG.items():e.b.profiles[n]=p;e.S[n]=s
if __name__=='__main__':
 register()
 assert len(REG)==31
 assert Weapon('test',3,5,0,2).scaled(7)==24
 assert price_options((Weapon('a',3,5),Weapon('b',2,1,12)))['highest_base']==14
 assert REG['Terminator'][1].resolve==6
 # Verify damage routes in source; live smoke check basic duel only.
 assert source.count('w.scaled(self.roll())')==3
 g=CanonicalGame(['Cadian'],['Intercessor'],'open_group',42);r,rounds=g.run();assert r in (0,1,2) and 1<=rounds<=6
 out={n:{'physical':asdict(p),'abilities':asdict(s),'pending':pending,'offense_cost_only':price_options(s.weapons)} for n,(p,s,pending) in REG.items()}
 Path(__file__).with_name('originless_canonical_registry.json').write_text(json.dumps(out,indent=2))
 print('31 registered; 6 smoke assertions passed; one basic duel executed, not fidelity evidence:',r,rounds)
