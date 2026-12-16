"""Fidelity audit: model-vs-reference coverage plus in-universe smoke tests.
All original crossover property flags preserved; no claims that pending traits are working."""
import json, collections, itertools, sys
from pathlib import Path
import originless_modular_battle_v2 as m
import originless_chain_test_v2_1 as c
import originless_canonical_harness as canon
import originless_integrated as e
import originless_sim as b
ROOT=Path(__file__).parent
CANON=Path(canon.__file__).parent
raw=json.loads((CANON/'originless_canonical_registry.json').read_text())
assert len(raw)==31
# Fidelity issue severity selected by game-mechanical impact, not aesthetic importance.
# Treat a pending entry as a blocker when it can change a matchup result.
optional={'weapon-specific Extra Attack','deployment teleport','space propulsion',
          'Phantom burst fatigue','scene loadout verification','finale spell availability'}
critical_patterns=('clones','surge trigger','Rotation','Byakugan','adaptation',
 'assimilation','conditional DEF','Death Coil target polarity','Mana Burn',
 'Metamorphosis','Shabon Spray','Akuryo Taisan','electric resistance',
 'Agility','rapid approach','alternate form','weapon-specific extra attack',
 'aura','Death Pact','independent weapons','area','Defend toggle',
 'ability lock','aircraft control','stun','retune')
fidelity=[]
for name,ref in raw.items():
 pending=list(ref['pending'])
 blockers=[x for x in pending if any(t.lower() in x.lower() for t in critical_patterns)]
 warn=[x for x in pending if x not in blockers]
 if blockers:grade='blocked'
 elif warn:grade='partial'
 else:grade='baseline'
 fidelity.append({'name':name,'grade':grade,'blocking':blockers,'secondary':warn})
# The official documented baseline roster's status is not the old abstract faction list.
bygrade=collections.Counter(x['grade'] for x in fidelity)
# Verify machine-level mechanics using fixed seeds and side swaps; primary tests are expected qualitative comparisons.
scenarios=[
 ('40K Cadian vs Intercessor',['Intercessor'],['Cadian']),
 ('Warcraft Grunt vs Footman',['Grunt'],['Footman']),
 ('Warcraft Knight vs Footman',['Knight'],['Footman']),
 ('Gundam early RX-78-2 vs two Zaku',['RX-78-2 early'],['Zaku II','Zaku II']),
 ('Naruto Neji vs Naruto',['Neji finals'],['Naruto finals']),
 ('Pokemon first bout Raichu vs Pikachu',['Raichu Surge'],['Pikachu first']),
 ('Pokemon rematch Pikachu vs Raichu',['Pikachu rematch'],['Raichu Surge']),
 ('Claymore Rigaldo vs base Clare',['Rigaldo'],['Clare Pieta']),
 ('Trek phaser security vs initial Borg',['Starfleet security'],['Borg initial']),
 ('Trek phaser security vs adapted Borg',['Starfleet security'],['Borg adapted']),
 ('Sailor Moon early vs Jadeite',['Moon early','Mercury early','Mars early'],['Jadeite']),
]
# m.Game inherits AI and ignores many pending status effects, so this is behavioral smoke-only.
def fight(a,bb,mode,n=120):
 out=[0,0,0]; rounds=0;st=collections.Counter()
 for i in range(n):
  flip=i%2
  left,right=(bb,a) if flip else (a,bb)
  g=m.Game(left,right,mode,8202612+i//2)
  r,rd=g.run()
  if r==2:out[2]+=1
  else:out[r^int(flip)]+=1
  rounds+=rd;st.update(g.stat)
 return dict(a_wins=out[0],b_wins=out[1],draws=out[2],mean_rounds=round(rounds/n,2),
  attacks=st['attacks'],hits_critical=st['critical'],
  substitutions=st['substitution'],area_attacks=st['area_attacks'],
  other_status={k:v for k,v in st.items() if k in ('locks','leech_hp','push','heals')})
results=[]
for title,a,bb in scenarios:
 for mode in ('open_group','strategic_group'):
  stats=fight(a,bb,mode)
  results.append({'match':title,'mode':mode,'n':120,**stats})
 print(title,'open',results[-2]['a_wins'],results[-2]['b_wins'],results[-2]['draws'],
       'strategic',stats['a_wins'],stats['b_wins'],stats['draws'],flush=True)
veillimits={
 'Levy':'Simple spear and small skeletal cultivation represented; equipment replacement not simulated.',
 'Spinecaster':'Projector represented as ordinary ranged attack; ammunition production/biological switching not simulated.',
 'Graft Tender':'Active 3 HP healing available; tissue graft material/resupply and select different grafts missing.',
 'Ribguard':'Regeneration and melee reaction present; targeted tissue hardening or shedding forms missing.',
 'Siege Husk':'Area and limited cannon present; independently functioning biological subsystems, pressure cycles and function loss missing.',
 'Bulwark Husk':'HP/DEF/regeneration present; core ally protection and cover emanation missing: role invalid for power judgment.',
}
report={'audit':'Fidelity gate 0.1','canonical_profiles':len(raw),
 'grade_counts':dict(bygrade),'profile_audit':fidelity,'scenarios':results,
 'trials':len(results)*120,'veils':veillimits,
 'gates':{'can_analyze_raw_in_universe_duels':True,
          'can_claim_canonical_fidelity':False,
          'can_claim_cross_faction_point_balance':False,
          'can_claim_complete_v2_4_rules':False},
 'method':'Frozen 31 file-backed source-version profiles; tested 11 in-universe matchups at two modes x120 trials, side swapping and paired seeds. Legacy AI and partial v2.0 area/lock/leech. Qualitative smoke only.'}
(ROOT/'fidelity_gate_v01_results.json').write_text(json.dumps(report,indent=2))
print('TOTAL',report['trials'],'GRADES',dict(bygrade),'CHECKS',m.verify(),c.checks(),flush=True)
