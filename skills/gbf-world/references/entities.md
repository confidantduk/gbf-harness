# Entities: Characters, Weapons, Summons, Classes

## Characters

- Each character has one element, a race, a style (Attack, Defense, Heal, Balance, Special; the wiki says style does not describe the kit), and up to two weapon specialties (+20% ATK from a matching weapon).
- **Variants are separate units.** Seasonal (Summer, Yukata, Valentine, Holiday, Halloween, Formal), Grand and element versions are different characters with different kits and elements. Players often write them with prefixes: S. Summer, Y. Yukata, V. Valentine, F. Formal, G. Grand, H. Holiday or Halloween. Keep the prefix; never merge variants.
- If a roster is loaded and a unit is not in it, treat it as unowned, including variants of units they do own. An export can miss items, so ask before calling anything unowned. With no roster, ask or recommend from everything and say so.
- Growth: Extended Mastery (EMP), rings and earrings (Over Mastery), awakening, transcendence (Eternals, Evokers and some others), support skills. Level and uncap gate skills. Whether a setup that needs a transcendence stage or a 4th skill the player lacks counts as available is set by the profile's `recommendation_scope`: under owned_built it is unavailable, not "available with a caveat"; under owned_buildable or any, list it with the missing step named.
- Backline (sub-ally) effects are real value. Choose the backline per the profile's `backline` setting (default deliberate).
- New character races were added 2026-04-23. Do not assume the old six-race list is complete.

## Weapon series

| Grid family | Series |
|---|---|
| Omega (Magna) | Omega, Regalia (Omega II), Omega Rebirth (Omega III), Cosmos |
| Optimus (Primal) | Grand, Primal |
| Endgame | Dark Opus, Ultima, Seraphic, Draconic / Draconic Provenance, Revenant, Revans, Destroyer, Ennead, Exo, Odious |
| Utility | Bahamut, Ancestral, Celestial, Class Champion |

(gbf.wiki/Weapon_Series, snapshot 2026-10-05. New series and awakenings arrive with new raids.)

## Weapon slot rules

- **Additional Weapon slots** (Party Set Extra) take listed series only: New World Foundation, Militis, Sephira, World, Draconic Provenance, Destroyer, and Bahamut, Ultima and Celestial at 5-star. They work only in Replicard Sandbox and certain raids. (gbf.wiki/Grid, page edited 2025-12-01, read 2026-12-22; the list may lag new series.) Check a weapon's series before placing it there. Never infer eligibility from level or from a past grid.
- **Class champion weapons are locked to their own class** as a main hand (player-confirmed 2026-10-29). A matching weapon type is not enough.
- One Celestial weapon per grid (player's raid notes, 2026-12-07; read the weapon page).

## Reading a weapon skill name

Format: `<Prefix>'s <Family> <Numeral>`. The prefix tells you the column and element. The family tells you the effect. **The family name never tells you the column.**

Decide the column in this order:
1. Starts with `Taboo ` -> Odious. Odious prefixes: Doomfire's (fire), Allowater's (water), Famishgold's (earth), Dreadwind's (wind), Banelight's (light), Netherfell's (dark).
2. Ironflame's, Oceansoul's, Lifetree's, Stormwyrm's, Knightcode's, Mistfall's -> Omega (fire, water, earth, wind, light, dark).
3. Fire's / Inferno's / Hellfire's, Water's / Tsunami's / Hoarfrost's, Earth's / Mountain's / Terra's, Wind's / Whirlwind's / Ventosus's, Light's / Thunder's / Zion's, Dark's / Hatred's / Oblivion's -> Normal (boosted by Optimus).
4. No element prefix -> EX or outside the columns. Bahamut, Ultima and Celestial skills land here and do not count toward an element's Optimus total.

Numerals: none = Small, II = Medium, III = Big, IV = Big at a higher value. Values per level are in `gbf-calc`.

Common families (verified effect class; always read the page for exact values):

| Family | Effect |
|---|---|
| Might | ATK |
| Majesty | ATK and HP |
| Aegis | HP |
| Enmity / Stamina | ATK scaling with HP lost / HP remaining |
| Trium | Multiattack |
| Fandango | ATK and TA |
| Celere | ATK and crit |
| Glory | C.A. and chain burst specs |
| Sentence | C.A. DMG and cap |
| Crux | Supplemental C.A. DMG |
| Tempering | Skill cap and supplemental skill DMG |
| Bloodshed | ATK plus self-damage at battle start |
| Empowerment / Apotheosis | Amplify (Seraphic) |
| Progression | Elemental ATK by turns |
| Vivification / Vitiation | ATK and cap per same-prefix weapon |
| Guile | Amplify skill DMG per same-prefix weapon |
| Enforcement | Conditional gate |
| Exalto (Odious) | Boost to Taboo skills of its element |

Anything not in this table: read the weapon page before describing it. Many families (Verity, Tyranny, Onslaught, Deathstrike and others) are easy to misread from the name.

**Gate weapons.** A weapon whose skill reads a threshold (Enforcement and similar) does not feed that threshold. Exclude it from the sum when checking whether a grid clears the gate.

## Summons

### Slots

| Slot | Main aura | Sub aura | ATK/HP | Callable |
|---|---|---|---|---|
| Main | Yes | No | Yes | Yes |
| Sub 1-4 | No | Yes | Yes | Yes |
| Sub-aura slots (2, Rank 101) | No | Yes | No | No |
| Friend | Yes | No | ATK and HP: no. gbf.wiki/Party: equipped summons' ATK and HP apply to the party "excluding support summons" (read 2026-11-22); battle logs agree for ATK (2026-10-20, 3 runs). Its aura applies in full and stacks with the main aura, which is why a support summon pulls its weight | Yes |

- Only one Quick Summon, chosen from main or the 4 regular subs.
- One call per turn. Yatima and Lyria enable two. A combo call deals 1.2x.
- Same sub aura effects do not stack. Highest only.
- Uncap stars and transcendence change an aura. Level does not. Plus marks are stats only.
- A grid without its amplifying summon is a different grid. Always confirm the summon pairing.
- Some content has no friend summon. See `content.md`. No support summons in Arcarum and Replicard Sandbox (gbf.wiki/Summons, 2026-10-05); Evoking Solomonis has no support slot (community, kamigame).
- Rank support summons by aura. Calling one is a choice for burst or critical turns, not a default (the player profile may set this).

### Summon types

- **Optimus (Primal):** amplify Normal (element-prefixed) weapon skills.
- **Omega (Magna):** amplify Omega weapon skills.
- **Providence:** large main auras, often a utility sub aura. One copy per grid. Beelzebub, Yatima, Triple Zero, Versusia, Orologia and The Supreme Conqueror cannot be support or friend summons, and neither can Belial (player-reported, 2026-12-31). Bahamut and Lucifer are the exceptions: they can (verified in game, 2026-10-05). Any other Providence summon: assume it can't until seen in the support list. A Providence summon in a sub-aura slot throws away its main value.
- **Six Dragons:** sub auras that amplify Normal weapon skills of their element (e.g. Wilnas 4* sub aura 40% to Fire's/Hellfire's/Inferno's skills).
- **Odious:** main or friend only, no sub aura. Boost Taboo skills: a base plus a bonus per Exorcision level, summed over equipped same-element Odious weapons, maxed at 20 levels. 0* 40% + 1% per level (max 60%); 3* 80% + 2% (120%); 4* 100% + 2.5% (150%); 5* 120% + 3% (180%). (gbf.wiki/Nihuyvintae, page edited 2026-11-30, read 2026-12-22; other Odious summons assumed to match, check their page.) 5* is not released for every element: check the page.
- **Arcarum / Evokers:** scoped to Arcarum content unless the summon page says otherwise.

## MC classes

- Row V has 9 classes: Viking, Paladin, Iatromantis, Manadiver, Street King, Onmyoji, Sumaibito, Boogeyman, Mariachi.
- Origin classes (as of 2026-07-02, check gbf.wiki/Classes for newer): Fighter Origin, Lancer Origin (2026-03-10), Wizard Origin (2026-07-02). Shared gate: every Row V class at Lv20 unlocks a one-time quest in Azure Sky Passage; each Origin then needs its parent Row IV class at Ultimate Mastery Lv6 plus CP.
- New Origins have arrived every 4 to 6 months. Assume one may exist that this file does not list.
- Before recommending a class, read its page rather than defaulting to a familiar one. Wizard Origin's manatura system in particular needs its own page. Only one manatura can be conjured at a time, so never plan a pair (gbf.wiki/Wizard_Origin, read 2026-12-29). On Wizard Origin, Abyssal Pact fires the manatura after normal and charge attacks at no charge bar cost; only its Crest condition applies. The bar cost on an item page is the Manadiver line (gbf.wiki/Wizard_Origin, read 2026-12-26).
- Class skills worded "Amplify ... damage" are the Seraphic modifier. Placement of other class modifiers: see `gbf-calc`.
- MC equip rule: the MC main hand must be one of the class's specialty weapon types, and the MC's element follows the main hand. Check this before proposing any grid or test that changes the main hand (confirmed in game 2026-10-19).
- Extended Mastery: the EMP pool is shared across classes, stars are not. Several MC perks are Rank-gated.

## Archetype levers

A team's archetype (normal attack, C.A., skill damage, survival, or omen-cancel tempo) is often set by one lever, not by the characters. Before shortlisting units, list every lever the setup includes, read each one live, and say which archetype it pushes toward and what it costs.

| Lever | What to read | Why it can flip the archetype |
|---|---|---|
| Mainhand weapon | Every skill, including selectable or awakening-dependent ones (e.g. Dark Opus second and third skills), and any penalty | Some mainhand skills grant party-wide effects tied to MC actions and impose costs on the whole party |
| MC class | Class passives, subskills, Origin systems | Can block or manufacture charge bar, or change what counts as a skill or normal attack |
| Main and friend summon | Aura, call effect, cooldown, call timing under full auto | Call effects can refresh skills or grant team buffs; full auto calls only the Quick Summon |
| Backline | Sub-ally passives; "When Switching to Main Ally" triggers; how a sub unit gets pulled forward (a front unit built to fall, or an MC skill that swaps allies) | Some are column-gated or content-gated. A unit whose value is its sub passive or switch-in trigger is wasted in front unless a pull-forward piece is in the comp; a source that seats one in front usually has a reason, so find it before moving the unit (community, player-reported 2026-10-10 and 2026-10-29; read the unit's page for exact wording) |
| Selectable weapon skills | Weapons whose skill slots the player picks or swaps (e.g. Draconic Provenance Teluma slots, awakenings, Dark Opus pendulums and chains). Ask which pick is equipped; never assume the default | A pick can key off the foe, not the team: on a non-elemental foe such as Hexa, a Draconic slot can hold Oblivion Teluma (+10% damage of its element against non-elemental foes) or Omega Teluma (an Omega skill) instead (verified, gbf.wiki Judgment_of_Torrential_Tides, read 2026-12-11). Read both picks and value each against this fight |
| Grid side effects | Penalties, gates, Befoulment | Charge gain penalties, HP cuts and gates reshape what is viable |
| Counter resources | Whether a fight's own status goes down with something the party can supply: cleanses received, buffs received, hits, triple attacks, chain bursts | The source of that resource can matter more than a damage pick. One Hard Odious raid lowers a party debuff by 1 level per 5 buffs received (gbf.wiki, page edited 2026-11-30); a JP guide reports another that counts cleanses received (GameWith, 2026-12-22). There, a summon, manatura or character that cleanses or buffs every turn is a core piece. Read the exact count and what qualifies |
| Raid-wide effects | Battle auras, field effects, element restrictions | Can reward or punish one attack type |

Example (player-reported 2026-10-07; verify names and wording live): as mainhand, a Dark Opus chain skill can give the party double strike when the MC uses a C.A., at a cost to party C.A. gain. The team becomes a normal attack team by design, and C.A.-reliant units and Fated Chain plans lose value.

Dark Opus skill slots (player-reported 2026-10-10; verify on gbf.wiki before quoting a specific skill): skill 1 is fixed and cannot be changed. Chain skills only ever occupy skill 3. Pendulum skills can occupy skill 2 or skill 3, depending on the pendulum. So a Dark Opus carries at most one chain, and a chain mainhand still has a pendulum or other skill in slot 2 to read.

**Missed lever rule.** If the player names an effect this table did not prompt for, treat it as a missed lever: add it to the current plan, and the retro adds it here.
