# gbf-harness

A set of skills that help an LLM give accurate Granblue Fantasy (GBF) advice: team comps, weapon grids, damage math and lookups. It holds method and durable game rules. Fight facts, unit kits and anything a patch can change are read live from gbf.wiki, not stored here.

## Skills

| Skill | Does | Status |
|---|---|---|
| `gbf-world` | How the game is structured: content families and versions, unit and summon rules, combat flow, omen counting, full auto | Stable |
| `gbf-wiki-nav` | How to find and verify a fact: exact page titles, name mapping (EN / JP / shorthand), page anatomy, freshness, fallbacks when a fetch is blocked | Stable |
| `gbf-team-builder` | Procedure for comps, backlines, classes and summons | Stable |
| `gbf-grid-builder` | Procedure for building and comparing weapon grids | Stable |
| `gbf-calc` | Damage pipeline, soft and hard caps, supplemental, plus a helper script that reproduces the party-screen estimate | Stable. Estimate constant checked on one account (see Known limits) |
| `gbf-session-retro` | Logs friction at the end of a session and routes each fix to the right layer | Stable |
| `gbf-roster` | Imports a "GBF Roster" browser extension export as the player's roster | Optional adapter. Skip it if you don't use that extension |
| `gbf-capture` | Reads inventory, stashes and Odious Exorcision straight from the logged-in game page via an LLM-driven browser | Optional, opt-in adapter. Needs a browser the LLM can drive in your logged-in session; see ADAPTERS.md |

## Three layers

| Layer | Holds | Where |
|---|---|---|
| Core | Game truth and method, true for every player | The skills in this plugin |
| Profile | One player's settings, holdings and constraints | Your own notes, from `PROFILE-TEMPLATE.md` |
| Adapters | How your toolset provides a capability Core needs | See `ADAPTERS.md` |

Core names capabilities ("a logged-in browser"), never products. If a capability is missing, the skills say what could not be checked and ask you for the specific input.

## Setup

1. Install the plugin. In Claude Code:
   ```
   /plugin marketplace add confidantduk/gbf-harness
   /plugin install gbf-harness@gbf-harness
   ```
   In the Claude app, download the latest `.plugin` file from Releases and open it in Claude. On another LLM, load each skill's `SKILL.md` (and the `references/` files it names) as instructions or knowledge files; the skills name capabilities, not one product's tools.
2. Copy `PROFILE-TEMPLATE.md` into wherever your LLM keeps persistent notes and fill it in. Every setting has a neutral default, so a blank profile still works.
3. Read `ADAPTERS.md` and note which capabilities your setup has.
4. Optional: keep account notes per element (grids, constraints), raid notes per fight (from `gbf-wiki-nav` `references/dossier-template.md`) and kit cards for built units (`references/kit-card-template.md`).

With no roster or account notes loaded, the builders recommend from everything in the game and say so.

## Known limits

- **Estimate model (`gbf-calc`).** The party-screen estimate model reproduces the game's own figure within about 0.2% on small grids and within 1% on full endgame grids (7 decks, including Seraphic, Stamina, sub auras and the soft cap), with each term traced to a gbf.wiki page. It has been checked on one account only: the constant `k`, the crew elemental term and the class N.A. amplify need a second account. Row V classes are unverified. Once a deck is over the soft cap, the result depends on listing every DMG cap line, including class support skills.
- **Full auto rules.** The source page was last edited in 2024-01, so newer classes are undocumented. The skills flag this instead of assuming.
- **Confidence tags.** Rules are tagged verified, community or inference, with a source and date. Treat community and inference lines as leads.
- **Calibration provenance.** The `gbf_calc.py` test fixtures and the calibration notes in `caps.md` come from one account's decks. They test the formula, not a typical grid; a second account's captures are the open check.
- **Tested on one LLM.** Built and battle-tested on Claude, including a run with only web fetch and search. Loading and triggering on other models is untested; reports welcome.
- **Dates.** Cap tables and skill values carry the date they were read. Recheck anything older than your profile's `staleness_days`.

## Contributing

- A capture from a second account that tests `k` is the most useful single contribution. `gbf-calc` `references/estimate-model.md` describes the check.
- Before a rule enters Core, test it against six players: new, manual, whale, F2P, JP reader, and someone on a different LLM. If it would be wrong or unhelpful for any of them, it belongs in Profile or Adapters.
- Game facts need a source and a date. Name mappings go in `gbf-wiki-nav` `references/aliases.md`, one row each.
- Every build bumps the version in `.claude-plugin/plugin.json` and adds a line to `CHANGELOG.md`.

## Forking

Forks are welcome. Keep your own account, roster and raid notes out of the repo (they live in your Profile, not Core). If you rename your fork, change `name` in `.claude-plugin/plugin.json`. Fixes that hold for every player are worth a pull request back here.

## Not affiliated

A fan project. Not affiliated with or endorsed by Cygames. Game data belongs to its owners. Fight and unit facts are read live from gbf.wiki; reference tables here cite the page and date they came from.

## License

Code and original text: MIT. See `LICENSE`.

Tables and notes summarised from gbf.wiki are derived from content licensed CC BY-NC-SA 4.0 (gbf.wiki/Granblue_Fantasy_Wiki:Copyrights, checked 2026-11-22; Cygames-owned images, art and lore excluded). That material keeps its CC BY-NC-SA 4.0 terms: credit gbf.wiki, no commercial use, share alike. Each table names the page it came from.
