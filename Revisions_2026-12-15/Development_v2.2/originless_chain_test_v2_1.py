"""Experimental v2.1 chain/Combo stress test. Requires v2.0 partial spatial model.
Not a complete rule engine. Combo candidate and trigger controls, not final prices."""
import collections, inspect, json, math, textwrap
from dataclasses import replace
from pathlib import Path
import originless_modular_battle_v2 as m
import originless_integrated as e
import originless_sim as b
N=120
COMBO={}
def add(name, hp=18, acc=3, dmg=3, defense=2, rng=0, combo=0, counter=0, extra=0, dodge=0, parry=0, block=0, move=9):
    b.profiles[name]=b.P(name,hp=hp,mov=move,a=acc,d=defense,dmg=dmg,rng=rng,counter=counter,extra=extra,dodge=dodge,parry=parry,block=block)
    e.S[name]=e.Spec((m.Ability('attack',acc,dmg,rng),),resolve=2)
    COMBO[name]=combo
for title,rng in [('Blade',0),('Rifle',18)]:
    for kind,kwargs in [('Plain',{}),('Combo1',{'combo':1}),('Combo2',{'combo':2}),('Combo3',{'combo':3}),('Counter1',{'counter':1}),('Counter2',{'counter':2}),('Counter3',{'counter':3}),('Extra1',{'extra':1}),('Extra2',{'extra':2}),('Extra3',{'extra':3}),('Dodge2',{'dodge':2}),('Parry2',{'parry':2}),('Block2',{'block':2})]:
        add(title+' '+kind,rng=rng,**kwargs)
add('Titan target',hp=72,acc=4,dmg=5,defense=4,counter=2,move=6)
add('Duel test',hp=120,acc=0,dmg=0,defense=5,counter=3)
add('Combo test',hp=120,acc=0,dmg=0,defense=5,combo=3)
add('Dummy test',hp=120,acc=0,dmg=0,defense=5)
class Game(m.Game):
    def __init__(self,a,t,mode,seed,*,trigger='targeted',partners=1,join='standard',combo_range='any'):
        super().__init__(a,t,mode,seed)
        self.trigger=trigger; self.partners=partners; self.join=join; self.combo_range=combo_range
        self.combo={u:COMBO.get(u.p.name,0) for u in self.u}
        self._root=None; self._count=0
    def legal(self,u,w,v):
        return u.hp>0 and v.hp>0 and u.pools[self.key(w)]!=0 and (w.name not in u.spec.single or w.name not in u.fires) and b.dist(u.pos,v.pos)<=max(3,w.range) and self.los(u.pos,v.pos)
    def hit(self,u,w,v,kind='reaction'):
        if not self.legal(u,w,v):return
        root=self._root is None
        if root:self._root=True;self._count=0
        try:
            # Declare eligible partner(s) with paid charge; no combo on counter, combo, extra,
            # opportunity, or overwatch; optional comparison on extra.
            joined=[]
            if root and (kind=='standard' or (kind=='extra' and self.join=='extra')) and self.partners:
                for ally in self.live(u.s):
                    if ally is u or not self.combo[ally]:continue
                    if self.combo_range=='near' and b.dist(ally.pos,u.pos)>6:continue
                    p=self.best(ally,[v])
                    if p and not p[1].area:joined.append((p[0],ally,p[1]))
                joined.sort(key=lambda x:-x[0]);joined=joined[:self.partners]
            self.strike(u,w,v,kind)
            # Each partner resolves after preceding strike + immediate counter chain.
            # Recheck legal reach, HP and pool before spending; no free redirection.
            for _,ally,weapon in joined:
                if self.combo[ally] and self.legal(ally,weapon,v):
                    self.combo[ally]-=1;self.stat['combo']+=1
                    self.strike(ally,weapon,v,'combo')
                else:self.stat['combo_cancelled']+=1
        finally:
            if root:
                self.stat['roots']+=1;self.stat['max_chain']=max(self.stat['max_chain'],self._count)
                self.stat['chain_hist:'+str(self._count)]+=1;self._root=None
    def strike(self,u,w,v,kind):
        if not self.legal(u,w,v):return
        self._count+=1;self.stat['attack:'+kind]+=1
        u.fires.add(w.name);self.stat['attacks']+=1
        if u.pools[self.key(w)] is not None:u.pools[self.key(w)]-=1
        self.sync(u);center=v.pos;targets=[v]
        if self.modular and w.area:
            targets += [x for x in self.u if x is not v and x.hp>0 and b.dist(center,x.pos)<=w.area and self.los(center,x.pos)]
            self.stat['area_attacks']+=1;self.stat['area_targets']+=len(targets)
        total=0; losses={}
        for x in targets:
            a=self.target_hit(u,w,x);losses[x]=a
            if x.s!=u.s:total+=a
        u.aimed=0
        if w.leech and u.hp>0:
            gain=min(u.p.hp-u.hp,total*w.leech//100);u.hp+=gain;self.stat['leech_hp']+=gain
        for x in targets:
            if x.s==u.s or x.hp<=0 or u.hp<=0 or not x.c['counter']:continue
            if self.trigger=='damage' and not losses[x]:continue
            p=self.best(x,[u],melee=True)
            if p:
                x.c['counter']-=1;self.stat['counter']+=1;self.strike(x,p[1],u,'counter')
    def attack(self,u,v,kind='standard'):
        p=self.best(u,[v])
        if p:self.hit(u,p[1],v,kind)
    # Preserve current turn/terrain behavior, explicitly tag standard/extra strikes.
    def activate(self,u):
        self.sync(u);activate_impl(self,u);u.locked=False
    def shared(self,g):
        if len(g)==1:self.activate(g[0]);return
        shared_impl(self,g)
    def run(self):return run_impl(self)
# Existing engine dynamically compiles functions; use known source, keep accuracy for walls.
src=m._src.replace('self.hit(u,w,v)','self.hit(u,w,v,"standard")').replace('self.hit(u,p[1],p[2])','self.hit(u,p[1],p[2],"extra")')
ns=dict(m._ns);exec(src,ns);activate_impl=ns['_activate']
import originless_crossover as c
src=textwrap.dedent(inspect.getsource(c.Game.shared)).replace('self.attack(v,u)','self.attack(v,u,"reaction")')
ns=dict(vars(c));exec(src,ns);shared_impl=ns['shared']
# Inherited group movement and standard attacks retained; no extra attacks for formations in legacy shared() path.
src=textwrap.dedent(inspect.getsource(e.Game.run)).replace('if u.hp>0:u.reset();','if u.hp>0:self.combo[u]=COMBO.get(u.p.name,0);u.reset();')
ns=dict(vars(e));ns['COMBO']=COMBO;exec(src,ns);run_impl=ns['run']
def checks():
    g=Game(['Duel test'],['Duel test'],'open_group',1)
    a,v=g.u;a.pos=(1,1,0);v.pos=(2,1,0);g.accuracy=lambda:(1,1)
    g.hit(a,a.spec.weapons[0],v,'standard')
    assert g.stat['attacks']==7 and g.stat['counter']==6 and g.stat['max_chain']==7
    assert not a.c['counter'] and not v.c['counter']
    g=Game(['Duel test'],['Duel test'],'open_group',1,trigger='damage')
    a,v=g.u;a.pos=(1,1,0);v.pos=(2,1,0);g.accuracy=lambda:(1,1)
    g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['attacks']==1 and g.stat['counter']==0
    g=Game(['Dummy test','Combo test','Combo test'],['Dummy test'],'open_group',2,partners=2)
    a,x,y,v=g.u;a.pos=(1,1,0);x.pos=(2,2,0);y.pos=(3,1,0);v.pos=(2,1,0);g.accuracy=lambda:(6,6);g.roll=lambda:1
    g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['combo']==2 and g.stat['attacks']==3 and v.hp==117 and g.combo[x]==g.combo[y]==2
    g.hit(a,a.spec.weapons[0],v,'extra');assert g.stat['combo']==2
    v.hp=1;g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['combo']==2 and g.stat['combo_cancelled']==2
    g=Game(['Dummy test','Combo test'],['Dummy test'],'open_group',3,partners=2)
    a,x,v=g.u;a.pos=(1,1,0);x.pos=(9,5,0);v.pos=(2,1,0);g.accuracy=lambda:(6,6);g.roll=lambda:1
    g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['combo']==0
    g=Game(['Combo test'],['Dummy test'],'open_group',4);a,v=g.u;a.pos=(1,1,0);v.pos=(2,1,0);g.accuracy=lambda:(6,6);g.roll=lambda:1
    g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['combo']==0
    g=Game(['Dummy test','Combo test'],['Duel test'],'open_group',5)
    a,x,v=g.u;a.pos=(1,1,0);x.pos=(2,2,0);v.pos=(2,1,0);g.accuracy=lambda:(6,6);g.roll=lambda:1
    g.hit(a,a.spec.weapons[0],v,'standard');assert g.stat['combo']==1 and g.stat['counter']==2 and g.stat['attacks']==4
    return 7
def trials(a,t,mode,n=N,**kw):
    wins=[0,0,0];stats=collections.Counter();mx=0; rounds=0;by_side=[collections.Counter(),collections.Counter()]
    for i in range(n):
        flip=i%2;g=Game(t if flip else a,a if flip else t,mode,521220+i//2,**kw)
        r,rd=g.run();wins[1-r if flip and r<2 else r]+=1;rounds+=rd
        mx=max(mx,g.stat['max_chain']);stats.update(g.stat)
    stats['max_chain']=mx
    return {'wins':wins,'n':n,'rounds':rounds,'stats':dict(stats)}
def cases():
    for title in ('Blade','Rifle'):
        for mode in ('open_group','strategic_group'):
            # Same base units, equal marginal 4/6/10 tariff for Combo/Counter/Extra.
            for other in ('Counter1','Extra1','Plain'):
                yield (title+': Combo1 vs '+other,[title+' Combo1']*4,[title+' '+other]*4,mode,{},N)
            yield (title+': Combo3 vs Extra3',[title+' Combo3']*4,[title+' Extra3']*4,mode,{},N)
            yield (title+': Combo3 vs Extra3 all partners',[title+' Combo3']*4,[title+' Extra3']*4,mode,{'partners':5},N)
            yield (title+': Combo1 vs Extra1 close partners',[title+' Combo1']*4,[title+' Extra1']*4,mode,{'combo_range':'near'},N)
    for mode in ('open_group','strategic_group'):
        for trigger in ('targeted','damage'):
            yield ('Blade Counter3 vs Extra3 '+trigger,['Blade Counter3']*4,['Blade Extra3']*4,mode,{'trigger':trigger},N)
            yield ('Duel Counter3 mirror '+trigger,['Blade Counter3'],['Blade Counter3'],mode,{'trigger':trigger},N)
        for title in ('Blade','Rifle'):
            yield (title+': Combo2 vs Titan',['%s Combo2'%title]*4,['Titan target'],mode,{},N)
            yield (title+': Extra2 vs Titan',['%s Extra2'%title]*4,['Titan target'],mode,{},N)
        for defensive in ('Dodge2','Parry2','Block2'):
            yield ('Blade '+defensive+' vs Plain',['Blade '+defensive]*4,['Blade Plain']*4,mode,{},N)
    # war sample: inherited grouped formation activations do not implement extras reliably;
    # compare Combo to Plain only, not equal-budget Extra.
    for title in ('Blade','Rifle'):
        yield (title+': War Combo1 vs Plain',[title+' Combo1']*8,[title+' Plain']*8,'strategic_war',{},N)
def job(case):
    label,a,t,mode,kw,n=case
    return dict(case=label,mode=mode,params=kw,**trials(a,t,mode,n,**kw))
if __name__=='__main__':
    import concurrent.futures
    k=checks(); print('checks',k,flush=True)
    cases=list(cases())
    results=[]
    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pool:
        for result in pool.map(job,cases):
            results.append(result);print(result['case'],result['mode'],result['wins'],flush=True)
    path=Path(__file__).with_name('originless_chain_results_v2_1.json')
    path.write_text(json.dumps({'version':'2.1 experimental','checks':k,'trials':sum(r['n'] for r in results),'cases':results},indent=2))
    print('DONE',len(results),sum(r['n'] for r in results),flush=True)
