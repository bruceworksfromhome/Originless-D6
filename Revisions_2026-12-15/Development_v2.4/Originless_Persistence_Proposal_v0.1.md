# Originless — Tenth fundamental effect candidate: Persistence
Date: 16 December 2026. User-proposed design expansion; provisional timing and pricing, not yet battle-engine certified.

## Definition
Persistence is a **root effect category** that schedules, sustains, transfers or reapplies another fully specified effect after the originating action has resolved. Persistence itself neither deals damage nor imposes a condition: it requires at least one payload from Damage, Recovery, Protection, Redirection, Movement, Modification, Restriction, Creation or Perception. The resulting set has ten categories.

Existing **duration** metadata only describes how long a state is valid. A one-round passive shield may have duration without Persistence; recurring poison is Damage + Persistence because later independent damage events are generated. Do not charge Persistence solely because a continuous defense bonus lasts beyond one action, absent additional scheduled effects.

## Required fields
- Source ID, ability ID, recipient ID (actor/object/terrain), payload effects and their base cost.
- Application eligibility (range/LOS, attack hit, failed resistance, environmental contact etc.).
- Application action and initial damage/secondary effect behavior; whether natural six impacts application (no free extra effect by default).
- Trigger (start/end of round, start/end of activation, on movement, on attack, upon receiving damage, upon leaving area); tick count or duration in rounds.
- Timing order and deterministic ownership of effect state; one trigger event produces at most the purchased number of activations.
- Removal/expiry, whether persists after originator death, immunity or valid removal tags, and what happens if a target leaves an aura.
- Stacking: same-source/same-type default refreshes duration without additive power; separately purchased sources may coexist under printed cap; additive stacks require explicit paid magnitudes/independent capacities.
- Actual impact: no ongoing damage or recovery without a declared resolution; no bonus full attack, no free new units, no retroactive effect.
- Source-specific constraints: toxin exposure, flame need not automatically require fuel, biological resistance/antidote if purchased or scenario-defined, and environment interaction if specifically defined.

## Examples
- Poison = initial successful attack (Damage) + a conditional 2 HP at start of each of next 3 victim activations (Damage + Persistence), ends when cleansed; no invented separate Poison damage rule.
- Burn = recurring 1d6 damage each start of victim activation for 2 rounds, optionally spreads through an independently bought Creation/Area delivery; fire does not automatically create fresh attacks.
- Paralytic toxin = conditional Restriction (lose 1 action next activation) + Persistence for up to 2 rounds. Avoid double-counting Suppression.
- Veil living graft infection = Recovery + Persistence with 1–2 HP each round; if removal is contested, require stated check/interaction.
- Continuing protective membrane = passive Protection with Duration alone if static; only Protection + Persistence if it renews consumable layers, adapts on triggers, or pulses a fresh protective effect.
- Lingering area cloud = Creation of a zone with duration + Perception/Restriction effects when entered; add Persistence if the field newly re-applies effects on successive contacts or rounds.
- Acid = Damage + Modification + Persistence if it causes repeated damage plus ongoing structural weakening. Base effects are independently priced.

## Timing candidate
After normal action/attack resolves, place effect token with a tracked unique ID. At each event trigger, check validity and resolve only the declared payload, then decrement ticks; remove at zero. On the first application, secondary effect does not tick immediately unless purchased or printed. Natural-six crit on accuracy is still one hit only. Ticks cause no attack roll unless the composition explicitly buys a new eligible attack; already-applied periodic damage can roll its specified separate exploding D6 if that is the bought magnitude. Death ends effects on a defeated recipient unless the card explicitly targets a corpse/terrain/object; effects sourced by defeated actor may persist if described as autonomous independent matter. Cleanse is Modification removing appropriate status, not a free cancellation.

## Pricing question
Cost of recurrence must be determined empirically, not given for free via duration. Compare (1) fixed instant damage, (2) instant damage + 1 delayed tick, (3) +3 delayed ticks, (4) unlimited but removable/contact dependent, across short 6-round Expedition and long Adventure scenes. Candidate factor based on additional expected successful triggers relative to immediate application: price each extra independent tick/capacity, then apply an availability/conditional discount once to entire option. No final tariff adopted. Preserve open builder uncapped purchases, including more than three recurrences at proper increasing cost.

## Critical safeguards
No recursive reaction loop: a persistence tick does not trigger another free tick of itself. If a tick triggers a paid reaction, expend its purchased capacity. Triggers at exactly the same moment resolve from a frozen list in declared priority order. Do not create additional roster activations or bypass capture/boarding ledgers. No universal damage-over-time rules added to 1–2 page Play: finished cards carry explicit behavior.

## Proposed core effect taxonomy
Damage / Recovery / Protection / Redirection / Movement / Modification / Restriction / Creation / Perception / Persistence.

## Status
Design proposal authorized for exploration. No full integration with the multi-unit spatial engine; no pricing or matchup results claimed.
