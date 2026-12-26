---
name: "gbf-session-retro"
description: "Run at the end of any GBF request or line of thought (answer delivered, comp/grid settled, research closed) to log friction into the harness improvement tracker without being asked, and to route each fix to the right layer: skill, player profile, or adapter."
---

# GBF Session Retro

Purpose: keep the harness friction log current without the player prompting for it, and make sure fixes land in the right place.

The log's location is set by the player's setup (`friction_log` adapter). **No `friction_log` capability:** skip steps 2, 7 and 9's tracker moves; post the rows in the reply instead (one table: ID or `new`, item, layer, fix, plus the evidence lines), and never write a file. The player can paste them into a log later. A player who has never set up a log, or is new to this: post only the Takeaway line, in plain words, and offer `gbf-setup` once if they have no profile.

## When to run

Run once, unprompted, when a GBF thread reaches a natural close:
- A comp, grid, or raid answer has been delivered
- A research question has been answered or ruled out
- The player says they'll stick with something, moves on, or switches topic

Do not run mid-task, on one-line factual answers, or more than once per thread. A reply that ends with a question to the player is mid-task: no Takeaway line yet.

## Steps

1. **Scan this thread for friction.** Count something as friction only if it cost a correction, a wasted fetch, a wrong recommendation, or a re-explanation by the player. Typical signals:
   - The player corrected a fact, name, or ownership claim
   - A large page was fetched that local notes should have covered
   - A number from another raid or version was used
   - A tool or source was a dead end (blocked, no data, wrong source order)
   - A mechanic was guessed instead of sourced
   - Something one player prefers was written into a shared skill or doc
   - The player raised a mechanic or lever no skill prompted for (an unknown unknown)
1b. **Find the takeaway.** Every run produces exactly one takeaway, even with no friction:
   - **Missed lever:** something the player raised that no skill prompted for. Log it as friction and route the fix to `gbf-world` entities.md (Archetype levers) or to the builder step that should have asked.
   - **If none:** name the single riskiest unverified assumption in this thread's answer, and the lookup or in-game check that settles it. Do not log it as a row unless it is later proven wrong.
2. **Read the log** (if the setup has one).
3. **Match before adding.** For each friction point, check the Open table. Same root cause means +1 the existing ID (bump Votes, update Last hit). Only add a new ID when no row shares the root cause.
4. **Route the fix.** Every new or updated row's Fix names its layer and destination:

   | The fix is... | Layer | Goes to |
   |---|---|---|
   | A game fact or mechanic | Core | `gbf-world` (or `gbf-calc` for math) reference file |
   | How to look something up, source status, source routing | Core | `gbf-wiki-nav` |
   | A confirmed EN / JP / shorthand name mapping | Core | `gbf-wiki-nav` references/aliases.md (one row, with source and date) |
   | A step in building teams or grids | Core | `gbf-team-builder` / `gbf-grid-builder` |
   | A step in planning what to farm | Core | `gbf-farm-planner` |
   | A badge, Lapis Merit or sextant price, rate or stock rule | Core | `gbf-farm-planner` references/badges-and-lapis.md (with source and date) |
   | One player's setting, constraint, goal or style | Profile | The player's profile / account docs |
   | How a tool or product provides a capability | Adapter | The setup's adapter notes or sources doc |

   Standing instructions (the player's system or project prompt) hold only profile settings, adapter pointers and the retro trigger. Never route a game fact or a method step there.
5. **Neutrality check before any Core edit.** Would the rule be wrong or unhelpful for a new player, a manual player, a whale, an F2P player, a JP reader, or someone on a different LLM? If yes, it is Profile or Adapter, not Core. Core names capabilities ("a logged-in browser"), never products, and never names the player, their roster or their constraints.
6. **Write one evidence line per hit:** `YYYY-MM-DD | ID | what went wrong (1 line)`. Concrete and specific, no adjectives.
6b. **Attempt log.** If the thread tested or settled a comp for a fight, append one dated line to that fight's raid notes: comp, result, turn of failure, verdict.
7. **Write to the log.** If the log is short, edit just the rows that changed. If it is too long to rewrite safely, append the new rows and evidence to one inbox note (`friction-inbox.md`) instead of creating a new dated file each time, and merge the inbox when it passes about 10 rows. Check both the log and the inbox for the next free ID, so no ID is used twice. (No log: the rows stay in the reply, per the note at the top.)
8. **Check the threshold.** If any item is at 3+ votes, flag it.
9. **When a fix ships into a skill:** start from the newest source, not from whatever copy is installed: check the version in the shared repository or release first, and take the next free number. Two sessions building from the same base under the same number silently drop one set of fixes. Before moving a row to Shipped, search the new build for the rule's own words. Then edit a copy of the skill and deliver it through the setup's `skill_delivery` capability (no capability: describe the edit for the player to apply), move the row to Shipped with the date and destination file, and remove any copy of that rule from the standing instructions.

## Output to the player

Append a short block at the end of the reply, no more than 4 lines (with no log, the rows table and evidence lines follow it):

```
Tracker: +1 <ID>, +1 <ID>, new <ID> (name aliases > gbf-wiki-nav).
At threshold: <ID> (3 votes) - ready to build.
Takeaway: <missed lever and where it goes, or riskiest assumption and its check>
```

If no friction qualified, the block is the Takeaway line only. Never pad the log to show activity.

## Rules

- One root cause per row. Prefer +1 over new rows.
- Never delete rows. Shipped items move to the Shipped table with a date.
- Evidence lines describe what happened, not who was at fault.
- Evidence can be account-specific. Before publishing, rewrite it generically (e.g. "used another raid's honor figure for a Hard raid").
- No en dashes or em dashes.
