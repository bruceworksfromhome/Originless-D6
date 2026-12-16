"""Borg Control and shared adaptation regression with the spatial fidelity engine."""
import json
from pathlib import Path
import originless_doctrine_spatial_v05 as x
p=Path(__file__).parent
g=x.Game(['Starfleet security'],['Borg initial','Borg adapted'],'open_group',7)
off,b1,b2=g.u
off.pos=(1,1,0);b1.pos=(2,1,0);b2.pos=(3,1,0)
b1.hp=b2.hp=30
g.accuracy=lambda:(5,5);g.roll=lambda:1
w=off.spec.weapons[0]
g.hit(off,w,b1);g.hit(off,w,b1)
assert g.hive_learning[b1.s]['phaser-A']==2
assert g.defense(off,w,b2)==5
g.retune(off)
assert g.defense(off,w,b2)==2
g2=x.Game(['Borg initial'],['Worf TNG'],'open_group',2,capture_protocol=True)
borg,worf=g2.u;borg.pos=(1,1,0);worf.pos=(2,1,0)
g2.accuracy=lambda:(6,6);g2.roll=lambda:1
g2.acted_this_round.add(worf)
g2.hit(borg,borg.spec.weapons[0],worf)
assert worf.s==1 and worf.hp==12
g2.hit(borg,borg.spec.weapons[0],worf)
assert worf.s==0 and worf.hp==12 and worf in g2.acted_this_round
assert g2.stat['assimilation_control']==1 and worf.hp==12  # Counter may damage the Borg; Control contact does not damage the target.
# Ensure policy does lead to conversions in a combat simulation with stronger targets.
combat=x.trials(['Borg initial']*2,['Worf TNG'],'open_group',120,capture_protocol=True)
assert combat['conversions']>0
# Hard regression: test 37 audited combat roles are completely enumerated.
assert len(x.DOCTRINES)==37
out={'hive_shares_learned_frequency':'PASS',
     'retune_bypasses_all_linked_drones':'PASS',
     'nonlethal_control_is_alternative_to_damage':'PASS',
     'no_extra_activation_on_conversion':'PASS',
     'capture_protocol_live_120':combat,
     'control_transformation_into_borg_appearance':'NOT IMPLEMENTED',
     'capture_battle_win_rate_is_not_fidelity_or_point_balance':True}
(p/'originless_borg_control_v05_results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
