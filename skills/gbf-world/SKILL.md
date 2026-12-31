---
name: gbf-world
description: "How Granblue Fantasy (GBF) is structured: elements, content families and versions (solo vs raid vs Hard, V1 vs V2), unit and weapon taxonomy, summon slots, combat flow, omen counting, full auto, and which facts go stale and how fast. Use for any GBF mechanics or 'how does X work' question, to work out which fight or unit a name refers to, and before any grid, team or raid recommendation. Also use for casual asks about a player's account: 'vibe check my account', 'which element should I build', 'is my dark any good', 'why can't I clear this'. Pairs with gbf-calc for damage math and gbf-wiki-nav for looking things up."
---

# GBF World Model

This skill teaches how the game is organised so you can reason about any fight, unit or question, including ones released after this was written. It deliberately holds no specific raid strategies or rosters. Raid facts are read live via gbf-wiki-nav; rosters live in the player profile.

Pitch explanations at the experience level in the player profile (default: explain non-obvious terms once). This file is for your reasoning, not for reciting. If the player has no profile yet, answer first, then offer `gbf-setup` once.

## Load only what the question needs

| Read | When the question involves |
|---|---|
| `references/content.md` | Which fight or mode a name refers to, raid tiers, solo vs co-op vs Hard, V1 vs V2, friend summon availability, Odious system rules, event content |
| `references/entities.md` | Characters and variants, weapon series, reading a weapon skill name, summon types and slot rules, MC classes, archetype levers |
| `references/combat.md` | Charge bar, chain burst, Fated Chain, omens and cancel counting, Guard, full auto behaviour |

For damage numbers, caps and grid math, use `gbf-calc`. To find or verify a specific unit, weapon, raid or news item, use `gbf-wiki-nav`.

## Ideas that prevent most errors

1. **Names collide.** A fight name can mean a solo Free Quest, a co-op raid, or a (Hard) version with different HP, omens and rules. A unit name can mean a character, a seasonal or element variant, or a summon. The same thing also has an EN name, a JP name and community shorthand. Resolve which one before reasoning, and before saying a player does or doesn't own something. `references/content.md` and `gbf-wiki-nav` cover how.
1b. **The boss element is not the team element.** A raid named for an element is fought with the element that beats it (Fire > Wind > Earth > Water > Fire; Light and Dark beat each other). A Light Odious boss is fought in Dark; an Earth Odious boss is fought in Wind. Pin the element the player fights IN before reading any grid, roster or summon.
1c. **Raid numbers are per raid AND per version.** Honor lines, chest thresholds, conversion ratios, HP triggers and drop rules do not transfer between raids, or between a base raid and its (Hard) version. Use only figures sourced for the exact fight. A figure from another fight can appear as a labelled comparison, never as the answer. If none exists, say so and ask for in-game data.
2. **Home content adds a bonus; it does not switch a weapon off.** Odious weapons work in all content; Odious raids add an extra boost on top, the same way Omega M3 raids boost their own weapons. Some Arcarum weapons likewise carry a bigger in-Arcarum value plus a smaller everywhere value. Never call a weapon dead outside its home content. Read the skill text for what is content-gated (only that clause is), and value the weapon in the content at hand.
3. **V2 changes the rules.** Fated Chain, Guard, end-of-turn omens and uncancellable omens exist only in V2 content. Check which system a fight uses before applying any of them.
4. **Tempo beats DPS in omen content.** Comps fail on action economy (hits, C.A.s, skill uses inside a cancel window), not column math. Count actions before claiming a cancel.
5. **Verify kits, never infer them.** Do not describe a unit's or weapon's skill from its name, art or reputation. Look it up via `gbf-wiki-nav`. This has caused repeated errors.
6. **Timing claims need a turn walk.** Any "X can happen by turn N" claim must step through the turns: staged skills (each stage is a separate cast with its own resource gate), cumulative charge cost, charge-gain modifiers from the grid, cooldowns, buff durations against the boss phase timeline, and full auto turn speed. See `references/combat.md`.
7. **One lever can set the archetype.** A mainhand skill, class system, summon call or grid penalty can make a team normal attack, C.A., skill or survival by design. Sweep the levers in `references/entities.md` (Archetype levers) before shortlisting units.

## Time awareness: what goes stale

Every fact you use belongs to one of these classes. Treat it accordingly.

| Class | Examples | How often it changes | What to do |
|---|---|---|---|
| Structural | Element cycle, column model, slot rules, V2 rules, skill naming grammar | Rarely, years | Trust this skill |
| Patch numbers | Cap values, class roster, summon lists, raid tier list | Yearly (anniversary 10 March) or on major patches | Use the dated value here; if the date is before a patch you know of, re-verify |
| Balance | Character kits, transcendences, weapon reworks | Monthly | Always look up the current page; check its last-edited date |
| New content | New raids, Hard variants, Origin classes | New raid roughly monthly, new Origin every 4 to 6 months | Assume something newer may exist; check gbf.wiki/Raids or Classes |
| Scheduled events | Unite and Fight, Rise of the Beasts, Dread Barrage, story events | Every few weeks | Never store; always look up live |
| Account state | The player's grids, roster, uncaps | Whenever they play | Read the player profile; ask the player to confirm if older than the profile's staleness window (default 14 days). Players keep several grids per element: ask which |

When an answer rests on a patch number or balance fact, say what date it is from.

**Dating a stored note**
- Use the date written inside the note ("export of", "read on"), not the file's created or modified date. Replacing a file can keep the old one.
- A newer partial capture (one element, one kind) beats an older full roster for that part only.
- A constraint that comes from a unit's kit ("all-different weapons for X") expires when that unit levels. Re-read the kit at the owned level, and check where the unit actually stands after the raid's entry effects, before applying it.
- A hedged statement ("I think", "iirc") stays hedged when you store or repeat it.

## Confidence tags

Tag claims you rely on: **verified** (source and date), **community** (consensus from guides, not the wiki), or **inference** (your reasoning). When an answer hinges on inference, give the in-game check that would settle it.
