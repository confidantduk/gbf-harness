# Player profile template

Copy this into your LLM's persistent notes or project instructions and fill it in. Leave a row on its default if unsure. The skills read these settings; they never store them.

## Settings

| Setting | Options | Default | Yours |
|---|---|---|---|
| `experience` | new / mid / endgame | mid: explain non-obvious terms once | |
| `reading_language` | en / ja / other | en | |
| `recommendation_scope` | owned_built / owned_buildable / any | owned_buildable (falls back to any with no roster loaded) | |
| `spending_policy` | never / ask / allowed | ask | |
| `frozen` | elements or units not to invest in | none | |
| `standing_constraints` | free list (e.g. a grid built around a passive) | none | |
| `automation` | per content family: full_auto / manual / either | either | |
| `goal` | ask / per content: clear / chest_or_honors / speed / farm_efficiency / solo_clear | ask each session | |
| `raid_entry` | host / join_late / either | either | |
| `effort_mode` | thorough / balanced / lean | balanced | |
| `question_budget` | 0 to 3 questions before assuming | 1 | |
| `staleness_days` | days before account facts need reconfirming | 14 | |
| `backline` | deliberate (with your rules) / leftovers_ok | deliberate | |
| `support_summons` | rank_by_aura / call_for_critical_only / always_call | rank_by_aura | |
| `output` | format, length, punctuation rules | plain markdown, short | |
| `extra_sources` | creators or sites you trust | none | |

## Where your things live

Tell the LLM where each of these is kept in your setup. All are optional.

| Need | Location |
|---|---|
| Account notes (unlocked classes, crew skills, constraints) | |
| Grids and holdings per element | |
| Roster (units, weapons, summons with level and uncap) | |
| Raid notes per fight, with an attempt log | |
| Kit cards for built units | |
| Friction log (for `gbf-session-retro`) | |

## Adapters

List which capabilities from `ADAPTERS.md` your setup provides and how.
