# Originless — Missing Core Mechanics Audit after Persistence proposal
Date 16 December 2026. The baseline v2.4 codex defines nine adopted categories; Persistence is a user-proposed tenth, not yet tariff-certified or combat-engine-integrated.

## Strong candidates for new root categories
1. CONTROL / AGENCY: change who can issue orders, who may use a model's activation, whom a unit recognizes as ally/enemy, or who owns a device; test with possession, hacked vehicles, boarding, animal command, Neji-like mind attacks. Existing Modification + Restriction + ownership tag may suffice, but ownership transfer must not create extra activations, duplicated cards, free commands or charge refresh. If it cannot compose cleanly across faction abilities, consider formal eleventh category.
2. TRANSFER / EXCHANGE: move HP, stamina/energy, ammunition, conditions, parts, position or abilities between two distinct entities. Many instances compose from Damage + Recovery or Modification + Redirection + Movement, but source depletion, conservation and conditional value matching require a generic transfer transaction. Consider a root only if repeated combinations require exceptions.
3. NULLIFICATION / CANCELLATION: cancel an ability before it resolves, remove persistent effects or prevent future activations. Usually Protection + Restriction + Modification; interrupt timing and recursion handling are missing. Not a distinct root unless a clean counterspell cannot be composed.
4. TIME / CAUSALITY: defer, speed up, pause or repeat ticks/actions; Persistence + Modification + Restriction covers scheduled effects, but changing command order or earning extra actions requires explicit purchased capacities, cannot be merely a free modifier. Do not casually admit retroactive edits.

## Important missing operating primitives (NOT necessarily new fundamental effects)
A. Typed resources (HP, ammunition, energy, biological reserves, cooldowns, purchased uses), with independent storage, recovery and conservation across actor/vehicle/captured asset.
B. Effect ownership and source/target IDs; control, conditions, expiration on death/source destruction, forms and clones; no duplicated deployment.
C. Persistent and triggered effect lifecycle: apply, tick, expire, cleanse, refresh, independent source stacking and exact scheduling at start/end of activation/round; simultaneous triggered effects resolution queue, recursion guard.
D. Targeting and sensory permissions: stealth, concealment, blindness, tracking, mental vs physical eligibility, environmental obstruction; Perception needs usable objective information rules.
E. Resistance and immunity: physical material incompatibility, damage type tags, conditional defense, adaptation keyed to signature and retune; avoid universal free blanket immunity.
F. Creation accounting: independent actors consume purchased model/activation permissions; objects, cover, hazards, terrain alterations and deployed turrets consume material and lifecycle; corpses and created units have IDs.
G. State and form mutation: actor retains identity, charges, injuries and activation when changing form; body maxima and damage recalculated without free heal; size and operational space.
H. Area and chain targeting: snapshot affected objects, allied fire, re-targeting, bouncing projectiles, cascading effects and propagation across successive contacts.
I. Forced motion and interaction: grapple, restraint, push, pull, drag, throw, boarding and capture; collision/path constraints and no free movement beyond purchased effect.
J. Action scheduling: one/two standard actions, paid reaction and extra attack capacities, separate combo/counter/overwatch triggers, finite charges; cancellation/reaction windows.
K. Summoned/borrowed capability: copy and mimicry, stolen ability, learned attacks; paid access, scope, lifetime and new capacity accounting.
L. Objective and victory effects: control/infrastructure abilities change scoring and capture progress, not directly kill units; neutral asset fairness and activation ledger.
M. Environmental statuses: hazard fields, water, vacuum, fire spread, radiation, vacuum, light/visibility, oxygen, regeneration blocks; composed from property, area, Persistence, restriction and creation.

## Mechanic-by-mechanic example probes
- Veil biological repair infection: Recovery + Persistence + consumable biological resource; no new root.
- Veil adaptive armor: Perception + conditional Protection + Modification; no new root.
- Veil choir amalgamation: Creation + Modification + Control/owner ledger; potentially needs generic identity merge rule.
- Borg assimilation and ship boarding: Control plus Restriction/Modification and capture; strongest root candidate.
- Naruto substitution: Redirection + Movement + Protection + nonacting Creation; current composition sufficient.
- Warcraft mana burn: Damage/Restriction on a named energy resource + Modification of remaining stock; resource ledger needed.
- Pokemon status Burn/Poison/Paralysis: Persistence + Damage or Restriction; no additional root.
- Star Trek transporter and phaser stun: Movement / Restriction; verification of landing and unwilling target Resistance.
- Sailor Mercury's Shabon Spray: Perception + Restriction + area; LOS geometry and expiry missing.
- Gundam combined weapon systems: independently paid attacks + resource pools, collision and scale rules.
- Time stop: Restriction on target activations with duration and resistance; paid action denial can be extremely strong.
- Counterspell: conditional Protection + Modification removing a pending effect; reaction priority/availability ledger.

## Recommendation
Promote no more new root categories immediately. Prototype CONTROL and TRANSFER as effect compositions with an ownership transaction and conservation ledger. If either requires exceptions repeatedly and cannot fit in quick-start or card text, elevate that to root-effect status. Develop the trigger/target/identity/resource core before adding effect categories. Persistence should remain a design candidate until repeat, duration, stacking and tariff tests verify it is mechanically distinguishable from duration metadata and passive recurring Recovery.

## Design constraints to protect
No additional dice; single non-exploding D6 accuracy, separately exploding damage, capped positive modifiers +6, DEF +5, RES +6. Two actions per activation and existing 6/12 mode cadence. No universal builder cap, but each independent paid source/charge must cost. Play introduction stays one to two pages. Keep special rules on finished cards, with clear trigger, target, uses, payload, duration and removal.
