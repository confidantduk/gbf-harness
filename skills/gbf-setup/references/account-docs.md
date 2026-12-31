# Account notes: formats

Rules for all of them: one fact per line, each with a date; `not set` for unknowns; "(unsure)" for anything the player hedged; under about 6,000 characters each. Examples are an invented player.

## gbf_account_state.md

Not needed at the start: rank, classes and limits begin in the project instructions. Add this note when they outgrow that, and move the lines instead of copying them.

```
# Account state
Facts older than 14 days: confirm before building on them.

## Basics
- Rank: <n> (<date>)
- Classes unlocked: <row 4 list, row 5 list, Origins> (<date>)
- Manaturas or class items: <list> (<date>)
- Crew skills active: <list> (<date>)

## Farming budget
- Valor Badges: <n>. Lapis Merit: <n>. Doppelworld Sextants: <n>. Gold Bricks: <n> (<date>)
- Eternals: <name, uncap or transcendence stage> (<date>)
- Evokers: <name, uncap or transcendence stage> (<date>)

## Farm plan (from gbf-farm-planner)
- <goal and date> | <item> | <have / need> | <from> | (<date>)

## Constraints
- <rule> | because <reason> | (<date>)

## Limits of my roster note
- Export or capture date: <date>. Stashes included: <yes / no>
- Not shown by exports: classes, manaturas, selected weapon skills

## Open questions
- <question> | how to settle it: <in-game check>
```

Example lines:
- `Classes unlocked: all row 4; row 5: Paladin, Manadiver (2026-12-01)`
- `Don't suggest uncapping Seofon | because saving Gold Bars for Fif | (2026-12-01)`

When a constraint comes from a unit's kit, name the unit and its level, so it can be rechecked when the unit levels.

## gbf_account_<element>.md

```
# Account: <Element>
Updated <date>. I keep more than one grid: ask which if it isn't clear.

## Grid: <name, e.g. Omega full auto> (<date>, from <typed list / screenshot / deck data>)
Class: <class>. Main summon: <name, uncap>. Support summon I usually pick: <name>
| Slot | Weapon | Level / uncap | SL | Notes (awakening, key skill, Exorcision and befoulment) |
|---|---|---|---|---|
| Main | | | | |
| 2 to 10 | | | | |
Other summons: <list>
On-screen estimated damage: <number> with <support summon or none>. HP: <number>

## Built units
- <Name (variant)> | lvl | uncap | awakening | notes

## Spare weapons worth knowing
- <Weapon> x<count> | level | where (inventory or stash)

## Not owned but often recommended
- <Name>
```

- Write variants in full: "Narmaya (Summer)", not "S. Narmaya".
- For an Odious weapon record both numbers: Exorcision (1 to 5, what auras count) and the befoulment type with its value. "Prm" is a third, fixed number and is not Exorcision.
- Record the support summon next to any estimated damage: two estimates with different supports can't be compared.

## gbf_account_weapons.md

For weapons whose skills the player picks (Dark Opus, Ultima, Draconic Provenance).

```
# Selectable weapon skills
| Weapon | Slot 2 | Slot 3 | Checked |
|---|---|---|---|
| <Dark Opus, wind> | <pendulum> | <pendulum or chain> | <date> |
```

These can be changed in game at any time, so confirm before a build depends on one.
