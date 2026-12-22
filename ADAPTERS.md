# Adapters

The skills name capabilities, not products. This file lists each capability, what it is used for, and what happens without it. Record how your setup provides each one in your profile.

| Capability | Used for | Without it |
|---|---|---|
| `web_fetch` / `web_search` | gbf.wiki pages, JP guides | One paste list: the pages and sections to copy, at most 5 |
| `logged_in_browser` | Exact page text, sites that refuse plain fetch, long wiki pages, `/Grids` | Those pages join the paste list |
| `transcript_source` | Video guides | The LLM asks for a named video's transcript, or uses written guides and says so |
| `script_execution` | `gbf-calc` math, roster import, battle logs | Calc compares options by ratio, by hand, labelled unchecked; roster is a typed list; logs become screenshots |
| `roster_import` | Owned units, weapons and summons | The LLM asks what you own, or recommends from everything and says so |
| `persistent_notes` | Account notes, raid notes, kit cards, captures | The LLM gives you a block to save and paste next time (`gbf-setup`, starter block) |
| `project_instructions` | Loading your settings in every chat | The same starter block |
| `past_session_search` | Finding earlier attempts at a raid | Raid notes with an attempt log, or the LLM asks what you tried |
| `research_agent` | Handing long reading to a helper | The LLM reads pages itself, fewer at a time |
| `friction_log` | Recording misses for `gbf-session-retro` | The retro posts its rows in the reply and writes no file |
| `game_payload` | Exact grid totals from the party screen, battle logs | The on-screen estimated damage before and after a change |
| `game_capture` | Reading inventory, stashes, Exorcision or a party deck from the logged-in game page (`gbf-capture`) | Use `roster_import`, or ask; Exorcision is read off the weapon detail screen |
| `skill_delivery` | Getting skill edits live | Edits are described, not applied |

**Minimum:** none. With only a chat box, use `LITE.md` or the skills plus the starter block; expect to paste pages and to get ratios instead of exact damage.

## Example: one working setup

| Capability | Provided by |
|---|---|
| `web_fetch` / `web_search` | The LLM client's built-in fetch and search |
| `logged_in_browser` | A browser extension that lets the LLM drive the player's own browser |
| `transcript_source` | The player pastes a transcript on request |
| `script_execution` | The LLM client's code tool |
| `game_payload` | Hand copy from developer tools, or `gbf-capture` |
| `game_capture` | `gbf-capture` via a browser extension that drives the player's logged-in Chrome (opt-in, 2026-11-27) |
| `roster_import` | "GBF Roster" browser extension export, read by the `gbf-roster` skill |
| `persistent_notes`, `project_instructions` and `friction_log` | A project in the LLM client: its instructions and documents |
| `skill_delivery` | This plugin, rebuilt and reinstalled per change |

## Account safety

By default game data is captured by hand. The one exception is the opt-in `gbf-capture` adapter: an LLM-driven browser pages read-only list screens and observes the game's responses. It changes one thing, the list filter, and puts it back. It never sends or edits requests, never fights, spends or trades, and stops at any captcha. Only enable it if you accept that risk after checking the game's terms; the core skills never require it.

## Writing an adapter

State which capability it provides, the exact steps, and its failure mode (what the LLM should do when it does not work). Keep it out of the Core skills.
