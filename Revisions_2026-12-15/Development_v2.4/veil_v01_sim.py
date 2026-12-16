"""Veil v0.1 provisional profile test on Originless v2.1 single-die accuracy / Combo spatial harness.
Uses v2.4 text rules where supported. NOT a full v2.4 engine nor a validated tariff."""
import json, random, collections, math
from dataclasses import replace
from pathlib import Path
import originless_chain_test_v2_1 as chain
import originless_modular_battle_v2 as mod
import originless_integrated as integ
import originless_sim as base
import originless_crossover2 as old
# Convert legacy fan-faction Attack profiles to the modular Ability schema.
for _name,_spec in list(integ.S.items()):
    if any(not isinstance(_w,mod.Ability) for _w in _spec.weapons):
        integ.S[_name]=replace(_spec,weapons=tuple(_w if isinstance(_w,mod.Ability) else mod.Ability(**vars(_w)) for _w in _spec.weapons))
P=Path(__file__).parent
# Unit specs: HP, movement inches, accuracy, defense, damage, range, reaction, regen, weapons.
def add(name,hp,mov,acc,defense,dmg,ran,*,weapons=None,resolve=2,scale=2,hero=False,heal=0,regen=0,parry=0,block=0,counter=0,dodge=0,extra=0,combo=0,single=(),suppress=()):
    base.profiles[name]=base.P(name,hp=hp,mov=mov,a=acc,d=defense,dmg=dmg,rng=ran,
        regen=regen,parry=parry,block=block,counter=counter,dodge=dodge,extra=extra)
    ws=weapons or (mod.Ability("grown strike",acc,dmg,ran),)
    integ.S[name]=integ.Spec(tuple(ws),resolve=resolve,scale=scale,hero=hero,heal=heal,
        single=single,suppress=suppress)
    chain.COMBO[name]=combo
add("Veil Levy",12,9,2,1,2,0,resolve=2,
    weapons=(mod.Ability("cultivated spear",2,2,0),))
add("Veil Spinecaster",6,9,3,1,2,18,resolve=2,
    weapons=(mod.Ability("spine projector",3,2,18),mod.Ability("bone knife",2,1,0)))
add("Veil Graft Tender",12,9,2,2,1,12,resolve=3,heal=3,
    weapons=(mod.Ability("spore dart",2,1,12),))
add("Veil Ribguard",24,6,3,3,3,0,resolve=3,regen=2,block=1,counter=1,
    weapons=(mod.Ability("split-bone cleaver",3,3,0),))
add("Veil Siege Husk",60,6,3,4,4,36,resolve=4,scale=4,regen=2,
    weapons=(mod.Ability("pressure lance",3,4,36,3,piercing=2,uses=3,area=3,pool="siege"),
             mod.Ability("osteal thorn",3,2,12)),single=("pressure lance",))
add("Veil Bulwark Husk",72,6,2,5,3,0,resolve=4,scale=4,regen=6,block=2,counter=1,
    weapons=(mod.Ability("crushing limb",2,3,0,2),
             mod.Ability("defensive barbs",2,2,12)),combo=0)
# Proxy point values use base b.P costs and explicitly add non-P abilities.
# Fan lore versions use the profile costs previously published, not exact v2.4 recomputation.
veils=list(n for n in base.profiles if n.startswith("Veil "))
proxy={n:replace(base.profiles[n],rng=(18 if base.profiles[n].rng==12 else 24 if base.profiles[n].rng==36 else base.profiles[n].rng)).cost()+(2 if n=="Veil Graft Tender" else 0)
       + (10 if n=="Veil Siege Husk" else 0) + (4 if n=="Veil Bulwark Husk" else 0) for n in veils}
proxy["Veil Siege Husk"]+=9  # area/range/limited burst interaction unvalidated
# Preserve unit cards for audit.
cards={n:{"body":vars(base.profiles[n]),"weapons":[vars(w) for w in integ.S[n].weapons],
          "resolve":integ.S[n].resolve,"scale":integ.S[n].scale,"heal":integ.S[n].heal,
          "single":integ.S[n].single,"proxy_cost":proxy[n]} for n in veils}
for n in veils:print("VEIL",n,proxy[n],flush=True)
# Use old converted-faction exemplars for a wide roster; canonical benchmark separately.
all_rosters=dict(old.armies)
# Armies with closest possible proxy points to each Veil force, without fractional models.
def fit(roster,target):
    unitcost={name:old.cost(name) for name in set(roster)}
    # optimize integer bounded subset of available list, prefer preserving roster diversity
    scores={0:[]}
    for name in roster:
        for amount,used in list(scores.items())[::-1]:
            k=amount+unitcost[name]
            if k>target+15:continue
            proposal=used+[name]
            if k not in scores or len(set(proposal))>len(set(scores[k])):
                scores[k]=proposal
    k=min(scores,key=lambda x:(abs(x-target),-len(set(scores[x]))))
    return scores[k],k
# veils have separate roles, not all massed identical. Patrol and mixed cadres each compared.
variants={
 "Veil starter": ["Veil Levy"]*3+["Veil Spinecaster"]*2+["Veil Graft Tender"]+["Veil Ribguard"],
 "Veil combined": ["Veil Levy"]*2+["Veil Spinecaster"]*2+["Veil Graft Tender"]+["Veil Siege Husk"],
 "Veil defense": ["Veil Levy"]*2+["Veil Spinecaster"]+["Veil Graft Tender"]+["Veil Bulwark Husk"]
}
# single-monster matchups also stress unit rating in terms of opponent army budget.
groups=["40K","Trek","WoW","Moon","Gundam","Claymore","Naruto","Pokemon"]
# Old roster keys may differ in capitalization.
def resolve_label(label):
 for k in all_rosters:
    if k.lower().replace(" ","")==label.lower().replace(" ",""):return k
 raise KeyError((label,list(all_rosters)))
def play(left,right,mode,seed):
  g=chain.Game(left,right,mode,seed,trigger="targeted",partners=1)
  winner,rd=g.run()
  return winner,rd,g.stat
def trial(a,b,mode,n=80):
  tally=[0,0,0]; stats=collections.Counter();dur=0
  for i in range(n):
    flip=i%2
    left,right=(b,a) if flip else (a,b)
    win,rd,st=play(left,right,mode,1202026+i//2)
    if win==2:tally[2]+=1
    else:tally[1-win if flip else win]+=1
    dur+=rd; stats.update(st)
  return {"wins_a":tally[0],"wins_b":tally[1],"draws":tally[2],
     "average_rounds":round(dur/n,2),
     "attacks":stats.get("attacks",0),"hp_removed":stats.get("hp_removed",0),
     "area_attacks":stats.get("area_attacks",0),"regen":stats.get("regen",0),
     "counter":stats.get("counter",0),"heal":stats.get("heals",0)}
checks={"single_accuracy":mod.verify(),"chain":chain.checks()}
results=[]
for label,a in variants.items():
 target=sum(proxy[n] for n in a)
 for faction in groups:
  key=resolve_label(faction)
  b,bcost=fit(all_rosters[key],target)
  for mode in ("open_group","strategic_group"):
   r=trial(a,b,mode)
   results.append(dict(veil=label,veil_points=target,opponent=faction,opponent_points=bcost,
        roster_a=a,roster_b=b,mode=mode,n=80,**r))
  print(label,faction,target,bcost,[q["wins_a"] for q in results[-2:]],flush=True)
out={"version":"Veil v0.1, v2.1 executable engine with v2.4 intent, incomplete rules",
 "verification":checks,"cards":cards,"rosters":variants,"trials":len(results)*80,
 "results":results,"limitations":[
 "Pricing proxy not validated v2.4 1-10 elementary tariff or unlimited charge scaling.",
 "Known spatial/AI limitations; no full capture, boarding, naval, War subsystem simulation.",
 "Passive regeneration/active healing and defensive reactions approximated by v2 engine.",
 "Siege area leech and cover optional; Bulwark adjacency shields NOT implemented.",
 "Fan opponents are older crossover conversion rosters, not canon-power absolute benchmarks.",
 "Results are conditional on 10x6 legacy arena and turn cap; compare modes separately."]}
(P/"veil_v01_results.json").write_text(json.dumps(out,indent=2))
(P/"veil_v01_cards.json").write_text(json.dumps(cards,indent=2))
print("FINAL",len(results),sum(x["wins_a"] for x in results),sum(x["wins_b"] for x in results),sum(x["draws"] for x in results),flush=True)
