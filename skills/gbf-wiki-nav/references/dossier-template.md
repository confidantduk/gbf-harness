# <Raid name> (<version>)

<!-- How to use: one file per fight and version, named raids/<fight>.md. Fill what you know, delete empty sections, keep it under about 6,000 characters. Mark each fact's source: (wiki), (in game), (log), (guess). In-game text wins over the wiki. -->

## Current best setup
Date, class and subskills, front, back, main and support summon, grid name, result. Replace it only when a later run beats it.

## Build sheet

The hand-off from planning to building. Complete it and the party can be set in game from this block alone. One line per slot, in the form `gbf-roster` scripts/gbf_index.py reads; text after `|` picks the copy.

```
# deck 215, element fire, copy from 142, class Kengo
# subskills: <1>, <2>, <3>   quick summon: s4   support: <name>
w1 <main weapon>
w2 <weapon> | <awakening, befoulment value or copy id>
c1 <front>        c4 and c5 are the back, one per line
s1 <main summon>
a1 <sub aura>
```

Below it, a numbered **Do this before you start** list of what the build can't set, one action per line with the current reading: support summon, manatura, each full auto toggle that must change, charge attacks on or off, guard. Then keys, pendulums and awakenings the source uses against what the player has, and the first in-game check.

## Locked by the player
Choices not to reopen (e.g. a fixed summon) and why, dated.

> Researched from <URL> on <date>. Page last edited <date>. Re-check anything marked unconfirmed before relying on it.

## Which fight this is

| | This fight | Other version(s) |
|---|---|---|
| Format (solo / co-op, players) | | |
| Stars, level, HP | | |
| Battle system (V1 / V2) | | |
| Friend summon | | |
| Elixirs, time limit | | |
| Unlock | | |
| Hard cap (6.6M / 13.1M, source) | | |

## Entry conditions and restrictions
Element locks, ally KO on join, forced boss buffs, omen-skip nullification. Entry damage, summon cooldowns and foe diamonds on join. What the team looks like after entry: who is dead, who moved to the front.

## Phases
HP thresholds and what changes at each.

## Omens

| Phase | Omen | Exact cancel condition | Notes |
|---|---|---|---|

Record cancel wording verbatim.

Record how many turns of warning each omen gives, and wiki vs in-game text where they differ.

## Levers
Omen conditions per phase, gauge rules, paid or optional modifiers, classes that reduce or cancel omens.

## Special attacks and triggers

## Traps
What punishes a specific team shape, or where the obvious answer is wrong.

## Rewards
Blue chest condition, conditional chest condition, notable drops.

## Open questions
What still needs checking, and how.

## Attempt log

One dated line per tested comp: `YYYY-MM-DD | auto or manual | joined at HP % | comp (class, front, back, summons) | result | turn of failure | verdict`. Read it before proposing a comp; append to it at the end of every comp thread.
