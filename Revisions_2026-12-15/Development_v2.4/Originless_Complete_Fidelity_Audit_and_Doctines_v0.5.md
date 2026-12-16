# Originless v0.5 — Full-unit fidelity audit and doctrine correction
Date 16 December 2026.

## Decision & scope
Twelve effects are in use: Damage, Recovery, Protection, Redirection, Movement, Modification, Restriction, Creation, Perception, Persistence, Control, Purification. **No generic resource tracking.** The existing limited-use permissions remain where specified by printed abilities. Construction tariffs are unchanged; nothing certified as equal-point balance.

A role-based tactical engine was implemented separately in originless_doctrine_spatial_v05.py (source legacy v2.0 spatial combat, not a replacement of original historical v2.2 scripts). It covers all 31 versioned canonical reference profiles and six draft original Veil cards: 37 total, 37 basic engine smoke tests passed. Results are archived in originless_doctrine_spatial_v05_results.json; full 37-character matrix is Originless_All_37_Fidelity_Audit_v0.5.md.

## Source-to-mechanics fidelity gate
F0 freeze source version, F1 12-root construction, F2 isolated test of individual signature effect, F3 integrated spatial interactions, F4 scenario/source qualitative expectation and action behavior validated. 37 passing smoke tests is engine executability, NOT 37 F4-certified units; currently **0 F4-certified**. Original source reference notes and pending abilities remain in effect, do not erase or silently certify them.

## Generic tactical doctrines now applied
ranged, assault, hybrid, artillery, skirmish, support, grapple, bulwark. Each of 37 references has exactly one doctrine mapping; doctrines are AI choice policies, not point-purchased character abilities. Melee-primary chooses route to reach, ranged-primary chooses available ranged attacks, support prioritizes healing, artillery prioritizes main destructive weapon. The present 10x6 grid and simplified line-of-sight may make doctrines behave differently than human play. Positioning tactics are not source feats.

## RX-78-2 versus two Zakus, 120 battles per condition
| Environment | Old W/L/D | Doctrine W/L/D |
|---|---|---|
| Open | 0/19/101 | 80/6/34 |
| Strategic | 13/65/42 | 88/3/29 |

No attack or HP or DEF values changed. Old ranged-only AI failed to use beam saber in open battles; doctrine aggressively closes. This is a material improvement in source fighting-style fidelity, but resulting 80/120 win rate is not an adopted canonical target and may reflect excessive melee preference; requires finer scene-oriented movement and opportunistic vulcan use.

## Other benchmark regressions, 120 per mode/AI
- Warcraft Grunt vs Footman open: old 102/17/1; doctrine 102/17/1. Strategic: old 59/59/2; doctrine 29/3/88, a new **stall/AI regression**. No fair balance claim.
- Naruto Neji vs Naruto open: old 106/14/0; doctrine 111/9/0, but Naruto clones/Neji Rotation and full ability lock still missing in spatial engine.
- Pokémon Pikachu rematch vs Raichu open: old 7/107/6; doctrine 4/116/0. Strategic: old 14/105/1; doctrine 11/108/1. **FAILED** fidelity; Agility, Quick Attack burst and symmetric electric resistance remain missing.
- Two Borg vs Starfleet officer open: old 92/28/0, doctrine 82/38/0; strategic old 64/53/3, doctrine 66/15/39. High stall and lack of actual assimilation are concerns.
- Veil Ribguard vs two Levy open: both 120/0/0; strategic old 57/63/0 vs doctrine 87/26/7. Terrain and tactical doctrine strong; not a point-matched force.

## Borg focused tests (originless_borg_control_v05.py)
1. Two Borg share learned phaser frequency after observations; if the attacker retunes, both lose same-frequency conditional +3 DEF. Verified.
2. Control has an alternative nonlethal grapple delivery; two successful contacts transfer command if alive. No free reactivation; target and HP preserved. Verified.
3. 120 paired live encounters (two Borg vs Worf): Borg W/L/D=12/108/0, **12 conversions**, 59 successful Control contacts, 69 phaser retunes, 843 movement events. These W/L/D values are a behavior probe, NOT a point-balanced or canon scene benchmark.
4. Missing: full assimilation progression / transformation of the victim's profile, named target capture eligibility / Resist, network signal reach/disruption, explicit Purification counterplay or reversibility, true boarding/asset Control. Prototype assumes 2 successful contact applications and includes no generic stock/mana.

## Eight groups of fidelity issues across 37 audited profiles
- **40K (4):** Terminator weapon-specific extra shot and deployment teleport; Leman Russ independent hull weapons and area/range/cover; infantry basics mostly representable.
- **Gundam (3):** beam-saber closing now in tactics; still requires accurate propulsion/space mobility and pilot-specific defensive actions; early Side 7 loadout fixed, later beam rifle separately.
- **Naruto (3):** clone creation and form transformation tested in isolated engine, but not full spatial command; Byakugan, Rotation and locks incomplete.
- **Star Trek (4):** collective adaptation, retune, and two-contact Control implemented; stun, assimilation and contest/control details incomplete.
- **Warcraft (5):** Grunt/Knight/Footman basics; Footman shield Defend, Arthas aura/Death Coil branch, Illidan Mana Burn (without mana system) and transformation absent.
- **Sailor Moon (4):** Moon Tiara baseline, Mercury concealment cloud, Mars talisman/area, Jadeite aircraft control missing in full battle; terrain and narrative victory critical.
- **Claymore (5):** basic regeneration/strikes; Quick Sword, Phantom Burst, partial-awakening actor identity, and fatigue missing.
- **Pokémon (3):** baseline Raichu dominance, but rematch fails. Missing Agility and electric resistance, Quick Attack approach in action geometry.
- **Veil (6 original):** basic Levy / Spinecaster attacks; Graft Tender purification and graft functions; Ribguard adaptive tissue hardening; Siege Husk actual biological cannon availability/subsystems; Bulwark aura active +1 DEF within 6 when alive, but incomplete LOS, printed removal/Counter support.

## Mandatory next F3/F4 improvements prior to price balance
1. Full 12-root event-state timing integrated with 3D movement and all defensive reactions, including Persistence and Purification.
2. Convert high-fidelity creation and transformation from isolated effects to actual individual movement/activation handling; preserve already-used activation and identity.
3. Finish no-resource Control and Purification interactions (including resistance/expiry) and Borg sustained assimilation/counters.
4. Fix stall handling in strategic terrain and role-based doctrine (Grunt/Footman). Preserve source-appropriate fallback attacks without suppressing main role.
5. Model rematch Pikachu speed/Quick Attack and source energy damage resistance; retest RX and all suite scenarios with 100+ seeded side-swapped runs.
6. Then run same-source fidelity events and only afterwards equal-internal-point pricing.
