---
name: gbf-farm-planner
description: "Decide what a Granblue Fantasy (GBF) player should farm, build or spend on next: compares their grid, characters and time with the next Guild War (Unite and Fight), current events, or one element's target grid, and returns one ranked list. Use for 'what should I farm next', 'what's next', 'what am I missing', 'how do I prepare for GW', 'I want to focus on <element>', which Eternal or Evoker to work on, and how to spend Valor Badges, Lapis Merit or Doppelworld Sextants. Defaults to Magna (Omega) grids; Primal only when asked."
---

# GBF Farm Planner

Procedure only. Turns "what's next?" into one ranked list the player can start today. Event dates, recommended weapons, recipes and drop sources are read live through `gbf-wiki-nav`, never from memory. Holdings and settings come from the **player profile**.

## 1. Pick the route

| The player says | Target comes from |
|---|---|
| "What should I farm?", "what's next?", nothing more specific | **Guild War route:** the next Unite and Fight and its preparation page |
| "I want to focus on <element>" | **Element route:** gbf.wiki/Advanced_Grids for that element |
| Names a raid, weapon or character | That goal. Use the raid notes or the item's page, then go to step 3 |
| "How do I spend badges / Lapis / sextants?" | Read `references/badges-and-lapis.md`, then steps 3 and 6 for the characters and weapons competing for them |

An element the player names always beats the Guild War element. If the two differ, say so in one line and follow the player.

**Grid type.** Default Magna (Omega). Give a Primal (Optimus) list only when the player explicitly asks for Primal. Owning Primal weapons, or a Primal grid in their notes, is not asking: give Magna and offer the Primal version in one line. Never put gacha-only weapons in a Magna list as if they were farmable; name them as optional upgrades, on one line.

**New players.** If levels, uncaps or weapon skill levels are low, or the Omega grid isn't filled yet, that comes first on either route. Can't tell? Give the normal list and add one line: "If your grid isn't full or skill levels are low, do that first." For new players, use gbf.wiki/Basic_Grids for the target instead of Advanced_Grids.

## 2. Read the target

**Guild War route**
1. Find the next event on the live page: dates, boss element, and the element to play. Guides say "Wind advantage" for the element the player uses, not the boss. Check the year too: guides reuse pages between events.
2. Read the preparation page. It is linked from the gbf.wiki left sidebar (player report, 2026-12-26; the exact title isn't recorded, so take it from the sidebar, never guess the address). Cross-check with gbfguide.com's guide for the same event, and say if that guide is marked preliminary.
3. Take from it: weapons with copy counts, summons, Eternals and Evokers, and its priority marks. gbfguide's stars rate **priority**, not uncap level.
4. If the event is over, or the next one isn't announced, say so and offer the element route on their main element.

**Element route.** Open the element's page under Advanced_Grids (page names from a search listing, 2026-12-26, not opened; if one fails, start from `Advanced_Grids`):

| Play in | Default: Magna | Only when asked: Primal |
|---|---|---|
| Fire | `Advanced_Grids/Colossus` | `Advanced_Grids/Agni` |
| Water | `Advanced_Grids/Leviathan` | `Advanced_Grids/Varuna` |
| Earth | `Advanced_Grids/Yggdrasil` | `Advanced_Grids/Titan` |
| Wind | `Advanced_Grids/Tiamat` | `Advanced_Grids/Zephyrus` |
| Light | `Advanced_Grids/Luminiera` | `Advanced_Grids/Zeus` |
| Dark | `Advanced_Grids/Celeste` | `Advanced_Grids/Hades` |

Pick **one** grid from the page that fits their play style and goal, and name it. Play style unknown: use the page's general or full auto grid and say so. Only a core weapon list is readable: use that, and call it a core list, not a full grid. A list built from several grids at once sends the player after weapons that never sit together.

**Either route: what's on now.** Check current and announced events for limited-time sources of something on the list (gbf.wiki main page, then `News_<year>`). An event that doesn't help the target gets no more than one line.

**Pages blocked?** Use one paste list (`gbf-wiki-nav`, Paste list), and in the same message give what a second source supports: gbfguide.com's guide for the event, or its page for that summon. For the preparation page, whose address isn't recorded, write: "On gbf.wiki, open the Guild War preparation link in the left sidebar, copy the weapons and characters sections, and send me its address too." Then record the title in `gbf-wiki-nav` references/index-pages.md. Say which page you could not read. Never present remembered weapon names as the page's recommendations.

## 3. Read what they have

Profile first, then the newest capture or roster for that element. Never ask what a note answers.

- **Weapons:** copies, uncap, skill level. Check stashes: an item missing from an export isn't proof they don't own it.
- **Characters:** which Eternals and Evokers, and at what uncap or transcendence stage.
- **Budget:** Valor Badges, Lapis Merit, Doppelworld Sextants, Gold Bricks, and time per day.

No holdings anywhere: spend the one question on this, and give a provisional list in the same message:

```
Tell me what you know, skip the rest: your <element> weapons (copies and uncaps),
Eternals and Evokers you have, Valor Badges and Lapis Merit, and rough minutes per day.
```

Unknown is not zero. Mark those rows "check first", and never tell a player to farm something they may already have without that check.

## 4. Find the gaps

One row per target item: needed, owned, gap. Three kinds (step 6 sets the order to do them in):

1. **Finish:** owned, but short on uncap, skill level or level.
2. **Copies:** owned, but fewer than the grid uses.
3. **Missing:** not owned.

Compare against the grid actually chosen in step 2, not every weapon the page mentions. "3-4 copies" on a page means the lower number is the target and the higher one is optional.

## 5. Add characters

Eternals and Evokers belong in the same list as weapons, not in a separate plan.

- Decide in this order: (1) an owned one that can reach a useful stage in time goes in the plan; (2) otherwise say "weapons first" in the plan, and name one long project under "After", owned before unowned, then whichever the target page rates higher; (3) none qualifies under the next rule: leave characters out.
- One qualifies only if the target page recommends it, or it's in the comp the player runs. Give its job in a few words, read live.
- Work on **one Eternal and one Evoker at a time**. Prefer the one closest to a stage that changes its kit. A half-finished stage gives nothing on the day.
- Read the next stage's materials live and list only that stage (`gbf-wiki-nav` references/upgrade-materials.md). Never quote the full path as if it were one step.
- Long projects (a new Evoker, a transcendence) rarely finish before a close event. If it can't, list it under "After", not in the plan.

## 6. Rank

**Work out the time first.** Days left x minutes per day. Treat the player's figure as time free for this plan, after dailies. None given: use the profile's `farm_time`, else assume 30 minutes, and say so. Element focus has no deadline: leave the "By" column out.

**Then filter.** Move an item to "After" before ranking only if it gives nothing until finished and clearly can't be finished by the date (a new Evoker, a transcendence stage). Keep in the plan: anything whose source expires, anything useful part-done (two of three copies), and anything whose rate is unknown. No date (element focus): skip this filter.

Rank what's left, top one wins:

1. **Expires soon and is on the list:** limited events, monthly shop stock, daily host limits. These lose value every day they're skipped.
2. **Finishes a piece they already have** that the target grid or the planned characters use.
3. **Core weapon,** required for the grid to work, before a supporting one.
4. **Useful past this event:** other elements, other raids, several grids.

**Run counts.** Give one only with a source for the drop rate or a guaranteed trade cost. Otherwise write "rate unknown" and give the daily habit instead ("host 3 a day"). A chest chance is not a drop chance. Never invent a rate to make the plan look complete.

Two missing weapons still tied: compare them with `gbf-calc`, or say it's a toss-up.

**Constraints** from the profile always apply: frozen elements, spending policy, saved materials. Before advising a scarce material (Gold Brick, Lapis Merit, Sunlight Stone), name what else it could be used for.

## 7. Answer

Short by default. At most 5 rows; count the rest.

```
**Goal:** <event, element to play, date, days left> or <element focus>. Grid: <name>, <Magna, or Primal if asked>.
**Do first today:** <one action>

| # | Get | You have / need | From | By |
|---|---|---|---|---|

**Characters:** <one Eternal, one Evoker: next stage and why>
**Badges:** <spend / hold, with the balance left>
**After <event>:** <long projects>
**Not checked:** <pages blocked, rates unknown, holdings to confirm>
```

- Leave out lines that don't apply. A badge question gets a badge answer, not the whole plan.
- "From" names the raid, shop or recipe, read live. Not found: "source not checked".
- Tag claims verified, community or inference, with the page date where it matters.
- Close by offering to save the plan to the account notes. On later visits, start from it: tick off what's done, then rank again. Don't start over.

## After the session

New holdings and the plan go to the player profile. Changed prices or rates go to `references/badges-and-lapis.md` with source and date.
