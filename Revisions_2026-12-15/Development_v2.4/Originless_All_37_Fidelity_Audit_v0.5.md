# Originless — Full 37-unit fidelity audit v0.5

Source: 31 canonical reference profiles, specific versions and weapons per existing source catalog; six Veil original draft cards. No generic resource tracking. 12 roots. Point-cost calibration deferred.

The following is a unit-by-unit development audit, not an assertion that every source character is accurate. Smoke tests are basic executable validity only. F4 requires source-scene testing.

| Character | Combat doctrine | Key authentic role and effect roots | Implemented / missing | Smoke |
|---|---|---|---|---|
| Cadian | ranged | lasgun and bayonet; no powered marine reactions (damage) | basic attack/LOS/movement; **pending:**  | PASS |
| Intercessor | ranged | bolt rifle with knife and reaction defenses (damage, protection) | basic attacks, existing Dodge/Parry/Counter; **pending:**  | PASS |
| Terminator | assault | storm bolter independent extra shot; power fist; deployment-only teleport (damage, protection, movement) | basic weapons, Block and Counter; extra shot missing; **pending:** weapon-specific Extra Attack, deployment teleport | PASS |
| Leman Russ | artillery | large-area battle cannon and independent suppressive hull weapon (damage, restriction, protection) | cannon area and suppression partially modeled; hull autonomy missing; **pending:** area, independent weapons | PASS |
| Zaku II | ranged | machine gun primary, heat hawk close; terrain-dependent propulsion (damage, movement, protection) | ranged weapon doctrine, heat hawk available; **pending:** space propulsion | PASS |
| RX-78-2 early | assault | beam saber decisive; vulcans for opportunistic suppression; no beam rifle (damage, movement, protection) | melee-primary pursuit and beam saber use; **pending:**  | PASS |
| RX-78-2 later | hybrid | beam rifle, beam saber, evasive reactions (damage, movement, protection) | hybrid assault primary; advanced reactions in legacy engine; **pending:**  | PASS |
| Naruto finals | assault | clones, substitution and conditional chakra surge (creation, redirection, movement, modification, recovery, protection) | substitution legacy, but clones and surge not integrated; **pending:** clones, surge trigger | PASS |
| Neji finals | assault | Byakugan perception, Rotation reaction, 64 Palms ability lock (damage, perception, protection, restriction) | ability lock legacy, Rotation and Byakugan missing; **pending:** ability lock, Rotation, Byakugan | PASS |
| Naruto surge | assault | changes stats, removes lock and heals limited HP (modification, recovery, purification) | separate reference profile but integration as state missing; **pending:** alternate form only; no separate deployment | PASS |
| Starfleet security | ranged | stun setting, retuning learned Borg frequency (damage, restriction, modification) | phaser adaptation countermeasure and retune in-battle, stun missing; **pending:** stun, retune | PASS |
| Worf TNG | hybrid | stronger unarmed/fighting, ranged phaser; learned-signature retuning (damage, restriction, modification, protection) | phaser retune and baseline melee/ranged, stun missing; **pending:** stun, retune | PASS |
| Borg initial | grapple | grapple; mark/convert living target through Control without automatic instantaneous conversion (damage, control, modification, perception, protection) | melee grapple, two-contact Control and shared signature learning; **pending:** adaptation, assimilation | PASS |
| Borg adapted | grapple | collective shares adaptation by phaser signature; still vulnerable to retune (perception, protection, modification, control) | conditional +3 DEF for learned hive signature, Control; source proof incomplete; **pending:** conditional DEF 5 vs learned signature; not active | PASS |
| Footman | assault | sword, shield block, Prepare Defend stance slows speed (damage, protection, modification) | shield Block; Defend toggle missing; **pending:** Defend toggle | PASS |
| Grunt | assault | powerful axe and counter reactions (damage, protection) | counter and assault doctrine; **pending:**  | PASS |
| Knight | assault | high speed and stronger endurance, shield block (damage, movement, protection) | melee doctrine and Block; **pending:**  | PASS |
| Arthas pre-merger | hybrid | Frostmourne; Death Coil damages living OR heals undead; aura and pact (damage, recovery, modification, protection) | Frostmourne; Death Coil healing polarity not in spatial combat; **pending:** Death Coil target polarity, aura, Death Pact, finale spell availability | PASS |
| Illidan finale | assault | extra attacks, agility; Mana Burn disrupts abilities without mana economy; form proposal (damage, restriction, modification, protection) | warglaives, extra attack partly; Mana Burn and form missing; **pending:** Mana Burn, Metamorphosis, finale spell availability | PASS |
| Moon early | ranged | Tiara, evasion; no late-era purification (damage, protection) | Tiara and Dodge; **pending:**  | PASS |
| Mercury early | support | Shabon Spray blocks LOS; deliberately no damaging attack (perception, restriction, creation) | support role, but concealment cloud entirely missing; **pending:** S, h, a, b, o, n,  , S, p, r, a, y, ;,  , u, t, i, l, i, t, y,  , o, n, l, y, ,,  , n, o,  , d, a, m, a, g, e | PASS |
| Mars early | ranged | Fire Soul area; Akuryo Taisan non-damage lock (damage, restriction, purification) | Fire Soul area partial; talisman lock missing; **pending:** area, Akuryo Taisan | PASS |
| Jadeite | ranged | energy attack; scene-limited aircraft environmental control (damage, control, movement) | ranged energy; aircraft control missing; **pending:** aircraft control, scene loadout verification | PASS |
| Yoma ordinary | grapple | claws and regeneration (damage, recovery) | passive regeneration and claws; **pending:**  | PASS |
| Clare Pieta | assault | Quick Sword extra shots; recovery; conditional partial awakening (damage, recovery, modification, protection) | base blade, heal; extra Quick Sword missing; **pending:** weapon-specific extra attack, partial awakening | PASS |
| Miria Pieta | assault | Phantom acceleration and fatigue, evasion (damage, movement, modification, restriction) | fast melee; Phantom fatigue missing; **pending:** Phantom burst fatigue | PASS |
| Rigaldo | assault | claws + two purchased extra attacks + regeneration (damage, recovery, protection) | claws and regenerative body, extra-attack engine partial; **pending:**  | PASS |
| Clare partial | assault | increased MOV/ACC/DMG with same identity and risk (modification, damage, recovery) | standalone reference but state transformation missing; **pending:** alternate form only; no separate deployment | PASS |
| Pikachu first | ranged | Thunder Shock, weaker than Raichu in first encounter (damage, protection) | Thunder Shock and Dodge; electric resistance missing; **pending:** electric resistance | PASS |
| Pikachu rematch | skirmish | Agility/Quick Attack must improve reach and evasion (damage, movement, modification, protection) | Quick Attack pursuit policy, but Agility and electric resistance missing; **pending:** electric resistance, Agility, rapid approach | PASS |
| Raichu Surge | ranged | Thunderbolt, electric resistance and displacement (damage, protection, movement) | Thunderbolt + push modeled; electric resistance missing; **pending:** electric resistance, displacement | PASS |
| Veil Levy | assault | detachable cultivated spear; near-zero membranes (damage, creation) | basic cultivated spear only; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |
| Veil Spinecaster | ranged | detachable/grown projection organ, not a conventional gun (damage, creation, modification) | ranged spine attack; projectile organ semantics missing; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |
| Veil Graft Tender | support | repair, graft alteration, Purification of unwanted effects (recovery, modification, purification) | healing through existing heal stat; purification not integrated; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |
| Veil Ribguard | assault | enhanced strut protection, local membrane, regeneration (damage, protection, recovery, modification) | cleaver, Block, Counter, passive regeneration; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |
| Veil Siege Husk | artillery | integrated pressure weapon; living subsystems, costly AoE (damage, creation, restriction) | limited-use area pressure lance; subsystem behavior missing; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |
| Veil Bulwark Husk | bulwark | living cover that vanishes if body defeated; regeneration (protection, recovery, modification) | conditional live +1 DEF aura within 6in, passive regeneration; **pending:** Complete printed original lore ability definition, gameplay and finite-use certification | PASS |

## Gates
F0 source/version, F1 effect decomposition, F2 isolated mechanics, F3 spatial interactions, F4 source benchmark. None of these rows yet has F4 certification.

## Critical fidelity failures remaining
Pokemon Pikachu rematch Agility/Quick Attack and electric resistance; Mercury concealment; Naruto clones/real transformation; Neji Rotation/Byakugan; Borg fully faithful assimilation vs instant control and hive networking conditions; independent vehicle weapons; Arthas polarity; Veil Graft Tender Purification; actual Veil Husk ally protection movement and line of sight.

## Combat role caveat
Unit role doctrines govern AI choice. They cost no points but may swing outcomes; tactics are not stats or ability purchases. Cannot use automated win rates to set points until policy and scenario are validated.
