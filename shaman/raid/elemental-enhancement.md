# Elemental-Enhancement Shaman — Raid (group)

[Shaman](../README.md) > [Raid (group)](README.md) > Elemental-Enhancement

*A melee shaman: Enhancement's Stormstrike and Flurry with Elemental's shock and Fire Nova talents.* (a hybrid: Elemental/Enhancement).

**[Elemental-Enhancement — Raid](../research/raid/builds/elemental-enhancement-ml-raid.md)** (17/29/5) — [open the talent tree](https://talentsforever.com/shaman/60/053303102-05303031005100224-05-12)

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull, then keep up all fight:** **Windfury Totem**, **Strength of Earth Totem**, **Mana Spring Totem**, **Magma Totem**.

**Then press the first one that is ready**, top to bottom:

1. **Flame Shock**: keep it on the target
2. **Stormstrike**
3. **Lightning Bolt** when you have exactly 5 stacks of Maelstrom Weapon
4. **Earth Shock**
5. **Fire Nova**

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

This hybrid is a melee shaman: Enhancement's **Stormstrike**, **Flurry** and **Maelstrom Weapon** with Elemental's **Elemental Devastation**, **Call of Flame** and **Trial by Fire**. It plays the Enhancement raid list: **Flame Shock**, **Stormstrike**, an instant **Lightning Bolt** at 5 **Maelstrom Weapon** stacks, **Earth Shock** and **Fire Nova** between your swings, which with **Windfury Weapon** do the most damage; **Windfury Totem**, **Strength of Earth Totem**, **Mana Spring Totem** and **Magma Totem** down. 1003 DPS in a full raid.

**Why it works**

- Before the pull, drop **Windfury Totem**, **Strength of Earth Totem** and **Mana Spring Totem**; the list recasts each of them, and **Magma Totem**, when it has 2 seconds left. **Windfury Totem**: since Blizzard's change of 2026-11-10 it works together with your own **Windfury Weapon**, for you and for your party's melee.
- **Stormstrike** is your main button: 8% of your base mana, a hit for 100% of your weapon damage and 20% more on your next **Lightning Bolt**, **Chain Lightning** or **Earth Shock**; with **Improved Stormstrike** each one keeps half your mana regeneration going while you cast for 15 seconds.
- **Flame Shock** whenever the burn is off the target, **Earth Shock** on every other free shock. Your Elemental points shape them: 3 points in **Reverberation** bring the shared cooldown to 5.4 seconds, **Concussion** adds 5% to **Earth Shock** and your bolts, **Shamanistic Focus** makes them 45% cheaper, and **Call of Flame** adds 15% to **Flame Shock**, **Fire Nova** and your Fire totems.
- **Lightning Bolt** only at 5 stacks of **Maelstrom Weapon**, when it is instant and free. This build takes 4 of the 5 points, so the stacks come a little slower than in the Enhancement build.
- **Magma Totem** is your Fire totem from the pull (one Fire totem at a time): it burns everything within 8 yards for 73 Fire damage every 2 seconds, and **Trial by Fire** stretches it to 40 seconds, so about 5 a fight. The list drops it again when it has 2 seconds left.
- **Fire Nova** last: it erupts around your Fire totem, so keep the totem within 10 yards of the boss. **Trial by Fire** makes it 20% stronger on a 6-second cooldown; adding Fire Nova to the Enhancement list measured about 7% more damage in the rotation search.
- **Elemental Devastation** turns every spell crit into 9% more melee crit chance for 10 seconds, which feeds **Flurry**: another reason to keep a shock going between swings. The five Restoration points are **Tidal Focus**: 5% more chance to hit.
- Put **Windfury Weapon** on your weapon with a sharpening stone or Shadow Oil on top: in Forever an imbue and a stone or oil stack, and **Elemental Weapons** makes the Windfury attacks 40% stronger. Keep it on: the re-tune of 2026-11-17 measured **Rockbiter Weapon** about 10% worse in a full raid.

**Caveats**

- No **Rage of the Farseer** in this build: use your trinkets at the pull; your potion is a mana potion, for when your mana runs low.
- Mana: **Improved Stormstrike** and **Shamanistic Focus** pay for the shocks; with only your own buffs the simulator's build still runs short for part of a 3-minute fight. Use a mana potion when low, and do not hold shocks back.
- Several targets: **Magma Totem** and **Fire Nova** hit every enemy within 8 and 10 yards of your Fire totem. You can have only one Fire totem out; **Totemic Call** brings it to you, with your other totems.
- For a **Lightning Bolt** caster, play Elemental: this split is a melee build.
- The page's full-raid number counts a party **Windfury Totem**: since Blizzard's change of 2026-11-10 it works together with your own **Windfury Weapon**.

**When to change it**

- In the last 10 seconds, skip **Flame Shock** (its burn would not finish) and use **Earth Shock**.
- In a party of warriors and rogues, your **Windfury Totem** serves them too: keep it down rather than another Air totem.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Elemental | 17 | Concussion 5, Elemental Devastation 3, Reverberation 3, Call of Flame 3, Elemental Focus 1, Trial by Fire 2 |
| Enhancement | 29 | Thundering Strikes 5, Ancestral Knowledge 3, Mental Dexterity 3, Elemental Weapons 3, Shamanistic Focus 1, Flurry 5, Stormstrike 1, Mental Quickness 2, Improved Stormstrike 2, Maelstrom Weapon 4 |
| Restoration | 5 | Tidal Focus 5 |

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-17 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1003 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 899 | - |
| True Pre-BiS | 1003 | +11.6% over Easy Pre-BiS |
| True BiS | 1003 | +11.6% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.8.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Skyfury Helm](https://www.wowhead.com/forever/item=20134) | quest: The Darkreaver Menace | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Magister's Mantle](https://www.wowhead.com/forever/item=16689) | Ras Frostwhisper, Scholomance, about 18% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) | Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Magister's Robes](https://www.wowhead.com/forever/item=16688) | General Drakkisath, Blackrock Spire, about 10% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Highlander's Lizardhide Girdle](https://www.wowhead.com/forever/item=20046) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687) | Baron Rivendare, Stratholme, about 11% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Malown's Slam](https://www.wowhead.com/forever/item=13393) | Postmaster Malown, Stratholme, about 17% a run | [Enchant 2H Weapon - Lesser Strength](https://www.wowhead.com/forever/item=249513) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.2% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 0.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.2% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Pyrite x4, Rosecap x4 |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same (loses the Magister's Regalia 3-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Magister's Regalia 3-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Royal Tribunal Cloak](https://www.wowhead.com/forever/item=13376), about 0.4% less<br>dungeon, Magistrate Barthilas, Stratholme | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about the same (loses the Magister's Regalia 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about the same as the 2nd (loses the Magister's Regalia 3-piece bonus)<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same as the 2nd<br>The Beast, Blackrock Spire, about 21% a run | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Voone's Vice Grips](https://www.wowhead.com/forever/item=13963), about 0.8% less<br>quest: Maxwell's Mission | [Gauntlets of Accuracy](https://www.wowhead.com/forever/item=18349), about the same as the 2nd<br>Illyanna Ravenoak, Dire Maul, about 23% a run | - |
| Waist | [Highlander's Chain Girdle](https://www.wowhead.com/forever/item=20043) **PvP**, about the same<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about the same (loses the Magister's Regalia 3-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 1.0% less (loses the Magister's Regalia 3-piece bonus)<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about the same<br>Kirtonos the Herald, Scholomance, about 18% a run | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about the same as the 2nd<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.1% less<br>quest: Blackmaw Reclamation | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 31% a run | [Slavedriver's Cane](https://www.wowhead.com/forever/item=13372), about 0.5% less<br>dungeon, Ramstein the Gorger, Stratholme | - |
| Ranged/relic | [Totem of Charged Flames](https://www.wowhead.com/forever/item=263412), about 0.4% less<br>quest: Call of Fire | not raced | - |

*Hit: melee (main hand) 7.9% of 8%; spells 14.9% (cap 17%).*
*Set bonuses on: Magister's Regalia (3pc).*
*Set bonus not simulated: Magister's Regalia (2 pieces): +8 All Resistances.*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Face of The Five Thunders](https://www.wowhead.com/forever/item=227021), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Skyfury Helm](https://www.wowhead.com/forever/item=20134), about the same as the 2nd<br>quest: The Darkreaver Menace | - |
| Neck | [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.3% less<br>dungeon, Hydrospawn, Dire Maul | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.3% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.1% less (loses The Five Thunders 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133), about 0.3% less (loses The Five Thunders 6-piece bonus)<br>quest: The Darkreaver Menace | [Gordok's Gauntlets](https://www.wowhead.com/forever/item=18367), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>quest: Unfinished Gordok Business | Essence of Earth x4 |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614), about the same (loses The Five Thunders 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.9% a run; Doctor Theolen Krastinov (1.9%) drops it too | [Windseeker's Belt](https://www.wowhead.com/forever/item=272410), about 0.6% less (loses The Five Thunders 6-piece bonus)<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486), about 0.4% less<br>crafted, Leatherworking | [Sentinel's Lizardhide Pants](https://www.wowhead.com/forever/item=22750) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.5% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.3% less<br>quest: Blackmaw Reclamation | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.4% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.5% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Brain Hacker](https://www.wowhead.com/forever/item=1263), about 0.6% less<br>auction house | [Malown's Slam](https://www.wowhead.com/forever/item=13393), about 1.5% less<br>Postmaster Malown, Stratholme, about 17% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about the same<br>Magmus, Blackrock Depths, about 19% a run | [Totem of the Maelstrom](https://www.wowhead.com/forever/item=272432), about 0.3% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals<br>*May be the best:* [Totem of Tides](https://www.wowhead.com/forever/item=22345), about 0.4% less on its stats alone (its effect is not simulated) | - |

*Hit: melee (main hand) 8% of 8%; spells 15% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.1% DPS on the same fights, measured on 2026-12-12 with the simulator of that date): Main hand: [Premier Grand Marshal's Demolisher](https://www.wowhead.com/forever/item=272858) in place of [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Skyfury Helm](https://www.wowhead.com/forever/item=20134), about 0.5% less<br>quest: The Darkreaver Menace | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.3% less<br>dungeon, Hydrospawn, Dire Maul | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.3% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Wildheart Bracers](https://www.wowhead.com/forever/item=16714), about 0.2% less (loses The Five Thunders 6-piece bonus)<br>Shrieking Banshee, Stratholme, about 4.7% a run; Crimson Inquisitor (4.2%) and Wailing Banshee (3.9%) drop it too | [Skirmisher's Mail Bracers](https://www.wowhead.com/forever/item=252572) *(you need Leatherworking)*, about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133), about 0.3% less (loses The Five Thunders 6-piece bonus)<br>quest: The Darkreaver Menace | [Gordok's Gauntlets](https://www.wowhead.com/forever/item=18367), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>quest: Unfinished Gordok Business | Essence of Earth x4 |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614), about the same (loses The Five Thunders 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.9% a run; Doctor Theolen Krastinov (1.9%) drops it too | [Windseeker's Belt](https://www.wowhead.com/forever/item=272410), about 0.6% less (loses The Five Thunders 6-piece bonus)<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486), about 0.4% less<br>crafted, Leatherworking | [Bloodmail Legguards](https://www.wowhead.com/forever/item=14612), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.3%) drops it too | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 0.5% less (loses The Five Thunders 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.5% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.3% less<br>quest: Blackmaw Reclamation | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.4% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.5% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Brain Hacker](https://www.wowhead.com/forever/item=1263), about 0.6% less<br>auction house | [Malown's Slam](https://www.wowhead.com/forever/item=13393), about 1.5% less<br>Postmaster Malown, Stratholme, about 17% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about the same<br>Magmus, Blackrock Depths, about 19% a run | [Totem of the Maelstrom](https://www.wowhead.com/forever/item=272432), about 0.3% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals<br>*May be the best:* [Totem of Tides](https://www.wowhead.com/forever/item=22345), about 0.4% less on its stats alone (its effect is not simulated) | - |

*Hit: melee (main hand) 8% of 8%; spells 15% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.1.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Face of The Five Thunders](https://www.wowhead.com/forever/item=227021), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.5% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.8% less (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | [Tunic of The Five Thunders](https://www.wowhead.com/forever/item=227016), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001), about 0.4% less<br>Tier 0.5 chain, sold by Deliana | [Tranquil Wristguards](https://www.wowhead.com/forever/item=279256), about 0.6% less (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006), about 0.8% less<br>Tier 0.5 chain, sold by Deliana | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | Essence of Earth x4 |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018), about 0.2% less<br>Tier 0.5 chain, sold by Deliana | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486), about 0.3% less<br>crafted, Leatherworking | [Sentinel's Lizardhide Pants](https://www.wowhead.com/forever/item=22750) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007), about 0.1% less<br>Tier 0.5 chain, sold by Deliana | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616), about 0.7% less (loses The Five Thunders 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.6% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.6% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.4% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Brain Hacker](https://www.wowhead.com/forever/item=1263), about 0.4% less<br>auction house | [Forest Defender's Axe](https://www.wowhead.com/forever/item=279260), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about the same<br>Magmus, Blackrock Depths, about 19% a run | [Totem of the Maelstrom](https://www.wowhead.com/forever/item=272432), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals<br>*May be the best:* [Totem of Tides](https://www.wowhead.com/forever/item=22345), about 0.2% less on its stats alone (its effect is not simulated) | - |

*Hit: melee (main hand) 8% of 8%; spells 15% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.1% DPS on the same fights, measured on 2026-12-14 with the simulator of that date): Main hand: [Premier Grand Marshal's Demolisher](https://www.wowhead.com/forever/item=272858) in place of [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Chest (Bloodmail Hauberk), Hands (Bloodmail Gauntlets), Waist (Bloodmail Belt), Legs (Bloodmail Legguards), Feet (Bloodmail Boots), Trinket (Highborne Research Tablet): the raid items (Head, Neck, Shoulders, Back, Wrist, Finger, Finger, Main hand) break True Pre-BiS's The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spiritcaller Crown](https://www.wowhead.com/forever/item=280957) *(a raid reward)* | Corrupted Helm of the Harbinger from Onyxia (Onyxia's Lair; 57%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Spiritcaller Spaulders](https://www.wowhead.com/forever/item=280956) *(a raid reward)* | Corrupted Pauldrons of the Harbinger from Kathris (Hyjal Summit; seen in 25 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Bloodmail Hauberk](https://www.wowhead.com/forever/item=14611) *(True Pre-BiS's Chain of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) drops it too | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Vambraces of Echoing Stone](https://www.wowhead.com/forever/item=279494) *(a raid reward)* | Amethrax, The Barrow Deeps, about 1.5% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) *(True Pre-BiS's Fists of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) *(True Pre-BiS's Cord of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | Lord Alexei Barov, Scholomance, about 2.9% a run; Doctor Theolen Krastinov (1.9%) drops it too | - |
| Legs | [Bloodmail Legguards](https://www.wowhead.com/forever/item=14612) | Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.3%) drops it too | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) *(True Pre-BiS's Treads of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Ring of Violet Diamonds](https://www.wowhead.com/forever/item=278921) *(a raid reward)* | Amethrax, The Barrow Deeps, about 6.6% a kill | - |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Abysswalker Greathammer](https://www.wowhead.com/forever/item=280206) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Skyfury Helm](https://www.wowhead.com/forever/item=20134), about 0.8% less (loses The Spiritcaller's Rage 2-piece bonus)<br>quest: The Darkreaver Menace | [Blue Dragonscale Helm](https://www.wowhead.com/forever/item=252604), about the same as the 2nd (loses The Spiritcaller's Rage 2-piece bonus)<br>crafted, Leatherworking | - |
| Neck | *without the raids:* [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.5% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses The Spiritcaller's Rage 2-piece bonus)<br>crafted, Tailoring | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd (loses The Spiritcaller's Rage 2-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | *without the raids:* [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.8% less (loses the Bloodmail Regalia 5-piece bonus)<br>crafted, Leatherworking | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.0% less (loses the Bloodmail Regalia 5-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | *without the raids:* [Tranquil Wristguards](https://www.wowhead.com/forever/item=279256), about 0.6% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Prowler's Leather Bracers](https://www.wowhead.com/forever/item=252539) *(you need Leatherworking)*, about the same as the 2nd<br>crafted, Leatherworking | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133), about 1.0% less (loses the Bloodmail Regalia 5-piece bonus)<br>quest: The Darkreaver Menace | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Bloodmail Regalia 5-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 0.3% less (loses the Bloodmail Regalia 5-piece bonus)<br>crafted, Tailoring | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 1.1% less (loses the Bloodmail Regalia 5-piece bonus)<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.3% less (loses the Bloodmail Regalia 5-piece bonus)<br>crafted, Leatherworking | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486), about the same as the 2nd (loses the Bloodmail Regalia 5-piece bonus)<br>crafted, Leatherworking | - |
| Feet | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about 1.0% less (loses the Bloodmail Regalia 5-piece bonus)<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about the same as the 2nd (loses the Bloodmail Regalia 5-piece bonus)<br>Kirtonos the Herald, Scholomance, about 18% a run | - |
| Finger | *without the raids:* [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | *without the raids:* [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.6% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.6% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.4% less<br>Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without the raids:* [Brain Hacker](https://www.wowhead.com/forever/item=1263), about 0.4% less<br>auction house | [Forest Defender's Axe](https://www.wowhead.com/forever/item=279260), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about the same<br>Magmus, Blackrock Depths, about 19% a run | [Totem of the Maelstrom](https://www.wowhead.com/forever/item=272432), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals<br>*May be the best:* [Totem of Tides](https://www.wowhead.com/forever/item=22345), about 0.2% less on its stats alone (its effect is not simulated) | - |

*Hit: melee (main hand) 8.1% of 8%; spells 15.1% (cap 17%).*
*Set bonuses on: The Spiritcaller's Rage (2pc), Bloodmail Regalia (2pc), Bloodmail Regalia (3pc), Bloodmail Regalia (4pc), Bloodmail Regalia (5pc).*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV9oW1UYv9+559775Uts0mPanh3nyCLVcDH1Jull0z30tirog6yNCr65Brf2gnbDFO2bay0oZerwrdWBs/MP4jqtINYHmX2qe5ApUsG9jMKwDgoVIYP5IucmrUnUF2Hse0ju+X2/78+P34FDexFSICEDOTgC43ACTgK8DvAewMcAIhFlmc4eBPVRDO2Uo14mBz88A3IjTjZ+MSXfCYjj5zNADl48DfKPQ+TgZzMgaxr59jTI3w8Rxw/OAHH8/l0NXpiJqh38+TzIU7r87AUgE2crutOSJm5tJ8nGH8blq2kyiOOfS5D1U2thbv1s0qtVhrfvngM2G74NrFZZAFx5dnH009FfBj+BxKnw2mLyWuHN8NfF5FWYDYcwEgEBfM32eX6p5JUKXjHv+SUv+vT8gucVi/15z19jcJmZG+ycQ/upizpu2nGKPV0NJ8YyTzw8PAcMWRbJJp4veVXqIlQ2cfzmhszGyCEr7/f5VUpTTDlk5UyslbMOWWTm+/9GOU7voKVm9NJIAy02o1d2uIUq9eyi11+R0Nij4FXFXWoPdbpJNAWrGJpC5gG/V3FiUoq9Sv0j6fUqi8xUrRKVJrN3UHwZsK5Ewo4mkVH76E63E7mw5kyGTCeIFau76toZ0MLQmtoZvI0xXW5nmG2MK2XBFXvIEAeUT33i/nZTKJElwvdBC/rt8fppWZ/wy1AbBuIBlaeU24EgzA0wtHKCwgZI6n4ynBh7/mjmqdEXx45OZsrHJ0cnw+MTolfdExVYrQUdlBg8/OguTZruG/CfPbpVekiQlbPw8kgKtBYyvReqglT9zvz0Goh+VaT7RC/FLnENrdyQJN1uBBFfjdxYidyIxvu6Q45w8yURV/Vr4ODSiEgoUkh2zsL5mnTXoXVFMaIO0yNiiLrdNNoidh31nNXpRtMSJZch0ViGpSwJ1ON2oSWsVabNpAWmB3HcKjfM2Cq3TmyVaf67zJaF/5fmYleT4QJ/5HWzN9kabLPnpk0jinRwE2x96xGyb5kxDRknjwWd+t8w+oI9C/M6vhvYfyyK9YHiJpM8M+BeZMZticlg5+uWxr3nb/mcB6Pf8rlgsAEER/QrMg/Rwbg64Jr4Vc9Q02PjwUEI4DEYhmdgHE7AFEzxvwYAo/H8TA==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV1oHNUXn3PnzszZk/2Y3G6S2/vvv2xXosvgxtndDK32IZuooA/SZFXwzSbYpgOaFjdIwAcbLCjBD/AhkPjgR/ogfhSMVIxgKXlKK+giEtQ+WCLBWFitCFsoCHJnNzG76otQPA8z9/7O755zfvwuXNqH4IKEDOTgKJyAU3Aa4EWANwHeARDxKMt09hCo92Jou456lhz87HxK/rKHbPxoRn5jE8fP6wly8PWaK387TA7W6gn5Q5IcvFRPyF818kU9IZ9PE8eLEfNCs4CDX9YT8vskcZyvucTx93kgjh+e099v54Fs3JyUPx8mgzi+cR6ygbsW5tbfSvmNidHr/58DdiZ8DVhjYhFw5fGl8ffHvxt+F+IvhZtLqc3CK+GPS6mrcCYcwUgIlOFTtt8PSiW/VPCLeT8o+dHSDwq+XywO5v1gjUGNmRvsrEMHqIeSN+0uij1aDacmMw/dOzoHDFkWySaeL/lV6iFUWv6FGzIbI4esfDAQVClNMeWQlTOxUck6ZJGZH/wT5Ti7jZZ2o5fHWmhxN3plm1uoUt8Oeu05Ca05Cn5V/E/tpW4vhaZgE4amkHkw6FecmJRin1J/Sfr9yiLTbUxER1PZBHUtAzaVSNjWJDJqP+3xupELa85kyHSCWLG6o66TAW0MramTwTsYs5VOhtnBuFIRXLF7DHFQBTQg7uw0heJZInwbtKCfHmzulvUOPw61YSDuUnlyvSSCMDfA0MoJChsgqffhcGryyWOZR8afnjw2namcnB6fDk9OiX51W3TAaj+QpPjwkft3aNL0XoZ/rNGr0iOCrJyFtTEXtBYy/aeqglTzznz9AohBVaQ7RD/FLnMNrdyQJL1eBNG1GrmxErkRtQ90hRzh1jOiSzWvgYPnxkRckUKycxYuNKS3Du0jijF1hO4TI9TrpdEWsWuo+6zOtoqWKLUM8dYwzLUkUJ/Xg5awVpk2kxaZbsSxXmmZUa+0d2yXaf69zLaB/5XmYs8uwwV+xZtmb7E1uM6emDWNKNLlm2DrW4+QfdWMacg4fbzcrf+GMVDeu7ig49LQgeNRrA8Vt5jkmSHvIjP+k5gub69uadz+wS3vc3f0rZwtD7eA8lH9kixAtDGuDnkmftI3suvB8eEQlOEBGIXH4AScghmY4X8MAD2WAW0=)
- True BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV1oHNUXn3PnzszZk/2Y3G6S2/vvv2xXosvgxtndDK32IZuooA/SZFXwzSbYpgOaFjdIwAcbLCjBD/AhkPjgR/ogfhSMVIxgKXlKK+giEtQ+WCLBWFitCFsoCHJnNzG76otQPA8z9/7O755zfvwuXNqH4IKEDOTgKJyAU3Aa4EWANwHeARDxKMt09hCo92Jou456lhz87HxK/rKHbPxoRn5jE8fP6wly8PWaK387TA7W6gn5Q5IcvFRPyF818kU9IZ9PE8eLEfNCs4CDX9YT8vskcZyvucTx93kgjh+e099v54Fs3JyUPx8mgzi+cR6ygbsW5tbfSvmNidHr/58DdiZ8DVhjYhFw5fGl8ffHvxt+F+IvhZtLqc3CK+GPS6mrcCYcwUgIlOFTtt8PSiW/VPCLeT8o+dHSDwq+XywO5v1gjUGNmRvsrEMHqIeSN+0uij1aDacmMw/dOzoHDFkWySaeL/lV6iFUWv6FGzIbI4esfDAQVClNMeWQlTOxUck6ZJGZH/wT5Ti7jZZ2o5fHWmhxN3plm1uoUt8Oeu05Ca05Cn5V/E/tpW4vhaZgE4amkHkw6FecmJRin1J/Sfr9yiLTbUxER1PZBHUtAzaVSNjWJDJqP+3xupELa85kyHSCWLG6o66TAW0MramTwTsYs5VOhtnBuFIRXLF7DHFQBTQg7uw0heJZInwbtKCfHmzulvUOPw61YSDuUnlyvSSCMDfA0MoJChsgqffhcGryyWOZR8afnjw2namcnB6fDk9OiX51W3TAaj+QpPjwkft3aNL0XoZ/rNGr0iOCrJyFtTEXtBYy/aeqglTzznz9AohBVaQ7RD/FLnMNrdyQJL1eBNG1GrmxErkRtQ90hRzh1jOiSzWvgYPnxkRckUKycxYuNKS3Du0jijF1hO4TI9TrpdEWsWuo+6zOtoqWKLUM8dYwzLUkUJ/Xg5awVpk2kxaZbsSxXmmZUa+0d2yXaf69zLaB/5XmYs8uwwV+xZtmb7E1uM6emDWNKNLlm2DrW4+QfdWMacg4fbzcrf+GMVDeu7ig49LQgeNRrA8Vt5jkmSHvIjP+k5gub69uadz+wS3vc3f0rZwtD7eA8lH9kixAtDGuDnkmftI3suvB8eEQlOEBGIXH4AScghmY4X8MAD2WAW0=)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Lizardhide Girdle (PvP: Arathi Basin, Honored), or Warpwood Binding without PvP, the same within 0.2%.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain; the flask alone is worth about 6%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +5.7% | 2 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +2.6% | 14 |
| Shadow Oil (main hand) | a chance on hit to deal Shadow damage (a proc), 30 min | +2.2% | 8 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +1.9% | 34 |
| Juju Power | +30 Strength, 30 min | +1.3% | 18 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +1.3% | 14 |
| R.O.I.D.S. | +25 Strength, 1 hour | +1.1% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Shadow Oil (main hand)**: Alchemy.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's The Blackrock Slicer. Not raced.
- **Dragonbreath Chili**: Cooking.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **Greater Arcane Elixir**: Alchemy.
- **R.O.I.D.S.**: A Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Mana Potion | restores mana, once a pull | +0.9% | 20 |
| Bear Bruscitti | +20 Strength (Well Fed), 15 min | +0.8% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.8% | 34 |
| Elixir of Nature Power | +40 nature damage, 1 hour | +0.7% | 14 |
| Demonic Rune | restores mana (costs some health), once a pull | +0.4% | 20 |

<details>
<summary>Where they come from</summary>

- **Major Mana Potion**: Alchemy.
- **Bear Bruscitti**: Cooked; the recipe drops in Winterspring.
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Elixir of Nature Power**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.1% | 14 |
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | about 0 | 14 |

<details>
<summary>Where they come from</summary>

- **Elixir of Fire Power**: Alchemy.
- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Elixir of the Mongoose
- [ ] 8 × Shadow Oil
- [ ] 34 × Dragonbreath Chili
- [ ] 18 × Juju Power (turn-in)
- [ ] 14 × Greater Arcane Elixir
- [ ] 14 × R.O.I.D.S. (turn-in)
- [ ] 20 × Major Mana Potion
- [ ] 26 × Bear Bruscitti
- [ ] 34 × Juju Might (turn-in)
- [ ] 14 × Elixir of Nature Power
- [ ] 20 × Demonic Rune

Optional (marginal or about 0 in the model):

- [ ] 14 × Elixir of Fire Power
- [ ] 14 × Greater Mageblood Elixir

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Ankh | Reincarnation |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.2% / -0.2% (seeds 1 / 2)
  - Dense Sharpening Stone for Shadow Oil (main hand): -1.6% / -1.7% (seeds 1 / 2)
- **What was left out, and why.**
  - Mageblood Elixir needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power, Elixir of Nature Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Fire Power, 1 Greater Arcane Elixir, 1 Elixir of Nature Power, 4 Bear Bruscitti, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 2 Shadow Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power, Greater Arcane Elixir, Elixir of Nature Power, Bear Bruscitti, Dragonbreath Chili, Juju Power, Juju Might, R.O.I.D.S..
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

