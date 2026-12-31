# Content: Families, Versions and Rules

## Elements

Fire > Wind > Earth > Water > Fire. Light and Dark are each strong against the other. (verified, gbf.wiki/Elements)

- Advantage: +50% in the Elemental column, 25% less damage taken, better debuff and crit odds.
- Disadvantage: -25% dealt, 50% more taken.
- Multi-element foes give no bonus. Some bosses cut damage from every element except their weak one.
- Build in the element that beats the boss unless the fight forces otherwise (Hexa solo knocks out allies not matching the MC element; Odious cuts all but one element by 90%, see below).

## Telling versions apart

Many names cover several fights with different HP, omens, cancel conditions and rules. Getting the version wrong invalidates a whole comp, so settle it first. If the player's wording is ambiguous, ask.

| Signal | Meaning |
|---|---|
| "(Raid)" suffix | The co-op version of something that also has a quest or summon page |
| "(Hard)" suffix | Higher-star co-op variant, usually 6 players, no elixirs, higher HP and harsher cancel conditions |
| "(Free Quest)", or listed under a quest such as "Heart of the Conqueror" or "Arrival of the Verboten" | Solo version |
| Bare boss name | Often the summon page, not the fight. Follow the hatnote |

Pattern inferred from wiki page names (inference). Always confirm on the page itself.

## Friend summon availability

- Arcarum / Replicard Sandbox and Solomonis runs: **no friend summon** (verified in game, 2026-10-05).
- Fight-specific rules (e.g. solo Free Quests) are read live from the raid or quest page, never stored here.
- Other solo content: check the quest page. Do not assume.
- Where there is no friend summon, the main summon is the only main aura. Plan the grid around that.

## Raid families and tiers

Snapshot from gbf.wiki/Raids, last edited 2026-09-18. New raids land roughly monthly, so check that page for anything newer.

| Tier | Family |
|---|---|
| 1-2* | Omega HL, Omega II HL, Ennead |
| 3* | Malice / Menace |
| 4* | Huanglong & Qilin, Lucilius, Four Primarchs, Lindwurm |
| 5* | Omega III HL |
| 5-6* | Six-Dragon (Wilnas, Wamdus, Galleon, Ewiyar, Lu Woh, Fediel) |
| 6* | Nightmare (Proto Baha, Akasha, Grand Order, Ultimate Bahamut), Odious |
| 7* | Odious (Hard), Revans (Mugen, Diaspora, Siegfried, Seofon, Cosmos, Agastia), Mastery Trials (Martial, Esoteric, Virtuosic) |
| 8* | Super Ultimate Bahamut |
| 9* | Hexachromatic Hierarch, Dark Rapture Zero |
| Unlimited | Destruction Incarnate (Versusia Genesis) |

Belial, Beelzebub and Ultimate-tier entries were not in the fetched summary. Do not invent star ratings for them.

## Battle system V1 vs V2

V2 content (gbf.wiki/Battle_System_2.0, 2026-08-13): Shenxian, Exo Crucibles, Replicard Sandbox, Ennead, Lindwurm, Six-Dragon, Odious, Pride of the Ascendant S2, Beelzebub, Belial, The World, Revans, Super Ultimate Bahamut, Hexachromatic Hierarch, Dark Rapture Zero, Destruction Incarnate. Everything else defaults to V1. New endgame content is almost always V2.

What V2 changes:
- No mode bar. Overdrive and Break become status effects.
- Omens appear only at end of turn, never more than one per turn. Two kinds: Stance (yellow) and Incanted (purple).
- Some omens cannot be cancelled once shown.
- Guard and Auto Guard exist (Auto Guard works in semi and full auto).
- Fated Chain exists.

Some fights nullify omen-skip effects entirely, so cancel conditions must be met directly (Hexa is the known case). Check the raid page.

Details of all of these: `references/combat.md`.

## Odious system

Six Odious raids, 6* Impossible, V2. The element on gbf.wiki/Odious_Raids is the **boss's element, and the element of the weapons and summon it drops**. You fight it in the element that beats it, so the weapons a raid drops are for a different raid.

| Raid | Boss, weapon and summon element | Fight it in | Weapons to bring |
|---|---|---|---|
| Prosperity Verboten: Belmervolk | Fire | Water | Mortality Verboten |
| Mortality Verboten: Nihuyvintae | Water | Earth | Desire Verboten |
| Desire Verboten: Narophirmidas | Earth | Wind | Liberation Verboten |
| Liberation Verboten: Macutanmacar | Wind | Fire | Prosperity Verboten |
| Knowledge Verboten: Papahlukruva | Light | Dark | Sanctity Verboten |
| Sanctity Verboten: Zamalvoch | Dark | Light | Knowledge Verboten |

Confidence: Nihuyvintae and Zamalvoch rows read from raid pages (2026-10-06, 2026-11-18). Belmervolk, Narophirmidas and Papahlukruva rows are player-reported. The Macutanmacar row follows the pattern (inference). Read the raid page's "reduced damage from elements other than" line before building.

**The 90% rule.** Each Odious raid cuts damage from every element except one by 90%. The page states which, verbatim: Nihuyvintae (Hard), a water raid, reads "Enemies take 90% reduced damage from elements other than Earth", and its battle-wide aura boosts Earth allies using equipped Earth Odious weapons. So the allowed element is the one that beats the boss, and the matching Odious weapons come from a different Odious raid (Earth Odious weapons drop from Desire Verboten). Read the line on each raid page rather than deriving it.

- Unlock: Rank 151, clear the quest "Arrival of the Verboten", have Party Set Extra (from Replicard Sandbox).
- (Hard) versions: 7*, 6 players, Rank 200, need the base clear, no elixirs. Exist for Nihuyvintae (2026-07-28) and Belmervolk (2026-09-18) as of 2026-10-05. Expect the rest to follow.
- **Off-element units** (anything but the allowed element) are there for utility or cancel-condition counting, not damage. Say which when recommending one.
- **Odious weapons and Taboo skills work in all content** (player-confirmed 2026-10-13). Odious raids add an extra boost on top (the battle-wide aura below), the same way Omega M3 raids boost their own weapons. Outside Odious raids, value an Odious grid on its Taboo skills, Odious summon and Befoulments like any other grid; never rule it out by content. Whether outside content a grid outperforms the player's Omega or Magna grid is a calc or in-game question.
- The Taboo/Odious column is boosted only by Odious summons and Exorcision. Primarch backline passives touch Normal and Omega columns, never Taboo. Before slotting any backliner for a column buff, confirm the column matches the grid in use.
- **Befoulment, Permeation and Exorcision are three different numbers** (gbf.wiki/Befoulments, edited 2026-06-13). Never mix them:
  - **Befoulment (BF):** the random penalty skill itself: a type plus a % value, rolled when the weapon drops.
  - **Permeation (Prm):** how badly the copy was befouled from the start. Higher is worse. Fixed for life; Exorcision never changes it. The in-game weapon list overlay "Prm 4 / -9.6%" means Permeation 4 and the current Befoulment value, **not** Exorcision 4.
  - **Exorcision Lvl:** raised by spending Fellcores. Starts at 1, max 5 per weapon. Each level shrinks the Befoulment value by a random amount. This, never Permeation, is what Odious summon auras and Odious raid auras count ("per Exorcision lvl of equipped ... Odious weapons"). Read it on the weapon detail screen.
  - BF types and lvl-1 ranges: ATK Lowered -6 to -16%; DEF Lowered -13 to -33%; Multiattack Rate Lowered -10 to -25%; C.A. DMG Lowered, Skill DMG Lowered and HP Lowered -22 to -50%; Turn DMG 6 to 16%; Debuff Success Rate Lowered -6 to -16%. HP Lowered and Turn DMG share one icon, so read the hover text. A value alone does not identify the type: ranges overlap once Exorcision shrinks them. In game data the type has an id: 2873 ATK, 2874 Skill DMG, 2875 C.A. DMG, 2877 Multiattack, 2878 Debuff Success, 2879 HP, 2880 DEF, 2881 Turn DMG (one account's payload icon names, 2026-12-07).
- Every Odious weapon carries one random Befoulment. Exorcision shrinks it and also scales the Odious summon aura. Inheritance does not carry the source weapon's Befoulment, which makes inheritance the reroll route. Same-type Befoulments stack, so spread types across weapons. Rank the types after fixing the play style, never from a flat avoid list: for a C.A. setup, C.A. DMG Lowered is the worst type; with charge attacks off it costs nothing. HP Lowered is mild unless the raid has an HP check or flat damage to survive. Debuff Success Lowered matters where the raid counts debuffs. Skill DMG Lowered subtracts from the skill's multiplier, so it is small on skills already at their cap (gbf.wiki/Befoulments, edited 2026-12-29).
- A battle-wide aura scales on Exorcision level of equipped same-element Odious weapons. On the two raid pages read with a stated maximum it stops at 20 levels in total, which is four weapons at 5/5: 1% per level up to 20% in a normal version, 2% up to 40% in a Hard one (gbf.wiki, both edited 2026-11-30). Past 20, choose weapons for their skills and Befoulment. Other raids: read the page. Check Exorcision (weapon detail screen, 1 to 5 each) before diagnosing survivability. Permeation does not count.
- Each raid has a conditional chest with its own condition. Read the raid page.

## Event and rotating content

Unite and Fight (Guild Wars) runs roughly every 2 to 3 months against a rotating element. Rise of the Beasts, Dread Barrage and story events are also scheduled. Never answer "when" or "what element" from memory or from the element rotation. Open the live event page. Guides reuse page addresses between events, so confirm the boss name and event date on the page before using its HP or mechanics. To prepare for one, use `gbf-farm-planner`.

Arcarum (classic) is a solo TP dungeon. Replicard Sandbox is its successor. Evokers come from fully forging Arcarum summons.
