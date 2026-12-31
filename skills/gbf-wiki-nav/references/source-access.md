# Source access

What each source needs, tested 2026-10-05 to 2026-12-31.

## What works and what does not

| Source | Status | Use for |
|---|---|---|
| gbf.wiki article pages | Plain fetch works in some setups (may be summarised) and is refused (403) in others; both seen 2026-12-26. Try once, then browser or paste list. A browser gives exact text | Primary source for kits, auras, raid mechanics, numbers |
| gbf.wiki API, Cargo, Special: pages, ?action= URLs | Blocked by robots.txt | Nothing. Do not try |
| Web search for gbf.wiki pages | Works poorly | Last resort for finding a title |
| gbfguide.com | Works, shows last-modified | Secondary: raid strategy, honor thresholds, cross-checks |
| JP guide sites (e.g. kamigame.jp, gameranbu.jp) | Works with plain fetch; search by JP name | Comps people actually run, honor and damage examples, new content |
| GameWith (JP) | Works with plain fetch, but articles load only on the Granblue subdomain: `https://グランブルーファンタジー.gamewith.jp/article/show/<id>`. The same id under `gamewith.jp/granblue` gives a 404 (2026-12-22) | Full auto raid comps, evaluations, tier lists |
| gbf-wiki.com (JP wiki) | Deep links silently return the homepage | Effectively unusable |
| Official news (granbluefantasy.com) | Renders empty | Unusable |
| x.com | Plain fetch blocked. Works with `logged_in_browser`; text extraction returns one post, so feeds need screenshots | First-week findings, clears, news. Community tier |
| Community team databases (e.g. granblue.team) | Plain fetch bot-blocked; needs `logged_in_browser`. Thin on Hard content; cards show portraits, not names. On granblue.team, filter by the raid's internal name in the address (`?raid=<name>`, lower case); the filter box matches tags, not team names | Last resort for comps |
| YouTube | Page fetch and caption endpoints return nothing usable | Via `transcript_source` only |
| Web search for JP news (e.g. Famitsu) | Works via snippets | New release announcements |

## Video guides

Video analysis is often the best source for "why" and for JP meta comps, but it can't be read directly. Ask the player for a transcript with this block, best video first, max 2 per question:

```
Transcript needed: <video title> - <URL>
Why: <what it should settle>
Language: Japanese (auto) or English (auto)
```

Pick Japanese when unit, weapon or raid names matter (auto-translation mangles them). When the transcript arrives, distill the answer, tag it community, and offer to file the durable part into the player's raid notes.

## JP news

New content appears in Japan first. For "what's new" questions: web search with JP terms (グラブル plus the topic, or Famitsu), X JP search if `logged_in_browser` is available (`x.com/search?q=<JP terms>&f=live`, narrow terms only), then gbf.wiki/News_<year> for what has been translated. State the date of every item. If nothing turns up, say so and ask the player to paste the announcement.

## Adding a source

**Adding a source to a shared list** needs all of: it shows its working, it is active within its stated cadence, it was confirmed correct in at least one real use, and it fills a gap (a question type or language not already covered). Until then it is a candidate.
