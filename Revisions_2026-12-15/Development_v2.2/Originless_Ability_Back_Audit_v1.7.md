# Originless — Ability Back-Audit v1.7
Current construction inventory; aliases are not separate rules. Pending entries are not implemented. Historical versions remain archived.

Coverage: 150 named entries; 246 profile-level entries across 31 canonical and 37 legacy profiles. Multiple aliases may refer to the same primitive.

## Named abilities and properties

| Name | Trigger | Delivery | Fundamental properties | Status | Notes |
|---|---|---|---|---|---|
| Move | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Climb | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Swim | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Burrow | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Jump | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Flight | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Teleport | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Space propulsion | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Rapid approach | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Agility | action/passive | self | movement, path permission | partial | Movement modes differ in permitted paths and landing/hover; Agility additionally modifies MOV when active. |
| Attack | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Damage | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Precision | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Dispersing | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Indirect | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Tracking | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Anti-Air | action | weapon | damage, targeting modifier | partial | Attack delivery, eligibility, range profile or targeting modifiers; indirect/tracking/anti-air rules pending. |
| Aim | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Prepare | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Setup | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Stationary | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Minimum Range | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Directional | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Single Fire | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Recharge | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Limited Use | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Cannot fire in melee | action/constraint | self/weapon | modification, restriction | partial | Timing or eligibility metadata, not independently acting effects. |
| Dodge | reaction | self | protection: negate on opposed success | implemented legacy |  |
| Parry | reaction | self | protection: negate on opposed success | implemented legacy |  |
| Block | reaction | self | protection: halve on opposed success | implemented legacy |  |
| Counter | reaction/extra action | weapon | damage, action permission | partial | Separate independent capacity; Cleave target selection pending. |
| Overwatch | reaction/extra action | weapon | damage, action permission | partial | Separate independent capacity; Cleave target selection pending. |
| Opportunity attack | reaction/extra action | weapon | damage, action permission | partial | Separate independent capacity; Cleave target selection pending. |
| Extra Attack | reaction/extra action | weapon | damage, action permission | partial | Separate independent capacity; Cleave target selection pending. |
| Cleave | reaction/extra action | weapon | damage, action permission | partial | Separate independent capacity; Cleave target selection pending. |
| Extra Reaction | permission | self | modification: action/reaction allowance | partial |  |
| Extra Action | permission | self | modification: action/reaction allowance | partial |  |
| Piercing | on hit | target | modification: effective defense, targeting | partial | Piercing implemented; structural Breach formula pending. |
| Breach | on hit | target | modification: effective defense, targeting | partial | Piercing implemented; structural Breach formula pending. |
| Heavy Breach | on hit | target | modification: effective defense, targeting | partial | Piercing implemented; structural Breach formula pending. |
| Suppression | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Disruption | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Ability lock | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Mana Burn | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| 64 Palms | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Akuryo Taisan | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Gentle Fist | on hit | target | restriction, modification, optional damage | partial | Suppression legacy; resource effects only when resource exists; specific disruption pending. |
| Anti-Regeneration | on hit | target | restriction, removal, modification | pending | Assimilation requires control/ownership transition; not a generic damaging attack. |
| Purification | on hit | target | restriction, removal, modification | pending | Assimilation requires control/ownership transition; not a generic damaging attack. |
| Stun | on hit | target | restriction, removal, modification | pending | Assimilation requires control/ownership transition; not a generic damaging attack. |
| Assimilation | on hit | target | restriction, removal, modification | pending | Assimilation requires control/ownership transition; not a generic damaging attack. |
| Recover | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Active healing | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Regeneration | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Life leech | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Soul Reaver | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Death Nova | action/passive/on damage | self/allies | recovery, optional damage, optional area | partial | Fixed healing implemented; proportional recovery/area pending battle integration. |
| Substitution | reaction | self/dummy | dodge trigger, movement, teleport path, creation: free damage dummy, redirection | partial | New free dummy version tested in isolated resolver; old prepared-decoy engine not migrated. |
| Warp Replacement | reaction | self/dummy | dodge trigger, movement, teleport path, creation: free damage dummy, redirection | partial | New free dummy version tested in isolated resolver; old prepared-decoy engine not migrated. |
| Blink | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Evasive maneuver | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Bodyguard | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Spatial exchange | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Illusionary defense | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Reflective barrier | reaction | self/other | protection, optional movement, optional redirection, optional dummy | pending | Components selected per profile; no default free extra reaction. |
| Knockback | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Pull | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Launch | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Displacement | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Telekinesis | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Rasengan | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Body Slam | action/on hit | target | movement: forced, optional damage | pending | Rasengan/Body Slam damage exists in profiles, displacement pending. |
| Area attack | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Sweeping | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Fireball | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Rasenshuriken | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Fire Soul | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Battle cannon area | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Dragon’s Descent | action | area | damage, optional movement | pending | Area delivery, not a separate damage effect; Dragon descent also uses flight movement. |
| Poison | on hit/recurring | target | damage, duration | pending |  |
| Burning | on hit/recurring | target | damage, duration | pending |  |
| Amaterasu | on hit/recurring | target | damage, duration | pending |  |
| Persistent damage | on hit/recurring | target | damage, duration | pending |  |
| Concealment | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Shabon Spray | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Genjutsu | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Byakugan | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Illusion | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Enhanced perception | action/passive | area/target | perception, optional restriction | pending | Legacy genjutsu is damage/suppression placeholder only. |
| Shadow Clone | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Shadow clones | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Clones | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Phantom Legion | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Summon | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Duplication | action | placement | creation: functional entity | pending | Independent capacity and recursion limits required. |
| Damage dummy | reaction/action | placement | creation: nonacting damage recipient | partial | Free only inside bounded substitution; independent decoys need separate profile. |
| Decoy | reaction/action | placement | creation: nonacting damage recipient | partial | Free only inside bounded substitution; independent decoys need separate profile. |
| Transformation | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Alternate profile | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Naruto surge | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Chakra surge | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Metamorphosis | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Partial awakening | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Awakened Clare | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Eight Gates | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Sage Mode | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Curse Mark | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Susanoo | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Tailed Beast transformation | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Sharingan activation | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Draconic Awakening | conditional/action | self | modification: fixed profile, optional recovery, optional creation | pending | No repeated free HP; no independently deployed alternate state. |
| Adaptation | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Borg adaptation | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Electric resistance | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Conditional resistance | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Retune | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Defend toggle | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Defend | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Rotation | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Protective aura | conditional/action/reaction | self/area | protection, modification, restriction | pending | Conditional defense capped; no immunity to eligible natural-six attacks. |
| Death Coil | action | target/range | alternative: damage living OR recovery undead | pending | Warcraft III variant; generic damage+area+proportional recovery is a different valid build. |
| Death Pact | action | ally/self | damage or sacrifice ally, recovery self | pending |  |
| Unholy Aura | passive | aura | modification, optional recovery | pending |  |
| Passive support | passive | aura | modification, optional recovery | pending |  |
| Quick Sword | extra action | weapon | damage, action permission | pending | Price independently; not discounted by action maximum. |
| Weapon-specific Extra Attack | extra action | weapon | damage, action permission | pending | Price independently; not discounted by action maximum. |
| Independent weapon operation | extra action | weapon | damage, action permission | pending | Price independently; not discounted by action maximum. |
| Independent weapons | extra action | weapon | damage, action permission | pending | Price independently; not discounted by action maximum. |
| Deployment teleport | scenario trigger | deployment | creation/deployment, movement | pending | Existing reserve must be paid; not a free summoned unit. |
| Terminator teleport | scenario trigger | deployment | creation/deployment, movement | pending | Existing reserve must be paid; not a free summoned unit. |
| Last Signal | scenario trigger | deployment | creation/deployment, movement | pending | Existing reserve must be paid; not a free summoned unit. |
| Hidden Reserve | scenario trigger | deployment | creation/deployment, movement | pending | Existing reserve must be paid; not a free summoned unit. |
| Ascension | conditional | self/area | modification, optional restriction | pending |  |
| Last Stand | conditional | self/area | modification, optional restriction | pending |  |
| Concentrated Assault | conditional | self/area | modification, optional restriction | pending |  |
| Prepared Position | conditional | self/area | modification, optional restriction | pending |  |
| Phantom burst fatigue | conditional | self/area | modification, optional restriction | pending |  |
| Interact | action | object | modification, movement, restriction | pending | Explicit scenario-defined result; no implicit control of units. |
| Aircraft control | action | object | modification, movement, restriction | pending | Explicit scenario-defined result; no implicit control of units. |
| Environmental interaction | action | object | modification, movement, restriction | pending | Explicit scenario-defined result; no implicit control of units. |
| Chidori | action | melee | damage, modification: piercing | partial |  |
| Primary Lotus | action | melee | damage, forced movement, self damage | pending |  |
| Shinra Tensei | action | area | forced movement, recharge | pending |  |
| Flying Thunder God | action | marked target | movement, teleport, targeting restriction | pending |  |
| Mental targeting | delivery | target | targeting: Resolve instead of DEF | implemented legacy |  |
| Cover | environment | area | protection, modification, restriction, damage | partial |  |
| Elevation | environment | area | protection, modification, restriction, damage | partial |  |
| Destructible terrain | environment | area | protection, modification, restriction, damage | partial |  |
| Difficult terrain | environment | area | protection, modification, restriction, damage | partial |  |
| Hazardous terrain | environment | area | protection, modification, restriction, damage | partial |  |

## Profile-level decomposition

### canonical — Cadian

- **lasgun**: {"trigger": "action", "range": 24, "accuracy": 2, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **bayonet**: {"trigger": "action", "range": 0, "accuracy": 1, "effects": [{"type": "damage", "modifier": 0, "multiplier": 1}], "uses": null, "single": false}

### canonical — Intercessor

- **bolt rifle**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **bolt pistol**: {"trigger": "action", "range": 12, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **knife**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### canonical — Terminator

- **storm bolter**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **power fist**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 5, "multiplier": 2}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **weapon-specific Extra Attack**: {"status": "pending; no implemented behavior assumed", "effects": ["action permission", "damage"]}
- **deployment teleport**: {"status": "pending; no implemented behavior assumed", "effects": ["movement", "teleport path", "reserve deployment"]}

### canonical — Leman Russ

- **battle cannon**: {"trigger": "action", "range": 36, "accuracy": 3, "effects": [{"type": "damage", "modifier": 5, "multiplier": 3}], "uses": null, "single": true}
- **heavy bolter**: {"trigger": "action", "range": 24, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **area**: {"status": "pending; no implemented behavior assumed", "effects": ["area delivery"]}
- **independent weapons**: {"status": "pending; no implemented behavior assumed", "effects": ["action permission", "damage"]}

### canonical — Zaku II

- **machine gun**: {"trigger": "action", "range": 36, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **heat hawk**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 3}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **space propulsion**: {"status": "pending; no implemented behavior assumed", "effects": ["movement", "environmental eligibility"]}

### canonical — RX-78-2 early

- **beam saber**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 6, "multiplier": 4}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **vulcans**: {"trigger": "action", "range": 18, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 2}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}

### canonical — RX-78-2 later

- **beam saber**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 6, "multiplier": 4}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **vulcans**: {"trigger": "action", "range": 18, "accuracy": 4, "effects": [{"type": "damage", "modifier": 3, "multiplier": 2}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **beam rifle**: {"trigger": "action", "range": 36, "accuracy": 4, "effects": [{"type": "damage", "modifier": 6, "multiplier": 4}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### canonical — Naruto finals

- **taijutsu**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **kunai**: {"trigger": "action", "range": 12, "accuracy": 2, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **sub**: {"trigger": "reaction", "effects": ["dodge trigger", "movement", "teleport path", "free damage dummy", "redirection"], "value": 1}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **clones**: {"status": "pending; no implemented behavior assumed", "effects": ["creation: functional entity"]}
- **surge trigger**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional modification"]}

### canonical — Neji finals

- **Gentle Fist**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **64 Palms**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": true}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **ability lock**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction"]}
- **Rotation**: {"status": "pending; no implemented behavior assumed", "effects": ["protection", "area delivery"]}
- **Byakugan**: {"status": "pending; no implemented behavior assumed", "effects": ["perception"]}

### canonical — Naruto surge

- **taijutsu**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **alternate form only; no separate deployment**: {"status": "pending; no implemented behavior assumed", "effects": ["modification", "deployment restriction"]}

### canonical — Starfleet security

- **phaser**: {"trigger": "action", "range": 24, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **unarmed**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 0, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **stun**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction"]}
- **retune**: {"status": "pending; no implemented behavior assumed", "effects": ["modification: signature"]}

### canonical — Worf TNG

- **phaser**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **unarmed**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **stun**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction"]}
- **retune**: {"status": "pending; no implemented behavior assumed", "effects": ["modification: signature"]}

### canonical — Borg initial

- **grapple**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **adaptation**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional protection"]}
- **assimilation**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction", "ownership change"]}

### canonical — Borg adapted

- **grapple**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **conditional DEF 5 vs learned signature; not active**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional modification"]}

### canonical — Footman

- **sword**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **Defend toggle**: {"status": "pending; no implemented behavior assumed", "effects": ["protection", "movement restriction"]}

### canonical — Grunt

- **axe**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### canonical — Knight

- **sword**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### canonical — Arthas pre-merger

- **Frostmourne**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 5, "multiplier": 2}, {"type": "modification", "piercing": 2}], "uses": null, "single": false}
- **Death Coil**: {"trigger": "action", "range": 18, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **Death Coil target polarity**: {"status": "pending; no implemented behavior assumed", "effects": ["alternative damage or recovery", "target predicate"]}
- **aura**: {"status": "pending; no implemented behavior assumed", "effects": ["area modification"]}
- **Death Pact**: {"status": "pending; no implemented behavior assumed", "effects": ["sacrifice", "recovery"]}
- **finale spell availability**: {"status": "pending; no implemented behavior assumed", "effects": ["verification only"]}

### canonical — Illidan finale

- **warglaives**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **extra**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **Mana Burn**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction", "resource modification"]}
- **Metamorphosis**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional modification"]}
- **finale spell availability**: {"status": "pending; no implemented behavior assumed", "effects": ["verification only"]}

### canonical — Moon early

- **Tiara**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### canonical — Mercury early

- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **Shabon Spray; utility only, no damage**: {"status": "pending; no implemented behavior assumed", "effects": ["area perception"]}

### canonical — Mars early

- **Fire Soul**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **area**: {"status": "pending; no implemented behavior assumed", "effects": ["area delivery"]}
- **Akuryo Taisan**: {"status": "pending; no implemented behavior assumed", "effects": ["restriction", "removal"]}

### canonical — Jadeite

- **energy attack**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **aircraft control**: {"status": "pending; no implemented behavior assumed", "effects": ["environmental movement", "object control"]}
- **scene loadout verification**: {"status": "pending; no implemented behavior assumed", "effects": ["verification only"]}

### canonical — Yoma ordinary

- **claws**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}

### canonical — Clare Pieta

- **sword**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **Quick Sword**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}
- **weapon-specific extra attack**: {"status": "pending; no implemented behavior assumed", "effects": ["action permission", "damage"]}
- **partial awakening**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional modification"]}

### canonical — Miria Pieta

- **sword**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}
- **Phantom burst fatigue**: {"status": "pending; no implemented behavior assumed", "effects": ["movement modification", "delayed restriction"]}

### canonical — Rigaldo

- **claws**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 5, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **extra**: {"trigger": "see component catalogue", "value": 2, "effects": "damage/action permission"}
- **regen**: {"trigger": "see component catalogue", "value": 6, "effects": "recovery"}

### canonical — Clare partial

- **sword**: {"trigger": "action", "range": 0, "accuracy": 5, "effects": [{"type": "damage", "modifier": 5, "multiplier": 2}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}
- **alternate form only; no separate deployment**: {"status": "pending; no implemented behavior assumed", "effects": ["modification", "deployment restriction"]}

### canonical — Pikachu first

- **Thunder Shock**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **electric resistance**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional protection"]}

### canonical — Pikachu rematch

- **Thunder Shock**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **Quick Attack**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **electric resistance**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional protection"]}
- **Agility**: {"status": "pending; no implemented behavior assumed", "effects": ["movement modification"]}
- **rapid approach**: {"status": "pending; no implemented behavior assumed", "effects": ["movement"]}

### canonical — Raichu Surge

- **Thunder Shock**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 5, "multiplier": 1}], "uses": null, "single": false}
- **Thunderbolt**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 5, "multiplier": 2}], "uses": null, "single": true}
- **Body Slam**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **electric resistance**: {"status": "pending; no implemented behavior assumed", "effects": ["conditional protection"]}
- **displacement**: {"status": "pending; no implemented behavior assumed", "effects": ["forced movement"]}

### legacy — Marine

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **knife**: {"trigger": "action", "range": 0, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}

### legacy — Assault Marine

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **pistol**: {"trigger": "action", "range": 6, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Captain

- **primary**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **extra**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — Security

- **primary**: {"trigger": "action", "range": 18, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **suppress**: {"trigger": "see component catalogue", "value": 1, "effects": "restriction"}

### legacy — Vulcan officer

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Medical officer

- **primary**: {"trigger": "action", "range": 18, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **heal**: {"trigger": "action", "effects": ["recovery"], "value": 3}

### legacy — Warrior

- **primary**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — Mage

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}

### legacy — Priest

- **mind blast**: {"trigger": "action", "range": 18, "accuracy": 1, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}, {"type": "targeting", "defense": "Resolve"}], "uses": null, "single": false}
- **heal**: {"trigger": "action", "effects": ["recovery"], "value": 3}

### legacy — Paladin

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **heal**: {"trigger": "action", "effects": ["recovery"], "value": 3}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Moon

- **primary**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **purification**: {"trigger": "action", "range": 12, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}, {"type": "targeting", "defense": "Resolve"}], "uses": 2, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Mercury

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **suppress**: {"trigger": "see component catalogue", "value": 1, "effects": "restriction"}

### legacy — Mars

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}

### legacy — Jupiter

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **strike**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}

### legacy — Venus

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}

### legacy — Mobile suit

- **primary**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": true}
- **beam saber**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **fly**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **breach**: {"trigger": "see component catalogue", "value": 1, "effects": "modification"}

### legacy — Beam saber suit

- **primary**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — Claymore warrior

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}

### legacy — Awakened being

- **primary**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 5, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **extra**: {"trigger": "see component catalogue", "value": 2, "effects": "damage/action permission"}
- **regen**: {"trigger": "see component catalogue", "value": 6, "effects": "recovery"}

### legacy — Ninja

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}
- **kunai**: {"trigger": "action", "range": 12, "accuracy": 2, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **sub**: {"trigger": "reaction", "effects": ["dodge trigger", "movement", "teleport path", "free damage dummy", "redirection"], "value": 1}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **extra**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — Space-time ninja

- **Rasengan**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 5, "multiplier": 1}], "uses": null, "single": true}
- **kunai**: {"trigger": "action", "range": 12, "accuracy": 2, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **teleport**: {"trigger": "action", "effects": ["movement", "teleport path"], "value": true}
- **sub**: {"trigger": "reaction", "effects": ["dodge trigger", "movement", "teleport path", "free damage dummy", "redirection"], "value": 2}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Ninjutsu specialist

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **genjutsu**: {"trigger": "action", "range": 12, "accuracy": 2, "effects": [{"type": "damage", "modifier": 0, "multiplier": 1}, {"type": "targeting", "defense": "Resolve"}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **suppress**: {"trigger": "see component catalogue", "value": 1, "effects": "restriction"}

### legacy — Electric creature

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **suppress**: {"trigger": "see component catalogue", "value": 1, "effects": "restriction"}

### legacy — Flame flyer

- **primary**: {"trigger": "action", "range": 18, "accuracy": 3, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": false}
- **fly**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}

### legacy — Water guardian

- **primary**: {"trigger": "action", "range": 18, "accuracy": 2, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}

### legacy — Fighting creature

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **extra**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — inf

- **primary**: {"trigger": "action", "range": 0, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}

### legacy — rifle

- **primary**: {"trigger": "action", "range": 18, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}

### legacy — guard

- **primary**: {"trigger": "action", "range": 0, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}], "uses": null, "single": false}

### legacy — jump

- **primary**: {"trigger": "action", "range": 0, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **jump**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}

### legacy — wing

- **primary**: {"trigger": "action", "range": 0, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **fly**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}

### legacy — sky

- **primary**: {"trigger": "action", "range": 18, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **fly**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}

### legacy — duel

- **primary**: {"trigger": "action", "range": 0, "accuracy": 3, "effects": [{"type": "damage", "modifier": 3, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **parry**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}
- **extra**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

### legacy — titan

- **primary**: {"trigger": "action", "range": 24, "accuracy": 4, "effects": [{"type": "damage", "modifier": 4, "multiplier": 1}], "uses": null, "single": true}
- **fly**: {"trigger": "see component catalogue", "value": 1, "effects": "movement"}
- **dodge**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **extra**: {"trigger": "see component catalogue", "value": 2, "effects": "damage/action permission"}
- **regen**: {"trigger": "see component catalogue", "value": 2, "effects": "recovery"}
- **breach**: {"trigger": "see component catalogue", "value": 1, "effects": "modification"}

### legacy — horror

- **primary**: {"trigger": "action", "range": 0, "accuracy": 4, "effects": [{"type": "damage", "modifier": 5, "multiplier": 1}], "uses": null, "single": false}
- **dodge**: {"trigger": "see component catalogue", "value": 2, "effects": "protection"}
- **counter**: {"trigger": "see component catalogue", "value": 2, "effects": "damage/action permission"}
- **extra**: {"trigger": "see component catalogue", "value": 3, "effects": "damage/action permission"}
- **regen**: {"trigger": "see component catalogue", "value": 6, "effects": "recovery"}

### legacy — hunter

- **primary**: {"trigger": "action", "range": 18, "accuracy": 2, "effects": [{"type": "damage", "modifier": 2, "multiplier": 1}, {"type": "modification", "piercing": 2}, {"type": "restriction", "kind": "suppression"}], "uses": null, "single": false}
- **suppress**: {"trigger": "see component catalogue", "value": 1, "effects": "restriction"}
- **pierce**: {"trigger": "see component catalogue", "value": 2, "effects": "modification"}
- **breach**: {"trigger": "see component catalogue", "value": 1, "effects": "modification"}

### legacy — sentinel

- **primary**: {"trigger": "action", "range": 18, "accuracy": 1, "effects": [{"type": "damage", "modifier": 1, "multiplier": 1}], "uses": null, "single": false}
- **block**: {"trigger": "see component catalogue", "value": 1, "effects": "protection"}
- **watch**: {"trigger": "see component catalogue", "value": 1, "effects": "damage/action permission"}

## Pricing results

| Model | Aggregate internal/display value across 31 profile records (includes alternate forms) |
|---|---:|
| A_highest_base | 1652 |
| B_highest_complete | 1581 |
| C_limited | 1579 |
| D_half | 797 |
| E_third | 535 |
| F_fifth | 325 |
| G_component_half | 843 |

No profile price is final: 22 canonical profiles have unresolved specialized behaviors; alternate-state records are not independently deployable. See raw JSON for per-profile and simulation results. Mercury pending metadata repaired in derived inventory (archived source serialized a string as characters). All prior full army results are historical controls, not results of this modular harness.
