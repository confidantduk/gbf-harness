# Valor Badges, Lapis Merit and Doppelworld Sextants

Use for "how do I spend my badges?" and whenever the plan includes a transcendence. The rule is to keep a reserve first, then spend badges on what is hardest to get any other way.

## Figures

gbf.wiki is the source of truth for prices and stock: read [Valor_Badge](https://gbf.wiki/Valor_Badge) live when you can, and use this table when you can't, giving its date. "Maintainer read" = the repo maintainer opened the page on 2026-12-26. "Search excerpt" = seen only in search results that day. Have the player check the in-game shop before spending.

Numbers in brackets are prices in Valor Badges.

| Fact | Value | Source and confidence |
|---|---|---|
| Lapis Merit price | 300 Valor Badges | gbf.wiki/Lapis_Merit and Dread_Barrage; search excerpt |
| Stock that **accumulates** | Lapis Merit, Heavenwake Sphere, Allotropic Agate | gbf.wiki/Valor_Badge; maintainer read |
| Stock that **resets each Unite and Fight** | Eternity Sand (100), Sunlight Stone Pack (275), Gold Brick Pack (450), Sephira Evolite Pack (500), Theorem Chisel Pack (500), and smaller packs | gbf.wiki/Valor_Badge; maintainer read |
| Stock that **resets each Dread Barrage** | Providence Globe (80), Astral Votum (90), Astral Spiritus (340), Apocalyptic packs (100 and 550) | gbf.wiki/Valor_Badge; maintainer read |
| When stock resets | At the start of the event | Player report, 2026-12-26 |
| Resetting stock worth buying | Sunlight Stone Pack, once every Unite and Fight. The rest usually isn't worth the badges | One experienced player's view, 2026-12-26 |
| Most badges per event | 525 Unite and Fight, 300 Dread Barrage | gbf.wiki, page not recorded; search excerpt, undated |
| Eternal transcendence | Lapis Merit at stage 3 and stage 5 | gbf.wiki/Eternals_Transcendence; search excerpt |
| How many each time | 1 | gbf.wiki/Lapis_Merit; maintainer read |
| Dark Opus transcendence | Lapis Merit at stage 4 | gbf.wiki/Lapis_Merit; search excerpt |
| Alchemy Lab source | 1 Lapis Merit for 10,000 Fragments of Creation | gbf.wiki/Lapis_Merit; maintainer read |
| Arcarum source | Sephira Boxes from Replicard Sandbox fights entered with **Doppelworld Sextants**. "Lucky Loot" lets the player pick Gold Brick, Sephira Evolite or Lapis Merit | gbf.wiki/Replicard_Sandbox and a 2026-02 player post; community |
| Box guarantee | Each clear adds 5 to 7 to that boss's gauge. At 100, the next clear drops a box. At the maximum box count, the next box has Lucky Loot | gbf.wiki/Replicard_Sandbox; maintainer read |
| Sextants per Lucky Loot, average | About 90 | One player's estimate, 2026-12-26. Sextants come in at about 1 a day (maintainer read) |
| Sextants per Lucky Loot, worst case | About 126 | Inference: at most 21 clears a box, six boxes, one sextant a clear. The page shows the six-box guarantee for one boss only |

JP and some guides call Lapis Merit "Blue Merit". Players may call sextants by a nickname or an autocorrected word ("saxophone"): confirm once, then use the full name.

## Reserve first

- **Keep `badge_reserve` badges** (profile setting, default 300). That is one Lapis Merit at the listed price: a cushion for a need that can't wait.
- **Count Lapis Merit already held first.** Don't buy one while the player holds enough for the stages in the plan.
- Spendable = balance - reserve. **If that is below the price of the item you'd buy, hold.** Don't break the reserve for something useful but not urgent.
- **Breaking the reserve:** the default is no. Mention it as the player's choice, never as the recommendation, and only when the purchase finishes a stage or weapon they need for a dated goal. Say what balance is left, and that refilling it depends on how much they earn next event (the figures above are maximums).
- Balance unknown: give the rule and ask for the number. Never assume a balance.

Worked example: 900 badges, reserve 300. Spendable 600, so at most two Lapis Merits, if stock allows, leaving 300.

## What to spend on

For badge purchases, this order replaces the ranking in `SKILL.md` step 6. Before saying "hold", check the Sunlight Stone Pack: its unused stock is lost when the next Unite and Fight starts, while Lapis Merit stock waits.

1. **Lapis Merit that finishes something now:** every other material for that stage is ready, and the Lapis Merit already held doesn't cover it.
2. **The Sunlight Stone Pack (275), once every Unite and Fight,** if it isn't bought since the last Unite and Fight started. Buy before the next one starts. The plan doesn't have to need it today, but the reserve still applies: can't afford it above the reserve, then hold, and say how many badges short they are. Badges earned in the next Unite and Fight go to that event's new stock.
3. **Any other shop item, resetting or not,** only when the plan is stuck on it and there is no other steady source. Name what it is for, and buy a resetting one before its next event starts (Dread Barrage items: the next Dread Barrage). Never buy one just because it resets.
4. **Nothing else yet.** Lapis Merit for a stage whose other materials aren't ready can wait: its stock carries over.

If the live shop can't be read, still advise on the items in the table, and give the date of the price.

## Badges or sextants?

Both can end in a Lapis Merit, but neither is free.

- A Lucky Loot spent on Lapis Merit is a **Gold Brick or Evolite not taken**. Compare what the player is short of before advising the pick.
- **Ask for the boss, its gauge and its box count,** and answer from zero in the same message if they're unknown. The gauge belongs to one boss, so stay on that boss: switching starts another count.
- **Plan with the average, and always state the worst case beside it.** Example: 270 sextants is about 3 Lucky Loots on average, 2 in the worst case. Count from the gauge and boxes already filled when they're known.
- **For a dated need, promise only what the worst case covers** with the sextants in hand. Otherwise use badges for the date and sextants as steady background progress.
- Default split: sextants used as they come in, with the pick decided by the shortest material. Badges cover Lapis Merit when a stage is otherwise ready.
- The boxes also give weapons and Evoker materials, so a player building an Evoker or a Sandbox weapon gets more from a sextant than its Lapis value.
- Rough comparison only: 300 badges against about 90 sextants is about 3 badges per sextant. It rests on one player's average; never show it as an exchange rate.

## Who gets the next Lapis Merit?

1. A stage that is one Lapis Merit short, for a unit or weapon in the plan.
2. The Eternal the target page recommends, over a favourite on a frozen element.
3. Eternal against Dark Opus: the one whose other materials are ready. Both ready: the Dark Opus if the target grid uses it, because it is in every fight for that element; otherwise the Eternal (inference; check the change with `gbf-calc` for the weapon and the kit page for the character).

List the remaining materials for the stage before recommending the purchase. A Lapis Merit bought for a stage that is months away is a reserve spent early.
