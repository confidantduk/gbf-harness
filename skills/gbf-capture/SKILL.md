---
name: gbf-capture
description: "Capture a Granblue Fantasy (GBF) player's weapons, summons or characters (incl. stashes, uncaps, SL, awakenings, Odious Exorcision and Befoulment) or a party deck straight from the logged-in game page via a browser the LLM can drive, without the GBF Roster extension. Use when the player asks to take stock, refresh or re-read their inventory, an export is stale or incomplete, or a question needs Exorcision levels. Optional adapter; needs the `game_capture` capability and the player's opt-in."
---

# GBF Capture

Optional adapter for the `game_capture` capability. Reads the game's own list responses while the LLM pages through read-only screens.

## Requirements (check all before starting)

1. **Opt-in.** The player has said, in this or a recorded earlier session, that they accept the risk of an agent navigating their logged-in game page. Tell a first-time player plainly: this reads the page's network responses, the game's terms may not allow tools like this, and an account penalty can't be ruled out. Without a clear yes, use `gbf-roster` or ask what they own.
2. **A browser the LLM can drive** in the player's logged-in session, able to navigate, run page JavaScript, click and read page text.
3. **The game open** on `https://game.granbluefantasy.jp/`, no battle in progress.

If one is missing, say which, then fall back: extension export (`gbf-roster`), else ask the player to list the 10 to 15 items that matter for the question.

**Names.** Responses carry master ids, not names or elements. Best source: the roster state file or a GBF Roster database export. **With neither, capture still works:** filter by element in game so the element is known, then name only the items the question turns on, by id from gbf.wiki (the id is in the page's Other Data and in its image file names) or by asking the player. Leave the rest as `?? (<id>)`.

## Guardrails

- Read-only screens only: inventory lists, stash lists, party. Never battles, gacha, shops, trades, or any button that spends or changes items or sets (Sell, Reduce, Stash, Unload, Save).
- The one allowed state change is the list Filter dialog, and it is always put back (step 7).
- Human pace: wait 2.5 to 4 s, randomised, between page loads.
- The script only observes. Never send, replay or edit game requests.
- A captcha or verification screen means stop and tell the player. Never attempt it.
- Never return a request URL or the start-page HTML (they carry session data).

## Routes

| Screen | Hash route | Page size |
|---|---|---|
| Weapons | `#list/-1/<page>/0/1` | 20 |
| Summons | `#list/-1/<page>/0/2` | 20 |
| Characters | `#list/-1/<page>/0/3` | 20 |
| Stash index | `#container` (each tile's `data-href` holds the stash id) | - |
| Weapon stash p1 | `#container/list/weapon/<stashId>/<stashNo>` | 20 |
| Weapon stash pN | `#container/list/weapon/<stashId>/<stashNo>/<page>/list` | 20 |
| Party deck | `#party/index/<slot><party>/weapon/0` (e.g. 194 = slot 19, party 4) | - |

Read stash ids live from `#container`; they differ per account.

## Procedure

1. **Install** `scripts/capture.js`: run the whole file in the page once. A full reload clears it; hash changes don't.
2. **Load page 1** of the screen, then `__gbf.status()`. Write down `filter` exactly as returned: that is the player's original filter. `{}` means none.
3. **Set the filter** if needed: click Filter, Reset All, the pills you want (one element keeps it small), OK. Run `__gbf.clear()` **before** pressing OK. Confirm with `status()`: filter key `6` is the element (`100000` fire, `010000` water, `001000` earth, `000100` wind, `000010` light, `000001` dark).
   - All weapon stashes share one filter: note it once, set it once, restore it once. The inventory has its own.
4. **Page through** by setting `location.hash`, not by clicking. Check `__gbf.page(n)` before moving on. A request fires only when the hash changes, so when already on page 1, scan from the last page down to 1.
5. **Save each screen:** `__gbf.save('inv')`, `save('s1')` ... `save('s6')`. `ok: false` says what is missing; reload those pages and save again. **Never report or store a screen that didn't save as ok**, and never treat items missing from it as sold.
6. **Export:** `__gbf.out('weapons')`, read the block between `GBFCAP_BEGIN` and `GBFCAP_END` with the page-text tool, repeat for each part, then `__gbf.hide()`. Don't export through the script tool's own result: it truncates at about 1,000 characters.
7. **Restore the filter.** Reopen the dialog on every screen you changed, set the original pills, OK, and check `status().filter` matches step 2. If it can't be matched, tell the player what it was and what it is now. Do this even if the capture failed part-way.
8. **Resolve names** (see Names). Befoulment types and known unnamed summons: `references/ids.md`. Never guess a name.
9. **Store** a dated note, `gbf_capture_<element>_<kind>_<date>.md`, in persistent notes: totals per location, one row per distinct item, notable stash items, changes against the last record. It supersedes the roster for that element and kind only. **No persistent notes:** give the same table in the reply as one copyable block and say to save it.
10. **Report** only the changes, the unknown ids and the filter state.

## Reading a party deck

Open the party route, then `__gbf.deck()` and read the block (about 25,000 characters; save it to a file and script it when you can). Gives the exact equipped grid, summons, stats and the server's damage estimate: see `gbf-calc` references/estimate-model.md. Note which party was showing first and return to it; whether opening the route changes the selected party is unconfirmed, so tell the player to check.

## Field notes

- `exorcision` is what Odious auras count. Permeation is not shown here.
- `evolution` 6 with `phase` = transcendence stage. `is_used` is unreliable; confirm in game before a grid recommendation.
- The element filter is the game's own, so it settles disputes about a weapon's element.
- Typical size: one element across inventory and 6 stashes was about 500 rows and 25 page loads.
- Confirmed on weapons (2026-12-07, 2026-12-22), and on summons and characters (2026-12-22). Rings, character awakenings and Dark Opus skill picks are not in the rows.
- Big stashes of fodder: add the SSR rarity pill so only useful rows load, and say in the note that lower rarities were skipped.
