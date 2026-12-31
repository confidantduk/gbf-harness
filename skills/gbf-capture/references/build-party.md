# Build a party in the game

Sets a planned team, grid and summons in the player's own party screen. Separate opt-in from reading: it changes a party set.

## Before the first click

1. **Permission.** The player asked, in this session, for the party to be set in game. A plan request ("what grid should I run") is not that. If the profile has `party_edit: never`, stop. Tell a first-time player once: this clicks in their account, the game's terms may not allow it, and a penalty can't be ruled out.
2. **Start from a build sheet** (`gbf-wiki-nav` references/dossier-template.md). If the plan is settled, load only this file, the script and the sheet: no wiki, no roster, no re-planning. No sheet: write one first.
3. **Never touch a set in use.** Work in the profile's `scratch_party`, or in an empty slot found through Switch Parties. If none is empty, ask which one may be overwritten, and save its `party()` readout with copy ids first.
4. **Slot capacity.** A Party Set Extra set holds 13 weapons (main plus up to 12), any other set 10 (gbf.wiki/Weapon_Skills, read 2026-12-31). A plan with additional weapons needs an Extra set; on the one account checked these are labelled Ex A and Ex B. `index()` shows "x of 13" or "x of 10".

## Hard limits

- Only these change: the target party's class, weapons, characters, summons, Quick Summon, subskills and support summon Auto Pick, and a list filter (restored at the end).
- Never: start a quest or raid, Disband, Auto Select, Plus Marks, Uncap, Upgrade, Awaken, Use Points, Unequip All, Sell, Reduce, Reserve, Stash, artifact changes, full auto toggles, Form Pacts (crafts a manatura from materials), key or pendulum changes. Report those as player steps.
- Real clicks for every change, at human pace (3 to 5 s after each page change). Page scripts only open screens and read. Never send or script game requests. Captcha: stop and tell the player.

## Direct links

Every other screen (pickers with a filter in the link, Manatura, Auto Pick, stashes): `references/links.md`.

Open an item's page by its exact copy, with no list and no filter. `<deck>` is slot and party together (215 = slot 21, party 5). Then a real click on Select.

| Item | Link |
|---|---|
| Weapon | `#party/list/detail_weapon/<deck>/<slot 1 to 13>/<copy id>/1` |
| Character | `#party/list/detail_npc/<deck>/<seat 1 to 5>/<copy id>/1` (4 and 5 are the back) |
| Summon | `#party/list/detail_summon/<deck>/<1 to 5>/0/<copy id>/1` (1 is the main summon) |
| Sub aura | `#party/list/detail_summon/<deck>/0/<1 or 2>/<copy id>/1` |
| Subskill picker | `#party/list_subaction/<deck>/<0 to 2>` |

`gbf-roster` scripts/gbf_index.py `routes` prints these links and a `plan` object from the sheet. Copy ids come from saved data, so an item it can't find may be new or stashed: get its id from `items()` on the game's own list.

**Check the weapon ids before the first weapon link.** Weapons get reduced or stashed between saves, and a link to a copy that is not in the inventory gives a Network Error whose OK button reloads the page and clears the script. Tap a weapon slot, Replace, filter to the party's element, load every page (the number after the slot in the list's hash is the page), then `__gbf.missing(plan)`. For each id it names, pick the replacement from `items()` and update the plan. If the error appears anyway, press OK, reinstall the script and check that id in the list; don't retry the link.

## Procedure

1. **Copy, then edit.** Open the closest set, Switch Parties, go to the target slot, Save this Party. The dialog shows Current Party (what is overwritten) above New Party. Check both, then Set and OK.
2. **Install** `scripts/capture.js`, open the target, and run `__gbf.party()` and `__gbf.check(plan)`. `check` lists only the slots that differ: that is the whole to-do list. Note HP and estimate as "before".
3. **Class first**, if it changes: Class Details, Classes, the arrow on the class, Switch Class, decline Reequip. The game then forces a main weapon pick on the next tab.
4. **Equip.** Per item: set `location.hash` to its link, wait, small screenshot, click Select, wait, close the pop-up.
   - Do the first weapon, character and summon one at a time: Select sits at a different height for each kind, and lower on anything with an awakening or Equipment Restrictions panel (e.g. one-per-party summons). In a batch, give each item its own Select position from its screenshot; an item with a different panel goes singly.
   - Then batch **three swaps of the same kind per call**, each with its small screenshot. Do the main weapon and additional weapons singly: they can raise an extra confirmation.
   - Free an item before placing it elsewhere: sub auras before summons, additional weapons after the main grid.
   - After each batch, `check(plan)`. If anything is wrong, stop batching and look.
5. **Subskills.** Open the picker by link. Its dropdown sets the category, and the name is all you need to choose it:

   | Category | Holds |
   |---|---|
   | Extended Mastery | Skills from class mastery (e.g. No More Doubt) |
   | Damaging | Anything that deals damage, even if its point is a buff or charge bar (e.g. Fighting Spirit) |
   | Debuffing | e.g. Miserable Mist |
   | Buffing, Healing | Pure buffs and heals |

   Picking a skill opens a confirmation: press OK, then check `party()`. At most 2 normal subskills. Picking one that is already set swaps the two slots, so when replacing a pair, remove the unwanted one first. Put the dropdown back as it was.
6. **Quick Summon.** Tap Set a Quick Summon, pick, check the Q marker, OK. A copied party keeps its old one.
   **Support summon.** If the plan names one, set it with Auto Pick: `references/links.md`, Support summon Auto Pick. A copied party keeps its old choices, so read them even when nothing changes. If Auto Pick can't be set, the support summon stays a player step.
7. **Restore** any list filter you changed. The weapon, character, summon and sub aura lists each keep their own, so read each before changing it. Reopen the dialog, screenshot it (it can open at a different height or tab), select the Basic tab, set the original pills, OK, compare with `status()`.
8. **Verify once.** `check(plan)` on the target reads ok, and `party()` for class, subskills and figures. Reopen the set you copied from and confirm it is unchanged. Run `__gbf.manatura()` and read which one is conjured: a copied party can hold a different one from the plan, and `party()` doesn't show it. Report a mismatch as a player step.
9. **Read every full auto toggle** when the plan is full auto. Toggles are saved per MC class and per character, not per party (player-confirmed 2026-12-31): one read covers every party, and a change made for this party applies in all of them. When you list one as a player step, say so, and name any other recorded party that uses the same class or character. Open each front unit (`#party/top/detail_npc/<deck>/<seat>/<copy id>`) and the class page (`#party/job/<deck>/0`), and run `__gbf.autos()` on each. A skill the plan needs that reads OFF does nothing: list it as a player step by name. Check again after changing a subskill, since a new one can arrive OFF.

## If a link doesn't open

Fall back to the list: tap the slot, Replace, one filter that covers every swap, then `items()`. It gives position, master id, copy id, awakening and befoulment (left to right, 4 per row, 20 per page). Use the copy id in the link, or tap by position and check the detail page before Select.

## Report

**Open with "Do this before you start"**: a numbered list of every player step, one action each, saying where to tap, what to set, and what it reads now (e.g. "1. Class Details, High Chaser: turn Full Auto on. It is off now"). Cover the support summon, manatura, full auto toggles, charge attacks, guard, keys. Put only real actions there; settings already right go under "Checked, no action". If nothing is left, say so. Never bury a step in prose or a later section.

Then: slot, before and after HP and estimate (same support setting), what differs from the plan and why, and "not tested in battle" unless it was.

## Screen notes (seen 2026-12-29, desktop browser)

- After Select, a pop-up covers the screen. The next slot tap does nothing until OK is pressed.
- Buttons can sit under the page footer: scroll before clicking.
- Don't return `location.hash` or page addresses from page scripts: browser tools may block the output.
- Direct links and three-swap batches were used once on one account. `scan()`, `index()` and `check()` were tested on made-up data only.
