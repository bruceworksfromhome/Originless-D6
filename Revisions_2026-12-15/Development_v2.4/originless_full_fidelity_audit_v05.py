"""Full 37-character fidelity inventory / smoke audit, unchanged construction prices.
Canonical reference source versions and pending properties from 31-profile registry.
Two extra principles: no generic resource pool; incomplete mechanics remain explicit."""
from pathlib import Path
import json,collections
import originless_doctrine_spatial_v05 as x
ROOT=Path(__file__).parent

# Intent framed from source reference text, NOT general alternate-universe canon.
DETAIL={
'Cadian':('Ranged ordinary infantry','lasgun and bayonet; no powered marine reactions','Damage'),
'Intercessor':('Mobile armored ranged warrior','bolt rifle with knife and reaction defenses','Damage, Protection'),
'Terminator':('Armored assault gunner','storm bolter independent extra shot; power fist; deployment-only teleport','Damage, Protection, Movement'),
'Leman Russ':('Armored fire-support vehicle','large-area battle cannon and independent suppressive hull weapon','Damage, Restriction, Protection'),
'Zaku II':('Trained mobile-suit gunner','machine gun primary, heat hawk close; terrain-dependent propulsion','Damage, Movement, Protection'),
'RX-78-2 early':('Inexperienced close-assault mobile-suit pilot','beam saber decisive; vulcans for opportunistic suppression; no beam rifle','Damage, Movement, Protection'),
'RX-78-2 later':('Skilled hybrid mobile-suit pilot','beam rifle, beam saber, evasive reactions','Damage, Movement, Protection'),
'Naruto finals':('Unpredictable close-range ninja','clones, substitution and conditional chakra surge','Creation, Redirection, Movement, Modification, Recovery, Protection'),
'Neji finals':('Precise defensive hand-to-hand specialist','Byakugan perception, Rotation reaction, 64 Palms ability lock','Damage, Perception, Protection, Restriction'),
'Naruto surge':('Alternate form of Naruto; not deployable separately','changes stats, removes lock and heals limited HP','Modification, Recovery, Purification'),
'Starfleet security':('Adjustable-phaser ranged officer','stun setting, retuning learned Borg frequency','Damage, Restriction, Modification'),
'Worf TNG':('Hybrid security commander','stronger unarmed/fighting, ranged phaser; learned-signature retuning','Damage, Restriction, Modification, Protection'),
'Borg initial':('Collective close-range assimilator','grapple; mark/convert living target through Control without automatic instantaneous conversion','Damage, Control, Modification, Perception, Protection'),
'Borg adapted':('Learned-signature resistant assimilator','collective shares adaptation by phaser signature; still vulnerable to retune','Perception, Protection, Modification, Control'),
'Footman':('Defensive infantry','sword, shield block, Prepare Defend stance slows speed','Damage, Protection, Modification'),
'Grunt':('Stronger melee infantry','powerful axe and counter reactions','Damage, Protection'),
'Knight':('Mobile armored melee cavalry','high speed and stronger endurance, shield block','Damage, Movement, Protection'),
'Arthas pre-merger':('Death knight hybrid','Frostmourne; Death Coil damages living OR heals undead; aura and pact','Damage, Recovery, Modification, Protection'),
'Illidan finale':('Fast warglaive fighter','extra attacks, agility; Mana Burn disrupts abilities without mana economy; form proposal','Damage, Restriction, Modification, Protection'),
'Moon early':('Early ranged Guardian','Tiara, evasion; no late-era purification','Damage, Protection'),
'Mercury early':('Pure support / concealment','Shabon Spray blocks LOS; deliberately no damaging attack','Perception, Restriction, Creation'),
'Mars early':('Ranged fire and binding Guardian','Fire Soul area; Akuryo Taisan non-damage lock','Damage, Restriction, Purification'),
'Jadeite':('Ranged antagonist/airfield manipulation','energy attack; scene-limited aircraft environmental control','Damage, Control, Movement'),
'Yoma ordinary':('Regenerating melee predator','claws and regeneration','Damage, Recovery'),
'Clare Pieta':('Mobile melee warrior','Quick Sword extra shots; recovery; conditional partial awakening','Damage, Recovery, Modification, Protection'),
'Miria Pieta':('Burst-speed melee warrior','Phantom acceleration and fatigue, evasion','Damage, Movement, Modification, Restriction'),
'Rigaldo':('Overwhelming multi-attack awakened predator','claws + two purchased extra attacks + regeneration','Damage, Recovery, Protection'),
'Clare partial':('Conditional alternate form of Clare','increased MOV/ACC/DMG with same identity and risk','Modification, Damage, Recovery'),
'Pikachu first':('Agile but inexperienced ranged fighter','Thunder Shock, weaker than Raichu in first encounter','Damage, Protection'),
'Pikachu rematch':('Speed-focused close/ranged fighter','Agility/Quick Attack must improve reach and evasion','Damage, Movement, Modification, Protection'),
'Raichu Surge':('Powerful electric ranged duelist','Thunderbolt, electric resistance and displacement','Damage, Protection, Movement'),
'Veil Levy':('Human-like baseline infantry','detachable cultivated spear; near-zero membranes','Damage, Creation'),
'Veil Spinecaster':('Biological ranged infantry','detachable/grown projection organ, not a conventional gun','Damage, Creation, Modification'),
'Veil Graft Tender':('Biological combat medic','repair, graft alteration, Purification of unwanted effects','Recovery, Modification, Purification'),
'Veil Ribguard':('Flesh-reforming heavy assault','enhanced strut protection, local membrane, regeneration','Damage, Protection, Recovery, Modification'),
'Veil Siege Husk':('Choir artillery organism','integrated pressure weapon; living subsystems, costly AoE','Damage, Creation, Restriction'),
'Veil Bulwark Husk':('Choir allied-protection organism','living cover that vanishes if body defeated; regeneration','Protection, Recovery, Modification')
}
assert set(DETAIL)==set(x.DOCTRINES) and len(DETAIL)==37
TWELVE={'damage','recovery','protection','redirection','movement','modification','restriction','creation','perception','persistence','control','purification'}
ROOTS={'damage','recovery','protection','redirection','movement','modification','restriction','creation','perception','persistence','control','purification'}
# Name -> a list of currently operational capabilities in the spatial experiment; avoid claiming full source fidelity.
implemented={
 'Cadian':'basic attack/LOS/movement','Intercessor':'basic attacks, existing Dodge/Parry/Counter','Terminator':'basic weapons, Block and Counter; extra shot missing',
 'Leman Russ':'cannon area and suppression partially modeled; hull autonomy missing',
 'Zaku II':'ranged weapon doctrine, heat hawk available','RX-78-2 early':'melee-primary pursuit and beam saber use',
 'RX-78-2 later':'hybrid assault primary; advanced reactions in legacy engine',
 'Naruto finals':'substitution legacy, but clones and surge not integrated',
 'Neji finals':'ability lock legacy, Rotation and Byakugan missing',
 'Naruto surge':'separate reference profile but integration as state missing',
 'Starfleet security':'phaser adaptation countermeasure and retune in-battle, stun missing',
 'Worf TNG':'phaser retune and baseline melee/ranged, stun missing',
 'Borg initial':'melee grapple, two-contact Control and shared signature learning',
 'Borg adapted':'conditional +3 DEF for learned hive signature, Control; source proof incomplete',
 'Footman':'shield Block; Defend toggle missing',
 'Grunt':'counter and assault doctrine','Knight':'melee doctrine and Block',
 'Arthas pre-merger':'Frostmourne; Death Coil healing polarity not in spatial combat',
 'Illidan finale':'warglaives, extra attack partly; Mana Burn and form missing',
 'Moon early':'Tiara and Dodge','Mercury early':'support role, but concealment cloud entirely missing',
 'Mars early':'Fire Soul area partial; talisman lock missing',
 'Jadeite':'ranged energy; aircraft control missing',
 'Yoma ordinary':'passive regeneration and claws','Clare Pieta':'base blade, heal; extra Quick Sword missing',
 'Miria Pieta':'fast melee; Phantom fatigue missing',
 'Rigaldo':'claws and regenerative body, extra-attack engine partial',
 'Clare partial':'standalone reference but state transformation missing',
 'Pikachu first':'Thunder Shock and Dodge; electric resistance missing',
 'Pikachu rematch':'Quick Attack pursuit policy, but Agility and electric resistance missing',
 'Raichu Surge':'Thunderbolt + push modeled; electric resistance missing',
 'Veil Levy':'basic cultivated spear only',
 'Veil Spinecaster':'ranged spine attack; projectile organ semantics missing',
 'Veil Graft Tender':'healing through existing heal stat; purification not integrated',
 'Veil Ribguard':'cleaver, Block, Counter, passive regeneration',
 'Veil Siege Husk':'limited-use area pressure lance; subsystem behavior missing',
 'Veil Bulwark Husk':'conditional live +1 DEF aura within 6in, passive regeneration'
}
rows=[]
for name in x.DOCTRINES:
 roletext,signature,roottext=DETAIL[name]
 assert set(map(str.strip,roottext.lower().split(',')))<=TWELVE
 if name in x.can.REG:
  _,spec,pending=x.can.REG[name]
  recorded=list(pending)
 else:recorded=['Complete printed original lore ability definition, gameplay and finite-use certification']
 # Smoke: engine creation and one round vs Cadian, same source stats; no scripted victory.
 try:
  foe='Cadian' if name!='Cadian' else 'Grunt'
  g=x.Game([name],[foe],'open_group',142600,doctrine=True)
  win,rounds=g.run()
  assert win in (0,1,2) and 1<=rounds<=6
  smoke='PASS'
 except Exception as exc:
  smoke='FAIL '+type(exc).__name__+': '+str(exc)[:100]
 # F3 is only a mechanical smoke grade; all source fidelity blocked until full source version benchmark.
 signature_integrated=(name in ('RX-78-2 early','Borg initial','Borg adapted','Starfleet security','Worf TNG','Veil Bulwark Husk'))
 rows.append({'name':name,'source':'Canonical fan compatibility' if name in x.can.REG else 'Veil original concept',
  'role':roletext,'doctrine':x.DOCTRINES[name],'fidelity_requirements':signature,
  'effect_roots':[t.strip() for t in roottext.lower().split(',')],
  'spatial_behaviors':implemented[name], 'open_gaps':recorded,
  'spatial_smoke':smoke,'isolated_signature_integration':signature_integrated,
  'fidelity_level':'F3_partial' if signature_integrated else 'F1_F2_partial',
  'full_source_benchmark_F4':'NOT CERTIFIED'})
assert len(rows)==37
bygroup=collections.Counter('canonical' if r['source'].startswith('Canonical') else 'Veil' for r in rows)
report={'audit':'all 37 unit concepts; twelve roots; fidelity first','unit_count':37,'groups':dict(bygroup),
 'doctrine_roles':dict(collections.Counter(x.DOCTRINES.values())),
 'spatial_smoke_passes':sum(r['spatial_smoke']=='PASS' for r in rows),
 'spatial_smoke_failures':[r for r in rows if r['spatial_smoke']!='PASS'],
 'rows':rows,'no_generic_resource_economy':True,'full_source_fidelity_verified':0,
 'grading':'F0 source version, F1 12-effect composition, F2 isolated, F3 spatial, F4 source-scene fidelity. Smoke pass != F4'}
(ROOT/'originless_full_fidelity_audit_v05_results.json').write_text(json.dumps(report,indent=2))
with (ROOT/'Originless_All_37_Fidelity_Audit_v0.5.md').open('w',encoding='utf-8') as f:
 f.write('# Originless — Full 37-unit fidelity audit v0.5\n\n')
 f.write('Source: 31 canonical reference profiles, specific versions and weapons per existing source catalog; six Veil original draft cards. No generic resource tracking. 12 roots. Point-cost calibration deferred.\n\n')
 f.write('The following is a unit-by-unit development audit, not an assertion that every source character is accurate. Smoke tests are basic executable validity only. F4 requires source-scene testing.\n\n')
 f.write('| Character | Combat doctrine | Key authentic role and effect roots | Implemented / missing | Smoke |\n|---|---|---|---|---|\n')
 for r in rows:
  f.write('| '+r['name']+' | '+r['doctrine']+' | '+r['fidelity_requirements']+' ('+', '.join(r['effect_roots'])+') | '+r['spatial_behaviors']+'; **pending:** '+(', '.join(r['open_gaps']))+' | '+r['spatial_smoke']+' |\n')
 f.write('\n## Gates\nF0 source/version, F1 effect decomposition, F2 isolated mechanics, F3 spatial interactions, F4 source benchmark. None of these rows yet has F4 certification.\n')
 f.write('\n## Critical fidelity failures remaining\nPokemon Pikachu rematch Agility/Quick Attack and electric resistance; Mercury concealment; Naruto clones/real transformation; Neji Rotation/Byakugan; Borg fully faithful assimilation vs instant control and hive networking conditions; independent vehicle weapons; Arthas polarity; Veil Graft Tender Purification; actual Veil Husk ally protection movement and line of sight.\n')
 f.write('\n## Combat role caveat\nUnit role doctrines govern AI choice. They cost no points but may swing outcomes; tactics are not stats or ability purchases. Cannot use automated win rates to set points until policy and scenario are validated.\n')
print('TOTAL',len(rows),'SMOKE',report['spatial_smoke_passes'],'FAILED',len(report['spatial_smoke_failures']),flush=True)
print('FAILURES',[(r['name'],r['spatial_smoke']) for r in report['spatial_smoke_failures']],flush=True)
