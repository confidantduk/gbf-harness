# In-Game Checks

When the web cannot settle a fact, ask the player for the specific check. One question costs less than a wrong grid.

| Question | Check |
|---|---|
| Which hard cap (6.6M or 13.1M) a fight uses | In that fight, compare a C.A. with and without Special C.A. DMG Cap Up; note where damage stops growing |
| Exact Odious column form | Grid screen Odious total with and without the Odious summon; then a damage comparison on a training dummy |
| Whether a sub aura adds inside the main aura parenthesis | Grid screen column % with and without the sub summon |
| Enmity / Stamina value at a given HP | Grid screen ATK display at that HP% |
| Which grid they are actually running | Ask. Players often keep several per element and exports cannot show what is equipped |
| Befoulment type on an Odious weapon | Hover the befoulment icon |
| Exorcision level (1 to 5; counts for Odious auras) | Weapon detail screen, or `gbf-capture` (list response `param.odiant.exorcision_level`). Not the "Prm N" overlay, which is Permeation and never changes |
| Whether a summon can be set as support | Try to set it; restricted ones show "Can't be set as support/friend summons" |
| Whether a full auto comp fires every skill | One full auto run, watching for skills that never fire |

Settled facts (do not ask again):
- Friend summon ATK and HP do not add to the party (gbf.wiki/Party, read 2026-11-22; battle logs agree for ATK). Its aura does apply and stacks with the main aura.
- Arcarum and Solomonis have no friend summon.
- Newer gacha Providence summons cannot be support or friend; Bahamut and Lucifer can.
