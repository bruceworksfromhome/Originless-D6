# Originless v2.1 — Combo, counter chains and accuracy audit
15 December 2026. Controlled simulations, not human playtests. The name Combo is adopted for joined attacks; all new prices, trigger and timing details remain experimental pending approval. 
## Proposed rules for joined attacks
Combo is a purchased independent attack permission. When a character declares a standard Attack action, nominate one eligible friendly character with a remaining Combo charge. The contributor must have a legal single-target attack against the *same target*, from their current position, using their own card and limits. No free movement, reach, damage modifier or accuracy bonus. The initiating attack resolves, including its immediate counter chain, then the nominated ally resolves a separate single-D6 accuracy roll, exploding damage and eligible reactions. Recheck survival, reach, LOS, uses before spending charge. If target defeated or illegal, cancel without spending charge. Contributor pays its own charge and keeps its normal activation; it does not need the initiator to buy Combo. If initiator dies during counter chain the contributor may still resolve their declared attack if legal. A participant can join at most once per initiating attack. Each Combo purchase grants one charge per round, no refresh inside chain. No recursive Combo on Counter, Overwatch, opportunity, Extra Attack or Combo. A comparison allowing Extra Attack roots was tested but not adopted. Battle-limited weapon uses are paid separately. No area Combo delivery in current trial. Multiple partners, proximity to initiator and additional trigger types are variants only.
Counter: after an eligible attack has resolved, living target may use one charge to counter attacker if a legal melee attack exists. Compare targeted (even on miss/Dodge/Parry/Substitution if still legal) vs actual hostile HP loss. Counter can trigger another Counter; no charges reset in chain. Defeated units stop and no die results create additional attacks. This retains previous eligibility and charge reset; exact counter trigger not final. Targeted is proposed next control; damage-only remains alternate. Counter + Combo is performed sequentially, never as one huge attack roll. 
Pricing candidate Combo marginal 3/5/8 (total 3/8/16); legacy Counter/Extra Attack 4/6/10 (4/10/20 cumulative) unchanged. Combo fits three purchase and 20-point skill caps. Test 4/6/10 and 2/3/5 as controls. No final price adopted.
## Simulation design
- 5,760 chain tests: 48 cells × 120 encounters, side-swapped paired seeds. Four HP18 MOV9 DEF2 ACC3 DMG3 models per side; either melee contact or 18-inch rifles, plus specified titan/duel and defensive tests. Counter contact only. Open elimination (both sides surviving after six rounds = draw); strategic three objectives and elimination. War eight per side, inherited formations. 
- 2,400 lower-price follow-ups: 20 cells ×120, Combo 2/3/5 compared with Extra 4/6/10 (reinvest points in HP at +6 HP per +2 points), mixed timing variants. 
- 1,440 middle-price follow-ups: 12 cells ×120, Combo 3/5/8. One charge saves 1/model, buy +6 HP on two of four; three charges save 4/model, buy +12 HP each. Equal internal roster cost in these comparisons. No unsupported pricing claims about other stats. This deliberately tests matched tactical rosters, not an optimization over all builds.
- 1,840 v2.0 modular spatial encounters rerun against prior test suite; not v2.1 Combo. Total 11,440 battlefield encounters, of which 9,600 chain/pricing and 1,840 accuracy revision regression tests. 7 chain verification groups and previous 10 v2.0 groups pass. Separately 1,000,000 paired accuracy/defense dice events across five ACC/DEF pairs (not encounters; conditional on passive hit).
- All counts are wins by first roster / second / draws. Same random seed per side-swap pair, maximum 6 rounds. Result sampling and simplistic AI mean differences are estimates. Not all core rules simulated.
## Result: same-price Combo vs Extra Attack
| Model | Open (Combo/Extra/draw) | Strategic |
|---|---|---|
| Melee, one charge | 39/81/0 | 40/75/5 |
| Rifle, one charge | 44/74/2 | 61/58/1 |
| Melee, three charges | 10/110/0 | 13/106/1 |
| Rifle, three charges | 15/105/0 | 31/89/0 |
At 4/6/10 Combo is generally weaker than Extra Attack; a turn cannot guarantee both a valid standard attack and eligible ally/target. Despite this, one charge improved wins vs no purchased skill (not equal budget): melee 78/120 open and 77/120 strategic; rifle 90/120 and 92/120. Single-purchase Combo/Extra same-price actual Combo uses avg melee 2.2–2.3 vs Extra 5.6–6.0 per battle; rifle 6.4–7.3 vs Extra 9.2–9.7. Thus eligibility is why marginal purchases are difficult to exploit.
## Matched-cost pricing (one partner, wins out of 120 per cell)
| Rate per purchase | Melee 1 open/strategic | Rifle 1 open/strategic | Melee 3 open/strategic | Rifle 3 open/strategic |
|---|---|---|---|---|
| 4/6/10 | 39/40 | 44/61 | 10/13 | 15/31 |
| 3/5/8 | 51/57 | 66/78 | 38/31 | 66/59 |
| 2/3/5 | 61/66 | 85/87 | 88/89 | 115/103 |
3/5/8 is a reasonable provisional compromise but triple melee purchase underperforms, ranged single purchase strong. At 2/3/5, especially three purchases, excess HP reinvestment dominates. No melee/ranged separate pricing yet; test terrain density, roster choices, meaningful tactical movement, mixed loadouts, HP alternatives and possibly 3/4/7. No blanket equalization of lore. One partner recommended for clarity: multiple-partner same-price cases barely improved melee and improved stacked rifles (strategic 31 -> 40 wins); discounted mid-price triple rifles strategic 59 -> 77 wins. Close initiator prerequisite reduced rifle one-charge win vs Extra from 44 to 33 open, 61 to 53 strategic; melee unchanged. Avoid mandatory arbitrary proximity beyond what attack itself physically requires. Allowing Combo to follow Extra Attack roots in mixed forces showed no consistent improvement and adds timing complexity.
## Counter trigger and chain length
| Counter3 vs Extra3 | Open | Strategic |
|---|---|---|
| Targeted, including misses | 79/41/0 | 81/35/4 |
| Only after actual HP loss | 41/79/0 | 44/74/2 |
With all three Counter charges each, two high-HP test participants can trade exactly 7 attacks without dealing damage; verified deterministic. Duel trials with targeted Counter reached max 7; damage-only max 6. Most four-member fights peaked at only 2–4 linked strikes, not 7. Counter on targeting remains a strong defensive archetype; actual-damage trigger is significantly weaker and makes a successful defensive avoidance prevent retaliation. Keep targeted as next experiment (not competitive adoption), maintain strict paid capacity, compare reduced counter counts/higher price rather than forcing damage-only. 
## Accuracy regression
v2.0 rerun 1,840 encounters: selected full modular 40-trial cells (old -> single-accuracy win/loss/draw): Intercessor vs guard open 25/14/1 -> 29/9/2; tank vs guard strategic 33/5/2 -> 31/8/1; burst vs guard open 28/11/1 -> 28/10/2; aliases vs guard same as leech shared pool both old/new; Naruto vs Neji open 4/36/0 -> 3/37/0. These are synthetic partial-ability representations, not lore fidelity claims. No conclusive general inversion. Under old code initial six always hit passive defense too; major difference is defensive reaction score and downstream random sequence.
| ACC / DEF | Old exploding accuracy dodge-negate % | New single accuracy dodge-negate % | Both single % | Critical hits negated old/new % |
|---|---:|---:|---:|---:|
| +1/+5 | 22.4 | 67.0 | 67.0 | 22.4/67.0 |
| +3/+2 | 18.0 | 20.1 | 12.6 | 5.0/13.6 |
| +3/+3 | 19.0 | 22.1 | 16.5 | 7.3/16.6 |
| +5/+2 | 15.8 | 16.7 | 8.4 | 2.7/8.2 |
| +6/+5 | 17.9 | 20.0 | 12.3 | 5.2/13.8 |
Percentages among passive hits with one avoidance charge available. Weak attacker vs strong defense is most affected: 1/6 passive hit chance × approximately 1/3 survives dodge = ~5.5% chance of reaching damage in this example, while defensive charges last; critical Substitution remains forbidden. Recommend no immediate defense change; compare cost and charge counts, consider single-die defense only as controlled variant, and preserve uncapped damage.
## War unresolved
Blade War Combo vs Plain had zero attacks and both War scenarios had 56/120 draws; Rifle War average 14 attacks and only 0.3 Combo per encounter. Inherited formation translation can stall, including obstacles/height and group motion; inherited grouped attack route also does not execute standard Extra Attack permissions reliably. Do not infer Combo balance in War. Correct terrain/cohesion, resolve formation orders (including extras), then rerun. 
## Next gate
Adopt name Combo; candidate rules one ally/round charge, standard attack roots, 3/5/8 as experimental only. Retest two- and three-purchase melee and ranged groups with diverse unit costs, allied melee access and HP vs accuracy/stat reinvestment; human timing; War formation navigation and ability parity. Test Counter charge counts and per-round price; avoid universal reaction changes until evidence. No new fundamental effect category needed: Combo is independent attack capacity.

## Counter price follow-up — conditional availability
User direction: Counter is conditional on incoming attacks and should be investigated for lower cost than proactive Extra Attack. Added 3,840 battle encounters comparing original 4/6/10 vs 3/5/8, for one or three purchases, targeted or actual damage trigger, melee/ranged opponents; 480 additional encounters for first-only 3/6/10. Total v2.1 pass: **15,760 battlefield encounters** (13,920 chain and pricing +1,840 v2.0 regression), plus 1M separate dice events. Same-weapon matchups use equal internal roster costs via HP reinvestment (+6 HP per 2 internal points); cross-weapon ranged tests are not equal-point (rifles cost more). All are synthetic.
| Counter3 price | Targeted open/strategic wins of 120 | Actual damage open/strategic wins of 120 |
|---|---|---|
| 4/6/10 | 79 / 81 | 41 / 44 |
| 3/5/8 | 113 / 110 | 100 / 100 |
| 3/6/10 | 86 / 88 | 58 / 69 |
Counter1 original targeted opens 68/120, strategic 68/120; reduced 3 points 77 and 80. Actual-damage Counter1 original 57 and 51, reduced 74 and 61. A first-only discount is the less disruptive change: 3/6/10 cumulative 3/9/19 vs Extra Attack 4/10/20, preserves three-charge cap. Fully discounted 3/5/8 with HP reinvestment produced extreme melee dominance even on damage-only trigger. Against ranged Extra Attack, melee Counter rosters won 0–8 of 120 in every cell in this specific test. The ranged force had a greater total price due to the range tariff, so this shows conditional exposure in the scenario, not equal-point ranged dominance. Recommend first-only 3/6/10 as candidate, particularly if Counter uses a stricter trigger. For targeted-on-miss Counter still strong in melee; do not declare lower price final. Consider middle trigger (successful passive hit, even if avoided) as next controlled experiment to distinguish miss from deliberate evade; not implemented in this pass. The user has not yet selected trigger. No universal damage immunity or defense change.
