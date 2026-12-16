"""Originless v0.4 source-profile mechanics fidelity harness.
Twelve-effect frame, no generic resource economy. Unit cards retain source-version numeric stats.
This is an instrumented event-combat module; NOT yet the full 2D/3D spatial Expedition engine."""
from __future__ import annotations
from dataclasses import dataclass,field,replace
from pathlib import Path
import json,random,collections,math
ROOT=Path(__file__).parent
LEGACY=ROOT.parent/'Development_v2.2'
ROOTS=('damage','recovery','protection','redirection','movement','modification',
       'restriction','creation','perception','persistence','control','purification')
assert len(ROOTS)==len(set(ROOTS))==12
REFERENCE=json.loads((LEGACY/'originless_canonical_registry.json').read_text())
@dataclass
class Condition:
    cid:int;source:int;target:int;name:str;kind:str;strength:int=0
    ticks:int=1;timing:str='activation_start';tag:str='';suppressed:int=0
    def __post_init__(self):assert self.kind in ROOTS and self.ticks>=0
@dataclass
class Actor:
    uid:int;name:str;owner:int;hp:int;maxhp:int;df:int;res:int;mov:int
    abilities:set=field(default_factory=set)
    actions:int=2;acted:bool=False;charges:dict=field(default_factory=dict)
    conditions:list=field(default_factory=list);learned:dict=field(default_factory=dict)
    base_owner:int=-1;regen:int=0;parent:int=-1;alive:bool=True
    def __post_init__(self):
        if self.base_owner<0:self.base_owner=self.owner
        self.alive=self.hp>0
@dataclass(frozen=True)
class Attack:
    name:str;acc:int;dmg:int;range:int=0;mult:int=1;sig:str='physical'
class Engine:
    def __init__(self,seed=1):
        self.r=random.Random(seed);self.actors={};self.next_uid=1;self.next_cid=1
        self.tot=collections.Counter();self.events=[];self.round=0
    def add(self,name,owner,*,hp=None,df=None,regen=None):
        ref=REFERENCE.get(name)
        if ref:
            phys=ref['physical'];attrs=ref['abilities']
            hp=phys['hp'] if hp is None else hp
            df=phys['d'] if df is None else df
            regen=phys['regen'] if regen is None else regen
            a=Actor(self.next_uid,name,owner,hp,hp,df,attrs['resolve'],phys['mov'],regen=regen)
        else:
            a=Actor(self.next_uid,name,owner,hp or 6,hp or 6,df or 1,2,6,regen=regen or 0)
        self.actors[a.uid]=a;self.next_uid+=1
        return a
    def effect(self,src,dst,name,kind,strength=0,ticks=1,timing='activation_start',tag=''):
        assert kind in ROOTS
        # Same source and same tag refreshes rather than freely adds potency.
        for s in dst.conditions:
            if (s.source,s.name,s.tag)==(src.uid,name,tag):
                s.ticks=max(s.ticks,ticks)
                self.tot['refresh']+=1;return s
        s=Condition(self.next_cid,src.uid,dst.uid,name,kind,strength,ticks,timing,tag)
        self.next_cid+=1;dst.conditions.append(s);self.tot['effects_applied']+=1
        return s
    def conditions(self,dst,name=None,active=True):
        return [c for c in dst.conditions if c.ticks>0 and (not name or c.name==name)
                and (not active or c.suppressed==0)]
    def purify(self,src,dst,*,mode,tag=None,strength=999,turns=0):
        assert mode in ('remove','suppress')
        self.spend(src)
        hit=[]
        for c in dst.conditions:
            if c.ticks==0 or c.strength>strength:continue
            if tag is not None and c.tag!=tag:continue
            if mode=='remove':c.ticks=0
            else:c.suppressed=max(c.suppressed,turns)
            hit.append(c.cid)
        # Treat purchased intrinsic regeneration as a named targetable trait, not a status resource.
        if tag=='regeneration' and dst.regen and mode=='suppress':
            self.effect(src,dst,'regen_suppressed','purification',0,turns,timing='round_start',tag='regeneration')
        self.tot['purifications']+=len(hit)
        return hit
    def spend(self,a):
        assert a.alive and a.actions>0 and not a.acted
        a.actions-=1
    def roll(self):
        total=0
        while True:
            d=self.r.randint(1,6);total+=d;self.tot['damage_dice']+=1
            if d<6:return total
    def weapon(self,a,name):
        for w in REFERENCE[a.name]['abilities']['weapons']:
            if w['name']==name:
                return Attack(name,w['accuracy'],w['damage'],w['range'],w['multiplier'],
                       'energy:phaser-A' if 'phaser' in name.lower() else 'physical')
        raise KeyError((a.name,name))
    def protection(self,target,signature):
        defense=target.df
        if 'adapt' in target.abilities and target.learned.get(signature,0)>=2:
            defense+=3
        # Intrinsic protection or Veil aura; effects are target- and signature-specific.
        defense+=sum(c.strength for c in self.conditions(target) if c.kind=='protection'
                     and (c.tag in ('',signature,'shield')))
        return min(5,defense)
    def damage(self,tgt,val):
        v=min(max(val,0),tgt.hp);tgt.hp-=v
        if tgt.hp<=0:tgt.alive=False
        self.tot['hp_lost']+=v;return v
    def heal(self,tgt,val):
        if not tgt.alive:return 0
        v=min(val,tgt.maxhp-tgt.hp);tgt.hp+=v;self.tot['hp_restored']+=v;return v
    def attack(self,src,dst,w,*,face=None,dmgdie=None):
        assert src.alive and dst.alive
        if self.conditions(src,'locked'):return ('locked',0)
        if self.conditions(dst,'hidden') and 'see_hidden' not in src.abilities:
            self.tot['concealment_denials']+=1;return ('hidden',0)
        face=self.r.randint(1,6) if face is None else face
        assert 1<=face<=6
        self.tot['accuracy_rolls']+=1
        hit=face==6 or face+min(w.acc,6)>=4+self.protection(dst,w.sig)
        if not hit:return ('miss',0)
        if 'rotation' in dst.abilities and dst.charges.get('rotation',0)>0 and w.sig!='mental':
            # Rotation is a purchased reaction with an explicit charge; no universal auto-immunity.
            dst.charges['rotation']-=1
            self.tot['rotations']+=1
            return ('rotation',0)
        d=(self.roll() if dmgdie is None else dmgdie)
        actual=self.damage(dst,(d+w.dmg)*w.mult)
        if 'adapt' in dst.abilities and w.sig.startswith('energy:'):
            dst.learned[w.sig]=dst.learned.get(w.sig,0)+1
        return ('hit',actual)
    def begin_round(self):
        self.round+=1
        for a in self.actors.values():
            if not a.alive:continue
            a.actions=2;a.acted=False
            # suppression remains for exactly this start if active before expiry
            blocked=bool(self.conditions(a,'regen_suppressed'))
            if a.regen and not blocked:self.heal(a,a.regen);self.tot['regen_triggered']+=1
        for a in self.actors.values():
            for c in list(a.conditions):
                if c.timing=='round_start' and c.ticks>0:
                    c.ticks-=1
                if c.suppressed>0:c.suppressed-=1
        self._restore_control()
    def begin_activation(self,a):
        assert a.alive and not a.acted
        # Status ticks are effects, not new attacks or rolls to hit.
        for c in list(a.conditions):
            if c.ticks<=0 or c.timing!='activation_start':continue
            if c.suppressed==0:
                if c.kind=='persistence' and c.tag in ('poison','burn'):
                    self.damage(a,c.strength);self.tot[c.tag+'_ticks']+=1
                if c.kind=='restriction' and c.tag=='stun':
                    a.actions=max(0,a.actions-c.strength)
            c.ticks-=1
        if a.hp<=0:a.acted=True
        self._restore_control()
    def end_activation(self,a):a.acted=True;a.actions=0
    def control(self,src,dst,turns):
        self.spend(src)
        assert dst.alive and src.uid!=dst.uid
        assert dst.base_owner!=src.owner
        self.effect(src,dst,'controlled','control',0,turns,timing='round_start',tag='command')
        dst.owner=src.owner
        # If target already acted this round, controller does not gain another activation.
        self.tot['controlled']+=1
    def _restore_control(self):
        for a in self.actors.values():
            if not self.conditions(a,'controlled'):
                a.owner=a.base_owner
    def clone(self,src,n=3):
        self.spend(src)
        assert n>0 and n<=3 and src.charges.get('clone',0)>0
        src.charges['clone']-=1
        created=[]
        for _ in range(n):
            a=self.add('Shadow clone',src.owner,hp=1,df=0)
            a.parent=src.uid;a.acted=True;a.actions=0
            created.append(a)
        self.tot['clones_created']+=len(created)
        return created
    def transform(self,src,*,to_hp=18,new_def=3,new_mov=15):
        self.spend(src)
        assert (src.hp<=6 or self.conditions(src,'locked')) and src.charges.get('surge',0)>0
        src.charges['surge']-=1
        src.maxhp=to_hp;self.heal(src,6);src.df=new_def;src.mov=new_mov
        for c in self.conditions(src,'locked'):c.ticks=0
        src.abilities.add('surge')
        self.tot['transforms']+=1
    def retune(self,src,weapon,new_signature):
        self.spend(src);return replace(weapon,sig=new_signature)
    def cleansing_restriction(self,src,dst,tag,turns=2):
        self.spend(src)
        return self.effect(src,dst,tag+'_suppression','restriction',1,turns,
                           timing='round_start',tag=tag)
    def living_bulwark(self,src,targets,range_ok=lambda _:True):
        # Protection tags are added to actual allies, vanish when source eliminated.
        for target in targets:
            if target.owner==src.owner and target.uid!=src.uid and range_ok(target):
                self.effect(src,target,'bulwark_cover','protection',1,2,timing='round_start',tag='shield')
    def purge_orphan_aura(self):
        for a in self.actors.values():
            for c in self.conditions(a,'bulwark_cover'):
                if not self.actors[c.source].alive:c.ticks=0

def verify():
    t={}
    g=Engine(1);p=g.add('Starfleet security',0);b=g.add('Borg initial',1,hp=40)
    b.abilities.add('adapt')
    w=g.weapon(p,'phaser')
    assert g.attack(p,b,w,face=5,dmgdie=1)[0]=='hit'
    assert g.attack(p,b,w,face=5,dmgdie=1)[0]=='hit'
    assert g.attack(p,b,w,face=3,dmgdie=1)[0]=='miss'
    fresh=g.retune(p,w,'energy:phaser-B')
    assert g.attack(p,b,fresh,face=3,dmgdie=1)[0]=='hit'
    t['conditional_adaptation_and_retuning']='pass'
    g=Engine();v=g.add('Clare Pieta',0);v.hp=6;v.regen=2
    d=g.add('Raichu Surge',1)
    g.begin_round();assert v.hp==8
    g.purify(d,v,mode='suppress',tag='regeneration',turns=2)
    g.begin_round();assert v.hp==8
    g.begin_round();assert v.hp==8
    g.begin_round();assert v.hp==10
    t['purification_temporarily_suppresses_passive_regen']='pass'
    g=Engine();p=g.add('Cadian',0);v=g.add('Cadian',1,hp=15)
    g.effect(p,v,'poison','persistence',2,3,tag='poison')
    g.begin_activation(v);assert v.hp==13
    g.begin_activation(v);assert v.hp==11
    g.purify(p,v,mode='remove',tag='poison')
    g.begin_activation(v);assert v.hp==11
    t['poison_ticks_and_cleanses']='pass'
    g=Engine();a=g.add('Starfleet security',0);b=g.add('Borg initial',1)
    g.control(a,b,2);assert b.owner==0 and b.base_owner==1
    b.acted=True
    g.begin_round();assert b.owner==0 and b.acted==False
    g.begin_round();assert b.owner==1
    t['temporary_control_and_identity']='pass'
    g=Engine();n=g.add('Naruto finals',0);n.charges={'clone':1,'surge':1}
    clones=g.clone(n);assert len(clones)==3 and all(x.acted for x in clones)
    n.hp=5
    g.transform(n);assert n.hp==11 and n.maxhp==18 and n.uid==1
    t['creation_transform_no_free_activation']='pass'
    g=Engine();b=g.add('Veil Bulwark',0,hp=72,df=5)
    a=g.add('Veil Levy',0,hp=12,df=1)
    g.living_bulwark(b,[a]);assert g.protection(a,'physical')==2
    b.hp=0;b.alive=False;g.purge_orphan_aura()
    assert g.protection(a,'physical')==1
    t['ally_cover_disappears_with_source']='pass'
    g=Engine();p=g.add('Starfleet security',0);b=g.add('Borg initial',1)
    g.effect(b,p,'hidden','restriction',0,1,tag='stealth')
    assert g.attack(b,p,Attack('strike',3,1),face=6,dmgdie=1)[0]=='hidden'
    g.purify(b,p,mode='remove',tag='stealth')
    assert g.attack(b,p,Attack('strike',3,1),face=6,dmgdie=1)[0]=='hit'
    t['concealment_and_purge']='pass'
    return t

def samples(n=1000):
    r={}
    for learned in (False,True):
        for fresh in (False,True):
            hit=0
            for i in range(n):
                g=Engine(i);o=g.add('Starfleet security',0);b=g.add('Borg initial',1,hp=80)
                b.abilities.add('adapt')
                if learned:b.learned['energy:phaser-A']=2
                w=g.weapon(o,'phaser')
                if fresh:w=replace(w,sig='energy:phaser-B')
                hit+=g.attack(o,b,w)[0]=='hit'
            r[f'learned={learned},retuned={fresh}']=round(hit/n,3)
    return r
if __name__=='__main__':
    checks=verify()
    out={'twelve_effects':ROOTS,'canonical_reference_profiles':len(REFERENCE),
         'deterministic_checks':checks,'phaser_conditional_accuracy':samples(),
         'simulation_scope':'effect-state operations + reference-profile single-attack checks; NOT full terrain, in-universe narrative or War execution',
         'full_fidelity_certified':False,
         'remaining':['Full multi-unit 3D spatial engine integration','Defense reactions including Dodge Parry Block','Reactions and real creation activation scheduler','Source-specific source feat and ability timing review','Complete source-specific abilities across 31 profiles','Timed ability immunity and status stacking/competing effects','Objective control and War'],
         'no_generic_resource_tracking':True,
         'charges':'existing paid ability-use limits only'}
    (ROOT/'originless_fidelity_v04_results.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2))
