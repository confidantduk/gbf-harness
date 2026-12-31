# INDEX.md: the router

One page that says which note answers what. An LLM reads it first and opens only what it names. It holds pointers and dates, never facts: a fact copied here will disagree with its source sooner or later.

Rules:
- Under about 4,000 characters. One line per question or note. Patterns such as `raids/<fight>.md` cover a family.
- Put each path in backticks, so `gbf-roster` scripts/gbf_index.py `docs` can check it.
- Say what NOT to read (big data files, old logs) and why.
- Add the line in the same step that creates the note, then run the check.

```
# Index
Read this first. Open only what the task needs. Checked against the note list: <date>

## By task
| Task | Read, in order |
|---|---|
| Build or fix a team | `gbf_account_state.md` (if it exists), `raids/<fight>.md`, `kits/<element>.md`, `party_index.md` |
| Set a party in game | The build sheet in `raids/<fight>.md`, nothing else |
| Do I own X, which copy | Ask `roster_state.json` with the script |

## Notes
| Note | Holds | As of |
|---|---|---|
| `gbf_account_water.md` | Water grids | 2026-12-01 |

## Never read whole
- `roster_state.json`: large. Ask it with the script
```
