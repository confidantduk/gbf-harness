---
name: gbf-calc
description: "Granblue Fantasy (GBF) damage calculation: turning a grid, summons, party buffs and enemy into column totals, damage per hit, soft caps, hard caps and supplemental. Use for any damage math, aura or column question, 'am I capped', cap-up or supplemental value, comparing weapon swaps numerically, Enmity/Stamina values, or when a grid or team answer depends on actual output. Pairs with gbf-world (how the game works) and gbf-grid-builder (what to change)."
---

# GBF Damage Calculation

The pipeline below is the durable part. Values that patches can change (caps, skill tables) live in `references/` with dates. Do the arithmetic with `scripts/gbf_calc.py` rather than in your head: multi-term products are exactly where mental math goes wrong.

**No `script_execution`?** Still answer, by hand, with these limits:
- Compute column totals and the ratio between two options, not absolute damage. Shared terms cancel, so a swap reads as `new columns / old columns`. Write every factor on its own line.
- Check the cap before trusting that ratio: if the current hit is already past the soft cap start in `references/caps.md`, say more ATK adds little and stop there.
- Round to whole percent, label the result "hand-calculated, unchecked", and give the player the party-screen number to compare before and after the swap: that is the game doing the calculation.
- Worked example: Normal skills 45% with two 120% auras = 1 + 0.45 x 3.4 = 2.53. Swap in a weapon adding 15%: 1 + 0.60 x 3.4 = 3.04. Ratio 3.04 / 2.53 = about +20%, only while under the cap.

**Status.** The pipeline, caps and column rules below are sourced from gbf.wiki. The party-screen estimate model (`references/estimate-model.md`) reproduces the game's own figure within 1% on the full endgame decks on file (v1.5.12), with every term traced to a gbf.wiki page. Its constant `k`, the crew term and the class N.A. amplify have only been checked on one account, and row V classes are unverified: say so when an absolute figure rests on them.

## The pipeline (run in this order)

1. **Total ATK** = character ATK + weapon ATK (x1.2 on specialty match) + summon ATK (main, subs and friend; sub-aura slots give none).
2. **Elemental column** = 1 + element advantage (+0.5 / -0.25 / 0) + elemental ATK auras + EMP + elemental buffs - debuffs. Elemental auras are flat adds here, not amplifiers.
3. **Weapon columns**, multiplied together:
   - Normal = 1 + Normal skill total x (1 + Optimus auras) + Bahamut + Ultima + flat Normal summon auras + buffs - debuffs
   - Omega = 1 + Omega skill total x (1 + Omega auras)
   - EX = 1 + EX skills (no aura, except Ranko-type specials)
   - Odious = 1 + Taboo skill total x (1 + Odious aura). Fitted from server estimates (2026-10-19, `references/estimate-model.md`); Odious amplify is a separate amplify term
   - Each of Normal, Omega and Odious also has its own Enmity and Stamina multiplier, aura-boosted the same way (EX takes no aura). They multiply the base; they do not add inside the ATK column. An Ultima Strength-key Stamina is one more multiplier.
   - The game's grid screen groups some skills by display, not by column (class-champion, Ultima, Arcarum and per-Taboo-weapon ATK show in the EX total). Use the totals as grouped: `references/estimate-model.md` "Reading the display totals".
4. **Character multipliers:** character Enmity x character Stamina x Perpetuity x Unique Stackable x Assassin x each Unique ATK buff x crew x (1 - ATK down).
5. **Hit:** x sleep boost x random (0.95 to 1.05) / enemy DEF (net DEF change capped at 50%), then x (1 + crits that proc).
6. **Hit type:** skill x (skill mod + skill DMG boost); C.A. x C.A. mod x (1 + grid C.A. DMG) x (1 + buff C.A. DMG) + fixed C.A. damage; chain burst = sum of party C.A. damage x 25% / 33.3% / 50% (2 / 3 / 4+ C.A.) x element advantage x burst boost.
7. **Soft cap:** thresholds x (1 + cap-up), tiered reduction, with Damage Cap Penetration lowering reduction rates.
8. **Seraphic / Amplify:** applied after the soft cap, so it stays live when capped. All amplify is ONE sum: 1 + highest Seraphic + every non-Seraphic amplify (Odious, advantage 4.94%, class NA, sub aura, pendulums); gbf.wiki/Damage_Formula. A capped hit = bands(raw ATK part) x that sum + supplemental (`references/caps.md`). Amplify terms never multiply each other.
9. **DMG Taken Amplified:** separate term. Whether it can exceed the hard cap is **in conflict** (see `references/caps.md`). Plan as if it cannot.
10. **Supplemental:** added after the soft cap. Highest per bucket, buckets stack. Ignores DEF and DMG cuts except a 100% cut. Seraphic boosts it only for skills and C.A.
11. **Hard (special) cap:** 6.6M or 13.1M per hit depending on content. Only Special C.A. DMG Cap Up raises it, and only for C.A.
12. **Echo / Bonus DMG:** a separate hit based on the pre-supplemental damage.

## Core rules

- **Additive within a column, multiplicative between columns.** A new column beats padding an existing one.
- **The aura term is `1 + aura`.** A 120% aura multiplies weapon skills by 2.2. Main and friend auras add inside the parenthesis. Example: 45% skills with dual 120% auras = 1 + 0.45 x 3.4 = 2.53.
- **Auras multiply only the weapon skill portion of a column**, never buffs.
- **The in-game grid screen shows pre-aura skill totals.** Thresholds worded "weapon skills have a boost of X% or above" test against that displayed number.

## Ground truth first

The estimate can be computed from grid details alone: param ATK, the grid screen's totals, summon auras, sub auras, class and crew (`gbf_calc.py estimate`). If the player can give the party screen's deck payload, use it as the check: read param ATK and column totals from it, and compare your estimate with the server's `assumed_advantage_damage` / `assumed_normal_damage` before reporting anything. Model, payload map, icon map and calibration test rules: `references/estimate-model.md`. How to get it (`game_payload` capability): `references/estimate-model.md`, Getting the payload. With no capture, compute from grid details and say the result is unchecked.

Against a default enemy (Trial Battles' Extreme Lignoid+), an unbuffed non-crit normal hit equals the party screen estimate within random variance; support summon ATK does not add (confirmed 2026-10-20). The estimate is itself soft-capped, and counts a class support skill's DMG cap at its maximum but not its ATK (e.g. Wizard Origin crests), so read the class page before using it as a battle prediction. Crew skills (e.g. elemental ATK) and class are player inputs. Ask for them; never assume another player's.

## Procedure for a damage question

1. Pin the inputs: which grid (players often keep several per element, ask), which summons in which slots, which content (sets friend availability, element advantage and hard cap), which hit type matters.
2. Compute column totals with the script. Show the column values, not just the result.
3. **Identify the binding constraint before proposing anything:** ATK-limited (below the soft cap) or cap-limited. If cap-limited, more ATK is worth nothing; the answer is cap-up, Seraphic, supplemental or more hits.
4. Compare options as deltas against the current setup.
5. Tag any step that rests on inference or an unverified value, and give the in-game check.

## Script

`scripts/gbf_calc.py` (Python 3, no dependencies):
- `python3 gbf_calc.py columns '<json>'` computes column multipliers.
- `python3 gbf_calc.py cap <raw_damage> <hit_type> [--cap-up 0.2] [--pen 0.05] [--amp 1.6] [--supp 100000] [--hard 6.6m|13.1m] [--special-ca-cap 0]` applies the cap stages (`--amp` = the amplify sum, e.g. 1.5294, applied after the soft cap; fold Seraphic into it).
- `python3 gbf_calc.py battle <estimate> --est-supp N --est-amp M [--est-cap-up X] --cap-up X [--raw-mult M] [--extra-amp M] [--supp N]` predicts a normal hit on a reference-DEF enemy from the party screen estimate (`--est-cap-up` undoes the estimate's own cap first).
- `python3 gbf_calc.py enmity <base_pct> <hp_pct>` gives the Enmity boost.
- `python3 gbf_calc.py estimate '<json>'` predicts the party screen estimate (neutral and advantage) from grid totals, with Stamina, sub auras, Seraphic and the soft cap; it prints the raw pre-cap value and where the cap starts. `test` regression-checks it against 21 captured payloads (14 small grids, 7 full grids).
- `python3 gbf_calc.py test` runs the self-checks against wiki effective caps.

## References

| Read | When |
|---|---|
| `references/caps.md` | Soft cap tiers, hard cap by content, cap-up limits, penetration, supplemental buckets |
| `references/estimate-model.md` | Party screen estimate formula, deck payload fields and icon map, checking a calc against the server estimate, designing calibration captures |
| `scripts/gbf_har_turns.py` | Turning a battle HAR into a short per-turn summary (omens, cancels, damage taken, deaths) for raid diagnosis |
| `references/battle-log.md` | Reading battle responses from a HAR, what they expose, and how to design a battle calibration capture (Trial Battles, Extreme Lignoid+) |
| `references/columns.md` | What each Odious Befoulment costs and how to price it, weapon skill values by level, Enmity and Stamina curves, modifier placement for class skills and specific effects |

## Tool note

Before designing any calibration capture, read gbf.wiki Damage_Formula, Detailed_Damage_Formula, Charge_Attack, Critical_Damage and Supplemental_Damage. Spend captures only on what those pages leave open.


Corroborate before deriving. Motocal (github.com/hoshimi/motocal, last commit 2021-12, `src/global_logic.js` and `src/global_const.js`) encodes the pre-2022 formula and agrees with this pipeline on columns, auras, element column, Enmity and Stamina curves, crit before cap, DMG-dealt-up after cap, and every soft cap band. Read it first for any mechanic that predates 2022, and spend calibration captures only where it disagrees or has nothing: Odious, Exalto, amplify, Damage Cap Penetration, supplemental, hard caps, Origin classes. Other public calculators are older still.
