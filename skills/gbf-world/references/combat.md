# Combat Flow, Omens and Full Auto

## Charge bar and C.A.

- Bar gain per turn: single attack 10%, double 22%, triple 37%. (verified, gbf.wiki/Charge_Attack)
- A character gains +10% when another ally uses a C.A., unless they have already used one that turn.
- Instant Charge is unaffected by charge-bar-gain modifiers.

## Chain burst

- Fires after the last main ally acts. One per turn.
- Takes the element of the first C.A.
- Only the first 4 C.A.s count toward its strength. 5+ C.A.s give Over Burst.
- It is built from already DEF-reduced C.A. damage, so DEF does not apply twice. Formula and caps: `gbf-calc`.

## Fated Chain (V2 only)

- Bar fills 10% per ally C.A., with a bonus for several in one turn. Total per turn: 1 C.A. 10%, 2 = 23%, 3 = 36%, 4 = 50%, then +10% each.
- Stacking C.A.s into one turn beats spreading them (four in one turn = 50%; four across four turns = 40%).
- Caps at 100%. Sandira raises the limit to 200%; each activation still uses 100%.
- Activated by tapping the bar, or automatically in full auto.
- Effect: 1,500,000 static elemental damage to all foes, plus a 20% DMG Taken Amplified debuff lasting 1 turn or 30 hits, whichever first, plus 20% supplemental.
- Its element matches the MC (inference; verify on gbf.wiki/Fated_Chain if it matters).
- A turn with many normal hits can burn the 30-hit debuff before the turn ends (inference).
- Seofon, Yamato and some weapons (e.g. Andromeda) interact with Fated Chain. Read their pages.

## Omens and cancel counting

Omen content (Revans, Hexa, Super Ultimate, Odious, Mastery Trials, Dark Rapture Zero and similar) is won on tempo. Before claiming a comp can cancel an omen, count the actions it actually produces inside the window.

How to count:
- In V2, omens appear at end of turn, one at most per turn, and fire on the boss's next action. Plan for **one turn of actions per omen**. Count two turns only when the raid page or a battle log shows that fight gives them. HP-trigger chains can ready one omen per turn back to back, so spread resources across consecutive omen turns.
- Read the exact cancel wording. "Deal 20m damage", "hit 40 times with normal attacks" and "deal 3m or more skill damage in one hit 6 times" need completely different comps.
- **Multiple conditions (AND vs OR):**
  - Conditions listed on **separate lines** under one CANCEL header: treat as **AND**, all must be met in the window. Tag: community (player experience, 2026-10-06). gbf.wiki/Omen (2026-08-13) does not state the rule; the header always says "the following condition" (singular) as template boilerplate, so do not read meaning into it.
  - An explicit **"or" inside one line** is **OR**. Verified: Sky Dragons' Trial, "Deal 18 triple attacks or 18 charge attacks" (gbf.wiki/Heart_of_the_Conqueror).
  - Example of the AND shape: Nihuyvintae (Hard), "Activate a Fated Chain" + "Use a damage skill 5 times" on two lines (gbf.wiki, read 2026-10-06).
  - In-game check: the remaining counter above the boss HP bar shows per-condition progress; if one condition completing does not cancel, it is AND.
- **Co-op: progress is per player.** Omen cancel progress is never pooled across players; every omen in a plan must be clearable by the player's own party. (community, player-confirmed 2026-10-18)
- **Same word, different counter.** Before crediting an action, match it to the counter's exact wording:
  - A counter worded "skill DMG" takes skill damage hits only. One worded just "hits" is a separate counter; read it as any hits (player-reported, 2026-12-22). One raid can have both, so never add them together.
  - A button can make a normal attack. Lancer Origin's Unbound Charge performs a normal attack without using up a turn (gbf.wiki/Lancer_Origin, edited 2026-08-28), so credit it to normal attack and triple attack counters, not to skill hits (counter behaviour player-reported, 2026-12-22).
  - "Remove a buff" from the foe means dispel (player-reported, 2026-12-22).
- **A charge attack replaces that unit's normal attack**, so it adds nothing to a triple attack counter. Wizard Origin's Burst Refrain is the usual trap: Abyssal Pact blocks charge bar gain, but Burst Refrain grants C.A. Flash (a charge attack with no bar) and C.A. Reactivation (gbf.wiki/Wizard_Origin, edited 2026-10-04). That turn the MC gives charge attacks and no triple attack (one battle log, 2026-12-29). Use it for charge attack omens; hold it on triple attack ones. It also means a class with no bar gain can still supply charge attacks.
- Subtract non-attackers: a unit using a control skill that stops it auto-attacking, or a Guarding unit, contributes no hits, no TA and no C.A. that turn.
- Backline units only enter on death. Their actions are not on demand.
- "Activate a Fated Chain" needs the bar full in time. Count bar gain per turn from the table above.
- Some fights nullify omen-skip effects. Some V2 omens cannot be cancelled. Check the raid page.
- If the comp cannot meet a mandatory cancel with realistic action economy, say so and change the comp. Do not ship it with a caveat.

If the player profile has an action taxonomy (which actions count toward which cancel type), use it and flag any action marked unconfirmed rather than crediting it.

## Omen timing

- Diamond (N) specials ready when the boss's charge diamonds fill; the omen shows as readied and fires on the boss's next action. A 2026-11-18 battle log showed one turn of warning (readied end of turn 2, fired turn 3). (battle log, one fight)
- HP-trigger specials fire on crossing the threshold, which in co-op the other players control.
- **Joining below a trigger does not skip it.** It was readied at the end of the joiner's first turn and hit on turn 2 (battle logs from two Hard raids, one player, December 2026). Joining late means meeting that special with nothing built up: cover turn 2, or join earlier.
- **Join timing is a full auto lever.** Full auto can't hold skills, so the clean fix is often to enter at the start or near full HP, where setup turns come before the first trigger. In one player's 7 full auto runs of one Hard raid, both joins at 98% HP or above had no deaths and all five later joins lost the front line (player-reported, November 2026). Try this before changing the comp.
- Unless the diamond count and fill rate are read (raid page, or a battle log from a full-HP start), the turn an omen appears is unknown. Plan cancels as a held reserve, not on fixed turns, and say which omens go uncovered while the reserve is on cooldown. Full auto cannot hold a reserve: it spends every skill as it comes up.
- Where the wiki and the in-game text disagree on a threshold or cancel number, the in-game text (omen popup, passive text, or battle log `special_skill_indicate`) wins. Example: a raid page said 71 normal attack hits, the in-game passive said 81 (2026-11-18).

## Guard (V2)

- Guard: 1000% DEF (90% damage cut), forfeits normal and charge attacks that turn. Auto-activated skills still fire.
- Auto Guard (semi and full auto): allies targeted by an omen Guard automatically at the start of the attack round. This silently removes their hits and C.A.s from cancel counts.

## Durations

Most party effects are turn-based and tick at end of turn. Many foe debuffs are second-based (e.g. 180 seconds) and run on wall-clock time. Faster turns under full auto mean a second-based debuff covers more turns. Overwriting a local effect overwrites its remaining duration.

## Sequencing: walking the turns

Before claiming a skill, buff, refresh or Fated Chain is available by a given turn, write the turn sequence out:
- **Staged skills:** a skill that upgrades through stages (I > II > III) needs a separate cast per stage, each gated on its own resource (charge %, stacks, prior stage). Sum the cost across every stage, not just the last.
- **Charge cost:** add up all charge-bar spend across the window. Apply charge-gain modifiers from the grid or main weapon (some reduce gain) before counting turns.
- **Cooldowns:** a skill used turn 1 with a 5T cooldown is next available turn 6. Cooldown reduction must come from a named, verified source.
- **Durations vs phases:** check a buff still runs when the phase or omen it is for arrives. Second-based effects shift under full auto (see Durations).
- **Once-per-battle and conditional skills:** a skill that fires once per battle, or only after a setup (stacks, a switch-in, the foe's charge diamonds full), is a bonus, not a plan pillar. It can carry a cancel only if its setup is walked turn by turn and lands inside that omen's window; otherwise plan the cancel without it.
- **Refresh loops:** if a plan depends on refreshing a skill (e.g. via a summon call), confirm the refresher fires at the right turn under the chosen play style. Under full auto, see the summon rules below.

If any step needs an assumption, tag it inference and give the in-game check.

## Full auto

Source page last edited 2024-01, so newer classes (Origins) are undocumented. Flag rather than assume.

- **Uses:** yellow, blue and red skills, in order Yellow > Blue > Red, left to right. 0T skills fire once per turn. No-cooldown skills fire once ever.
- **Never uses:** green or purple skills, anything needing ally selection or a submenu, anything with unmet prerequisites, anything toggled off.
- **A skipped skill is skipped for the whole turn**, even if its requirement is met later. This is the main reason a comp that works manually stalls on full auto.
- **Summons:** only the Quick Summon is auto-called, on cooldown, if Full Auto Quick Summon is on. It resolves before allies' skills, and in V2 before Fated Chains. Friend summons are never auto-called.
  - A friend summon cannot be set as the Quick Summon. (community, player-confirmed 2026-10-06)
  - The Quick Summon fires as soon as it is off cooldown, so its first call is turn 1. Full auto cannot hold a summon for a later turn. (community, player-confirmed 2026-10-06)
  - Consequence: any plan that needs a summon called on a specific later turn (e.g. a turn-4 skill refresh) is manual only. For full auto, feed that condition another way.
- **Toggle scope:** each skill's full auto on/off setting is saved per MC class and per character, and applies in every party (player-confirmed 2026-12-31). Turning a skill off for one fight turns it off everywhere: say so, and list it to switch back after.
- **Consequence for omens:** auto presses skills as they come off cooldown, not on the omen turn, so a cancel that needs skills or a full charge bar on a specific turn is often missed. Plan full auto omen fights as cancel-or-race (`gbf-team-builder` step 11). (inference from the rules above)
- **Open question:** whether auto-activated procs count as "use a skill" for omen cancels. Treat as unconfirmed; do not credit them without a source.
- Check the player profile for their play style (full auto vs manual) per content type; default is either. For a full auto comp, check every skill in it will actually fire.
