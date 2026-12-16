# Veil — provisional stat cards and first simulation, 16 December 2026
NOT approved canon mechanics, pricing or finished collector product cards. First Veil original faction prototypes. Six designs from agreed visual evolution; cloth player-customizable, membranes increase as complexity/power. Weapons grown, replaceable or integrated. 75mm collector concept scale; tabletop scale not necessarily identical.

## Provisional units
| Name | Role | HP | MOV | DEF | RES | Weapons | Reactions/traits | Internal cost proxy |
|---|---|---:|---:|---:|---:|---|---|---:|
| Veil Levy | Basic light melee | 12 | 9 | +1 | +2 | Cultivated spear ACC+2 / DMG+2 / contact | None; no membrane or minimal | 14 |
| Veil Spinecaster | Basic ranged | 6 | 9 | +1 | +2 | Spine projector ACC+3 / DMG+2 / 18in; bone knife ACC+2 / DMG+1 / contact | None; no membrane or minimal | 21 |
| Veil Graft Tender | Combat medic | 12 | 9 | +2 | +3 | Spore dart ACC+2 / DMG+1 / 12in | Heal 3 HP to damaged adjacent/within 6in ally, one action, unlimited in current test; cost proxy inadequate | 23 |
| Veil Ribguard | Heavy combatant | 24 | 6 | +3 | +3 | Split-bone cleaver ACC+3 / DMG+3 / contact | Passive regeneration 2 HP per round; Block 1 and Counter 1 per round; modest membrane | 36 |
| Veil Siege Husk | Living siege organism / Choir amalgamation | 60 | 6 | +4 | +4 | Pressure lance ACC+3 / DMG+4 / 36in / x3 / 3in area / Piercing2 / 3 battle uses / Single Fire; osteal thorn ACC+3 / DMG+2 /12in | Regeneration 2 HP per round; extensive functional membranes | 77 |
| Veil Bulwark Husk | Mobile living barrier / Choir amalgamation | 72 | 6 | +5 | +4 | Crushing limb ACC+2 / DMG+3 / contact / x2; defensive barbs ACC+2 / DMG+2 /12in | Regeneration 6 HP/round; Block twice, Counter once / round; functional membrane shields (allied protection conceptual only) | 76 |

Important: Costs are UNVALIDATED legacy-engine proxies, not the approved 1–10 builder cost system. The engine cost method supports only limited range values and does not fully charge every modular feature. The Siege and Bulwark cards also need a full deconstruction and separate point audit. No direct Alliance/Husk membrane bonus; appearance is not a substitute for purchased abilities. The Bulwark's squad-protection concept has not been implemented.

## Three provisional test rosters
- Veil starter: 3 Levy, 2 Spinecaster, 1 Graft Tender, 1 Ribguard = 143 proxy points.
- Veil combined: 2 Levy, 2 Spinecaster, 1 Graft Tender, 1 Siege Husk = 170 proxy points.
- Veil defense: 2 Levy, 1 Spinecaster, 1 Graft Tender, 1 Bulwark Husk = 148 proxy points.

## First run methodology and limitations
Execute 'veil_v01_sim.py' from this folder with PYTHONPATH pointing to the v2.2 engine directory on Erza. 8 fan factions (40K, Trek, WoW, Moon, Gundam, Claymore, Naruto, Pokemon); each Veil roster vs each opponent, open and strategic group maps, 80 trials per matchup. 48 cells, 3,840 combats. Alternating initial sides and shared paired seeds. Six-round 10x6 legacy board. All 17 deterministic mechanical checks passed. **This is a v2.1 executable engine with some v2.4-compatible rules; there is no validated complete v2.4 engine.** Opponent profiles are converted old faction representations, not full later canonical profiles. Fan budgets are ~130–138 vs Veil's 143/170/148; unequal budget and missing abilities prevent honest balance claims. Same-result many draws, often stall/no full elimination. No captured asset simulation, no boarding, no fleet, no 4+ stack pricing. No real human session. Siege has area attack; see possible area/AI/targeting distortions. Bulwark's allied protection is not operational.

## Result summary (Win / loss / draw across 1280 trials each)
- Starter: 483 / 598 / 199, 37.7% / 46.7% / 15.5%.
- Combined: 883 / 145 / 252, 69.0% / 11.3% / 19.7%, BUT 170-vs-130 to 138 cost disadvantage for opponents, area attack.
- Defense: 311 / 288 / 681, 24.3% / 22.5% / 53.2%, largely unresolved/stalling due short-ranged, slow pressure. A drawn-out defense test cannot be interpreted as balanced.

### Starter vs each faction (80 open + 80 strategic)
| Opponent | Open W/L/D | Strategic W/L/D |
|---|---|---|
| 40K | 4/61/15 | 34/42/4 |
| Trek | 43/21/16 | 62/15/3 |
| WoW | 28/13/39 | 51/26/3 |
| Moon | 9/66/5 | 44/33/3 |
| Gundam | 1/62/17 | 24/53/3 |
| Claymore | 6/35/39 | 44/30/6 |
| Naruto | 14/41/25 | 42/35/3 |
| Pokemon | 29/39/12 | 48/26/6 |

## Conclusions
- Basic Veil need specialist coverage for strongly armored enemies and possibly improved access to targets in open terrain. Do not grant all Veil a generic antiarmor bonus.
- Huge shift between open and strategic maps implies mobility, chokepoints or cover/objective interaction sensitivity, not only faction points.
- Siege multi-target burst may be undervalued by proxy; avoid adopting its 77-point price. Investigate area scaling, limited use, and frontloaded fire.
- Bulwark requires tested protective mechanics/mission-scoring before it can be priced or judged as intended; its very high draws currently indicate stalling and incomplete role model.
- Follow-up tests must normalize internal and printed costs with actual expanded construction model, use 4+ repeated charges, match opponent points closely, run in-universe canon reference profiles, isolate unit interactions, improve War formation navigation and implement captured assets.
