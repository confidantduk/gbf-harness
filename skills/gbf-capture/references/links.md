# In-game links

Open a screen directly by setting the hash on `https://game.granbluefantasy.jp/`. Check here before tapping through menus. The patterns are the same for every player; only the ids differ.

**Status.** `live` = opened by link alone from a different screen, 2026-12-31, one account, desktop browser. `code` = the pattern is in the game's own route table but was not opened. Anything the game updates can break a link: if one fails, use the taps in "No link" and mark it here.

**Terms**
- `<deck>`: slot and party together. 245 = slot 24, party 5.
- `<copy>`: the item's own copy id, from `__gbf.items()` or a saved capture. Never the master id.
- `<element>`: 1 fire, 2 water, 3 earth, 4 wind, 5 light, 6 dark.
- `<rarity>`: this rarity **and higher**. 4 = SSR only, 3 = SR and SSR, 1 = N and up (2 = R and up, by the pattern).

**Rules**
- Keep ids out of shared files. Never save session values or full request addresses.
- Give every part up to and including the page. A shortened Auto Pick link gave a Network Error.
- A copy that is not in the inventory also gives a Network Error. Its OK reloads the page and clears page scripts.
- Asking for a page past the last one returns page 1.

## Party

| Screen | Link | Status |
|---|---|---|
| Party tab | `#party/index/<deck>/npc/0`, `/weapon/0`, `/summon/0` | live |
| Selected party | `#party/index/0/npc/0` | live |
| Class Details, MC skills, full auto toggles | `#party/job/<deck>/0` | live |
| Subskill picker | `#party/list_subaction/<deck>/<0 to 2>` | live |
| Character in party (toggles) | `#party/top/detail_npc/<deck>/<seat>/<copy>` | live |
| Weapon in party (Replace, Unequip) | `#party/top/detail_weapon/<deck>/<slot>/<copy>` | live |
| Summon in party | `#party/top/detail_summon/<deck>/<slot>/<sub slot>/<copy>` | code |
| Manatura | `#job/familiar/<deck>/<group id>/<combination id>/<own class id>` | live |

**Manatura ids** differ per player and party. They are in the party's own response: `deck.combination_group_id`, `deck.combination_id`, `deck.pc.job.param.id`. Open the party, then run `__gbf.manatura()`, which builds the link and opens it. An empty party opened on the Summon tab may ask for a main weapon: Cancel.

## Pickers (choose an item for a slot)

| Picker | Link | Status |
|---|---|---|
| Character | `#party/list_npc/<deck>/<seat 1 to 5>/<page>` | live |
| Weapon | `#party/list_weapon/pc/<deck>/<slot 1 to 13>/<page>` | live |
| Summon (1 = main) | `#party/list_summon/pc/<deck>/<1 to 5>/0/<page>` | live |
| Sub aura | `#party/list_summon/pc/<deck>/0/<1 or 2>/<page>` | live |

**With a filter:** add `/null/<rarity>/<element>` after the page. Example, SSR dark characters: `#party/list_npc/<deck>/1/1/null/4/6`. Live on the character, weapon and summon pickers.
- **It overwrites the player's saved filter for that picker.** Read `status().filter` first and put it back after. If the original was only rarity and element, the same kind of link restores it. Any other pill needs the dialog.
- Only rarity and element change. Other pills already on stay on (seen: weapon type), so check `status()`.
- Read later pages without the filter part: the filter is saved by then.

## Equip by exact copy (then a real click on Select)

| Item | Link | Status |
|---|---|---|
| Weapon | `#party/list/detail_weapon/<deck>/<slot 1 to 13>/<copy>/1` | live |
| Character | `#party/list/detail_npc/<deck>/<seat 1 to 5>/<copy>/1` | live |
| Summon | `#party/list/detail_summon/<deck>/<1 to 5>/0/<copy>/1` | live |
| Sub aura | `#party/list/detail_summon/<deck>/0/<1 or 2>/<copy>/1` | live |

## Support summon Auto Pick

`#party/autoselect_supporter/list_summon/<slot>/<party>/<page>/<1, 2 or 3>/0/<element>` (live)

| Part | Meaning |
|---|---|
| slot, party | Separate here, not joined. Slot 22 party 1 is `22/1` |
| page | Page of the summon list |
| 1, 2 or 3 | Which priority slot is being set |
| 0 | Page to go back to |
| element | Optional. Filters the list to SSR of that element. **It is not the party number** |

- The element part overwrites this page's saved filter. Leave it off to keep the player's filter: `.../<page>/<1, 2 or 3>/0` (live).
- No link part sets the star level. Use the dropdown (All, 3, 4 or 5 stars or more, 210+, 230+, 250).
- By hand: party page, Summon tab, Auto Pick under the sub auras. The filter is inside Sort on this page.

**Set it** (only while building a party the player asked for):
1. Open the link for the 1st slot with the summon's element. Read what is already set.
2. Set the star dropdown to the level the plan needs.
3. Tap the summon. Check that the name and level appear in the highlighted slot.
4. Repeat with 2 and 3 for the fallbacks, in order of preference.
5. Uncap Matching: Include Higher unless the plan needs one exact uncap.
6. Check that Auto Pick is on, then reopen the link and read the three slots back.

The choices are stored with the party and carried over when it is copied, so read them after a copy. Steps 2 to 6 come from the screen and one player's account of it. They have not been run by an agent yet: do the first one singly, with screenshots.

## Inventory and stashes

| Screen | Link | Status |
|---|---|---|
| Weapons, Summons, Characters, Artifacts | `#list/-1/<page>/0/1`, `/2`, `/3`, `/4` | live |
| Weapon detail | `#list/detail_weapon/-1/<page>/<copy>/1` | live |
| Summon detail | `#list/detail_summon/-1/<page>/<copy>/2` | live |
| Character detail (artifact, rings) | `#list/detail_npc/-1/<page>/<copy>/3` | live |
| Artifact detail | `#artifact/detail/<artifact id>` | code |
| Stash index | `#container` | live |
| Weapon stash | `#container/list/weapon/<stash id>/<stash no>`, later pages add `/<page>/list` | live |
| Summon stash | `#container/list/summon/<stash id>/<stash no>`, later pages add `/<page>/list` | live |
| Item in a stash | `#container/detail/weapon/<copy>/<stash id>/<stash no>/<page>` (or `summon`) | live for weapon, code for summon |

Stash ids differ per account. Read them from `data-href` on the `#container` tiles.

**Do not open** other stash routes: `sell`, `move`, `decompose`, `recycle`, `bonus_stock`.

### Temporary filter (inventory and stashes only)

Put it before the hash. **It does not touch the saved filter, so there is nothing to restore.** Prefer it for any stock take.

`https://game.granbluefantasy.jp/?held_detail=weapon:0&rarity=00010&attribute=010000#list/-1/1/0/1`

| Part | Values |
|---|---|
| `held_detail` | `weapon:0` or `summon:0` for the inventory, `weapon:<stash id>` or `summon:<stash id>` for a stash. It must match the list opened, or it is ignored |
| `rarity` | Filter key 5 below |
| `attribute` | Filter key 6 |
| `kind` | Filter key 8, weapons only |
| `angel`, `material` | Keys 12 and 22 (code, not opened) |

- Live: weapon inventory and a weapon stash. Summons: code.
- No series, skill or character version. The list sorts by ATK (Low) while it is on.
- It stays on while paging that list and clears on moving to another. Each stash needs its own link.
- Opening it reloads the page, so install page scripts after it.

## Filters

`status().filter` lists what is on, by key. Values are strings of 0 and 1 in pill order.

| Key | Filter | Lists | Order or values |
|---|---|---|---|
| 5 | Rarity | all | N, R, SR, SSR (5th place unused). `00010` = SSR |
| 6 | Element | all | Fire, water, earth, wind, light, dark. `000001` = dark |
| 7 | Style | characters | 5 values, order not named |
| 8 | Weapon group | weapons | Sabre, dagger, spear, axe, staff, gun, melee, bow, harp, katana |
| 29 | Specialty | characters | Same order as key 8 |
| 64 | Race | characters | 10 values, order not named |
| 18 | Gender | characters | 3 values |
| 24 | Series | all | Ids below |
| 51 to 55 | Weapon skill: attack, HP, defense, other, EX | weapons | Skill ids; the pills are pictures, not named here |
| 56 | Show unlearned skills | weapons | on or off |
| 9, 21 | Plus marks: with, without | weapons, summons | |
| 10, 11 | Skill: with, without | weapons | |
| 30, 31 | EX skill: with, without | weapons | |
| 12, 22 | Angel; material | weapons, summons | |
| 25, 26 | Level: max, not max | weapons, summons | |
| 27, 28 | Skill level: max, not max | weapons | |
| 45, 46 | Awakening: with, without | weapons | |
| 57, 58 | Befoulment: with, without | weapons | |
| 37, 38 | Sub aura: with, without | summons | |
| 35, 36 | Backline ability: with, without | characters | |
| 39, 40 | Locked: on, off | weapons, summons | |
| 65, 66 | From draws: include, exclude | weapons, summons | |
| 34 | `npcaugment` in the game's code, label not read | characters | |
| 59 to 63, 72 to 77 | Artifact skill filters | artifacts | not opened |

**Weapon series (24):** 1 Seraphic, 2 Grand, 3 Dark Opus, 4 Revenant, 5 Primal, 6 Beast, 7 Regalia, 8 Omega, 9 Olden Primal, 10 Hollowsky, 11 Xeno, 12 Rose, 13 Ultima, 14 Bahamut, 15 Epic, 16 Cosmos, 17 Superlative, 18 Vintage, 19 Class Champion, 20 Replicas, 21 Relics, 22 Rusted, 23 Sephira, 24 Vyrmament, 25 Upgraders, 26 Astral, 27 Draconic, 28 Eternal Splendor, 29 Ancestral, 30 New World Foundation, 31 Ennead, 32 Militis, 33 Malice, 34 Menace, 35 Illustrious, 36 Proven, 37 Revans, 38 World, 39 Exo, 40 Draconic Provenance, 41 Celestial, 42 Omega Rebirth, 43 Collab, 44 Destroyer, 45 Odious.

**Summon series (24):** 1 Providence, 2 Genesis, 3 Omega, 4 Optimus, 5 Demi Optimus, 6 Archangel, 7 Arcarum, 8 Epic, 9 Carbuncle, 10 Dynamis, 11 Upgrader, 12 Cryptid, 13 Six Dragons, 14 Summer, 15 Yukata, 16 Holiday, 17 Collab, 18 Bellum, 19 Crest, 20 Robur, 21 Odious, 22 Acies.

**Character series (24):** 1 Summer, 2 Yukata, 3 Valentine, 4 Halloween, 5 Holiday, 6 12 Generals, 7 Grand, 8 Fantasy, 9 Collab, 10 Eternals, 11 Evokers, 12 4 Saints, 13 Formal, 14 13 Buddhas.

**Which lists share a saved filter**
- Each has its own: weapon picker, character picker, summon picker, sub aura picker, Auto Pick, and each inventory tab. The picker and the inventory tab for the same kind do not share.
- All seats or slots of one picker share one. Main and sub summon slots share.
- All weapon stashes share one (seen in captures). Weapon and summon stashes do not share.

## No link: fewest taps

| Want | Do this |
|---|---|
| Series, skill or any other pill | List, Filter, tab, pill, OK. Saved, so restore it |
| Sort order | List, sort button |
| Star level in Auto Pick | Its dropdown |
| Filter by link on characters in the inventory | Use the character picker link instead |

## Finding a new link

Don't work numbers out by trial. The page's own route table names each part (`party/list_npc/:deck_num/:set_num(/:page)...`): in the loaded page modules, find the ones whose prototype has `routes` and read the keys. Some routers load only after their area is opened once. This is reading only. Then open the link from another screen before marking it live.
