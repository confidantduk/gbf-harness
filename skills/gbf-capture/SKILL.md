---
name: gbf-capture
description: Capture a Granblue Fantasy (GBF) player's weapons, summons or characters (incl. stashes, uncaps, SL, awakenings, Odious Exorcision) straight from the logged-in game page via a browser the LLM can drive, without the GBF Roster extension. Use when the player asks to take stock, refresh or re-read their inventory, an export is stale or incomplete, or a question needs Exorcision levels. Optional adapter; needs the `game_capture` capability and the player's opt-in.
---

# GBF Capture

Optional adapter for the `game_capture` capability (see ADAPTERS.md). Reads the game's own list responses while the LLM pages through read-only screens. Does not use the GBF Roster extension, so its cache limits and wipes don't apply.

## Requirements (check all before starting)

1. **Opt-in.** The player has said, in this or a recorded earlier session, that they accept the risk of an agent navigating their logged-in game page. This reads the page's network responses. Check the game's terms. Without opt-in, use `gbf-roster` (extension export) or ask what they own.
2. **A browser the LLM can drive** in the player's logged-in session. It needs four abilities: navigate, run page JavaScript, click, and read page text. A cloud browser without the player's login cannot do this.
3. **The game open** on `https://game.granbluefantasy.jp/`. No battle in progress.
4. **A name source** that maps master_id to name and element: the `gbf-roster` state file or the GBF Roster DB export. The game responses carry no names and no element.

If any one is missing, say which and stop. Don't improvise another route.

## Guardrails

- Only read-only screens: inventory lists, stash lists, party. Never battles, gacha, shops, trades, or any button that spends or changes items (Sell, Reduce, Stash, Unload, Save Custom Filter).
- The one allowed state change is the list Filter dialog. Record the original filter first, and tell the player at the end what it was and what it is now.
- Human pace: wait 2.5 to 4 s, randomised, between page loads.
- The hook only observes responses. Never send, replay or edit game requests.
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

Read the stash ids live from `#container`; they differ per account.

## Procedure

1. **Install the hook** (page JS, once per page load; a full reload clears it). Wrap `XMLHttpRequest.open/send`, and on `loadend` with status 200 parse the JSON. When `Array.isArray(d.list)`, push `{options, current, last, count, list}` to `window.__gbfCap` and cap the buffer at ~60.
2. **Load page 1** of the screen and read `options.filter`. Any non-zero digit means a filter is active (also check `options.rarity`). Record it.
3. **Set the filter** in the dialog: click Filter, then Reset All, then the pills you want (one element keeps it small), then OK. Confirm `options.filter["6"]` (`100000` fire, `010000` water, `001000` earth, `000100` wind, `000010` light, `000001` dark).
   - The weapon stash filter is **one setting shared by all stashes**. Set it once.
4. **Page through** by setting `location.hash`, not by clicking (clicks outrun the loads). Match each response on `current == page`. Page 1 only fires a request on a hash change, so scan from the last page down to 1 when you are already on page 1.
5. **Trim each item:** `param.id` (instance), `master.id`, `param.level`, `param.evolution`, `param.phase`, `master.max_evolution_level`, `param.skill_level`, `param.arousal.form_name` + `level`, `param.odiant.exorcision_level` / `max_exorcision_level` / `reduction_effect_value`, `is_used`, plus a `location` tag (`inv`, `s1` ... `s6`).
6. **Verify** that captured rows equal `count` on every screen. If not, re-run that screen.
7. **Export:** build compact CSV in the page, put it in a `<pre>` between `GBFCAP_BEGIN` / `GBFCAP_END`, read it with the page-text tool, then remove the `<pre>`. Inline JS results truncate at ~1,000 characters, so don't export through them. Split above ~30k characters.
8. **Resolve names** by joining `master.id` to the name source. Show unknown ids as `?? (<id>)` and tell the player to Sync the extension's DB. Never guess a name.
9. **Write** a dated capture doc (`gbf_capture_<element>_<kind>_<date>.md`) to persistent notes. It supersedes that element and kind in the roster until the next full import. Report only changes against the previous record, the filter state, and the unknown ids.

## Field notes

- Exorcision **is** in the list response (`param.odiant`). Permeation is not shown here. Befoulment detail lives in `param.augment_skill_info`.
- `evolution` 6 with `phase` = transcendence stage. `is_used` is unreliable; confirm in game before a grid recommendation.
- The element filter is the game's own, so it settles disputes about a weapon's element (e.g. Sanctity Verboten weapons read dark).
- Typical size: a dark weapon sweep over inventory plus 6 stashes is about 500 rows and about 25 page loads.
