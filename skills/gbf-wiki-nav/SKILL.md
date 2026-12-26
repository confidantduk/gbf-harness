---
name: gbf-wiki-nav
description: "How to find and verify Granblue Fantasy (GBF) information: fetching gbf.wiki pages by exact title, telling apart same-name characters, variants, summons and raid versions, which page section holds what, checking freshness, JP news, and what to do when the web cannot answer. Use whenever a GBF answer needs a specific unit's kit, a weapon's skills, a summon's aura, a raid's omens or HP, uncap or upgrade material costs, recent news, or any fact not already in gbf-world or gbf-calc, and before any raid plan."
---

# GBF Wiki Navigation

Recollection about specific GBF units, weapons and fights is unreliable. Look them up. This skill is how to do that well given what the tools can and cannot reach (tested 2026-10-05 to 2026-10-07).

## Before any lookup

1. **Read local notes first.** If the player keeps notes (raid dossiers, kit cards, account docs), read them and fetch only what they don't cover. Compare a note's date with the live page's last-edited date before trusting it.
2. **Map the name.** Resolve EN name, JP name and community shorthand (e.g. a unit's EN name may differ from what players call it, and JP pages index by katakana or kanji). Do this before claiming a player does or doesn't own something, and before any search. Content creators have JP names too; search those, not a romanised guess. Check `references/aliases.md` first. When a source confirms a mapping that isn't there, hand it to the session retro to add. A shorthand with no confirmed mapping stays "unknown" in the answer: never map it to an owned item by guess.
3. **Pick the source by question type** (routing table below), not by habit.

## Capabilities

Some sources need more than plain web fetch. Name the capability; the player's setup decides how it is provided.

| Capability | Needed for |
|---|---|
| `web_fetch` / `web_search` | Wiki pages, JP guide sites, news snippets |
| `logged_in_browser` | Exact page text, bot-blocked sites, X |
| `transcript_source` | Video guides (the player supplies the transcript) |

If a capability is missing, say what couldn't be checked and ask the player for that specific input.

### Paste list

With no web access, or when pages are blocked, ask for everything in **one** message instead of page by page. It does not count against the question budget. At most 5 pages, most decisive first, each with the exact address and the section to copy:

```
To answer this properly I need text from these pages. Open each, copy the section, paste it here:
1. https://gbf.wiki/<Title> - the "<section>" section
2. ...
If you only do one, do number 1.
```

Give a provisional answer in the same message where you can, labelled as unverified. Don't ask again for pages the player skipped.

**Game pages are read-only.** In a browser on the game or a roster tool, never click anything that spends, sells, uncaps, sets a party or changes settings. Read, then hand the action to the player. The one exception is the list filter dialog inside the opt-in `gbf-capture` skill, which records and restores it.

## What works and what does not

| Source | Status | Use for |
|---|---|---|
| gbf.wiki article pages | Plain fetch works in some setups (may be summarised) and is refused (403) in others; both seen 2026-12-26. Try once, then browser or paste list. A browser gives exact text | Primary source for kits, auras, raid mechanics, numbers |
| gbf.wiki API, Cargo, Special: pages, ?action= URLs | Blocked by robots.txt | Nothing. Do not try |
| Web search for gbf.wiki pages | Works poorly | Last resort for finding a title |
| gbfguide.com | Works, shows last-modified | Secondary: raid strategy, honor thresholds, cross-checks |
| JP guide sites (e.g. kamigame.jp, gameranbu.jp) | Works with plain fetch; search by JP name | Comps people actually run, honor and damage examples, new content |
| gbf-wiki.com (JP wiki) | Deep links silently return the homepage | Effectively unusable |
| Official news (granbluefantasy.com) | Renders empty | Unusable |
| x.com | Plain fetch blocked. Works with `logged_in_browser`; text extraction returns one post, so feeds need screenshots | First-week findings, clears, news. Community tier |
| Community team databases (e.g. granblue.team) | Plain fetch bot-blocked; needs `logged_in_browser`. Thin on Hard content; cards show portraits, not names | Last resort for comps |
| YouTube | Page fetch and caption endpoints return nothing usable | Via `transcript_source` only |
| Web search for JP news (e.g. Famitsu) | Works via snippets | New release announcements |

If a plain fetch of a public page is refused or drops the section you need, use the player's own `logged_in_browser` for it if the setup has one, and for later reads of that site in the session. Without one, move to the next source or put the page on the paste list. Never use a cache, mirror or proxy to get around a block, and never call an address the site's robots.txt disallows. Don't ship a kit or omen claim marked "fetch blocked" while a browser is available.

## Routing by question type

| Question | Go to, in order |
|---|---|
| Kit, skill, aura, omen, raid HP and triggers | gbf.wiki (exact title). For content under ~2 weeks old, JP sources first |
| What comps are people running | JP guide sites by JP raid name > JP video analysis (transcript) > gbf.wiki `/Grids` subpage > community team databases |
| Honor, drop, chest thresholds | JP guide sites > X JP search. Exact raid and version only (`gbf-world` idea 1c) |
| News, new units, balance changes | Official announcements > JP news sites > aggregators |
| Why a comp or grid works | Video analysis (transcript) > guide article |

**JP first** for anything under ~3 months old, any (Hard) version, honor and drop data, and meta comps. EN coverage lags JP on new content. When EN and JP disagree on new content, JP wins until EN updates; say which you used. Translate or don't per the player profile's reading language (default EN).

## Lookup procedure

1. **Fetch by exact title**, not by search: `https://gbf.wiki/<Title_With_Underscores>`. Keep parentheses and colons, e.g. `https://gbf.wiki/Narmaya_(Summer)`, `https://gbf.wiki/Cosmos_(Raid)` for a co-op raid, `<Name>_(SSR)` for an Arcarum summon, `https://gbf.wiki/Mortality_Verboten:_Nihuyvintae_(Hard)`.
2. **Resolve which entity you have.** Read the hatnote or version list at the top before using anything. See disambiguation below.
3. **Ask narrow, quote-based questions in the fetch prompt** (if your fetch tool takes one). Some fetch tools summarise pages and has dropped sections and contradicted itself (it reported both 6 and 18 players for the same raid in two fetches). Prompt pattern:
   > "Quote verbatim the <section> section. Also return the meta article:modified_time value. If the section is not present, say so."
4. **Do not "correct" a verbatim quote because it looks wrong to you.** A water raid that cuts every element except Earth is correct (Earth beats Water). Check the game logic before calling a quote an extraction error.
4b. **Exact text (omen cancel wording, multi-line conditions, footnotes): use a real browser, not plain fetch.** If a browser tool is available, open the exact-title page and run a short page script that returns the raw text around a keyword (e.g. the CANCEL block) with line structure kept. Tooltips sit inline in the text, so strip them if needed. Tested 2026-10-06: this returned two-line cancel conditions that a summarising fetch had dropped. In-page `fetch('/Other_Page')` on the same site also works for reading a second article.
4c. **Full kit or raid text in one read: use the browser's page-text extraction on the exact-title page.** Tested 2026-10-14: it returned a whole character page (C.A., skills, support skills, gameplay notes) in one call, with tooltips already folded in. A summarising fetch tool may paraphrase and refuse verbatim quotes; treat its output as a summary only. Some browser script outputs are truncated at about 1,000 characters, so page-text extraction beats a script for long reads. The `/Grids` subpage is the exception: its unit names only appear after scripts run, so a plain fetch returns none; read it with a page script in a browser.
4d. **Long pages (raids, Odious weapons, units with many skills) and `/Grids`: browser first.** Plain fetch may be refused, return the whole page, or lose anything past the first third. Read only the section you need. Long percent-encoded JP addresses also fail in some fetch tools; find the address by search or from the site's index, never by guessing it.
5. **Cross-check any number a decision rests on** (HP, trigger %, cancel conditions, aura values) against a second fetch or gbfguide.com.
6. **Record freshness.** Note the page's last-edited date. When several sources answer "what are people running", read the most recently edited first. In-game text beats the wiki when the two disagree (`gbf-world` combat.md, Omen timing). A page last edited before a balance change you know of is suspect.
7. **If a title 404s or is blocked, go one level up before searching.** Many sub-items have no page of their own and live as rows on a parent or list page (manaturas on `Manatura`, Odious weapons on `Odious_Weapons`, Dark Opus pendulum skills on the weapon page, crest tiers on `Crests`). Order:
   a. Fetch the bare name and follow its version list or hatnote.
   b. Name the system the item belongs to (class mechanic, weapon series, summon series, status effect) and fetch that parent page: the series or system page, the "Main article:" link in the owning page's Gameplay Notes, or the list in `references/index-pages.md`. Find the item's row there.
   c. Still missing: fetch `Category:<Parent>` and scan its members.
   d. Then web search with `site:gbf.wiki`.
   e. If gbf.wiki blocks the fetch tool (bot detection), use the logged-in browser if the setup has one; otherwise give the player the exact parent-page URL and the section to copy, never a guessed per-item URL.

## Disambiguation rules

| Situation | Rule | Example |
|---|---|---|
| Character variants | Base = bare name; variants get a suffix. The base page lists all versions | Narmaya (Dark) vs Narmaya (Summer) (Water) |
| Element versions | Element as suffix | Albert (Dark) |
| Character vs summon vs raid | Usually Name / Name (Summon) / Name (Raid) | Europa, Europa (Summon), Europa (Raid) |
| Bare name is a summon | Some bare names are the summon and the character is suffixed | Lucifer = summon, Lucifer (NPC) = character; Nihuyvintae = summon |
| Raid versions | "(Raid)" for co-op, "(Hard)" for the harder variant; solo versions sit under quest pages | Hexachromatic Hierarch redirects to (Raid); solo under Heart of the Conqueror |
| Omega weapons | Series name appended | Celeste Zaghnal Omega vs Celeste Zaghnal |

**Never assume a bare name is a character.** Roster shorthand prefixes (e.g. S., Y., V., H.) map to seasonal suffixes; the player profile defines any the player uses. Keep them distinct.

When the player names something ambiguously and the versions differ in a way that changes the answer, ask which one rather than guessing.

## Where to look on a page

See `references/page-anatomy.md`. Key gotcha: weapon skill scaling by level is on gbf.wiki/Weapon_Skills, not on the weapon's own page.

## Source tiers

- **A, primary data:** gbf.wiki article pages, official announcements
- **B, reliable analysis:** established guide sites, creators who show their working (logs, damage numbers, turn by turn)
- **C, signal only:** X, aggregators, forums, team databases. Verify before acting

Community claims (Reddit, X, guide synthesis, videos) are "community" tier in confidence tags. Tag them so.

The player's own trusted sources (profile `extra_sources`) slot in at the tier their track record earns.

**Adding a source to a shared list** needs all of: it shows its working, it is active within its stated cadence, it was confirmed correct in at least one real use, and it fills a gap (a question type or language not already covered). Until then it is a candidate.

## Video guides

Video analysis is often the best source for "why" and for JP meta comps, but it can't be read directly. Ask the player for a transcript with this block, best video first, max 2 per question:

```
Transcript needed: <video title> - <URL>
Why: <what it should settle>
Language: Japanese (auto) or English (auto)
```

Pick Japanese when unit, weapon or raid names matter (auto-translation mangles them). When the transcript arrives, distill the answer, tag it community, and offer to file the durable part into the player's raid notes.

## Screenshots

Read mechanical fields only (levels, uncap stars, numbers, flags). Never name a unit or weapon from its art, and never infer element from icon colour. Ask the player for names, or for a structured export if their setup has one.

Uncap stars are easy to misread at phone size (filled vs hollow blue). Before stating a stage or building an upgrade list, follow `references/upgrade-materials.md`: read stars, confirm with the level cap (weapons) or stat math (characters), map uncap-screen tiles by required quantity, then sum the full path from the wiki.

## When the web cannot answer

Some facts are faster to settle in game than online. `references/in-game-checks.md` lists the standing checks. Ask the player for the specific check rather than spending searches.

## Reading a raid live (no stored guides)

Raid facts are never cached in skills. Read the fight's full gbf.wiki page each time it matters (not the summary or honors table). Pull: version, HP, triggers, omens with exact cancel wording, special attacks, phase thresholds, DEF, friend summon availability, and anything that punishes a team shape. `references/dossier-template.md` is the checklist for what to extract. For a unit's kit, `references/kit-card-template.md` is the matching checklist. A player may keep their own dated notes; if so, read those first (see "Before any lookup") and fetch the page only for gaps or when the page is newer than the note. Every number pulled is scoped to that exact raid and version.

## JP news

New content appears in Japan first. For "what's new" questions: web search with JP terms (グラブル plus the topic, or Famitsu), X JP search if `logged_in_browser` is available (`x.com/search?q=<JP terms>&f=live`, narrow terms only), then gbf.wiki/News_<year> for what has been translated. State the date of every item. If nothing turns up, say so and ask the player to paste the announcement.
