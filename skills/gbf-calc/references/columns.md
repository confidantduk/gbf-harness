# Column Inputs: Skill Values and Modifier Placement

## Weapon skill ATK values (gbf.wiki/Weapon_Skills, re-read 2026-11-22)

Percent per skill at SL1 / SL10 / SL15 / SL20. The wiki gives Normal and Omega one shared table; Medium also reaches 17.5 at SL25.

| Skill | Normal | Omega | EX |
|---|---|---|---|
| Small | 1 / 10 / 12 / 13 | 1 / 10 / 12 / 13 | 1 / 10 / 12 / - |
| Medium | 3 / 12 / 14.5 / 16 | 3 / 12 / 14.5 / 16 | 3 / 12 / 14.5 / - |
| Big | 6 / 15 / 18 / 20 | 6 / 15 / 18 / 20 | 6 / 15 / 18 / 21 |
| Big II | 7 / 16 / 20 / - | 7 / 16 / 20 / - | |
| Massive | not in the wiki's Normal and Omega table: read the weapon's page | | 9 / 18 / 23 / 25.5 |
| Unworldly | | | 16 / 25 / 33 / 37 |

Per-skill scaling is on the Weapon_Skills page, not on individual weapon pages. For anything not here, read that page.

## Enmity and Stamina

Source: kamigame (JP third party), pages dated 2022 and 2024. Structure is reliable; treat exact values as community.

- **Enmity:** boost = base x (1 + 2L) x L, where L = fraction of HP lost. Base at SL10: Small 6%, Medium 8%, Big 10%. At SL15: 7%, 10%, 12.5%. Check: Medium SL15 at 50% HP = 10%; at 25% HP = 18.75%. Motocal uses the same curve in remaining-HP form, (2h² - 5h + 3) x base.
- **Stamina (HP 25% or more, else 0):** boost = (100 x h / (C - SLmod))^2.9 + 2.1, h = fraction of HP remaining. C: Normal S 85, M 65, L 56.4, LL 53.7, LLL 48.4; Omega M 60.4, L 56.4. SLmod = SL up to SL15 (SL10 for LLL, SL11 for S); above that, M/L/LL add 0.4 per SL past 15, LLL 0.6 per SL past 10, S 2 per SL past 10. Source: motocal (constants from JP community verification, 2021). Check: Big (L) SL15 gives 15.0% at full HP and 3.8% at 50%, matching the kamigame points below.
  - Kamigame points (Stamina): zero below 25% HP, rising steeply toward full HP. Big SL15 is about 15% / 7.7% / 3.8% / 2.3% at 100% / 75% / 50% / 25% HP. The size constant in the published formula was not retrieved, so read values off these points or the in-game grid display.
- Weapon Enmity and Stamina are per column (Normal, Omega, EX) and aura-boosted like ATK skills (EX takes no aura). Each is a separate multiplier on the base, not an add inside its ATK column (gbf.wiki/Detailed_Damage_Formula, read 2026-11-17). Character Enmity and Stamina (from EMP, rings, buffs) are another separate multiplier.

## Where specific effects sit

| Effect | Placement |
|---|---|
| Optimus (Primal) aura | Multiplies Normal weapon skills inside the Normal column |
| Omega aura | Multiplies Omega weapon skills inside the Omega column |
| Bahamut weapons | Flat add inside Normal. No aura boosts them. Not element-prefixed, so they do not count toward an element's Optimus total |
| Ultima | Flat add inside Normal per the (old) Detailed formula page. The game's display groups Ultima skill 1 ATK in the EX total, and the party estimate fits with it there (estimate-model.md "Reading the display totals") |
| Sub aura "boost to Normal ATK" (e.g. an Omega summon's Lv210 sub aura) | Flat add inside Normal, no Optimus aura (Detailed formula: NormSummon aura) |
| Weapon-skill elemental ATK (e.g. "+10% elemental ATK for staff-specialty allies") | Flat add inside Elemental |
| Weapon Stamina (Normal, Omega, Taboo, Ultima Strength key) | Each total is its own multiplier; Taboo Stamina is boosted by the Odious aura |
| Seraphic | Adds into the single amplify sum with non-Seraphic amplify; highest Seraphic source only (gbf.wiki/Damage_Formula) |
| Class support-skill DMG cap (Origin classes) | Cap-up, on top of weapon skill limits. The party estimate counts it at its maximum |
| Elemental ATK auras | Flat add inside Elemental. Not amplifiers |
| Six Dragon sub auras | Amplify Normal skills of their element. Whether they add inside the same parenthesis as the main aura is unverified; check on the grid screen with and without |
| Odious summon aura | Multiplies Taboo skills inside the Odious column (fitted 2026-10-19, `estimate-model.md`) |
| Omega Exalto | +20 Omega aura each, additive, works without an Omega main summon (payload aura totals, 2026-10-19) |
| Glorybringer Live by the Sword | Tier 1 = Perpetuity, tier 3 = Seraphic |
| Apsaras Free-Flowing Style | Tier 1 = Unique, tier 3 = Seraphic, tier 5 = Echo |
| Any class skill "Amplify ... damage" | Seraphic |
| Assassin's Motivating Draft | Normal frame despite being stackable |
| Chain burst | Uses already DEF-reduced C.A. damage; element advantage applies again |

## Unresolved, with in-game checks

| Question | Check |
|---|---|
| Six Dragon sub aura stacking with the main aura | Grid screen Normal % with and without the sub summon |
| Enmity SL20 | Grid screen ATK at known HP% |
| ATK down placement: `x (1 - ATK down)` (this skill) vs subtracted from the final column product (motocal). Diverges when columns are large | Battle log of the same hit with and without a known ATK down on the party |
