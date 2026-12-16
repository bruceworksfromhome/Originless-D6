# Originless — Veil / canonical fidelity gate, 16 December 2026

## Decision
Do not treat previous 3,840 Veil crossover encounters as certified balance evidence. Their opponents were earlier abstract faction rosters, the Veil got unverified point proxies, and key intended abilities are absent. Character **fidelity is a prerequisite for cross-universe balance**, not a value inferred from winning.

### Inspectable sources
- Originless_Canonical_Profiles_Combined.md and originless_canonical_registry.json (31 independently versioned fan benchmarks).
- originless_canonical_harness.py, originless_modular_battle_v2.py, originless_chain_test_v2_1.py, veil_v01_sim.py (actual executable behavior).
- fidelity_gate_v01.py, fidelity_gate_v01_results.json (fresh 2,640 source-anchored scenario simulations).
- Veil_Stat_Cards_and_Balance_v0.1.md (approved aesthetic direction vs provisional stat translations).

## Audit of reference coverage
31 documented canonical benchmark profiles; 19 marked **blocked** due to potentially outcome-changing pending mechanics; 3 **partial** with secondary gaps; 9 **baseline** lacking flagged outstanding features, NOT an endorsement of canonical accuracy. The original reference file explicitly documents pending behavior. Each representation must include a specific timeline/episode/arc, its actual loadout, physical and action conditions, and a frozen expected outcome range before simulations.

### New in-universe baseline smoke tests
120 side-swapped, paired-seed simulations per mode, 11 matchups x 2 environments = 2,640 encounters. Original v2.0 accuracy and v2.1 engine parts; **no v2.4 complete battle engine**. Wins listed for first named side; draw is neither victory nor defeat.

| Benchmark | Open W/L/D | Strategic W/L/D | Finding |
|---|---|---|---|
| 40K Intercessor vs Cadian | 120/0/0 | 118/1/1 | Sensible large qualitative power gap, no fidelity certification |
| Warcraft Grunt vs Footman | 104/16/0 | 60/60/0 | Huge context reversal: investigate terrain/AI, not points |
| Warcraft Knight vs Footman | 115/5/0 | 120/0/0 | Consistent stronger knight |
| Gundam early RX-78-2 vs TWO Zaku II | 0/19/101 | 12/65/43 | **Fails source episode expectation**; severe map/AI/size/range issue |
| Naruto Neji vs Naruto (base) | 107/13/0 | 109/11/0 | Neji favored in base kit as expected; clones and transformation missing |
| Pokemon first bout Raichu vs Pikachu | 111/5/4 | 100/19/1 | Raichu favored as intended |
| Pokemon rematch Pikachu vs Raichu | 5/111/4 | 17/103/0 | **Fails intended rematch improvement/feasible win**; ability timing, speed evasions missing |
| Claymore Rigaldo vs Clare base | 120/0/0 | 120/0/0 | Rigaldo substantially stronger; awakened forms not tested |
| Trek security vs Borg initial | 107/13/0 | 92/28/0 | Basic initial drone vulnerability plausible |
| Trek security vs Borg adapted | 107/13/0 | 92/28/0 | **Proves adaptation missing:** EXACT same outcome as initial, no signature-specific defense |
| Sailor Moon/Mercury/Mars early vs Jadeite | 49/52/19 | 59/59/2 | Close combat outcome meaningless without concealment, talismans and plane hazards |

Important: The Gundam source-expected outcome is a **feasible** RX victory, not compulsory 100%. In test at open map, RX never wins: likely pathfinding/range/terrain problem and early unarmed weapon-range asymmetry. Rematch failure is not evidence that electric creature should get arbitrary statistical boosts; requires Agility/Quick Attack and correctly framed action tactics. Borg adapted profile is a dormant placeholder (same effective defense as initial), so the identical outcomes are expected.

## Veil authenticity gate
1. Levy: low fleshcraft human, detachable grown spear. Existing stat behavior is plausible baseline; no special biological equipment replacement required in normal melee.
2. Spinecaster: biological projectile organ with capacity, ammunition, cycling / regrowth. Currently only generic 18-inch attack; decide biological recoil/rate and range before pricing.
3. Graft Tender: ordinary support practitioner, transferable organic grafts and healing. Current 3HP action always available; test meaningful selection and limitations (recovery costs should reflect application range and charges).
4. Ribguard: heavier skeletal growth, local membrane, defensive live-tissue reformation. Regen and Block present, but protection adaptation and shedding/reforming need explicit card actions.
5. Siege Husk: choir amalgamation grown into artillery. Its cannon needs legal offensive timing, internal pressure reservoir, limited bursts and living subsystems, not just inflated area damage. v0.1 proxy 77 not reliable.
6. Bulwark Husk: choir amalgamation / mobile defense. Its purpose is protecting nearby allies with physical tissue shields and living cover; presently **no allied protection**, so its current high draw rate measures the wrong unit.
7. Ship/interceptor: insufficiently designed; no card and no inclusion in simulation. Do not infer from other Husk data.

## Locked testing protocol
A. Character source identity and intended role. Declare what a standard non-combat specialist does, not only weapon/HP stats.
B. Ability inventory: list core nine effects, triggers/target/range/duration/charges/conditions. Mark engine support as FULL / PARTIAL / ABSENT.
C. Run deterministic unit tests for each signature behavior, including negatives and conservation of charges/HP/activation count. Only FULL abilities count as fidelity-ready.
D. Perform in-universe isolated scenarios with versions and terrain; use expected qualitative relationships from source before seeing results. Paired seeds, side swap and 100+ replicates, track objective outcomes and damage.
E. Recheck expense: newly decomposed v2.4 1–10 component pricing for complete ability, number of uses and every extra independent attack; no pricing legacy proxies as authoritative.
F. Run equal-cost and asymmetric canonical power crossovers; score objective wins, stalling and destructive wins separately. Fairness of points and lore authenticity are separate axes.
G. Test linked capture/boarding/naval only after their functional rules and control ledger are implemented.

## Work required before next balance pass
Highest-impact engine modules:
- Conditional protection and adaptation keyed to attack identity and retuning (Borg, Veil biological armor).
- On-card simultaneous effects / triggered transforms / attacks with availability (Naruto chakra surge and clones, Clare, Illidan).
- Non-damage utility, visibility, restrictions, ability lock and independent entities (Sailor Mercury, Neji, support factions).
- Flight/space movement and reach geometry; weapon-specific Extra Attack and vehicles with separate weapons (Gundam, 40K vehicles).
- Ally protection / area cover from one unit and role-based objectives (Veil Bulwark).
- Charge/cooldown and self-healing of living equipment, especially finite pressure-based artillery.
- Battle resolution: close-combat pursuit, objectives, stalling, six-round outcomes, valid 3D movement and formation handling.

## Playability integrity
Two-page introduction remains the target. None of these source-fidelity features need become global compulsory rules: they should be precomputed and printed on completed cards. A rich custom builder is not a justification for unfamiliar mandatory combat procedures. Preserve the adopted 1–2 page learning gate and uncapped character construction.
