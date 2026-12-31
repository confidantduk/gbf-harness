---
name: "gbf-grid-builder"
description: "Build, evaluate or compare Granblue Fantasy (GBF) weapon grids: swaps, summon auras, Magna vs Primal vs Odious, caps, 'is my grid good'. Procedure only; filtered by the player profile."
---

# GBF Grid Builder

Procedure only. Mechanics live in `gbf-world`, math in `gbf-calc`, lookups in `gbf-wiki-nav`. Holdings live in the **player profile** (a doc outside the skills that lists the player's grids, weapons, summons and settings). If no profile is available, say so and ask for the grid before proposing one (a typed list or a screenshot plus weapon names is enough); after answering, offer `gbf-setup` once so it is saved. Any template given before then is one line, labelled "if you own these".

## Procedure

1. **Pin the content.** Resolve the exact fight and version (`gbf-world` content.md). It sets the element fought in (not the boss element), friend summon availability, hard cap and scope (Odious, Arcarum). **Non-elemental foe** (e.g. Hexachromatic Hierarch, Dark Rapture Zero): element advantage, advantage-only amplify and Seraphic all switch off, so recompute the capped ceiling without them and flag slots whose value depends on them.
2. **Pin the grid.** Players keep several per element. Ask which one; never infer from a past session. Read it from the profile and note the profile's date. If `game_capture` is available, read the live party and the item list before proposing: notes lag behind uncaps, new copies and stashed items. If it isn't, label the grid provisional.
2b. **Fix the play style.** Charge attacks on or off, and full auto or manual, before judging any penalty or C.A. skill: a C.A. penalty costs nothing with charge attacks off. For a named raid, read the newest guide for that exact version, and look at its grid pictures in a browser: a text fetch drops them.
3. **Find the binding constraint.** Levels, uncaps and skill levels come first: if they're low, say so before any swap; if they're unknown, ask, or say the answer depends on them. Then run `gbf-calc`: ATK-limited or cap-limited? Say which before proposing any swap. If capped, more ATK is worth nothing.
4. **Check scope.** Read each skill's text for content-gated clauses (e.g. an Arcarum-only bonus beside an everywhere value). Only the gated clause switches off outside its content. Odious weapons work everywhere; Odious raids only add an extra boost (`gbf-world` content.md).
4b. **Before advising a scarce uncap item or a move from Magna to Primal:** count each weapon across every listed grid and split by the player's play mode, skip grids the source marks as old, and check the Dark Opus series (Renunciation for Magna, Repudiation for Primal), pendulum locks and the main summon's uncap.
5. **Filter by recommendation scope and constraints.** Scope from the profile: owned and built / owned and buildable (default) / any. Include uncap and skill level. Apply standing constraints (spending policy, frozen elements, grid rules such as all-different weapons) before proposing a swap. Respect any reliability warnings the profile lists. A constraint that comes from a unit's kit is re-checked at that unit's current level and actual battle position first (`gbf-world`, Dating a stored note). Check slot rules before placing anything in an Additional Weapon slot (`gbf-world` entities.md, Weapon slot rules).
6. **Verify every weapon's skills** via `gbf-wiki-nav`, or from a dated note under 90 days old that quotes them. Selectable skills are always read from the grid itself. Never describe a skill from memory or from the weapon name. Read the mainhand's full skill list, including selectable and awakening-dependent skills, and say whether it sets the team archetype (`gbf-world` entities.md, Archetype levers). If it does, hand that back to `gbf-team-builder`.
6b. **Comparing main summons:** read every clause of each main aura at the player's uncap, not just the headline percent. Price any DMG Taken Amplified, extra-hit or cap effect before naming a winner; a secondary effect can flip the result. An unread clause means no verdict yet.
7. **Show deltas.** Present each swap as column change and damage delta vs the current grid, with confidence tags (verified / community / inference).

8. **Odious weapons: show what each one costs.** Any answer that includes them gets one row per copy, never only a total:

   | Weapon | Gives | Befoulment | Costs here |
   |---|---|---|---|
   | (invented) Spear A | Taboo Majesty, +5 Exorcision levels | C.A. DMG -30% | Nothing, charge attacks are off |
   | (invented) Spear B | Taboo Majesty, +5 Exorcision levels | HP -24% | Party HP 100k to 76k, under the raid's 80k check: swap first |

   Price it with `gbf-calc` references/columns.md, Pricing a Befoulment, for this play style and this fight. End with the totals per type and the one copy to replace first. Type or value unknown: say "not read" in that row and ask for it. Don't leave the row out.

## Output

Current grid summary, binding constraint, ranked swaps with deltas, and the in-game check for any inference. Length follows the profile's `output` setting (default short): lead with the pick, give detail when asked.

**Setting it in game:** if the player asks for that, hand over to `gbf-capture` (`references/build-party.md`).

**"What should I farm?"** goes to `gbf-farm-planner`, which picks the target grid and ranks the gaps. Hand it the swaps this skill found that the player doesn't own yet.

## After the session

If a mechanic was settled, name the `gbf-world` or `gbf-calc` file that should change. If something about the account changed, it goes to the player profile, never to a skill.