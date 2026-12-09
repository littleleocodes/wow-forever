# Discipline Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Discipline

**[Discipline — Raid healing](../research/raid/builds/discipline-ml-heal.md)** (29/22/0) — [open the talent tree](https://talentsforever.com/priest/60/10431503133001103-3150102323002--12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the healer lab (this project's healing model; healers are not in the community simulator), then raced against the spec's builds; it beat the hand-made build (Discipline — Penance / Divine Aegis / Power Infusion), which stays below as the alternative. A model of the beta, to check at launch.

## How to heal

The healer lab plays Discipline with the class's heal choices: **Penance** on the tank whenever it is ready, downranked **Greater Heal** on the tank, **Prayer of Healing** when the group drops below 60%, and **Power Word: Shield** and **Flash Heal** for emergencies. **Divine Aegis** and **Soul Warding** are what the deep Discipline points buy here; this build, the deep search's winner, takes neither **Power Infusion** nor **Renewed Hope**.

**Why it works**

- **Penance** goes on the tank whenever it comes off cooldown and he is missing most of what it heals: 425 healing at once and every second for 2 seconds, 385 mana less **Improved Healing**'s 15%. It heals more per mana than **Heal** and **Greater Heal**, and the healer lab measured about 4% more capacity than keeping it for emergencies.
- **Greater Heal** on the tank is your biggest heal. Start it when he is missing about half of what it heals and a boss swing is coming, at the lowest rank that covers the damage.
- In an emergency (anyone below 20% health): **Power Word: Shield** on the tank if Weakened Soul is gone, then **Penance** if it is ready, then a full-rank **Flash Heal**. **Soul Warding** removes the shield's 4-second cooldown and cuts its cost by 15%; **Improved Power Word: Shield** makes it absorb 20% more.
- Each critical direct heal leaves an absorb of 15% of the heal on the target (**Divine Aegis**, at most 1,200) and gives him 25% more armor for 15 seconds (**Inspiration**); **Holy Specialization** makes the crits more common.
- **Inner Focus** on a full-rank **Greater Heal** when the tank is missing more than half of one; **Prayer of Healing** when two or more of the group drop below 60% (the tuned policy; the default was 70%); **Renew** on the tank once he is missing a fifth of his health.

**Caveats**

- Mana runs out first. **Meditation** keeps half your regeneration going while you cast; the tuned policy takes a mana potion below 40% of your mana.
- The lab shields only in emergencies: shielding the tank every time Weakened Soul ends measured slightly worse there, because the shields cost mana the fight runs short of.
- Ranks far below your level get less from your healing power (a Forever change; the formula is our assumption). In our model **Greater Heal** ranks 3 to 5 lose nothing, so downranking within **Greater Heal** still pays.
- This build gives up **Power Infusion**, **Renewed Hope**, **Spiritual Guidance**, **Spiritual Healing** and **Prayer of Mending**; in the healer lab it holds about 6% less than the Holy page's build (0.65 against 0.69).
- **Silent Resolve** (3 points) cuts the threat your spells cause by 30%: the healer lab models no threat, so it measures nothing there.

**When to change it**

- **Litany of Light** (2 points) gives back 10% of a heal's base cost when it differs from your previous heal: alternate heals when two fit equally well. The second point measured +3.6% capacity in the healer lab (2026-11-09).
- With mana to spare, shield the tank more often: the lab's shields only went out in emergencies because mana ran out first.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 29 | Power in Light 1, Twin Disciplines 4, Silent Resolve 3, Holy Precision 1, Mental Strength 5, Mental Agility 3, Inner Focus 1, Improved Power Word: Shield 3, Meditation 3, Soul Warding 1, Penance 1, Divine Aegis 3 |
| Holy | 22 | Twilight Focus 3, Improved Renew 1, Holy Specialization 5, Divine Fury 1, Blessed Recovery 2, Inspiration 3, Holy Reach 2, Improved Healing 3, Litany of Light 2 |

## The numbers

Healing capacity 0.65 (the raid damage it heals through in this project's healer lab), 357 healing per second. Healers are not in the community simulator.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Bad Hat](https://www.wowhead.com/forever/item=260212) | quest: Deadliest Catch (Alliance) or quest: Deadliest Catch (Horde) | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141) | General Drakkisath, Blackrock Spire, about 25% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of the Exalted](https://www.wowhead.com/forever/item=13346) | Baron Rivendare, Stratholme, about 14% a run | - |
| Wrist | [Wyrmthalak's Shackles](https://www.wowhead.com/forever/item=13958) | quest: Maxwell's Mission (Alliance) or quest: Warlord's Command (Horde) | [Enchant Bracer - Mana Regeneration](https://www.wowhead.com/forever/spell=23795) (needs Essence of Water x2; Argent Dawn, Honored) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Faith Healer's Boots](https://www.wowhead.com/forever/item=22247) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Finger | [Rosewine Circle](https://www.wowhead.com/forever/item=13178) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) | Grand Crusader Dathrohan, Stratholme, about 17% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Penelope's Rose](https://www.wowhead.com/forever/item=15805) | quest: Kirtonos the Herald | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Cairnstone Sliver](https://www.wowhead.com/forever/item=9654) | quest: The Morrow Stone | - |


#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 60.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop); otherwise [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.5% less)* | world drop: the auction house, about 100 gold | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Virtuous Mantle](https://www.wowhead.com/forever/item=226951) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Virtuous Bracers](https://www.wowhead.com/forever/item=226949) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) (needs Living Essence x6; Argent Dawn, Revered) |
| Hands | [Virtuous Mitts](https://www.wowhead.com/forever/item=226950) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Virtuous Belt](https://www.wowhead.com/forever/item=226948) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812) *(no raced alternative in the records)* | world drop: the auction house, about 130 gold | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) (needs Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4) |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761) | Death Knight Darkreaver, Scholomance, about 25% a run | - |


#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.2. It differs from True Pre-BiS in Neck (Wavefront Necklace, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Wavefront Necklace](https://www.wowhead.com/forever/item=20685) *(a summoned Abyssal lord's drop: a group fight; otherwise [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141), not raced)* | Lord Skwol, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 32% a kill by Classic's counts | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Virtuous Mantle](https://www.wowhead.com/forever/item=226951) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Virtuous Bracers](https://www.wowhead.com/forever/item=226949) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) (needs Living Essence x6; Argent Dawn, Revered) |
| Hands | [Handguards of Conviction](https://www.wowhead.com/forever/item=273925) *(a raid reward, from 2026-12-09; otherwise [Virtuous Mitts](https://www.wowhead.com/forever/item=226950), not raced)* | a raid of 2026-12-09, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Virtuous Belt](https://www.wowhead.com/forever/item=226948) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812) *(no raced alternative in the records)* | world drop: the auction house, about 130 gold | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) (needs Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4) |
| Ranged/relic | [Torch of Light](https://www.wowhead.com/forever/item=279246) *(a raid reward, from 2026-12-09; otherwise [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), not raced)* | a raid of 2026-12-09, Enchanting | - |


*Healer sets are chosen by the stat weights of this project's healer lab (healers are in no community simulator), with the lists' pools and rules and each list taking the list below's set when that is better; not yet for healers: set bonuses and item effects (the lab does not value them), no-PvP and faction sets, a check against published lists (the next pass).*

## Other builds of this spec

- [Discipline — Penance / Divine Aegis / Power Infusion](../research/raid/builds/disc-penance-healer.md) (31/20/0) — [open the talent tree](https://talentsforever.com/priest/60/005203031330011531-215050030301--12)

## Builds that play as a hybrid

- Discipline/Holy — Smite (31/17/3): 30+ points in Discipline, but it plays as the [Smite](smite.md); it is ranked there

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309). Simulations, not in-game measurements. Do not hand-edit.*

*The live client is 1.60.1.71346 (2026-12-09); the spell and talent text these pages quote is on 1.60.1.71309; an update follows.*

