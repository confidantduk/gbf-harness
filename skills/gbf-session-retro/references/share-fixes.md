# Sharing a fix with the harness repository

Repository: https://github.com/confidantduk/gbf-harness. A fork's README may name another one: use that.

An issue is enough. The player doesn't need to write code, and a pull request is only for someone who offers one.

## Before drafting

1. **Is it already fixed?** Compare the installed version (`plugin.json`, or the top of `CHANGELOG.md`) with the newest one in the repository. If the newer changelog covers it, tell the player to update and stop.
2. **Is it already reported?** Search the open issues for the item's own words. Found: offer to add this case as a comment instead of a new issue. Can't open the page: say it wasn't checked.
3. **Is it ready?** A game fact needs a page and date, or "player-reported" with a date. Seen once with no source: keep it in the notes and don't send it.
4. **Would it hold for every player?** Run the neutrality check (`SKILL.md` step 5). If not, it stays in the player's notes.

## Privacy pass

Issues are public. Rewrite each item from scratch in general words; don't paste rows from the log. Leave out:
- names, handles, player or crew ids, copy ids, party numbers, links from the game page
- the roster, grid, spending, honors and attempt history
- file names or paths from the player's notes, tracker ids, screenshots, battle log files

Good: "The comp planned cancels on fixed turns, but the omen turn wasn't known." Not: "My party 3 died on turn 4 to ...".

## Issue format

```
Title: <skill>: <what goes wrong, in under 12 words>

Harness version: <n>
Skill and file: <e.g. gbf-world references/combat.md>

What happened: <1 or 2 general sentences>
What it should say or do: <the proposed rule, ready to paste>
Source: <page and its last-edited date, or player-reported and date>
Holds for every player because: <1 line>
```

One root cause per issue. More than 3 items: send the 3 that matter most and keep the rest.

## Posting

1. Show the full text and where it goes. Say that it will be public and appear under the player's own GitHub account.
2. On a yes, post it if the setup has a tool or browser signed in to the player's account. Never create an account, and never ask for a password or token in chat.
3. Otherwise give the text as one copyable block, with the address: https://github.com/confidantduk/gbf-harness/issues/new. Don't put the text in the link.
4. Add `shared: <issue link>` to the row. The player posted it and gave no link: write `shared: <date>`.
5. A no, or no answer: leave the row as it is and don't ask again this session.
