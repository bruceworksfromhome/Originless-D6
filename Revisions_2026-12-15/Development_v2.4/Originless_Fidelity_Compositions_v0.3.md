# Originless — Fidelity components v0.3 / implementation notes
Date: 16 December 2026. Experimental development, not approved new fundamental mechanics.

## Architectural finding
Existing nine effects — Damage, Recovery, Protection, Redirection, Movement, Modification, Restriction, Creation, Perception — suffice to express all abilities implemented in the first component batch. No tenth core property proposed. Trigger, delivery, targeting, duration, charges and resolution order remain cross-cutting metadata. Engineering a general reusable condition interpreter and persistent state ledger is necessary to implement these across game modes, but that is an engine capability, not necessarily a new rule taught to players.

| Signature ability | Atomic properties | Trigger / use details | Test coverage |
|---|---|---|---|
| Borg adaptation | Perception+Modification+Protection | After 2 eligible energy hits, +3 DEF vs same frequency only (DEF cap 5); frequency retune action changes weapon signature | Deterministic + 2,400 sampled shots |
| Phaser retune | Modification | One Prepare action; new signature avoids learned conditional defense | Deterministic + sampled |
| Naruto Shadow Clones | Creation | One action; three 1 HP independent entities, no free instant actions, paid finite capacity | Deterministic |
| Naruto chakra surge | Modification+Recovery+Restriction removal | Once after HP threshold or lock; increase max HP to18, current +6 not full heal; forms share identity and charges | Deterministic |
| Neji Rotation | Protection+Movement | Test proxy automatic block consuming one charge; nuanced reaction and displacement unbalanced | Deterministic only |
| Pikachu Agility | Modification | Action changes one-round movement and defense-reaction capacity | Deterministic only |
| Mercury concealment | Perception+Restriction | Concealed target denies attack line of sight unless targeter has valid detection; area/duration still requires 3D map | Deterministic only |
| Death Coil | Damage OR Recovery | One cast chosen by target type (living/undead), shared charges; never both on same target | Deterministic |
| Veil Bulwark | Protection + Area delivery | Living Bulwark gives adjacent allied +1 DEF, within 6; drops when Bulwark defeated | Deterministic |
| Veil tissue hardening | Modification + Protection | Can alter defense conditionally, not yet represented in actual combat unit | Composition only |
| Veil Graft Tender | Recovery | Existing active heal; biological material cost/stocks unresolved | Composition + legacy action |
| Veil Siege Husk | Damage + Restriction | Finite uses, area delivery, living pressure mechanism as descriptive source; independently priced | Composition + legacy area test |

## Verified output
originless_fidelity_components_v03.py creates originless_fidelity_components_v03_results.json.
Seven functional deterministic assertions passed. Borg 4 conditions x600 shots: baseline hit 63.8%, adapted/unretuned hit 14%, adapted/retuned hit 63.8%. This is a 600-shot Monte Carlo sample for each condition, not a unique full battle.
Single D6 accuracy; exploding damage independent; natural-six chance included. Hero and skill point tariffs have NOT been validated. Ability effects are NOT yet wired into the full scene engine.

## Why previous battles are excluded from current certified balance
3,840 Veil-vs-older-crossover encounters: model identity/roles incomplete, unequal and incompatible proxy prices, legacy engine.
2,640 in-universe smoke encounters: identify failures and partial capabilities; do not substitute for full-feat source benchmarks.
31 canonical reference profiles: 19 blocked by meaningful missing signature capabilities, three partial; source/version evidence in Originless_Canonical_Profiles_Combined.md.

## Next implementation tasks within existing nine properties
1. Implement a standard reusable condition predicate and event timing schedule for triggers such as observing two phaser hits, a clone action, HP-threshold transformation, attack cancellation and conditional ranged protection.
2. Require typed source/target/ability tags and a persistent unique actor identity with charges and activation ledger. A model created in battle cannot add free activations; alternate forms do not count as newly purchased models.
3. Implement visibility and concealment as a geometry-aware Perception/Restriction effect; differentiate full obstruction vs cover vs target hidden.
4. Extend a temporary effect's start/end and aura suppression logic; status durations, power source and on-death cleanup.
5. Add reaction tests for Neji Rotation and armor counters and a defense-against-attack signature resistance trait; avoid automatic immunity unless explicitly priced.
6. Implement movement bursts (Quick Attack), charge-capped defensive reactions, functional cloning and transformations in the multi-unit battle simulator.
7. Implement multi-target area, allied defense auras and living weapon subsystem failure in the real spatial engine.
8. Re-test canonical source scene relations with 100+ paired seeds per case, including exact gear and environmental constraints, then price complete unit cards with uncapped charges.

## No-new-base-property finding
No demonstrated need for new root effect in this batch. If an ability later requires e.g. editing control of a unit, use existing Modification/Restriction plus an ownership state tag and explicit activation/point transfer rules. A new root effect is justified only if a concrete test cannot compose from nine effects without repeated special-case mechanics or large amounts of mandatory gameplay explanation.

## Caution on canonical fidelity
The simple baseline reference values (e.g. +3 DEF after two hits) are deliberately game translations, not source-canonical numbers. Tests establish mechanics, not an assertion that fictional combat is now perfectly recreated. Neji's guaranteed Rotation prevention is an intentionally over-simplified stress proxy; lore scene conditions and exact timing require further review. The actual cards are not approved for commercial production.
