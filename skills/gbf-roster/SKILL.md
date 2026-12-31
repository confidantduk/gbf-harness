---
name: gbf-roster
description: "Import a Granblue Fantasy (GBF) 'GBF Roster' Chrome extension export (roster JSON + database JSON) as the player's roster: each import replaces the roster, with a drop guard, per-copy rows and a copies table; reports only changes. Use whenever the player uploads gbf_roster_*.json / gbf_database_*.json or asks to update their roster."
---

# GBF Roster

Optional adapter: only for players who use the GBF Roster browser extension. Every other skill works without it; with no roster loaded, ask the player what they own.

**Needs `script_execution`.** Without it, don't read the JSON by eye. Ask the player to list the units, weapons and summons that matter for the question (name, level, uncap), or use `gbf-setup` to write a short holdings note.

Turns two extension exports into the player's roster. Never load the JSON into context; always run the script.

## Capture docs

A dated `gbf_capture_<element>_<kind>_<date>.md` from `gbf-capture` is newer than the roster for that element and kind. Read it first, and fold it in at the next full import.

## Inputs

- `gbf_roster_<date>.json`: the player's inventory (instance_id, master_id, level, evolution, flags). No names.
- `gbf_database_<date>.json`: gbf.wiki DB cache (id to name, element, type, series). Use the same-date pair when possible.

## How the extension captures data

It records items as the game loads them in the browser, into a cache. An export holds only what is in that cache, so a tab the player did not open is missing. Weapons in stashes are missing too unless each stash was opened, so an item absent from the roster is not proof the player doesn't own it. Ask the player to open and page through every inventory tab (and stash) before exporting, and to Sync the DB tables if they are older than about a month.

## Procedure

1. Locate the player's state file (`roster_state.json`) in the player profile. None: first import.
2. Run:
   `python3 scripts/gbf_roster.py merge --roster R.json --db D.json --state roster_state.json --out <dir> [--dry-run]`
3. **Each import replaces the roster.** The previous state is used only to diff and to guard.
4. **Drop guard.** If any kind/element count falls more than 10% vs the previous roster, the script writes nothing and lists the items that would be removed. Show the player that list and ask: missed tab (re-export after opening it) or real (sold/fused, re-run with `--accept-drops`). Never pass `--accept-drops` without the player's answer.
5. Report to the player only: drops, Added, Removed, Changed (level, uncap, SL, awakening, ring, Odious). No full roster dumps.
6. Save `roster_state.json` and the regenerated `gbf_roster_<element>.md` files back to the player profile. No persistent notes: hand the files to the player and say to attach them next time.
7. In later sessions ask the file, don't read it (below). Read `gbf_roster_<element>.md` only to browse a whole element. Never read `roster_state.json` into context.

## Asking the roster

Needs `roster_state.json` as a file on disk. If the notes tool returns a file path for it, use that path; if it would return the text itself, use the element file instead.

```
python3 -I scripts/gbf_index.py find   roster_state.json "Yatima" "Fiendspear" --aliases <aliases.md>
python3 -I scripts/gbf_index.py routes roster_state.json plan.txt --deck 215 --element fire --aliases <aliases.md>
python3 -I scripts/gbf_index.py docs   INDEX.md doclist.txt
```

- `find`: one line per copy, with its copy id and the date it was last seen.
- `routes`: turns a build sheet into direct in-game links plus the `plan` for `__gbf.check()` (`gbf-capture` references/build-party.md). Copies that differ are listed for a choice, never picked silently.
- `docs`: notes the router forgot, and router lines whose note is gone. Run it after adding a note.
- `NOT IN FILE` is not "not owned": check the newest capture note or the game's list. `--aliases` is the table in `gbf-wiki-nav` references/aliases.md.

## Rules

- **Match on IDs.** instance_id identifies each owned copy; master_id joins to the DB. Never match on names.
- **Copies matter.** Every copy is its own row, and each element file has a "Weapon copies" table (count, uncap and SL per copy) for stacking questions. Stacking caps are looked up live, not stored here.
- **Phantom records are skipped.** A record whose instance_id equals its master_id is not an owned copy (captured from a non-inventory screen) and is dropped automatically.
- **Volatile fields are not changes.** `is_used` (In Party / In Grid / Equipped) reflects what was loaded at export time. It is stored, never reported as a change, and must be confirmed in game before a grid recommendation.
- **No guessing.** Unresolved names show as `[?] master_id N` (DB too old: Sync and re-export the DB). Raw evolution below 3 shows as "unclear". The ten Arcarum summons the wiki database lacks are named from their ids; eight are marked "inferred from id". Befoulment types come from a fixed id table and unknown ids stay raw (`gbf-capture` references/ids.md). Never treat `depth`/Permeation as Exorcision.
- Generated markdown is never hand-edited; change data by importing again.

## Field mapping (extension format as of 2026-10)

| Field | Meaning |
|---|---|
| evolution 3/4/5/6 | 3-star / 4-star / 5-star (FLB) / 6 (Transcended at weapon lvl 150+, summon lvl 210+, character lvl 101+; else Transcending) |
| max_evo < 4 | Capped item (e.g. job weapons): shown as "N-star (max M)" |
| is_used | In Party (characters), In Grid (weapons, unreliable), Equipped (summons) |
| has_npcaugment | Ring equipped |
| arousal_* | Weapon Awakening form and level |
| is_odiant, augment[] | Odious weapon and Befoulment value. `depth` = **Permeation** (confirmed 2026-10-08: export depth 4 / -9.6% matched in-game "Prm 4 / -9.6%"). `skill_id` gives the Befoulment type (mapped 2026-12-07). On non-Odious weapons `augment[]` holds AX skills and is ignored. **Exorcision level is not in the export**; never derive it from depth. Get it from `gbf-capture` (list response `param.odiant`) or ask |
| skill_level "SP" | Valid for some weapon types |
