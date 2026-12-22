# Ids the game data uses without names

## Befoulment type (`skill_id` in `augment_skill_info`, export field `augment[].skill_id`)

| id | Type | id | Type |
|---|---|---|---|
| 2873 | ATK down | 2878 | Debuff success down |
| 2874 | Skill DMG down | 2879 | HP down |
| 2875 | C.A. DMG down | 2880 | DEF down |
| 2877 | Multiattack down | 2881 | Turn DMG |

Source: icon names in one account's game data, 2026-12-07. Covers all 8 types on gbf.wiki/Befoulments. Any other id is not a known befoulment: report it raw.

## Arcarum summons missing from the wiki database

Exports show these as `[?]`.

| master_id | Summon | Element | Status |
|---|---|---|---|
| 2040313000 | Justice | water | inferred |
| 2040314000 | The Hanged Man | earth | inferred |
| 2040315000 | Death | dark | confirmed in game, 2026-11-21 |
| 2040316000 | Temperance | wind | inferred |
| 2040317000 | The Devil | fire | inferred |
| 2040318000 | The Tower | earth | inferred |
| 2040319000 | The Star | light | inferred; element confirmed by the in-game Light filter, 2026-12-22 |
| 2040320000 | The Moon | water | confirmed by deck data, 2026-10-19 |
| 2040321000 | The Sun | fire | inferred |
| 2040322000 | Judgement | wind | inferred |

Inferred = the ids run in Arcarum order and both confirmed ids fit it. Have the player check in game before a build depends on one.
