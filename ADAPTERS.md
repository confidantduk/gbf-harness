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
| `skill_delivery` | Getting skill edits live | Edits are described, not applied |

## Example: one working setup

| Capability | Provided by |
|---|---|
| `web_fetch` / `web_search` | The LLM client's built-in fetch and search |
| `logged_in_browser` | A browser extension that lets the LLM drive the player's own browser |
| `transcript_source` | The player pastes from a transcript extension on request |
| `roster_import` | "GBF Roster" browser extension export, read by the `gbf-roster` skill |
| `persistent_notes` and `friction_log` | Project documents in the LLM client |
| `skill_delivery` | This plugin, rebuilt and reinstalled per change |

## Account safety

Game data is captured by hand. Nothing in this plugin automates, scripts or attaches to the game client, and an adapter should not either. Check the game's terms before using any tool that reads from the game page.

## Writing an adapter

State which capability it provides, the exact steps, and its failure mode (what the LLM should do when it does not work). Keep it out of the Core skills.
