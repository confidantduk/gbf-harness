# Battle Logs (HAR) as Ground Truth

First mapped 2026-10-19/20 from three captures: a buffed raid fight and two single-weapon test fights. A battle log gives the final damage per hit. It does not give ATK, DEF, columns, caps or buff values, so it is only useful paired with a party screen deck payload for the same setup (`references/estimate-model.md`).

## Capture recipe (player-driven, manual)

1. DevTools open on the game tab, Network panel, "Preserve log" on.
2. Start recording **before** tapping the quest, so the HAR includes `start.json` (enemy, summons, support summon). A HAR started mid-fight cannot be used for calibration.
3. Play the turn(s) by hand.
4. Network panel: export HAR.
5. Separately copy the party screen deck payload for the exact same deck. A HAR started at the quest screen does not contain it.

The HAR file arrives as an upload. Read it with a script, never into context. For raid diagnosis (what readied when, which cancels landed, who died to what) run `python3 -I scripts/gbf_har_turns.py run1.har`; a log from a full-HP start also shows how fast the boss's charge diamonds fill. Without `script_execution`, ask the player for screenshots of each omen popup and the turn number instead. Before reading, check it for cookies and auth headers. Request URLs carry `uid`, `token` and `sid` query parameters, so never echo URLs. Skip the game's start page document, which holds a session state.

## Before reviewing a run

1. **Compare the log with the plan first.** List the class, units, summons, support and subskills in the log and note every difference. Never advise on a summon or unit that wasn't in the party used.
2. **Support summon:** read it from the result page (`supporter_user.summon_name`). If it isn't there, ask.
3. **When a prediction misses, doubt the prediction first**, then the player's setup.
4. **Status ids:** name an id from the raid page's icon file before drawing a conclusion from it. The log gives numbers only, and the number in the icon's file name is the same id. Invented example: the log shows `9001_3`; on the raid page the icon beside "Frostbite" has 9001 in its file name, so the ally has Frostbite, and `_3` is level 3. Two statuses in one raid can have similar numbers and move together, so look up each one.
4b. **What caused this damage?** Walk `scenario[]` of `normal_attack_result.json` in order and keep the last boss command seen before each player damage line: that is the source. Some skills log with no name: report them as unnamed, don't guess.
5. Note the boss HP at the first logged action: it decides which triggers landed when.

## Where damage lives

Endpoints: `POST /rest/raid/<action>.json` (solo quests and Trial Battles) and `POST /rest/multiraid/<action>.json` (raids). Actions: `start`, `normal_attack_result`, `ability_result`, `summon_result`, `fatal_chain_result`.

| Source | Field | Meaning |
|---|---|---|
| `start.json` | `boss.param[]` | Enemy name (`monster`), level, `hpmax`, attribute. No DEF |
| `start.json` | `player.param[]`, `summon`, `supporter`, `weapon` | Party, summons (main and support), main hand ID. No ATK |
| `scenario[]` cmd `attack` | `damage` (list or dict of swings) | Each swing = main hit + concurrent echo/bonus hits as separate entries. Per hit: `value`, `critical`, `color`, `hp` (foe HP after), `miss`, `guard`. `total_attack_num` 1/2/3 = single/DA/TA |
| cmd `special`, `special_npc`, `super` | `list[].damage[]` | C.A. hits, same per-hit fields |
| cmd `damage`, `loop_damage` | `list[]` | Skill hits |
| cmd `summon` | `list[].damage[]` | Summon call damage |
| cmd `condition` | `condition.buff/debuff[].status` | Buff and debuff **status IDs only**, no values |

Supplemental is folded into the main hit's `value`; it is not a separate entry.

## Asking the player for a capture

- First state in one line which open question it answers. If no result could change a rule or the advice, don't ask.
- At most 2 numbered asks. Give the deck in one line (class, main hand, summons, support), then the action: "start recording, press Attack once, attach the file".
- Give each prediction in one line. Keep the design reasoning out of the request.

## Designing a battle calibration capture

**Check the target is reachable first.** For cap work, compute the estimate on that class before planning steps: it scales with the class's param ATK, and a plain row class can sit far below an Origin class on the same grid (about half to 70% in one set of captures), under the cap you want to test. If it can't reach the cap, use the player's real class and read the cap from capped hits.

A buffed real fight cannot test the formula: every input that matters is hidden and the hits sit at caps. Use this instead:

- **Enemy:** Trial Battles, Extreme Lignoid+ (Lv80, 35M HP, fire). Trial elixirs are free and its stats match Unite and Fight Extreme+ (gbf.wiki/Trial_Raids). Its DEF is not listed on the wiki. It behaves like the party estimate's reference enemy.
- **Class:** a plain row class with no buff passives (Priest).
- **Grid:** one main hand, nothing else. Avoid supplemental and DEF-ignore skills (their battle value depends on the support summon's aura). Avoid crit-rate skills where possible; drop crit hits from the sample.
- **Summons:** a main and a support summon whose auras do not apply to the MC's element.
- **Party:** MC alone.
- **Turn:** turn 1, press Attack only, then export.
- **Read:** mean non-crit hit ÷ `assumed_advantage_damage` (or neutral, by foe element). Expect 1.00 ± random variance; random spread seen ±5%. Skills before the attack are fine only if they cannot touch normal attacks (Elemental Focus is skill DMG only).

## Support summon choice

A support summon whose main aura matches the MC's element changes everything that aura scales, not just supplemental. Nihuyvintae support on a water Odious grid raised Odious aura 205 to 385 in battle: Odious column, Pact, Puncturing and Vitiation all grew (hits +30%). For calibration, pick a support whose aura cannot touch the MC (Agni or Colossus Omega for water).

## Getting a turn-1 C.A. (2026-10-20)

- Rallying Gong (crew) starts the MC at 30% bar.
- **Full Elixir** fills the bar and HP. Trial Battles elixirs are free. Works for every class tested (Priest, Wizard Origin). Preferred: no HP loss, no buffs.
- Splitting Spirit converts HP to bar (+70% for ~18% HP here). Leaves Enmity active: avoid. Wizard Origin cannot gain bar from it.
- Burst Refrain (Wizard Origin) gives C.A. Flash + Reactivation but also lowers the foe's DEF (50% for 2 turns, gbf.wiki/Wizard_Origin, edited 2026-10-04). Not usable for calibration.
- Sequence per fight: start fresh, Full Elixir, Attack. The C.A. replaces the normal attack.

## Fight hygiene

- Start every capture fight fresh from the quest list. A fight entered with state carried over keeps HP, bar, buffs (ATK/DEF stacks, Deluge Crest) and foe debuffs. Check `start.json`: `player.param[0].condition.buff` must be empty and HP = max.
- The support summon's aura also lifts max HP in battle (Nihuyvintae 36,097 vs Agni 32,370, same deck).

## Findings (2026-10-19/20)

- Unbuffed non-crit hits on Extreme Lignoid+ = the party estimate (ratios 0.985 and 0.991 over two setups).
- Support summon ATK does not add to battle damage (confirmed: transcended Colossus Omega support, hit 1.02x estimate vs 1.24x if counted). Its aura does apply.
- Crit = base x 1.5 (Flood's Verity) plus crit supplemental flat (Azure Covenant 50,000 cap on a 35M HP foe). To use a crit hit as a sample, subtract the crit supplemental, then divide by the crit multiplier.
- Capped normal hits are crit-invariant and flat within a turn (0.01-0.5%): crit applies before the soft cap.
- Echo/bonus shares of (main - supplemental) are stable per unit across turns.
- C.A. per-hit lists expose every hit of multi-hit C.A.s and follow-ups.
- Battle = estimate on a second class (Paladin, row V): 1.012 single weapon, 1.003 full grid with elemental amplify, Odious amplify and supplemental all in the deck (2026-10-20). The estimate includes elemental amplify and supplemental.
- Amplify applies after the soft cap; the cap model and fits are in `references/caps.md`.
- Same grid, no subs: Priest 0.995 x estimate, Wizard Origin 1.107 x estimate (1.12 on the ATK part). That is Overbrimming Crests: 1 crest before the first attack = +10% ATK (gbf.wiki/Wizard_Origin). Class support skills can add battle-only ATK the estimate omits, while the estimate does count their DMG cap; read the class page first.
- The party estimate is soft-capped and includes sub aura supplemental. To predict a hit, start from the raw pre-cap value (`gbf_calc.py estimate`), not from the estimate itself.
- A HAR can hold several fights; `start.json` marks each one. Split by it before reading hits.
