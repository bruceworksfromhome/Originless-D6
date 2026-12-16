# Originless — 12-effect unit fidelity repair report v0.4
Date: 16 December 2026. Fidelities are provisional. No point balance conclusions authorized.

## Primary decisions held constant
Twelve fundamental effects including newly added Persistence, Control and Purification. No universal resource pools; existing purchased charges and action counts remain. No modified stat cap, dice, HP table, mode limit or source-specific card stat in this experiment. Profile source version and loadout are frozen in Development_v2.2/Originless_Canonical_Profiles_Combined.md and originless_canonical_registry.json.

## Effect-state engine verified
Executable: originless_fidelity_v04.py; data: originless_fidelity_v04_results.json.
All seven deterministic checks PASS:
1. Borg same-frequency adaptation only after observing eligible attacks; changing signature bypasses adaptation.
2. Purification suppresses passive regeneration for stated number of rounds, then source regenerates.
3. Damage + Persistence creates repeated poison ticks that can be removed by Purification before next tick.
4. Temporary Control transfers owner, restores previous owner at expiry without duplicated actor and without immediate free activation.
5. Creation generates 1HP Naruto clones with no same-round free action; conditional transformation preserves actor identity and does not heal full new HP.
6. Veil Bulwark distributes protection to allies, ending when source is destroyed.
7. Perception/Restriction concealment prevents attack and can be purged.

Attack sample: 4 conditions x1,000 = 4,000 single-attack sample events. Phaser chance to hit versus an unadapted Borg: 65.1%; after same frequency learned: 15.0%; after retune: 65.1%. All results from event module, NOT spatial battles. Natural six accuracy auto-hits passive Defense, not Dodge/Parry, and exploding damage uses separate dice. **Remaining**: fully spatial exposure, timing, Dodge/Parry/Block, trigger stacking, action scheduler and source certification.

## Full-weapon targeting fidelity flaw discovered
Executable: originless_fidelity_tactics_probe_v04.py; results JSON.
Early RX-78-2 (Side 7, no beam rifle) vs TWO Zaku II, 240 seeded and side-swapped engagements per environment per policy, four cells = 960 bouts. Stats and abilities not altered.

| Mode | Policy | RX wins | Zaku wins | Draw | Beam saber attacks | Vulcan attacks |
|---|---|---:|---:|---:|---:|---:|
| Open | Old best-ranged attack AI | 0 | 35 | 205 | 0 | 2,016 |
| Open | Melee-priority close assault | 98 | 131 | 11 | 1,024 | 0 |
| Strategic | Old best-ranged attack AI | 23 | 143 | 74 | 115 | 1,655 |
| Strategic | Melee-priority close assault | 85 | 152 | 3 | 997 | 0 |

Diagnosis: old AI repeated weak ranged Vulcans and seldom reached the dramatic melee identity of the source. No amount of point balancing could fix a physically correct saber card that is never used. Close-assault proof-of-concept overcorrects, using NO vulcans. **Do not adopt this as final tactical policy.** Next: generalized combat doctrine field on a finished card, select role-driven attack preference (advance toward main weapon while still firing vulcans opportunistically), valid opportunity reactions and staggered cover, then retest the event with scene-specific terrain and conditions. Avoid scripted RX victory; the episode shows a *feasible* victory against two Zakus.

## 31 canonical reference profiles plus 6 Veil designs
For every profile, source/version/gear and root-effect decomposition are in Originless_Fidelity_Repair_Matrix_v0.4.md. Mechanics implemented isolated are NOT fully integrated into reference profile spatial battle. The register did not remove old pending flags.

## Development gate
F0 version/source fixed; F1 twelve-effect decomposition; F2 isolated behavior; F3 spatial/action/reaction integration; F4 canonical scene plausibility benchmark. F4 before source-versus-source crossover or numerical tariffs. No source-unit yet certified F4 by these tests.

## Next repair order
1. Core spatial engine injects twelve-root effect-state resolver between existing action declaration and damage resolution; purge/control statuses enforce actual activation ledger.
2. Add combat doctrine or purpose to unit cards: strong close-combatants advance rather than spam low-damage ranged secondary (Gundam shows severity); maintain appropriate ranged opportunistic attacks.
3. Run paired in-universe verification (Naruto clones/Neji; Pokémon speed/Quick Attack; Star Trek Borg adaptation/retune; Veil Graft Tender/Bulwark with purge).
4. Resolve explicit no-resource versions of Illidan Mana Burn/skill disruption, Veil fleshcraft, and source-specific non-damage objective hazards.
5. Only then decompose prices and run point-matched crossovers.
