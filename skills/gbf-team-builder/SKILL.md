---
name: "gbf-team-builder"
description: "Recommend Granblue Fantasy (GBF) team comps, backlines, classes and summons for any raid, farm, GW, Hexa or Odious content, incl. full auto. Procedure only; filtered by the player profile."
---

# GBF Team Builder

Procedure only. Fight facts are read live (`gbf-wiki-nav`), never stored. Holdings and play style live in the **player profile**. If no profile is available, say so and ask what the player owns.

## Procedure

0. **Read the player profile first.** Read the account notes in full, then the notes and roster for the element in play, before any web research, research-agent launch or question. Never ask something they already answer (e.g. unlocked classes). Pass owned units and constraints into any research brief: a research agent cannot read the profile, so its output is never owned-filtered on its own.
1. **Resolve the fight and version** (`gbf-world` content.md). Solo vs raid vs Hard changes everything. Pin the element the player fights IN, not the boss element (`gbf-world` idea 1b).
2. **Read the raid notes, then the raid page** via `gbf-wiki-nav`: HP, triggers, omens with exact cancel wording, phases, friend summon availability, team-shape punishers. If the notes hold an attempt log, read it and diagnose past failures before proposing (no log: search past sessions for this raid if the setup can, before recommending); never re-propose a comp the log already dropped without saying what changed. **Read the join trigger** (entry damage, element KOs, summon cooldown resets, foe diamonds filled) and the raid's /Guide page for opening specials, which can live only there. When the player hosts or joins at the start (profile), the comp must survive that opening; follow every "fills diamonds" or "resets cooldowns" effect to its consequence.
3. **Ask the goal; set play style.** Goals change per request, so ask (clear / chest or honors / speed / farm efficiency / solo clear) unless the profile fixes one. A solo clear puts survivability and omen clearing ahead of damage. Full auto vs manual comes from the profile per content; default either.
4. **Apply standing constraints** from the profile (spending policy, frozen elements or units, grid constraints) before shortlisting. Never recommend what the profile rules out.
5. **Sweep the levers before seating anyone.** List the fight's levers first: omen cancel conditions per phase or state, meter or gauge rules, paid or optional raid modifiers, and the player's classes with omen-cancel or requirement-reduction skills. Then list every archetype lever in the setup (`gbf-world` entities.md, Archetype levers): mainhand with all its skills, class, summons, backline passives, grid side effects, raid-wide effects. Pick the class from that list, then units; a default or carried-over class must be justified against the list in one line. Read each live. State one archetype line before shortlisting (e.g. "mainhand makes this a normal attack team; C.A. units lose value").
6. **Name the unknowns.** List what the answer depends on that isn't in the profile or notes, and how each gets settled (lookup, transcript request, or one in-game check). Ask at most the profile's question budget (default 1); assume the rest and say so. When a question is spare, spend it on: "Running any lever not on this list?"
7. **Count actions before claiming any cancel.** Use `gbf-world` combat.md counting rules. In co-op, count only the player's own party: omen progress is per player (combat.md). A comp that cannot meet a cancel inside its window fails, regardless of damage. Walk the turn sequence for any timing claim (combat.md, Sequencing).
8. **Filter by recommendation scope** from the profile: owned and built / owned and buildable (default) / any. With no roster loaded, use any and say so. Check level, uncap, transcendence and rings against the profile. Variants are separate units; map EN / JP / shorthand names before ruling a unit out.
9. **Verify every kit live.** Never describe a skill from memory. A claim about a unit's hits, cancels or seat value needs that unit's page read in this session; otherwise label it a guess. Then **seat by kit**: take seat order from the source comp when there is one. When a source seats an Evoker or another attack-locked unit in front, find out why before moving it (sacrificial setup, pull-forward piece, or a front-only kit worth the slot); move it back only if no reason holds. Justify every backline pick by its sub-ally or switch-in effect. Then for each unit, split its kit into front-only and sub-slot effects (`gbf-wiki-nav` references/kit-card-template.md). A unit goes front only if it can attack and C.A. there, or its front kit is worth the slot anyway. A unit goes back only if its value survives the move; say what front-only levers (omen blockers, elemental damage-taken caps, cancel-count skills) the backline seat gives up.
10. **Check class and summons.** Check the current class list live; check summon slot rules in `gbf-world` entities.md.
11. **Full auto check.** For full auto comps, confirm each key skill actually fires under auto, and that no step needs a timed summon call (`gbf-world` combat.md, Full auto). Check each omen cancel and per-turn threshold against what auto actually fires on that turn. If the cancels cannot be met, model the uncancelled clock (stack or omen growth per turn) and plan a damage race to the next reset trigger. State which plan it is: cancel or race.
12. **Grid.** Hand weapon questions to `gbf-grid-builder`; use `gbf-calc` only where output decides the pick.

## Output

Goal, archetype line, comp (front, back, class, summons), the turn plan or auto behaviour, the omen cancel plan with action counts, risks, confidence tags and in-game checks. Length follows the profile's `output` setting (default short): lead with the pick, give detail when asked.

## After the session

Mechanics findings name the `gbf-world` file to change. Account changes go to the player profile. Each tested comp gets one dated line in the raid notes' attempt log (comp, result, turn of failure, verdict).