# Party Screen Estimate Model and Payload Ground Truth

This models the party screen's "estimated DMG to <element> foes": one normal attack against a 10 DEF foe (gbf.wiki/Damage_Formula, "Estimated Damage Panel"). It is the cheapest ground truth a player can give: one copy-paste, server-computed, no battle needed. It is not a battle calc: no crit below 100% crit chance, no buffs, no skills.

**Goal.** Compute any player's grid from its details and the published formula. Payloads are a check, not the method. Before asking for a capture or proposing a refit, state in one line which formula term it settles. If the answer would only describe one account's current setup, don't ask; close the term from the formula pages instead.

**Status (v1.5.12, 2026-11-17).** Every term below is traced to a gbf.wiki page. The model reproduces 14 small-grid captures within 0.2% and 7 full endgame decks (11 server figures, 10 to 13 weapons, with and without subs, Seraphic, Stamina and the soft cap) within 1%. Still single-account: `k`, `crew_elem` and the class N.A. amplify come from one account's captures (see Open). A second account that misses by more than 0.5% on an uncapped grid means `k` is per-account or patch-dependent; report it.

## Estimate formula

```
raw      = param_ATK x k x element_col x Normal x Omega x Odious x EX
           x product(1 + each Stamina total) / (1 - DEF_ignore)
estimate = bands(raw, thresholds x (1 + cap_up)) x amplify + supplemental

element_col = 1 (+0.5 vs advantage) + crew_elem + every elemental ATK line (summon auras AND weapon skills)
Normal      = 1 + Normal total (post Optimus aura) + flat Normal ATK (sub auras worded "boost to Normal ATK")
Omega       = 1 + Omega total (post Omega aura, incl. Exalto)
Odious      = 1 + Taboo total (post Odious aura)
EX          = 1 + EX total + Voltage-type total            (additive, no aura)
Stamina     = each Stamina total is its own multiplier (Normal, Omega, Taboo, Ultima Strength key), at full HP
amplify     = 1 + class_NA_amp + every non-Seraphic amplify + adv_amp + Seraphic      (ONE sum)
              adv_amp 0.0494 and Seraphic apply vs the advantage element only
cap_up      = every DMG cap line that reaches a normal attack, summed (see Cap stage)
supplemental = every normal-attack supplemental source, sub auras included

k = 0.12001          class_NA_amp = 0.03 for classes with the "not row V" mastery perk, 0 for row V
bands = the normal attack soft cap in caps.md (300k / 400k / 500k / 600k)
```

Where each term comes from:

| Term | Source page (read 2026-11-17) |
|---|---|
| Soft cap, then amplify, then supplemental | gbf.wiki/Damage_Formula: `f_SoftCap(Raw DMG / Enemy DEF) x DMG Amp. + Supp. DMG` |
| The estimate is a capped normal attack vs 10 DEF; class support-skill DMG cap counts | Damage_Formula, "Estimated Damage Panel" (page edited 2026-10-01) |
| Amplify is one sum, Seraphic added, highest Seraphic only | Damage_Formula: "Total DMG Amp. = 1 + Seraphic Amp. + sum(Non-Seraphic Amp.)" |
| Stamina boosts are separate multipliers | gbf.wiki/Detailed_Damage_Formula: "Normal/Omega/EX Enmity and Stamina boosts", multiplied into "NormalOmegaEX boosts" |
| Flat Normal ATK from a summon aura | Detailed_Damage_Formula: "Normal ATK boost = 1 + Norm ATK mod x (1 + Optimus aura) + Bahamut mod + Ultima mod + NormSummon aura" |
| Elemental ATK lines add in the element column | Detailed_Damage_Formula: "Elemental boost" |

Inputs, never constants:
- `crew_elem`: crew skill elemental ATK (one account fitted +0.10). Ask any other player for their active crew skills.
- Class and mastery perks: already inside `param_ATK`, so read it, don't rebuild it.
- Summons: a main aura counts only when the summon element = MC element.
- `seraphic`, `cap_up`, selectable weapon skills (Ultima keys, Dark Opus pendulums, Arcarum and Revans picks): read them from the grid each time. A past grid never proves today's value.

## Cap stage

The estimate is soft-capped. Once raw passes 300,000 x (1 + cap_up), more ATK adds little and the estimate moves with cap, amplify and supplemental instead. `gbf_calc.py estimate` prints the raw value and where the cap starts.

`cap_up` is the sum of every line that raises a normal attack's cap:

| Line | Where to read it |
|---|---|
| General DMG cap (weapon skills, 20% limit) | grid screen / payload `dmg_cap` |
| DMG cap (Special), e.g. per-Taboo-weapon skills | grid screen / payload |
| Normal attack DMG cap (Strike-type, alpha pendulum, Ultima alpha key, awakening) | grid screen / payload |
| Sub aura cap (e.g. a Primarch sub aura "boost to <element> allies' damage cap") | the summon's page, by uncap |
| Class mastery DMG cap | the class's master bonus list (payload: job master bonuses) |
| Class support-skill DMG cap | the class page. **Counted at its maximum value** |

Class support skills: gbf.wiki says passive effects are "not consistently taken into account", with the example that Lancer Origin's Volitional Armaments DMG cap counts while its other effects do not. Wizard Origin behaves the same way: Overbrimming Crests' DMG cap enters at the 10-crest maximum (20%) and its ATK does not (two capped decks need 58.8% and 62.6% total against 38.5% and 41% from the other lines; Priest and Wizard Origin give the same estimate per param ATK below the cap). For any other class with a conditional or stacking DMG cap in a support skill, take the maximum and tag it inference until a capture confirms it.

A capped estimate is a weak check on ATK terms: deep in the cap, a 10% error in raw moves the estimate by about 0.5%. Check ATK terms on a deck that sits under the cap (drop cap-heavy pieces or the support aura), and cap terms on one that sits over it.

## Sub auras

Sub aura effects are inside the estimate. Read each sub's "Sub Aura" row at the player's uncap and place it by its wording:

| Wording | Goes into |
|---|---|
| "boost to <element> allies' Normal ATK" | Normal, flat (no Optimus aura) |
| "boost to <element> allies' damage against <element> foes" | non-Seraphic amplify, vs that element only (`amplify_adv`) |
| "Supplement damage ... (Damage cap: N per hit)" | supplemental, N in full |
| "boost to <element> allies' damage cap" | cap_up |
| Battle-triggered effects (on charge attack, at end of turn, at battle start), healing, HP | nothing |

Sub-aura-only slots add no ATK to param; the four sub summons do (x1.25 rule).

## Reading the display totals

The payload's `effect_value_info` (and the grid screen) group skills by display icon, not by formula column. Use the totals as grouped; they reproduce the server figure. Decoded from weapon pages (gbf.wiki, 2026-11-17):

- **EX total (`might_03`)** also holds: class-champion "Shine" ATK (higher for the weapon-type specialty), per-Taboo-weapon ATK skills (Vitiation), Ultima skill 1 ATK, "Enforcement" ATK that needs a 280%+ boost, and Arcarum weapon Massive ATK. The old Detailed page puts Ultima ATK flat in Normal; keeping it in the EX total fits the server (+0.3%), moving it misses by +3.9%.
- **Normal total (`might_01`)** also holds flat "boost to ATK for all allies" skills (e.g. a 30% one on a class-champion weapon).
- **Voltage total (`might_04`)**: Voltage-type, per weapon of the type in the grid. Adds to EX.
- **Stamina totals** are shown per source. Each is a separate multiplier. A Taboo Stamina total is already post Odious aura.
- **Elemental ATK lines from weapon skills** (e.g. "+10% elemental ATK for staff-specialty allies") go in the element column with summon auras and crew.

## Seraphic (superior element)

Applies only vs the element MC's element beats (advantage). 0 vs neutral, weak and non-elemental foes (Hexa, Dark Rapture Zero). It **adds into the amplify sum** with the non-Seraphic terms (gbf.wiki/Damage_Formula); v1.5.9 to v1.5.11 gave it its own factor, which overshot full grids by about 4%. Only the single highest Seraphic source counts. After the soft cap; also boosts skill and C.A. supplemental (not NA supplemental).

| Source | Value | How to spot it |
|---|---|---|
| Seraphic weapon, SR | 10% | weapon in the "Seraphic" series |
| Seraphic weapon, SSR | 20% (23% at 4 star) | same |
| Ultima weapon (lvl 200), Gauph Key Tria = skill 3 "Fulgor Impetus" | 25% | skill 3 name. Other keys (Ena Fortis 10% DMG cap, Dio Sanatio heal cap, Tessera Elatio charge gain) give 0 |
| Destroyer weapons (Anklets) | 30% | gbf.wiki/Damage_Formula |
| Character support skills that amplify all damage (e.g. Eternals' lvl 95) | varies | character-only; not ones that amplify one damage type |
| Class skills worded "Amplify ... damage" | Seraphic | buff, not in the party estimate |

Detection order: (1) payload `effect_value_info` superior-element / Seraphic line, (2) grid skill names above, (3) ask. The same Ultima weapon can change key between sessions, so a past grid never proves today's value.

Excluded from the estimate: skill-only effects (skill supplemental, skill amplify, skill cap), crit below 100% crit chance, buffs, in-battle effects (crests gained, support summon aura unless the payload was taken with a support selected), Enmity and Stamina at non-full HP. Weapon skills that only add Bonus DMG, skill or C.A. effects can lower the estimate while helping in battle (gbf.wiki/Damage_Formula).

Party HP (exact on captures):
```
party_HP = param_HP x (1 + HP%) x (1 - HP befoulment)
```
With no HP skills, party HP = param HP.

## Getting the payload

Most players never need this. The on-screen "estimated DMG" number before and after a swap answers most questions. Ask for a payload only when it settles something that number can't.

**By hand (desktop browser, about a minute):**
1. Set the grid in game, then refresh the party page.
2. Check that the on-screen "estimated DMG to <element> foes" changed. If it didn't, the copy will be stale.
3. Open developer tools (F12) > Network > Fetch/XHR. Press Ctrl+F inside the Network panel and search for that on-screen number.
4. Open the matching request > Response > copy all. Save it as a text file and attach it. Pasting also works but fills about 25,000 characters of the conversation.

One capture per message. Never share the game's start page document: it holds login session data. Never share request addresses or headers.

**Hands-off:** `gbf-capture`, Reading a party deck (opt-in).

**Keep it:** after reading, write a short extract (weapons with skills and levels, summons, param, totals, both estimates; about 2,000 characters) to persistent notes, so no later session needs the raw copy.

## Payload as ground truth

The deck payload (party screen XHR) carries the server's own numbers. Every path below sits under `deck.pc` (e.g. `deck.pc.damage_info.assumed_advantage_damage`), not at the top level. Before reporting any calc for a grid the player has captured:

1. Read `deck.pc.param.attack` as param ATK. Do not rebuild it from weapon and summon ATK.
2. Read column totals from `damage_info.effect_value_info` (already post-aura) and aura totals from `damage_info.weapon_skill_enhance_param`.
3. Compute the estimate and check it against `damage_info.assumed_advantage_damage` (on-screen figure, vs advantage) and `assumed_normal_damage` (vs neutral). A miss over ~0.5% under the cap, or ~2% over it, means an input is wrong; find it before reporting. Over the cap, list the cap lines first.
4. Only then extend to battle damage (pipeline in SKILL.md: buffs, crit, caps).

Read only `deck.pc.weapons`, `deck.pc.summons`, `deck.pc.param` and `damage_info`. The rest is UI templates and session data.

| Path | Meaning |
|---|---|
| `deck.pc.param.attack` / `.hp` | MC ATK/HP. Includes weapons (specialty factor), summons, mastery %. Grid ATK % skills NOT included |
| `deck.pc.weapons["1".."13"]` | Grid slots (10 + 3 additional). Slot 1 = main hand |
| `weapons[n].skill1..4`, `.skill_level`, `.param.odiant.exorcision_level` | Skills, SL, Odious Exorcision |
| `weapons[n].param.augment_image` / `.augment_skill_info` | Befoulment (or awakening) type by name, e.g. `ex_skill_hp_down`, with its value. Read the type here; never infer it from the value |
| `deck.pc.summons["1".."5"]`, `sub_summons["1".."2"]` | Main + 4 subs, 2 sub-aura slots |
| `deck.pc.job.master.weapon1/weapon2` | Class specialty weapon kinds |
| `deck.pc.damage_info.assumed_advantage_damage` / `assumed_normal_damage` | Server estimate vs advantage / neutral |
| `deck.pc.damage_info.hp` | Party HP estimate |
| `deck.pc.damage_info.weapon_skill_enhance_param` | Aura totals: `weapon_skill_enhance` (Optimus), `_magna` (Omega), `_evil` (Odious). Includes grid aura boosts (each Omega Exalto +20, even without an Omega summon) |
| `deck.pc.damage_info.effect_value_info` | Per-category totals, post-aura, display rounded down (190.8 shows 190) |

## `effect_value_info` icon map

| Icon | Meaning | Goes into |
|---|---|---|
| `might_01` | Normal (Optimus) ATK | Normal |
| `might_02` | Omega ATK | Omega |
| `might_05` | Odious (Taboo) ATK | Odious |
| `might_03` | EX ATK display group (incl. Vivification; see "Reading the display totals") | EX |
| `might_04` | Voltage-type | EX (additive) |
| `amplify_odiant` | Odious amplify | amplify |
| `penetrate_def` | DEF ignore | divides the estimate |
| `dmg_supp` | Normal-attack supplemental | flat add |
| `hp` / `hp_down` | HP boost / HP befoulment | party HP |
| `dmg_cap` and the other DMG cap lines that reach a normal attack (general, Special, N.A.) | DMG cap | cap_up |
| Stamina lines | Stamina total per source | one multiplier each |
| Elemental ATK line | weapon-skill elemental ATK | element column |
| Superior-element / Seraphic line | Seraphic | amplify sum, advantage only |
| `skill_dmg_supp`, `skill_dmg_cap_other`, `ability_dmg_amplify_other`, `turn_dmg`, `debuff_suc_down`, C.A. cap lines, element-omega display icons | Skill-only, C.A.-only, befoulment or display-only | not in the estimate |

Icon codes are for reading the payload only. Never ask a player to find or name a weapon by icon code.

## Rules confirmed by capture

- Elemental ATK auras add inside the element column (a 200% elemental summon = +2.0).
- Damage is proportional to param ATK when nothing else changes.
- Odious column = 1 + Taboo x (1 + Odious aura); Odious amplify is its own amplify term, not an ATK column.
- The advantage-only 4.94% is amplify, not an element column term.
- Omega Exalto: +20 Omega aura each, additive, works without an Omega main summon.
- Taboo Pact supplemental and Taboo Puncturing DEF ignore scale with (1 + Odious aura) like any Taboo skill (Pact III 7,000 and Puncturing 1.0% at Exorcision 5, shown as 18,200 and 2.6% under a 160 aura). In battle a support summon's Odious aura adds on top, so battle supplemental and DEF ignore exceed the party screen values.
- **Battle = estimate against a default enemy.** On Trial Battles' Extreme Lignoid+, unbuffed non-crit normal hits matched `assumed_advantage_damage` within random variance (2026-10-20: one deck, 3 hits over 2 runs, mean ratio 0.996; a second deck 0.991). gbf.wiki gives the estimate's foe 10 DEF, the same as the Trial Battles Lignoids. The party estimate is therefore a direct per-hit prediction for that enemy.
- **Support summon ATK does not add to battle damage** (confirmed 2026-10-20). With a transcended Colossus Omega (~2,665 ATK) as support, the hit was 1.02x the estimate; counting its ATK would predict 1.24x. Its aura does apply.
- **Estimate includes elemental amplify, supplemental and sub aura effects** (Paladin full grid battle mean 1.003 x estimate, 2026-10-20). A sub aura's supplemental is inside too (v1.5.x said one was not; five server figures need it, 2026-11-17).
- **Class battle factors:** Priest and Paladin hit their estimates. Wizard Origin hits about x1.10 above on the ATK part: one Overbrimming Crest before the first attack, +10% ATK per crest (gbf.wiki/Wizard_Origin); observed x1.12 on one uncapped run (3 hits). Read the class page's support skills for "before attacking" or per-stack effects before using the estimate as a battle prediction.
- **The estimate is soft-capped** (see Cap stage). For battle, take raw from `gbf_calc.py estimate`, apply battle-only ATK changes, cap, then amplify and supplemental (`gbf_calc.py battle`).
- **Odious summon aura** (5 star example, gbf.wiki/Nihuyvintae): 120% plus a boost by equipped same-element Odious weapons' Exorcision level, max 180% in total; each Odious Exalto adds 25. Fits 160 (one Exorcision 5 weapon + Exalto) and 205 (six + Exalto). A support copy adds its own aura in battle, and every Taboo total scales with it (ATK, Stamina, Pact supplemental, DEF ignore).
- **Crit:** a crit normal hit = base hit x 1.5 (Flood's Verity at SL15), then crit supplemental added flat (Azure Covenant: 1% of foe max HP, cap 50,000). Observed 54,510 = 2,998 x 1.504 + 50,000.

## Test design (calibration captures)

1. **One change per capture.** Each step isolates one column or effect against the previous capture.
2. **Check MC equip rules before proposing a step.** The MC main hand must be a class specialty type (`job.master.weapon1/weapon2`), and MC element follows the main hand. Judge a capture against the step's purpose, not the literal wording of the plan.
3. **Name weapons from the roster.** Pick specific owned weapons from the player's roster (no roster: ask what they own), label any skill-type guess as a guess, and let the payload confirm. Re-read the roster for every new step; never reuse a weapon name from an earlier capture without checking it is in the roster. Never phrase a step in payload field names or icon codes.
4. **Flag stale captures.** If a capture's weapon IDs and estimates exactly match a previous capture, the player copied an old response (or changed the grid without refreshing). Say so before fitting anything.
5. A class with no specialty or mastery perks on the test weapons (e.g. Priest at ML1 with staff/spear) gives the cleanest param ATK.
6. **Record the range each fitted rule was fitted on:** largest raw value and grid size. When a capture outside that range misses, re-read the formula page's section on that exact output before fitting anything. A rule such as "no cap applies" can hold on small grids only because they never reached the cap.
7. **Compare two decks only under the same support summon.** Check that `damage_info.summon_name` matches in both, or that both have none, before reading a difference in the estimates. Same for two screenshots.

## Open

- **`k` is single-account.** 0.12001 fits one account from a blank grid to a full one. gbf.wiki gives the estimate's foe 10 DEF; what the remaining 1.2001 is has no source yet. A second account's blank-grid capture settles whether it is universal.
- **Row V classes (2026-10-20, medium-low).** Paladin's estimate per param ATK (one weapon) is 1.9425x Priest's; x 1.03 = 2.0008. Fits a x2.00 Paladin factor of unknown source plus loss of the not-row-V +3% NA amplify. A second row V class would separate the two. Until then, a row V estimate is unverified.
- **Class support-skill caps beyond Wizard Origin.** "Counted at its maximum" is confirmed for one class here and stated for one more on gbf.wiki. Other classes: inference.
- **Wizard Origin crest DMG cap in battle.** The wiki table gives 2% per crest. One turn-1 capped normal run and one C.A. run fit about 20% from the first hit, the same as the estimate. Treat the per-crest scaling as unverified; a turn-1 against turn-5 capped hit settles it.
- **Capped decks check the cap, not ATK.** The one 13-weapon deck on file (Arcarum and Lagrange weapons, 385 aura) is deep in the cap, so its ATK-side lines are checked by the display decode only, not by the server figure.
- **Residual pattern.** Uncapped full-grid decks sit +0.1% to +0.25% over the server; the deep-capped deck sits 0.7% to 0.9% under (about 1.5% of cap-up unaccounted for). Both inside tolerance; neither was tuned away.
- Crit and supplemental vs caps need battle-log responses, not the deck estimate.
