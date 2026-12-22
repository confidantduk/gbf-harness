# Adapters

The skills name capabilities, not products. This file lists each capability, what it is used for, and what happens without it. Record how your setup provides each one in your profile.

| Capability | Used for | Without it |
|---|---|---|
| `web_fetch` / `web_search` | gbf.wiki pages, JP guides | The LLM asks you to paste the page section it names |
| `logged_in_browser` | Exact page text, bot-blocked or login-walled sites, long wiki pages | The LLM gives you the exact page and section to copy |
| `transcript_source` | Video guides | The LLM asks you for the transcript of a named video and time range |
| `roster_import` | Owned units, weapons and summons | The LLM asks what you own, or recommends from everything and says so |
| `persistent_notes` | Account notes, raid notes, kit cards | Each session starts cold; expect more lookups and questions |
| `friction_log` | Recording misses for `gbf-session-retro` | The retro posts its rows (ID, item, layer, fix, evidence) in the reply and writes no file |
| `game_capture` | Reading inventory, stashes and Exorcision straight from the logged-in game page (`gbf-capture`) | Use `roster_import`, or ask; Exorcision is read off the weapon detail screen |
| `skill_delivery` | Getting skill edits live | Edits are described, not applied |

## Example: one working setup

| Capability | Provided by |
|---|---|
| `web_fetch` / `web_search` | The LLM client's built-in fetch and search |
| `logged_in_browser` | A browser extension that lets the LLM drive the player's own browser |
| `transcript_source` | The player pastes from a transcript extension on request |
| `game_capture` | `gbf-capture` via a browser extension that drives the player's logged-in Chrome (opt-in, 2026-11-27) |
| `roster_import` | "GBF Roster" browser extension export, read by the `gbf-roster` skill |
| `persistent_notes` and `friction_log` | Project documents in the LLM client |
| `skill_delivery` | This plugin, rebuilt and reinstalled per change |

## Account safety

By default game data is captured by hand. The one exception is the opt-in `gbf-capture` adapter: an LLM-driven browser pages read-only list screens and observes the game's responses. It never sends or edits requests, never fights, spends or trades, and stops at any captcha. Only enable it if you accept that risk after checking the game's terms; the core skills never require it.

## Writing an adapter

State which capability it provides, the exact steps, and its failure mode (what the LLM should do when it does not work). Keep it out of the Core skills.
