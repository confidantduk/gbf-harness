# Damage Caps

Source: gbf.wiki/Damage_Cap, last edited 2026-05-19, unless noted. Caps change rarely (anniversary patches). If a patch after that date touched caps, re-verify.

## Soft caps per hit

Thresholds are raw damage before cap-up. Reduction applies to the portion inside each band. "Effective" is the practical ceiling.

| Hit type | Bands (reduction) | Effective |
|---|---|---|
| Normal attack | 0-300k (0%), 300-400k (20%), 400-500k (40%), 500-600k (95%), 600k+ (99%) | 445,000 |
| Normal under Assassin | 0-1.0M (0%), 1.0-1.2M (40%), 1.2-1.3M (70%), 1.3-1.5M (95%), 1.5M+ (99%) | 1,160,000 |
| Charge attack | 0-1.5M (0%), 1.5-1.7M (40%), 1.7-1.8M (70%), 1.8-2.5M (95%), 2.5M+ (99%) | 1,685,000 |
| C.A., Eternals 5* / 6* Lv110 / 6* Lv150 | | 2,020,000 / 2,305,000 / 3,370,000 |
| Chain burst 2 chain | 0-1.0M (0%), 1.0-1.2M (40%), 1.2-1.3M (70%), 1.3-1.5M (95%), 1.5M+ (99%) | 1,160,000 |
| Chain burst 3 chain | 0-1.25M (0%), 1.25-1.45M (40%), 1.45-1.5M (70%), 1.5-2.0M (95%), 2.0M+ (99%) | 1,410,000 |
| Chain burst 4+ chain | 0-1.5M (0%), 1.5-1.7M (40%), 1.7-1.8M (70%), 1.8-2.5M (95%), 2.5M+ (99%) | 1,685,000 |
| Skills | Each skill has its own thresholds; skills under 601% get an extra 80% reduction between thresholds 1 and 2 and 99.9% beyond | Read the skill page |

Chain burst bands: motocal source (2021-12), cross-checked: they reproduce the wiki effective caps above exactly. Chain burst cap-up scales its thresholds like any other cap-up.

Normal, Assassin and C.A. bands above are also independently confirmed by motocal (identical thresholds and rates). Motocal has no hard cap, supplemental or penetration; those rest on the wiki only.

## Battle log evidence (2026-10-19)

- Capped main hits are crit-invariant: in a fully buffed fight, non-crit and crit normal hits landed at the same per-turn ceiling, varying 0.01-0.5% within a turn. Consistent with crit applying before the soft cap.
- Echo / bonus hits arrive as separate damage entries after the main hit, each a steady share of (main hit - supplemental).
- Detail and capture recipe: `references/battle-log.md`.

## Battle calibration on Extreme Lignoid+ (2026-10-20, re-derived 2026-11-17)

Wizard Origin and Priest, one water Odious grid, MC alone, turn-1 normal attacks.

**Confirmed: amplify sits after the soft cap, and amplify is one sum.**
```
hit = bands(raw, thresholds x (1 + total cap-up)) x amplify + supplemental
amplify = 1 + highest Seraphic + every non-Seraphic amplify        (gbf.wiki/Damage_Formula)
raw = the pre-cap ATK part: `gbf_calc.py estimate` prints it, or undo the estimate's own cap (`battle --est-cap-up`)
```
- Amplify terms in the sum: Seraphic only if the grid has one (read it per grid, see estimate-model.md Seraphic), Odious amplify, the advantage 4.94%, class "not row V" NA amplify 3%, sub aura amplify (e.g. 10% vs one element). v1.5.4 to v1.5.11 multiplied Seraphic, (Odious + advantage) and the class term as three factors (1.607 where the sum is 1.5294); that was wrong and the fixtures were refit on the summed form.
- Cap-up used: general DMG cap 10% + Special 12% + NA cap 7.5% + class mastery 4% (+ 5% from a sub aura when set) = 33.5% / 38.5%, all added. **Wizard Origin adds 20%** from Overbrimming Crests (below).
- **The party estimate is itself soft-capped** (gbf.wiki/Damage_Formula, "Estimated Damage Panel"; estimate-model.md Cap stage). Recover raw before predicting a battle hit; do not treat (estimate - supplemental) / amplify as raw once the estimate is over the cap.
- **Wizard Origin (gbf.wiki/Wizard_Origin, 2026-11-17).** Overbrimming Crests: 1 own-element crest before every attack, so a turn-1 hit carries 1 crest = +10% ATK (table: +10% ATK, +10% DEF, +20% DA, +10% TA, +2% DMG cap per crest, max 10 at Lv30). The ATK is battle-only and sits before the cap. This replaces the fitted "x1.12 battle-only factor" of v1.5.5. The DMG cap behaves as the full 20% from the first hit, in the estimate and in battle (inference for battle: the capped support-aura run fits 58.5% total, not 40.5%; the C.A. run agrees). The wiki's 2% per crest is unverified against these runs.
- Sub aura supplemental (e.g. 30,000 per hit) is inside the estimate; do not add it again in battle.
- A support copy of the Odious summon lifts every Taboo total in battle (aura 205 to 385 here): Odious column, Taboo Stamina, Pact supplemental, DEF ignore. Per-Taboo-weapon skills (Vitiation's Special DMG cap, 2% per Taboo weapon) and maxed lines (Odious amplify at its 20% limit) do not move. v1.5.5 assumed Vitiation's cap scaled 12% to 19%; that is withdrawn.
- Fits (v1.5.12, summed amplify, no tuned factor; tolerance 4%): Wizard Origin with subs, off-element support +0.4% (4 hits); same with the Odious support summon -1.3% (3 flat hits); Wizard Origin no subs -1.6% (3 hits); Priest no subs +0.5%; Paladin uncapped -0.3%. Amplify-before-cap misses the capped runs by over 15%: rejected.

## Charge attack calibration (Extreme Lignoid+, 2026-10-20, session 3)

Priest, Party 5 water Odious grid, MC alone, Agni or Nihuyvintae support. Payload: C.A. DMG 20%, C.A. cap 15%.

```
C.A. hit = bands_CA(ATK part x M x (1 + C.A. DMG), thresholds x (1 + C.A. cap-up)) x amplify + supplemental
ATK part  = (estimate - supplemental) / estimate amplify      (no NA-only amplify)
C.A. cap-up = C.A. cap + general DMG cap + other cap (Vitiation) + class/master cap   (41% here)
```
- **Confirmed (2 decks):** C.A. DMG multiplies before the cap. Post-cap C.A. DMG misses the capped run by +10 to +12%; pre-cap fits within +0.4 to +2.5%.
- **Confirmed:** amplify sits after the C.A. cap, as on normals, and is one sum: 1 + highest Seraphic + non-Seraphic terms (gbf.wiki/Damage_Formula). The class NA amplify does not apply to a C.A.
- **C.A. multiplier:** read the main hand's page (Staff of Renunciation: 550% below Lv250, 950% at Lv250; T5 upgrades to Unworldly with a 2,527,500 cap). Two C.A. DMG buckets multiply (Detailed Damage Formula). Dark Opus pendulums add conditional C.A. or N.A. amplify (see Pendulum conditions below).
- **Inference:** Staff of Renunciation (Lv220) effective C.A. multiplier M = 6.0 (uncapped hits give M x 1.2 = 7.2 to 7.3 after Enmity/Stamina at 87.7% HP).
- C.A. hits carry random variance: same state, 2,774,965 vs 2,691,850 (3%). Use 2+ hits per rung.
- Weapon C.A. "additional effect" follow-ups arrive as a separate `damage` entry (skill hit, own cap). Do not add it to the C.A.
- **Wizard Origin (gbf.wiki, 2026-10-27).** The manatura's support effect is always on: e.g. Ouroboros Mino adds 30,000 + 5,000 per crest generic supplemental (max 55,000). Manaturas live on the `Manatura` list page, not their own pages. Name the manatura before predicting a Wizard Origin hit.
- **Wizard Origin C.A. (was open at +11%).** With the crest ATK (x1.10 at 1 crest) and the 20% crest DMG cap, the full-HP C.A. lands -2.8% (C.A. cap-up 61% = the Priest run's 41% + 20). No extra factor needed.
- **Fits (v1.5.12):** Priest C.A. +2.5%; Priest C.A. with the Odious support summon -2.3%; Wizard Origin C.A. -2.8%. These still carry three legacy inputs that were not refit: M = 6.0 (the wiki lists 550%), x1.019 for Enmity/Stamina at 87.7% HP, and x1.005 on the support-aura run. With Stamina now known to be its own multiplier, x1.019 is suspect (Stamina falls below full HP); a full-HP Priest C.A. would settle M.
- **Open:** whether Pact supplemental adds to C.A. (worth ~1%). Whether a sub aura's cap-up applies to C.A. Priest with subs observed 4,098,113 vs ~3.86 to 3.93M predicted without its payload (+4 to +6%, unfitted).

## Pendulum and support-aura conditions (gbf.wiki, 2026-10-27)

- Dark Opus Lv210 pendulums (Extremity = Ruination: +40% EX, +7% cap, +10% special N.A. amplify; Supremacy = Fathoms: same EX/cap, +10% special C.A. amplify) only switch on when an Omega, Taboo or Optimus skill boost is 280%+. Check the boost under the actual support summon: a run can switch the pendulum on or off just by changing support.
- Odious summon auras (e.g. Nihuyvintae) boost every Taboo skill of their element: base % plus a per-Exorcision-level term up to a stated maximum (5 star: 120%, max 180%). That lifts Taboo Stamina, Empowerment amplify (up to its 20% limit), Pact supplemental and DEF ignore too, not just the Odious ATK column. Skills that count Taboo weapons (Vitiation) do not scale with the aura.

- Crit (gbf.wiki Critical_Damage): procced sources sum; weapon-skill crits are +50% each.
- The Moon (SSR) sub aura: non-Seraphic 10% amplify vs fire (7% at 3 star), summed with the rest.
- Arcarum weapons at lvl 200 (Sephira Maxi): 5% general DMG cap each (gbf.wiki weapon pages, 2026-11-17). Class-champion "Shine II": general DMG cap, higher for the weapon-type specialty.

## Cap-up

- Cap-up sources add together and multiply every threshold: new threshold = old x (1 + total cap-up). 20% cap-up turns 445k into 534k.
- Weapon skill cap-up limits by type: normal attack 20%, C.A. 100%, chain burst 100%, skill 100%. General DMG cap weapon skills share a separate 20% limit.
- Lines outside the weapon skill limits add on top: sub aura cap, class mastery cap, class support-skill cap (e.g. Wizard Origin crests, Lancer Origin's Volitional Armaments), DMG cap (Special). The party estimate counts all of them (estimate-model.md Cap stage).
- Skill cap modifier = 1 + general cap + skill cap.

## Damage Cap Penetration (gbf.wiki/Overskills, 2025-11-11)

- An overskill: general or Special DMG Cap in the grid above 20%. Excess must be at least 2%.
- Each 1% of excess gives 0.5% penetration, max 20%.
- New reduction rate = 1 - (1 - r) x (1 + pen). Example: a 20% band with 5% pen becomes 16%.
- Does not apply to the hard caps.

## Hard (special) cap per hit

| Cap | Bands | Ceiling |
|---|---|---|
| 6.6M | 0-6.0M (0%), 6.0-7.0M (50%), 7.0-8.0M (90%), 8.0M+ (99.999%) | 6,600,000 |
| 13.1M | 0-12M (0%), 12-14M (50%), 14-15M (90%), 15M+ (99.999%) | 13,100,000 |

- Applies per hit, to every damage type. Multi-hit skills can exceed it in total.
- Normal cap-up and penetration do not affect it. Only Special C.A. DMG Cap Up raises it, and only for C.A.

### Which content uses which (community, kamigame and GameWith via a Google synthesis, 2026-10-05)

Treat this as community-sourced, not wiki-verified. The synthesis that produced it also contained one obviously wrong citation, so weight it accordingly.

- **13.1M:** Super Ultimate Bahamut, Hexachromatic Hierarch, Dark Rapture Zero, Revans raids, Ennead, parts of Replicard Sandbox, Unite and Fight 250 HELL and 200 HELL (200 HELL raised to 13.1M around late 2025 / Jan 2026). Kamigame's framing: "Revans and above".
- **6.6M (the default):** standard raids (Omega I to III), Six Dragons, Proto Bahamut HL, Lucilius (Hard), Belial HL, Unite and Fight 90 to 150 HELL.
- **Unknown:** Odious and Odious (Hard), Mastery Trials, Destruction Incarnate. Assume 13.1M for 7* and above by the "Revans and above" pattern (inference), and verify in game if a calc depends on it.
- In-game check: in the fight, compare a C.A. with and without Special C.A. DMG Cap Up and note where damage stops growing.

### Conflict: does DMG Taken Amplified exceed the hard cap?

- gbf.wiki/Detailed_Damage_Formula (2026-09-07, flagged as outdated) says that on normal attacks it applies after Seraphic and can exceed the hard cap.
- The community synthesis says nothing except Special C.A. Cap Up breaches the hard cap.
- Until resolved: plan as if it cannot, and say so when an answer depends on it.

## Supplemental damage (gbf.wiki/Supplemental_Damage)

- Added after the soft cap. Ignores DEF and DMG cuts, but not a 100% DMG cut.
- Sources sort into buckets. Within a bucket only the highest applies; buckets stack with each other. Buckets: Standard (Buff, Keen, Support A-D), Weapon Skill (A-E), Summon Aura, Character Debuff (A-C), Summon Debuff, Field.
- Weapon skill caps: A 100,000 (shared with Hollowsky and Odious Taboo Pact), D skill-only 200,000, E C.A.-only 1,000,000. B and C not captured.
- Seraphic boosts supplemental only for skills and C.A., not normal attacks.
- A deck's normal-attack supplemental is the sum of its sources across buckets (e.g. Taboo Pact x (1 + Odious aura) + a "Maneuver" skill's 50,000 + a sub aura's 30,000). The party estimate includes all of it.
- When a grid is cap-limited, supplemental is one of the few things that still scales.
