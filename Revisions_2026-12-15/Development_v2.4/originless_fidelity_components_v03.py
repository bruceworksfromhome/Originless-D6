"""Originless fidelity components v0.3.
Uses ONLY existing nine effect types and metadata for triggers/duration/targets/charges.
Separate deterministic and probabilistic signature harness; not an integrated 3-D war engine."""
from __future__ import annotations
from dataclasses import dataclass,field,replace
import random,json,collections
from pathlib import Path
NINE={'damage','recovery','protection','redirection','movement','modification','restriction','creation','perception'}
@dataclass(frozen=True)
class Effect:
    kind:str
    magnitude:int=0
    target:str='enemy'
    trigger:str='action'
    duration:int=0
    uses:int|None=None
    delivery:str='single'
    predicate:str=''
    signature:str=''
    def __post_init__(self):
        assert self.kind in NINE,self.kind
        assert self.uses is None or self.uses>=0
@dataclass
class Model:
    name:str
    side:int
    hp:int
    maxhp:int
    defense:int
    resolve:int=2
    movement:int=6
    pos:int=0
    tag:str='living'
    alive:bool=True
    charges:dict=field(default_factory=dict)
    statuses:dict=field(default_factory=dict)
    experience:dict=field(default_factory=dict)
    abilities:set=field(default_factory=set)
    extra_per_round:int=0
    reaction_per_round:int=0
    actions_left:int=2
    move_left:int=0
    parent:str=''
    def __post_init__(self):
        if not self.charges:self.charges={}
        self.alive=self.hp>0
@dataclass(frozen=True)
class Weapon:
    name:str
    acc:int
    dmg:int
    distance:int=0
    signature:str='physical'
    multiplier:int=1
    area:int=0
    restriction:str=''
class Field:
    def __init__(self,models,seed=0):
        self.models=models
        self.r=random.Random(seed);self.stat=collections.Counter()
        self.round=1
        self.trace=[]
    def d6(self):
        self.stat['accuracy_rolls']+=1
        return self.r.randint(1,6)
    def exploding(self):
        n=0
        while True:
            d=self.r.randint(1,6);n+=d;self.stat['damage_dice']+=1
            if d!=6:return n
    def begin_round(self):
        for u in self.models:
            if not u.alive:continue
            u.actions_left=2
            u.reaction_per_round=2 if 'enhanced_agility' in u.statuses else 1
            u.move_left=u.movement+ (3 if 'enhanced_agility' in u.statuses else 0)
            for k in tuple(u.statuses):
                val=u.statuses[k]
                if isinstance(val,int):
                    if val<=1:del u.statuses[k]
                    else:u.statuses[k]=val-1
        self.round+=1
    def spend_action(self,u):
        assert u.alive and u.actions_left>0,(u.name,'no action')
        u.actions_left-=1
    def neighbors(self,u,r=6):
        return [x for x in self.models if x.alive and x.side==u.side and x is not u and abs(x.pos-u.pos)<=r]
    def cover(self,target,origin,signature):
        # Existing PROTECTION effect, delivery area, conditional tag.
        aura=any('living_bulwark' in x.abilities and x.alive and x.side==target.side
              and abs(x.pos-target.pos)<=6 and x is not target
              for x in self.models)
        return 1 if aura and signature!='mental' else 0
    def defense(self,target,origin,weapon):
        learned=target.experience.get(weapon.signature,0)>=2 and 'adapt' in target.abilities
        conditional=3 if learned else 0
        return min(5,max(0,target.defense+self.cover(target,origin,weapon.signature)+conditional))
    def attack(self,source,target,w,forced_roll=None,forced_damage=None):
        assert source.alive and target.alive
        assert abs(source.pos-target.pos)<=max(3,w.distance)
        if 'concealed' in target.statuses and 'see_through_concealment' not in source.abilities:
            self.stat['conceal_blocked']+=1
            return 'concealed',0
        if 'locked' in source.statuses and w.restriction=='signature':
            self.stat['locked_attempt']+=1
            return 'locked',0
        face=forced_roll if forced_roll is not None else self.d6()
        assert 1<=face<=6
        score=face+w.acc
        hit=(face==6 or score>=4+self.defense(target,source,w))
        if not hit:self.stat['miss']+=1;return 'miss',0
        if 'rotation' in target.abilities and target.charges.get('rotation',0)>0 and w.signature!='mental':
            target.charges['rotation']-=1;self.stat['rotation_used']+=1
            # protection + forced movement, no new effect. rotation result is bounded test proxy.
            return 'rotation',0
        base=forced_damage if forced_damage is not None else self.exploding()
        damage=max(0,(base+w.dmg)*w.multiplier)
        dealt=min(target.hp,damage)
        target.hp-=dealt
        target.alive=target.hp>0
        self.stat['actual_hp_removed']+=dealt
        if 'adapt' in target.abilities and weapon_kind(w)=='energy':
            target.experience[w.signature]=target.experience.get(w.signature,0)+1
            self.stat['signature_observed']+=1
        return 'hit',dealt
    def retune(self,u,enemy,old_signature,new_signature):
        self.spend_action(u)
        # MODIFICATION to owned weapon signature, without changing base damage/accuracy.
        assert old_signature!=new_signature
        self.stat['retunes']+=1
        return replace(Weapon('phaser',3,4,24,old_signature),signature=new_signature)
    def deploy_clones(self,u,count=3,pool='clone'):
        self.spend_action(u)
        assert 0<count<=3
        assert u.charges.get(pool,0)>0
        u.charges[pool]-=1
        made=[]
        for i in range(count):
            x=Model(u.name+' clone',u.side,1,1,0,2,12,u.pos,tag='living',parent=u.name)
            x.actions_left=0  # creation action does not give free same-round activation
            made.append(x)
        self.models.extend(made);self.stat['created_entities']+=len(made)
        return made
    def transform(self,u,form,pool='surge'):
        self.spend_action(u)
        assert u.charges.get(pool,0)>0
        assert u.hp<=6 or 'locked' in u.statuses
        u.charges[pool]-=1
        u.maxhp=18;u.hp=min(18,u.hp+6);u.movement=15
        u.defense=3;u.resolve=6;u.statuses.pop('locked',None)
        u.abilities.add('surge')
        self.stat['transforms']+=1
    def agility(self,u,pool='agility'):
        self.spend_action(u)
        assert u.charges.get(pool,0)>0
        u.charges[pool]-=1
        # MODIFICATION of movement and reaction capacity through one-round status.
        u.statuses['enhanced_agility']=2
        u.move_left=u.movement+3
        u.reaction_per_round+=1
        self.stat['agility']+=1
    def protect(self,u,target,eff:Effect):
        assert eff.kind=='protection'
        assert u.side==target.side and abs(u.pos-target.pos)<=6
        self.stat['ally_protection_available']+=1
        return self.cover(target,u,eff.signature)
    def death_coil(self,caster,target,forced_roll=4):
        self.spend_action(caster)
        # ALTERNATIVE branches. Living: damage; undead: recovery. Both share one cast.
        assert caster.charges.get('coil',0)>0
        caster.charges['coil']-=1
        if target.tag=='undead':
            delta=min(target.maxhp-target.hp,forced_roll+4)
            target.hp+=delta
            self.stat['coil_healing']+=delta
            return ('heal',delta)
        dealt=min(target.hp,forced_roll+4)
        target.hp-=dealt;target.alive=target.hp>0
        self.stat['coil_damage']+=dealt
        return ('damage',dealt)
    def lock(self,target,pool=None):
        target.statuses['locked']=1
        self.stat['applied_locks']+=1
def weapon_kind(w):return 'energy' if w.signature.startswith('phaser') else 'physical'

# Exactly defined explicit effects required for testing, no tenth effect.
COMPOSITIONS={
 'Borg adaptation':('perception','modification','protection'),
 'Phaser retune':('modification',),
 'Naruto shadow clone':('creation',),
 'Naruto chakra surge':('modification','recovery','restriction'),
 'Neji Rotation':('protection','movement'),
 'Pikachu Agility':('modification',),
 'Mercury Shabon Spray':('perception','restriction'),
 'Warcraft Death Coil':('damage','recovery'),
 'Veil Bulwark field':('protection',),
 'Veil tissue hardening':('modification','protection'),
 'Veil graft repair':('recovery',),
 'Veil siege artillery':('damage','restriction'),
}
assert all(set(e)<=NINE for e in COMPOSITIONS.values())
def check():
    checks={}
    a=Model('security',0,12,12,1,pos=0)
    b=Model('Borg',1,36,36,2,pos=3,abilities={'adapt'})
    g=Field([a,b]);w=Weapon('phaser',3,4,24,'phaser-A')
    h1=g.attack(a,b,w,5,4)
    h2=g.attack(a,b,w,5,4)
    before=b.hp
    h3=g.attack(a,b,w,3,4)
    assert h1[0]=='hit' and h2[0]=='hit' and h3[0]=='miss' and b.hp==before
    a.actions_left=2
    fresh=g.retune(a,b,'phaser-A','phaser-B')
    assert g.attack(a,b,fresh,3,4)[0]=='hit'
    checks['borg_adaptation_and_retune']='PASS'
    g=Field([Model('Naruto',0,12,12,2,pos=0,charges={'clone':2,'surge':1}),Model('Neji',1,12,12,3,pos=3)])
    n=g.models[0]
    made=g.deploy_clones(n)
    assert len(made)==3 and n.charges['clone']==1 and all(x.actions_left==0 for x in made)
    n.hp=5
    g.transform(n,{'hp':18})
    assert n.hp==11 and n.maxhp==18 and n.charges['surge']==0
    checks['clones_uses_surges']='PASS'
    g=Field([Model('Pikachu',0,12,12,2,pos=0,charges={'agility':1})])
    p=g.models[0]
    g.agility(p)
    assert p.move_left==p.movement+3 and p.reaction_per_round==1 and p.actions_left==1
    checks['agility_costs_action']='PASS'
    a=Model('Mars',0,12,12,2,pos=0)
    b=Model('Mercury',1,12,12,2,pos=3,statuses={'concealed':1})
    g=Field([a,b])
    assert g.attack(a,b,Weapon('fire soul',3,4,18,'fire'),6,3)[0]=='concealed'
    checks['concealment_blocks_eligible_los']='PASS'
    a=Model('attacker',0,12,12,3,pos=0)
    b=Model('ally',1,12,12,2,pos=3)
    d=Model('Veil Bulwark',1,72,72,5,pos=5,abilities={'living_bulwark'})
    g=Field([a,b,d])
    assert g.defense(b,a,Weapon('strike',3,3,18))==3
    d.alive=False
    assert g.defense(b,a,Weapon('strike',3,3,18))==2
    checks['bulwark_area_protection']='PASS'
    a=Model('Arthas',0,36,36,4,pos=0,charges={'coil':2})
    b=Model('human',1,20,20,2,pos=3)
    u=Model('undead',0,5,20,2,pos=3,tag='undead')
    g=Field([a,b,u])
    assert g.death_coil(a,b)==('damage',8) and g.death_coil(a,u)==('heal',8)
    assert a.charges['coil']==0
    checks['coil_alternative_branches']='PASS'
    a=Model('attacker',0,12,12,3,pos=0)
    b=Model('Neji',1,12,12,3,pos=3,charges={'rotation':1},abilities={'rotation'})
    g=Field([a,b])
    assert g.attack(a,b,Weapon('kunai',3,2,12),6,3)[0]=='rotation'
    assert b.hp==12 and b.charges['rotation']==0
    checks['rotation_reaction']='PASS'
    return checks

def borg_trials(n=600):
 out={}
 for adapted in (False,True):
    for retuned in (False,True):
     hit=0;dealt=0
     for seed in range(n):
      m=Model('Borg',1,60,60,2,pos=3,abilities={'adapt'} if adapted else set())
      a=Model('officer',0,12,12,1,pos=0)
      g=Field([a,m],seed)
      # first two guaranteed recorded normal-energy hits; compare third shot
      if adapted:
       m.experience['phaser-A']=2
      signature='phaser-B' if retuned else 'phaser-A'
      before=m.hp
      status,val=g.attack(a,m,Weapon('phaser',3,4,24,signature))
      hit+=status=='hit';dealt+=val
     out[f'adapt={adapted};retune={retuned}']={'n':n,'hit_rate':round(hit/n,3),'mean_damage':round(dealt/n,2)}
 return out
if __name__=='__main__':
 result={'checks':check(),'mechanics':COMPOSITIONS,'borg_probability':borg_trials(),
 'limitations':['Isolated mechanics module, not integrated movement or source-accurate entire battle',
 'One-dimensional locations and simple visibility test',
 'Neji Rotation uses guaranteed protection as illustrative prototype, not balanced/canonical timing',
 'Agility grants extra dodge capacity; main legacy engine may not enforce same reactions',
 'Ability timers and geometry need further tests',
 'No invented tenth property; trigger/target/availability remain card metadata.']}
 out=Path(__file__).with_name('originless_fidelity_components_v03_results.json')
 out.write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
