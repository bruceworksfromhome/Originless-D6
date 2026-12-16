# Originless — Playability status, v2.4
2026-12-15. This is a state audit, not a new balance run. User-adopted principle: core play learnable from one or two readable pages; faction learning via cards supplied with units/free printable reference; unrestricted original construction can be a days/weeks-long hobby. Target 5–15 minutes to first legal activation; not measured. Complexity belongs in creation rather than mandatory memorization.
## Verified evidence
- v2.0 single accuracy regression: 1,840 spatial battle encounters, 10 verification groups.
- v2.1 5,760 chain + 2,400 initial Combo tariff + 1,440 middle Combo tariff + 3,840 Counter price + 480 first-only Counter price = 13,920 chain/pricing encounters; plus 1,840 v2.0 regression = 15,760 distinct encounters in that pass, not multiple additions of the same tests. Seven chain verification groups. Also 1,000,000 paired accuracy/reaction dice events (not battles).
- On 2026-12-15 reran originless_modular_battle_v2.verify() and originless_chain_test_v2_1.checks(): 10/10 and 7/7 groups pass. Existing code only; no new v2.2–2.4 feature simulation. Includes one-die accuracy, uncapped exploding damage example, Substitution, shared pools, leech, push, basic combo and counter chain limits.
- Older v1.7 component stress test: 150,000 component roll trials and 30,000 roster samples, not battlefield simulations. Evidence records archived; all prices and statistical conclusions remain provisional.
## Status matrix
| Feature | State | Evidence / limitation |
|---|---|---|
| D6 accuracy and critical hit, exploding damage | Mechanically verified | Single draw, natural six, damage explosion; not every effect or matchup. |
| Base movement, terrain, range and objective skirmish | Working partial prototype | Prior spatial open/strategic samples; actual geometry and eligibility need further QA. |
| HP, defense, recovery, substitution and shared charges | Partial implementation verified | Some linked/area recovery, push and free-dummy checks; full effects not implemented. |
| Counter and Combo | Implemented experimentally | Earlier 1–3 charges, trigger comparisons; no accepted competitive pricing or unlimited-stack evidence. |
| Expedition | Best candidate for first human test | Skirmish prototype runs; resource, extraction/capture mission procedures not fully integrated. |
| Adventure | Basic combat usable, RPG incomplete | No recorded live narrative session; progression, social/exploration systems and GM encounter calibration not fully defined. |
| War | Partial prototype with blocker | Inherited formation AI can stall: Blade War sample zero attacks, rifle average 14, 56/120 draws each; grouped extra attacks unreliable. Do not infer balance from these. |
| Unrestricted construction v2.2 | Adopted architecture, unvalidated | 1–10 elementary pricing candidate and fourth+ charges not tested; old cap-based results not equivalent. |
| Capture, boarding, asset transfer v2.3 | Documented option, unimplemented | Map fairness, contested progress, transfers, neutral budgets, crew and activation continuity not yet simulated. |
| Naval / space and linked scales | Concept and scenario framework | Firing arcs, scale, subsystem damage, fleet movement and reinforcement clock not yet validated. |
| Two-page learning target v2.4 | Adopted design acceptance gate | Printable two-page quick-start + novice blind human playtest not complete; no measured learning or session duration. |
## Current release judgment
Core tactical prototype is ready to attempt controlled human skirmish testing with predefined cards; not a competitively balanced or complete release. Expedition is closest to a testable experience; Adventure basic combat can be tested independently; War and linked advanced scenarios not ready for claim of balance. Simulation outcomes and deterministic checks cannot establish accessibility, table time or tactical fun. No record of blind human playtests.
## Next sequence
1. Design actual printable two-page core guide and 4–6 complete unit cards (different melee, ranged, support and flight options), one basic map/mission, objective tokens. Avoid uncapped stacking for first learner test; this is scenario selection, not builder cap.
2. Human teaching trial: novice + experienced participants; target 5–15 min initial instruction, no external construction-table lookups. Record rule lookups, activation errors, clarification requests, turns and minutes. Test without live coaching beyond initial intro. Then add capture and faction card familiarity as separately measured modules.
3. Repair War formation navigation/extra attacks; run terrain/path and objective tests before any further War claims.
4. Implement open construction candidate 1–10 price schedule and >3 independently paid charges; equal-budget, one supreme character vs elite/army/swarm; paired seeds; no free access/movement. Verify effect interaction and unchanged dice caps.
5. Implement capture state and placement eligibility; test symmetric/strategic maps and asset budget options, no duplicate activation, no reset of damage/charges, recapture; then abstract boarding, then linked interiors. 
6. Develop progression, narrative scenario support and naval/space-specific optional rules; keep separate from beginner guide. 
## Proposed first test card pack
Melee infantry, ranged infantry, a duelist with printed Counter/Parry (candidate trigger explicitly declared), mobile flyer, healer/support, heavy or hero. Start with 2–4 units each, no capture/formation module, one shared objective and six-round maximum. Next run Expedition with neutral assets as separate scenario. Print and measure page count at readable size; do not count this text audit as the two-page guide.
