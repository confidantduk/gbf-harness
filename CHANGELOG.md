# gbf-harness changelog

## 1.7.9 (2026-12-31)
- gbf-session-retro: new step 10 and references/share-fixes.md. When a fix would help every player, it offers to draft an issue for this repository: checks for a newer version and a duplicate, strips account details, shows the text, and posts only on a yes. It also offers to start a log when notes can be written and none exists. New setting `share_fixes`; new capability `issue_post`.
- gbf-grid-builder: any answer with Odious weapons shows each copy's Befoulment and what it costs in this setup, beside what it gives. gbf-calc columns.md: how each of the 8 types applies and how to price it (gbf.wiki/Befoulments, edited 2026-12-29).
- gbf-setup: beginner setup is two pastes, the instructions and one element note. Rank, classes and limits moved into the instructions; the account note is added later. The miss log is offered once the project works.
- gbf-world: Belial can't be a support summon (player-reported). Bahamut and Lucifer are the Providence exceptions.
- Not tested on a live request or a new simulated beginner.

## 1.7.8 (2026-12-31)
General findings that had stayed in one player's notes, moved into the skills so every player gets them.
- gbf-world combat.md: which counter an action feeds (skill hits, any hits, normal attacks made by a button, dispels); charge attacks and triple attack counters, with Burst Refrain; joining below an HP trigger; join timing as a full auto lever; full auto toggles are saved per class and per character, not per party.
- gbf-world entities.md: counter resources (cleanses, buffs received) as an archetype lever. content.md: the Odious raid aura stops at 20 Exorcision levels on the two pages read with a maximum.
- gbf-farm-planner: new references/gold-moons.md. An Illustrious weapon to Lv250 is 200 Gold Moons, not 150. Every top option on a fixed list gets a verdict; check a ranking's date against class releases. Sunlight Stone Pack: two players' view.
- gbf-calc: reading status ids and damage sources in a log, how to ask for a capture, record a rule's fitted range, compare decks under the same support summon. Corrected: Burst Refrain lowers foe DEF by 50%, not 12%.
- gbf-grid-builder: read every clause of a main aura before comparing summons.
- gbf-team-builder: short path for a comp already settled. gbf-world and gbf-team-builder also trigger on casual questions.
- gbf-wiki-nav: GameWith and granblue.team addresses; 6 aliases. gbf-capture: which sets hold 13 weapons.
- gbf-session-retro: every new note is sorted MOVE or KEEP when written, and MOVE items get a log row naming the skill file.
- Player-reported lines are labelled with a date. No scripts changed.

## 1.7.7 (2026-12-31)
In-game links directory, for every player.
- gbf-capture: new references/links.md. Direct links to party screens, pickers, item pages, inventory tabs, stashes, Manatura and support summon Auto Pick, with what each part means, all filter keys, and series values. Opened live on one account unless marked `code`.
- Filters by link: rarity and element on the pickers and Auto Pick (these overwrite the saved filter), and a temporary filter for inventory and stashes that leaves the saved one alone.
- build-party.md: support summon Auto Pick can be set as part of a build. The steps are from the screen and a player's account, not yet run by an agent.
- capture.js: manatura() opens the newest party's Manatura page. The same link logic was run live; the function itself was tested on made-up data.
- SKILL.md: the route table moved to links.md.

## 1.7.6 (2026-12-31)
Fixes four misses the player found in the first live build.
- gbf-capture build-party.md and capture.js: new autos() reads the full auto toggles of front units and MC; any needed skill that is OFF becomes a named player step. The same reading logic was run live on 3 characters and the class page, before it was put in the script.
- gbf-capture build-party.md, gbf-team-builder, dossier template: player steps come first, numbered, one action each, with the current reading.
- gbf-team-builder step 10: test every summon aura's condition against the team. A sub aura that needed an absent unit had been set.
- gbf-team-builder step 5: justify subskills against the class's other mastery skills, with a runner-up.
- gbf-capture build-party.md: picking a subskill needs an OK.
- missing() from 1.7.5 is still tested on made-up data only.

## 1.7.5 (2026-12-31)
Fixes three faults from the first live build on 1.7.4 (15 swaps, one party).
- gbf-capture build-party.md and capture.js: new missing(plan) checks planned weapon ids against the game's list before any link. One saved id was out of date; its link gave a Network Error and the reload cleared the script.
- gbf-capture build-party.md: Select also sits lower on items with an Equipment Restrictions panel. One summon was missed in a batch for this; check() caught it.
- gbf-capture build-party.md: read the conjured manatura at the end. The copied party held a different one from the plan.
- Confirmed live on 1.7.4: scan(), index(), check(), direct links for all three item kinds, batched swaps. missing() was tested on made-up data only.

## 1.7.4 (2026-12-31)
Faster team builds. Two real builds took 130 and 145 tool calls, mostly re-reading pages already in the notes and finding items through filtered lists.
- gbf-team-builder: quick and full depth, set by `effort_mode`. A dated kit card now counts as read. Builds end in a build sheet. New checks: boss, boss element and team element in one line first; HP triggers against boss HP; charge attack buffs before advising charge attacks off; keys and awakenings carried over from the source.
- gbf-capture build-party.md: direct links to an exact copy, three swaps per call, subskill categories, class change, 10 and 13 weapon sets. capture.js: scan(), index(), check(), copy ids in items(), class and subskills in party().
- gbf-roster: new scripts/gbf_index.py answers ownership questions, turns a build sheet into in-game links, and checks the router against the notes.
- gbf-setup: INDEX.md router format. gbf-capture: party index.
- gbf-session-retro: one read and one write; the full log is searched, not read.
- gbf-wiki-nav: source table, transcripts and JP news moved to references/source-access.md; `Advanced_Grids/<Summon>/<Raid>` lookup; 5 aliases.
- gbf-calc battle-log.md: compare the log with the plan before reviewing. gbf-grid-builder: checks before scarce uncap items or a Primal move. gbf-world: Wizard Origin manatura cost. gbf-capture: filter restore, summon stash route, say what a change unlocks.
- Tested: gbf_index.py on one real roster file (it first picked the wrong element of a weapon that exists in all six; fixed), capture.js on made-up data. Not yet run in a live build.

## 1.7.3 (2026-12-29)
1.7.2 is reserved for a pending contribution.
- gbf-capture: new references/build-party.md, setting a planned party in game on direct request. Copies the closest set into an empty or scratch slot, changes only the differences, checks each item before equipping, verifies the result and the original. Never starts a battle or spends anything. Run once on a real account (3 weapons, 3 characters, 1 summon, Quick Summon, 1 subskill); not run a second time from these notes.
- scripts/capture.js: party() and items(), short readouts of the equipped party and the visible list.
- gbf-grid-builder: live party before proposing when a browser is available; play style fixed before judging penalties; guide grid pictures read in a browser.
- gbf-world: Befoulment types ranked by play style, not a flat list; one manatura at a time.
- Settings party_edit and scratch_party; ADAPTERS.md: game_party_edit.

## 1.7.1 (2026-12-26)
- gbf-farm-planner: removed angle brackets from the skill description. claude.ai reads them as XML tags and refused to install 1.7.0.
- New scripts/check_plugin.py, run on every pull request: fails on angle brackets in skill frontmatter or the manifests, a skill name that doesn't match its folder, or a missing or overlong description.

## 1.7.0 (2026-12-26)
- New skill gbf-farm-planner: answers "what should I farm next?" with one ranked list. No element named: follows the next Guild War: Unite_and_Fight/Preparation with Advanced_Grids. Element named: follows gbf.wiki Advanced_Grids. Magna by default, Primal only when asked. Covers Eternals, Evokers, current events and time per day.
- New references/badges-and-lapis.md: Valor Badge reserve (default 300), which shop stock resets and when (Sunlight Stone Pack is the one to buy every Unite and Fight), when to buy Lapis Merit, and Doppelworld Sextants planned on the average (about 90, one player's estimate) with the worst case (about 126, calculated). Every figure says how it was obtained.
- Settings `badge_reserve` and `farm_time`; account notes gain a farming budget and a farm plan; the starter block gains Eternals, badges and minutes per day.
- LITE.md: What to farm next. "Only what I own" now applies to teams and grids, not farming.
- gbf-wiki-nav: gbf.wiki refuses plain fetch in some setups, so try once, then browser or paste list. Lapis Merit alias.
- gbf-farm-planner also handles frozen elements, a grid that is already finished, owned but unlevelled characters, and class-locked main hands. gbf-session-retro: routing rows for it.
- Tested on simulated players, including a frozen Guild War element, a badge item whose stock resets, Lapis Merit already held, sextants against a deadline and a finished grid, and run once on a real account. gbf.wiki was blocked in every run, so the route through its pages is untested.

## 1.6.2 (2026-12-22)
Fixes from two simulated beginner runs (new player in a projects app; chat box with LITE.md only).
- LITE.md: answers with a labelled guess first and lists pages to paste once, instead of withholding the answer. New Basics: party shape, class means the main character's job, explain game words. Full auto never presses green or purple skills. Omega raids aren't on the wiki's omen list, so no omen hunt there. Order of checks when a player keeps dying. Omega boss elements. Replies under about 150 words.
- gbf-setup: asks its questions before writing files; if a player skips a file, its lines move into the project instructions so nothing points to a missing note.
- gbf-grid-builder: levels, uncaps and skill levels are checked before caps and swaps.
- Starter block: weapon skill levels, boss level and what goes wrong. README: what a chat box without web access can give you.

## 1.6.1 (2026-12-22)
- New skill gbf-setup: guided first run (five questions), project creation, project instructions, and formats with filled examples for account, grid, selectable-skill, source and log notes; a starter block for apps without projects. The builders offer it once when no profile exists, after answering. PROFILE-TEMPLATE.md now points to it.
- New LITE.md: one page to paste into apps that can't load skills, or models with a small context. README gains Start here.
- Restored fixes lost when two builds shared a version number. From one 1.4.0 build: gbf-wiki-nav references/upgrade-materials.md (uncap stars, stat checks, shopping list). From one 1.5.13 build: gbf-team-builder cooldown ledger, two-way seat rule and survival check; gbf-world combat.md Omen timing, in-game text beats the wiki.
- ADAPTERS.md: declares script_execution, game_payload, project_instructions, past_session_search and research_agent, each with a fallback. gbf-calc: hand method without scripts, payload recipe (was only in private notes), scripts/gbf_har_turns.py. gbf-wiki-nav: one paste list when pages can't be opened; browser first for long pages.
- gbf-capture: ships its page script (scripts/capture.js) with incomplete-scan checks, restores the player's filter, works without the extension's database, reads party decks. New references/ids.md.
- gbf-roster: Befoulment types named, the ten unnamed Arcarum summons named (eight marked inferred), AX skills no longer listed as Befoulments; old state files are relabelled so this isn't reported as change.
- gbf-world: Odious raid table (boss element, element to fight in, weapons to bring), Odious aura at every uncap, Additional Weapon slot series, champion-weapon class lock, dating stored notes, one turn of actions per omen. gbf-team-builder: bare name means raid, version as a pick-one, goal read from the request, farm cost. gbf-grid-builder: non-elemental foes. aliases.md: 7 rows. dossier-template.md: current best setup, locked choices, levers, state after entry.
- gbf-session-retro: single inbox, unique IDs, build from the newest source and check the rule is in the build before calling it shipped.

## 1.6.0 (2026-12-22)
- New skill gbf-capture (optional `game_capture` adapter): reads weapons, summons, characters and stashes from the logged-in game page via an LLM-driven browser, with in-game element filters, verified counts, and Exorcision from the list response. It states its requirements (opt-in, drivable logged-in browser, name source) and stops if any is missing. First run: a dark weapon sweep, 498 rows.
- gbf-roster: dated capture docs supersede the roster for their element and kind; Exorcision is available via gbf-capture.
- ADAPTERS.md: `game_capture` capability, and Account safety reworded for the opt-in exception. in-game-checks.md: Exorcision source.

## 1.5.17 (2026-12-11)
- gbf-world entities.md Archetype levers: new row for selectable weapon skills (Draconic Provenance Teluma slots, awakenings, Opus picks). Ask which pick is equipped and value both against the foe; a non-elemental foe changes which pick matters (Hexa retro).
- gbf-team-builder step 7: C.A. cancels counted as demand per omen window against charge supply; uncovered windows are named as the gap.
- gbf-world combat.md Sequencing: once-per-battle and conditional setup skills are bonuses unless their setup is walked into the window.

## 1.5.16 (2026-11-22)
- gbf-world entities.md and gbf-wiki-nav in-game-checks.md: support summon HP settled. gbf.wiki/Party says equipped summons' ATK and HP apply to the party excluding support summons; its aura applies in full and stacks with the main aura.

## 1.5.15 (2026-11-22)
- gbf-calc columns.md: weapon skill table re-read from gbf.wiki/Weapon_Skills. Big II has no SL20 value (was 22); Omega Small reaches 13 at SL20 (shared Normal and Omega table); EX Small and Medium added; Normal Massive is not in the wiki table, so read the weapon's page.
- gbf-team-builder and gbf-grid-builder Output: length follows the profile's `output` setting (battle-test: every reply ran over a 150-word reader).
- README: install note for other LLMs; Known limits states the harness is tested on one LLM.

## 1.5.14 (2026-11-22)
- Publishing readiness: Core neutrality pass. gbf-wiki-nav and kit-card-template name tools generically (plain fetch, web search); gbf-calc capture pointer and gbf-session-retro delivery and instruction lines name capabilities, not products; gbf-world entities.md backline follows the profile and roster absence is not proof of non-ownership; in-game-checks.md friend summon line corrected (ATK does not add, HP unconfirmed). Internal tracker IDs removed from skills and this changelog.
- gbf-calc estimate-model.md test rule 3: re-read the roster for every step, never reuse a weapon name from an earlier capture. gbf-team-builder step 9: a claim about hits, cancels or seat value needs that unit's page read this session, else it is labelled a guess.
- gbf-session-retro and ADAPTERS.md: with no friction_log the retro posts its rows in the reply and writes no file; a reply that ends with a question is mid-task (no Takeaway yet). gbf-grid-builder: with no profile, ask for the grid before proposing one (battle-test, F2P persona on another LLM).
- README: calibration provenance in Known limits; License states gbf.wiki's CC BY-NC-SA 4.0 for wiki-derived material (checked 2026-11-22).

## 1.5.13 (2026-11-18)
- Publishing: MIT LICENSE and .gitignore added; author removed from plugin.json (license and keywords added); README adds install-from-GitHub, Forking and License sections.

## 1.5.12 (2026-11-17)
- gbf-calc: the party-screen estimate now reproduces the game's figure on full endgame grids. 7 full decks, 11 server figures, all within 1% (was 20-45% under); the 14 small-grid captures still pass. No term fitted to an account; each traced to gbf.wiki (Damage_Formula, Detailed_Damage_Formula, Wizard_Origin, weapon and summon pages, read 2026-11-17).
- Model changes in `estimate()` and estimate-model.md: the estimate is soft-capped (`cap_up`, incl. sub aura, mastery and class support-skill caps at their maximum); Seraphic adds into the one amplify sum instead of its own factor; each Stamina total is its own multiplier (`stamina`); sub aura Normal ATK is flat in Normal (`normal_flat`); weapon-skill elemental ATK adds in the element column; advantage-only amplify (`amplify_adv`); supplemental is the sum of all sources, sub aura supplemental included (v1.5.x said one was outside the estimate: wrong). New sections: Cap stage, Sub auras, Reading the display totals. "Experimental" label removed; `k` stays single-account.
- Battle and C.A. fixtures no longer use the product 1.25 x 1.248 x 1.03. Amplify is one sum (1.5294 N.A., 1.4994 C.A.); Seraphic 25% recorded as payload-verified for those decks. The fitted Wizard Origin "x1.12" is replaced by the wiki's crest ATK (x1.10 at 1 crest) and a 20% crest DMG cap. All fixtures stay inside 4% with no tuned factor; a Wizard Origin C.A. check added (-2.8%, was an open +11%).
- `gbf_calc.py`: `battle --est-cap-up` undoes the estimate's cap; `invert_bands`; `estimate` prints raw, cap start and the amplify sums. caps.md, columns.md, battle-log.md, SKILL.md steps 3 and 8 and README Known limits carry the same corrections. Withdrawn: Vitiation DMG cap scaling with the Odious aura.

## 1.5.11 (2026-11-17)
- gbf-world entities.md: Backline lever row adds switch-in triggers and pull-forward pieces.
- gbf-team-builder step 2: with no attempt log, search past sessions for the raid before recommending.

## 1.5.10 (2026-11-17)
- Publishing prep: README.md, PROFILE-TEMPLATE.md and ADAPTERS.md added at the plugin root. gbf-roster marked as an optional adapter.
- gbf-team-builder: step 0 reads the player profile before any research or question; step 2 reads the attempt log and the join trigger plus /Guide opening specials; step 5 lists fight levers before the class pick; step 7 counts only the player's own party in co-op; step 9 takes seat order from the source and asks why a locked unit sits front before moving it; step 11 adds the cancel-or-race check for full auto.
- gbf-world combat.md: co-op omen progress is per player; full auto fires skills on cooldown, not on omen turns.
- gbf-calc: estimate model labelled experimental (one-account fit, 20-45% under on full grids) in SKILL.md, estimate-model.md and gbf_calc.py; goal line added (compute from grid details, payloads are a check); scope sentence fixed; private doc pointers removed from caps.md.
- gbf-wiki-nav dossier-template.md and gbf-session-retro: attempt log.

## 1.5.9 (2026-11-08)
- gbf-calc: Seraphic is an input read from the grid, never a constant. estimate-model.md adds a Seraphic source table (Seraphic weapons 10/20/23%, Ultima Tria Fulgor Impetus 25%, Eternals, class Amplify skills), detection order and the advantage-only, highest-single rule. caps.md and gbf_calc.py stop tying Ultima Staff to 25% (key changed to Fulgor Elatio by 2026-11-08).

## 1.5.8 (2026-10-27)
- gbf-wiki-nav: step 7 one-level-up lookup (parent or list page, then Category, then site search; on bot block, hand the player the parent URL). index-pages.md adds Manatura, Odious_Weapons, Crests.
- gbf-calc caps.md: Wizard Origin crest table, manatura support always on (Ouroboros supplemental), Dark Opus pendulum 280% activation, Odious summon aura boosts all Taboo skills (cap, amplify, Pact).

## 1.5.7 (2026-10-22, folded into 1.5.8; never installed)
- gbf-calc: summed non-Seraphic amplify, Seraphic highest-only; K_EST 0.12001 + class NA amp 0.03 + advantage amp 0.0494; estimate() updated, all regressions pass. Odious 96% gap settled. C.A. multiplier from weapon page; crit sums; The Moon summed. SKILL.md: read the wiki formula pages before designing a capture.

## 1.5.6 (2026-10-20)
- gbf-calc caps.md: charge attack calibration. C.A. DMG multiplies before the C.A. cap (post-cap rejected, +10-12%); amplify after it; C.A. cap-up = C.A. cap + general caps; C.A. random spread ~3%; weapon C.A. follow-ups are separate skill hits. Open: Wizard Origin C.A. +11%, Pact on C.A., Gabriel sub cap on C.A.
- battle-log.md: turn-1 C.A. routes (Full Elixir free in Trial Battles; Rallying Gong 30% start; Splitting Spirit and Burst Refrain unsuitable) and fight hygiene (start fresh; carried-over fights keep buffs, HP and foe debuffs). Support aura lifts max HP.
- estimate-model.md: full-grid lead, amplify sources may sum inside the estimate (adv/neutral 1.759 vs 1.768 summed, 1.842 multiplied).
- gbf_calc.py: `battle --ca-mult --ca-dmg --ca-amp` predicts a C.A. hit; 2 C.A. regression captures.

## 1.5.5 (2026-10-20)
- gbf-calc correction: the party estimate includes sub-aura effects (The Moon amplify, Leviathan Omega sub ATK); v1.5.4 treated The Moon as battle-only. Wizard Origin hits x1.12 above its estimate (battle-only, pre-cap); Priest on the same grid matches. Amplify-after-cap stands. caps.md, estimate-model.md, battle-log.md updated; gbf_calc.py battle regression captures refit (5 runs).

## 1.5.4 (2026-10-20)
- gbf-calc: amplify sits after the normal-attack soft cap (battle-confirmed on Extreme Lignoid+, Wizard Origin; amplify-before-cap rejected). caps.md gains the cap model, fits and the open The Moon sub-aura gap. SKILL.md pipeline step 8 updated.
- gbf_calc.py: `cap --amp` (post-cap amplify product); new `battle` subcommand predicts a normal hit from the party estimate; 3 battle regression captures added.
- estimate-model.md: estimate includes elemental amplify and supplemental (Paladin battle 1.003); Nihuyvintae aura formula; row V lead (Paladin x1.9425 per ATK).
- battle-log.md: support summon aura changes the whole aura-scaled grid in battle; multi-fight HARs split by start.json.

## 1.5.3 (2026-10-20)
- gbf-calc: support summon ATK does not add to battle damage, now confirmed (transcended Colossus Omega support run). Crit = base x 1.5 plus crit supplemental flat (Azure Covenant). battle-log.md recipe: start recording before tapping the quest so `start.json` is captured.
- gbf-world entities.md: friend summon ATK row settled (no for damage; HP unconfirmed).

## 1.5.2 (2026-10-20)
- gbf-calc: new references/battle-log.md. HAR recipe, battle response schema (solo `/rest/raid/` and raid `/rest/multiraid/`), what it does and does not expose, and the battle calibration design on Trial Battles' Extreme Lignoid+.
- gbf-calc estimate-model.md: battle hits on Extreme Lignoid+ equal the party estimate; support summon ATK does not add in battle (medium); Taboo Pact and Puncturing scale with Odious aura; `augment_image` names befoulment type; k lead updated (k / 1.03 = 0.120, class NA amplify); payload paths now `deck.pc.*`; scope note, full grids can miss ~9%.
- gbf-calc caps.md: battle log evidence that capped hits are crit-invariant (crit before cap) and echo hits are separate entries.
- gbf_calc.py: new `estimate` subcommand; `test` now regression-checks 14 deck payload captures (Odious ones at 0.6% tolerance, open amplify gap).

## 1.5.1 (2026-10-19)
- gbf-calc: motocal corroboration pass. caps.md gains chain burst bands (2 / 3 / 4+ chain) and notes which bands are confirmed by two sources. columns.md gains the Stamina formula and size constants, Enmity cross-check, and an ATK down placement conflict. estimate-model.md gains the k = 1 / reference DEF lead. SKILL.md tool note now says corroborate against motocal before spending captures.

## 1.5.0 (2026-10-19)
- gbf-calc: new references/estimate-model.md, party screen estimate formula fitted to deck payload captures, payload field and icon map, ground-truth check against the server estimate, calibration test rules. SKILL.md gains "Ground truth first"; Odious column no longer marked inference.
- gbf-calc columns.md: Odious aura and Omega Exalto placement settled; unresolved Odious row removed.
- gbf-world entities.md: MC equip rule, main hand must be a class specialty type and sets MC element.

## 1.4.0 (2026-10-14)
- gbf-wiki-nav: new references/kit-card-template.md, linked from "Reading a raid live".
- gbf-wiki-nav step 4c: browser page-text extraction is the route for full kit or raid text; WebFetch output is summary only; /Grids needs a page script.
- gbf-team-builder step 9: seat by kit; check front-only vs sub-slot effects before choosing front or back.

## 1.3.3 (2026-10-13)
- Corrected a wrong rule: Odious weapons work in all content; Odious raids only add an extra boost (like Omega M3 raids). Fixed in gbf-world SKILL.md idea 2, gbf-world content.md, gbf-grid-builder step 4. Player-confirmed.

## 1.3.2 (2026-10-10)
- gbf-world entities.md: Dark Opus skill slots (skill 1 fixed; chains only in skill 3; pendulums in skill 2 or 3), player-reported.

## 1.3.1 (2026-10-10)
- gbf-wiki-nav aliases.md: removed the wrong "M終末" shorthand from Harp of Renunciation; added the Dark Opus (dopus) row and a Renunciation vs Repudiation note.

## 1.3.0 (2026-10-10)
- gbf-wiki-nav: new references/aliases.md (EN title / JP / shorthand / source and date) for characters, raids, weapons, classes, community terms and creators; "Map the name" now checks it first.
- gbf-session-retro: routing row sends confirmed name mappings to aliases.md.

## 1.2.0 (2026-10-08)
- gbf-world content.md: defined Befoulment vs Permeation vs Exorcision (from gbf.wiki/Befoulments), added BF types and ranges; auras count Exorcision only.
- gbf-roster: export `depth` is Permeation, not Exorcision; script label renamed; Exorcision is not exported.
- gbf-wiki-nav in-game-checks.md: Exorcision check now warns that the "Prm N" overlay is Permeation.

## 1.1.0 (2026-10-08)
- gbf-world entities.md: skill-gate availability now follows the profile's recommendation_scope instead of hard-coding owned_built.

## 1.0.0 (2026-10-07)
- Bundled the seven standalone gbf-* skills into one plugin. No content changes.
