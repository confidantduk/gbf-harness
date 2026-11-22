#!/usr/bin/env python3
"""GBF damage helper. Values from gbf.wiki/Damage_Cap (2026-05-19).

Usage:
  gbf_calc.py columns '<json>'
  gbf_calc.py cap <raw> <hit_type> [--cap-up X] [--pen X] [--seraphic X]
                  [--amp M] [--supp N] [--hard 6.6m|13.1m] [--special-ca-cap X]
  gbf_calc.py battle <estimate> [--est-supp N] [--est-amp M] [--est-cap-up X]
                  [--cap-up X] [--raw-mult M] [--extra-amp M] [--supp N]
                  [--ca-mult M --ca-dmg X --ca-amp A]   (C.A. hit)
  gbf_calc.py enmity <base_pct> <hp_pct>
  gbf_calc.py estimate '<json>'
  gbf_calc.py test

estimate JSON (party screen estimate, references/estimate-model.md). Column
values are the POST-aura totals (the grid screen totals x (1 + aura), or the
payload's damage_info.effect_value_info). Every key except param_atk is optional:
  {"param_atk": 16818, "crew_elem": 0.10, "elem_aura": 0.0,
   "normal": 0.0, "normal_flat": 0.0, "omega": 0.0, "odious": 0.0, "ex": 0.0,
   "stamina": [0.204, 0.204],
   "amplify": 0.0, "amplify_adv": 0.0, "seraphic": 0.0, "class_amp": 0.03,
   "def_ignore": 0.026, "supp": 18200, "cap_up": 0.0}
  elem_aura   every elemental ATK line (summon auras and weapon skills), summed
  normal_flat Normal ATK that takes no Optimus aura (e.g. a sub aura "+10% Normal ATK")
  ex          EX total + Voltage-type total (both additive)
  stamina     each Stamina total is its own multiplier (full HP)
  amplify     non-Seraphic amplify that applies vs any foe (e.g. Odious amplify)
  amplify_adv non-Seraphic amplify that applies only vs the advantage element
              (e.g. a sub aura "damage against Fire foes")
  seraphic    highest single Seraphic source; advantage only; ADDS into the amplify sum
  supp        every normal-attack supplemental source, sub auras included
  cap_up      every DMG cap line that applies to a normal attack (general, Special,
              N.A. cap, sub aura cap, mastery cap, class support-skill cap), summed
The estimate is soft-capped: bands(raw, 1 + cap_up) x amplify + supp
(gbf.wiki/Damage_Formula). Returns neutral and advantage estimates plus the raw
(pre-cap) ATK parts. k was derived on one account; see estimate-model.md Open.

hit_type: normal | assassin | ca | skill_raw (no soft cap, hard cap only)

Amplify sits AFTER the soft cap (battle-confirmed 2026-10-20, Extreme Lignoid+).
--amp is the total amplify modifier, ONE sum (gbf.wiki/Damage_Formula):
1 + highest Seraphic + every non-Seraphic amplify, e.g. Seraphic 25% (only if the
grid carries one) + Odious 20% + advantage 4.94% + class N.A. 3% = 1.5294.
--seraphic is kept for old calls only; it multiplies, so fold Seraphic into --amp.

battle: predict a normal hit from the party screen estimate.
  raw = unbands((estimate - est_supp) / est_amp, est-cap-up) * raw_mult
  hit = bands(raw, cap-up) * est_amp * extra_amp + supp
est_amp = the amplify sum inside the estimate (sub-aura amplify IS inside);
est-cap-up = the cap-up the estimate was computed with (omit if the estimate
is under the cap; deep in the cap the inversion is ill-conditioned, so compute
raw with `estimate` instead); extra_amp = battle-only amplify; raw_mult =
battle-only ATK changes (support summon aura, a class support-skill ATK such
as Wizard Origin's +10% per Crest); supp = battle supplemental (default
est_supp; sub-aura supplemental is already inside the estimate).
Fractions are decimals: 20% cap-up = 0.2.

columns JSON example:
  {"elemental": {"advantage": 0.5, "auras": [1.4], "other": 0.0},
   "normal": {"skills": 0.45, "auras": [1.2, 1.2], "flat": 0.0},
   "omega":  {"skills": 0.0, "auras": []},
   "ex":     {"skills": 0.2},
   "odious": {"skills": 0.0, "auras": []}}
Skill totals are the pre-aura sums shown on the in-game grid screen.
"""
import json
import sys

# (band upper bound, reduction rate within band); last band is open-ended.
SOFT_CAPS = {
    "normal":   [(300_000, 0.0), (400_000, 0.20), (500_000, 0.40), (600_000, 0.95), (None, 0.99)],
    "assassin": [(1_000_000, 0.0), (1_200_000, 0.40), (1_300_000, 0.70), (1_500_000, 0.95), (None, 0.99)],
    "ca":       [(1_500_000, 0.0), (1_700_000, 0.40), (1_800_000, 0.70), (2_500_000, 0.95), (None, 0.99)],
}
HARD_CAPS = {
    "6.6m":  [(6_000_000, 0.0), (7_000_000, 0.50), (8_000_000, 0.90), (None, 0.99999)],
    "13.1m": [(12_000_000, 0.0), (14_000_000, 0.50), (15_000_000, 0.90), (None, 0.99999)],
}


def apply_bands(raw, bands, scale=1.0, pen=0.0):
    """Apply tiered reduction. scale multiplies thresholds (cap-up).
    pen lowers each reduction: r' = 1 - (1 - r)(1 + pen), floored at 0."""
    out, lower = 0.0, 0.0
    for upper, rate in bands:
        r = max(0.0, 1 - (1 - rate) * (1 + pen)) if rate > 0 else 0.0
        top = raw if upper is None else min(raw, upper * scale)
        if top > lower:
            out += (top - lower) * (1 - r)
        if upper is None or raw <= upper * scale:
            break
        lower = upper * scale
    return out


def invert_bands(capped, bands, scale=1.0):
    """Inverse of apply_bands (pen 0): the raw value that caps to `capped`."""
    out, lower = 0.0, 0.0
    for upper, rate in bands:
        if upper is None:
            return lower + (capped - out) / (1 - rate)
        width = upper * scale - lower
        if capped <= out + width * (1 - rate):
            return lower + (capped - out) / (1 - rate)
        out += width * (1 - rate)
        lower = upper * scale
    return lower


def cap(raw, hit_type, cap_up=0.0, pen=0.0, seraphic=0.0, supp=0.0,
        hard="6.6m", special_ca_cap=0.0, amp=1.0):
    steps = {"raw": raw}
    if hit_type in SOFT_CAPS:
        soft = apply_bands(raw, SOFT_CAPS[hit_type], 1 + cap_up, pen)
    else:
        soft = raw
    steps["after_soft_cap"] = soft
    ser = soft * (1 + seraphic) * amp
    steps["after_amplify"] = ser
    total = ser + supp
    steps["after_supplemental"] = total
    hard_scale = 1 + (special_ca_cap if hit_type == "ca" else 0.0)
    final = apply_bands(total, HARD_CAPS[hard], hard_scale)
    steps["final"] = final
    return steps


def columns(spec):
    def amp(c):
        return 1 + c.get("skills", 0.0) * (1 + sum(c.get("auras", []))) + c.get("flat", 0.0)
    e = spec.get("elemental", {})
    res = {
        "elemental": 1 + e.get("advantage", 0.0) + sum(e.get("auras", [])) + e.get("other", 0.0),
        "normal": amp(spec.get("normal", {})),
        "omega": amp(spec.get("omega", {})),
        "ex": 1 + spec.get("ex", {}).get("skills", 0.0),
        "odious": amp(spec.get("odious", {})),  # inferred form
    }
    prod = 1.0
    for v in res.values():
        prod *= v
    res["product"] = prod
    res["note"] = "odious column form is inference; enmity/stamina not included"
    return res


K_EST = 0.12001      # estimate constant, class NA amplify split out (v1.5.7 refit)
CLASS_NA_AMP = 0.03  # "not row V" mastery perk; 0 for row V classes
ADV_AMP = 0.0494     # advantage-only amplify (summed with other non-Seraphic amplify)


def estimate(spec):
    """Party screen estimate = bands(raw, 1 + cap_up) x amplify sum + supplemental.
    Sources (gbf.wiki): Damage_Formula (soft cap, one amplify sum with Seraphic
    added, Estimated Damage Panel), Detailed_Damage_Formula (each Stamina boost
    its own multiplier, elemental boost, Normal summon aura flat in Normal)."""
    g = spec.get
    base = (g("param_atk") * K_EST * (1 + g("normal", 0.0) + g("normal_flat", 0.0))
            * (1 + g("omega", 0.0)) * (1 + g("odious", 0.0)) * (1 + g("ex", 0.0))
            / (1 - g("def_ignore", 0.0)))
    for st in g("stamina", []) or []:
        base *= 1 + st
    elem = g("crew_elem", 0.10) + g("elem_aura", 0.0)
    amp = 1 + g("amplify", 0.0) + g("class_amp", CLASS_NA_AMP)
    amp_adv = amp + ADV_AMP + g("amplify_adv", 0.0) + g("seraphic", 0.0)
    scale = 1 + g("cap_up", 0.0)
    supp = g("supp", 0.0)
    raw_n, raw_a = base * (1 + elem), base * (1.5 + elem)
    return {"neutral": apply_bands(raw_n, SOFT_CAPS["normal"], scale) * amp + supp,
            "advantage": apply_bands(raw_a, SOFT_CAPS["normal"], scale) * amp_adv + supp,
            "raw_neutral": raw_n, "raw_advantage": raw_a,
            "cap_start": SOFT_CAPS["normal"][0][0] * scale,
            "amp_neutral": amp, "amp_advantage": amp_adv}


# Regression captures: deck payloads (server assumed_normal / assumed_advantage).
# tol 0.002 (Odious captures kept at 0.006 until re-checked on the staple payload).
# Excluded: step 2b (non-specialty off-hand param shortfall, open).
ESTIMATE_CAPTURES = [
    ("step0 blank + Nihuyvintae", {"param_atk": 24025}, 3268, 4981, 0.002),
    ("step1 Versusia 200% elem", {"param_atk": 25793, "elem_aura": 2.0}, 9885, 12031, 0.002),
    ("step1b Colossus Omega", {"param_atk": 24820}, 3375, 5145, 0.002),
    ("step2a Storyteller main", {"param_atk": 31188}, 4240, 6464, 0.002),
    ("step2c Storyteller slot 2", {"param_atk": 31050}, 4222, 6436, 0.002),
    ("step2d Priest", {"param_atk": 17185}, 2338, 3563, 0.002),
    ("step3 Cane Ira x1", {"param_atk": 16383, "omega": 0.522, "ex": 0.02}, 3462, 5277, 0.002),
    ("step3b Cane Ira x3", {"param_atk": 23367, "omega": 1.782, "ex": 0.18}, 10429, 15899, 0.002),
    ("step4 Odious x3", {"param_atk": 24714, "odious": 1.908, "ex": 0.18, "amplify": 0.1431}, 13116, 19884, 0.006),
    ("step5 + EX axe", {"param_atk": 28229, "omega": 1.782, "ex": 0.44, "supp": 50000}, 65372, 73434, 0.002),
    ("step6 Sennen Goji on Agni", {"param_atk": 24975, "normal": 0.216, "omega": 0.864, "ex": 0.18, "def_ignore": 0.036}, 9421, 14362, 0.002),
    ("step7 Odious x2", {"param_atk": 20765, "odious": 1.2, "ex": 0.18, "amplify": 0.09}, 7968, 12102, 0.006),
    ("2026-10-20 Fiendspear + Nihuyvintae", {"param_atk": 16818, "def_ignore": 0.026, "supp": 18200}, 20548, 21780, 0.002),
    ("2026-10-20 Wamdus's Cnidocyte + Agni", {"param_atk": 14161, "ex": 0.02}, 1967, 2998, 0.002),
]

# Full endgame grids (v1.5.12), tol 0.01. One water Odious grid, 10 weapons: a
# Dark Opus staff main, 4 Taboo ATK swords, a Taboo harp (EX per Taboo weapon,
# Taboo Stamina), an Ultima staff (Strength key Stamina), a Taboo spear (Pact,
# DEF ignore, Odious Exalto), a class-champion staff (elemental ATK, DMG cap),
# and a gun (N.A. cap, N.A. supplemental). Totals as shown under an Odious aura
# of 205. Subs: one "+10% Normal ATK" sub aura (normal_flat) and one 30,000
# supplemental sub aura. supp = 21,350 + 50,000 (+ 30,000 with subs).
# cap_up = 10 general + 12 Special + 7.5 N.A. + 4 mastery (+ 5 sub aura)
# (+ 20 Wizard Origin Overbrimming Crests, counted at its maximum).
# None = no server figure on file for that side.
_FG = {"normal": 0.445, "omega": 0.22, "odious": 2.928, "ex": 0.89 + 0.24,
       "stamina": [0.204, 0.204], "elem_aura": 0.10, "amplify": 0.20,
       "def_ignore": 0.0305}
_SUBS = {"normal_flat": 0.10, "supp": 101350}
ESTIMATE_CAPTURES += [
    ("full grid, Priest, no subs, Seraphic 25%", dict(_FG, param_atk=56329,
        seraphic=0.25, supp=71350, cap_up=0.335), None, 457861, 0.01),
    ("full grid, Wizard Origin, no subs, Seraphic 25%", dict(_FG, param_atk=84632,
        seraphic=0.25, supp=71350, cap_up=0.535), None, 652127, 0.01),
    ("full grid, Wizard Origin, subs + 10% vs-fire sub aura, Seraphic 25% (cap binds)",
        dict(_FG, **_SUBS, param_atk=102651, seraphic=0.25, amplify_adv=0.10,
             cap_up=0.585), None, 898919, 0.01),
    ("full grid, Priest, subs, no Seraphic", dict(_FG, **_SUBS, param_atk=74489,
        cap_up=0.335), 411933, 559085, 0.01),
    ("full grid, Priest, subs + 10% vs-fire sub aura", dict(_FG, **_SUBS,
        param_atk=74489, amplify_adv=0.10, cap_up=0.385), 411933, 594568, 0.01),
    ("full grid, Priest, subs, Ultima staff out", dict(_FG, **_SUBS, param_atk=69031,
        ex=0.64 + 0.16, stamina=[0.204], cap_up=0.335), 303406, 399138, 0.01),
    # 13-weapon grid under a 385 aura (support summon counted): deep in the cap on
    # both sides, so it checks the cap stage. cap_up = 20 general + 12 Special
    # + 5 sub aura + 4 mastery + 20 Wizard Origin crests. tol 0.02.
    ("full grid, Wizard Origin, 13 weapons, aura 385 (deep in cap)",
        {"param_atk": 116901, "normal": 0.816, "normal_flat": 0.10, "omega": 0.264,
         "odious": 3.49, "ex": 1.60 + 0.32, "stamina": [0.204, 0.3248],
         "elem_aura": 0.10, "amplify": 0.20, "amplify_adv": 0.10, "seraphic": 0.25,
         "def_ignore": 0.0485, "supp": 33950, "cap_up": 0.61}, 919137, 1214326, 0.02),
]


def battle(est, est_supp=0.0, est_amp=1.0, cap_up=0.0, raw_mult=1.0,
           extra_amp=1.0, supp=None, ca_mult=0.0, ca_dmg=0.0, ca_amp=None,
           est_cap_up=None):
    """Normal hit, or a C.A. hit when ca_mult > 0 (session 3, 2026-10-20).
    C.A.: raw = ATK part x ca_mult x (1 + ca_dmg), C.A. DMG pre-cap;
    cap_up = C.A. cap + general caps; ca_amp = amplify without NA-only terms.
    est_cap_up: the estimate's own N.A. cap-up, to undo its soft cap first."""
    atk = (est - est_supp) / est_amp
    if est_cap_up is not None:
        atk = invert_bands(atk, SOFT_CAPS["normal"], 1 + est_cap_up)
    raw = atk * raw_mult
    if ca_mult > 0:
        raw *= ca_mult * (1 + ca_dmg)
        amp = (est_amp if ca_amp is None else ca_amp) * extra_amp
        s = cap(raw, "ca", cap_up, amp=amp, supp=est_supp if supp is None else supp)
        s["raw_pre_cap"] = raw
        return s
    s = cap(raw, "normal", cap_up, amp=est_amp * extra_amp,
            supp=est_supp if supp is None else supp)
    s["raw_pre_cap"] = raw
    return s


# Battle captures, Extreme Lignoid+, observed mean of non-crit main hits, on
# the full grid of the estimate cases above (Odious aura 205 from the main summon).
# Amplify is ONE sum (gbf.wiki/Damage_Formula): 1 + Seraphic 0.25 + Odious 0.20
# + advantage 0.0494 + class N.A. 0.03; a 10% vs-fire sub aura adds 0.10.
# Seraphic 25% is verified for these decks: their payloads list it (Ultima Gauph
# Key Tria "Fulgor Impetus" on 2026-10-19/20). Read it per grid; never assume it.
# est_supp includes the 30,000 sub-aura supplemental where that sub was set.
# Wizard Origin: 1 Overbrimming Crest before the first attack = +10% ATK
# (gbf.wiki/Wizard_Origin), applied pre-cap. Its crest DMG cap is taken at the
# 20% maximum, as the estimate does (inference for battle: run G and the W4
# C.A. fit 20%, not the 2% per crest in the wiki table).
# tol 0.04 (1-4 hits, random +/-5%). Nothing below is tuned to the hits.
A0 = 1 + 0.25 + 0.20 + 0.0494 + 0.03
WO_CREST = 1.10
# Support summon aura 205 -> 385: Odious column, DEF ignore, Taboo Stamina.
OD385 = (1 + 0.96 * 4.85) / (1 + 0.96 * 3.05) * (1 - 0.0305) / (1 - 0.0485)
ST385 = (1 + 0.3248) / (1 + 0.2043)
BATTLE_CAPTURES = [
    ("WO subs, Agni/Colossus support (4 hits)", dict(est=898919, est_supp=101350,
        est_amp=A0 + 0.10, est_cap_up=0.585, cap_up=0.585, raw_mult=WO_CREST),
        959119, 0.04),
    ("WO subs, Nihuyvintae support (aura 385)", dict(est=898919, est_supp=101350,
        est_amp=A0 + 0.10, est_cap_up=0.585, cap_up=0.585,
        raw_mult=WO_CREST * OD385 * ST385, supp=113950), 1273152, 0.04),
    ("WO no subs, Agni support", dict(est=652127, est_supp=71350, est_amp=A0,
        est_cap_up=0.535, cap_up=0.535, raw_mult=WO_CREST), 721955, 0.04),
    ("Priest same grid, no subs", dict(est=457861, est_supp=71350, est_amp=A0,
        est_cap_up=0.335, cap_up=0.335), 455542, 0.04),
    ("Paladin Party 6, uncapped", dict(est=338147, est_supp=21350,
        est_amp=1 + 0.25 + 0.1647 + 0.0494, cap_up=0.17), 339098, 0.03),
]


# C.A. captures, Extreme Lignoid+, same grid, no subs (payload C.A. DMG 20%,
# C.A. cap 15%). Legacy inputs kept as they were, NOT refit in v1.5.12:
# M = 6.0 for the main-hand C.A. (inference; its wiki page lists 550%),
# raw_mult 1.019 for Enmity/Stamina at 87.7% HP, and the x1.005 on the aura
# run. Only the amplify form changed (sum, no N.A. class amp on a C.A.).
CA_AMP = 1 + 0.25 + 0.20 + 0.0494
CA_CAPTURES = [
    ("CA Priest no subs, Agni (mean of 2)", dict(est=457861, est_supp=71350,
        est_amp=A0, cap_up=0.41, raw_mult=1.019, supp=21350, ca_mult=6.0,
        ca_dmg=0.20, ca_amp=CA_AMP), 2733408, 0.04),
    ("CA Priest no subs, Nihuyvintae (aura 385)", dict(est=457861, est_supp=71350,
        est_amp=A0, cap_up=0.41, raw_mult=1.019 * OD385 * 1.005, supp=33950,
        ca_mult=6.0, ca_dmg=0.20, ca_amp=CA_AMP), 3620086, 0.04),
    # Wizard Origin, full HP: crest ATK 1.10; cap-up = the Priest run's 41%
    # (C.A. 15 + general 10 + Special 12 + mastery 4; N.A. cap does not apply)
    # + 20 crest cap = 61%. A check only: nothing was fitted to it.
    ("CA Wizard Origin no subs, Agni, full HP", dict(est=652127, est_supp=71350,
        est_amp=A0, cap_up=0.61, raw_mult=WO_CREST, supp=21350, ca_mult=6.0,
        ca_dmg=0.20, ca_amp=CA_AMP), 4127599, 0.04),
]


def enmity(base_pct, hp_pct):
    lost = 1 - hp_pct / 100
    return base_pct * (1 + 2 * lost) * lost


def test():
    checks = [
        ("normal effective", apply_bands(600_000, SOFT_CAPS["normal"]), 445_000),
        ("assassin effective", apply_bands(1_500_000, SOFT_CAPS["assassin"]), 1_160_000),
        ("ca effective", apply_bands(2_500_000, SOFT_CAPS["ca"]), 1_685_000),
        ("hard 6.6m", apply_bands(8_000_000, HARD_CAPS["6.6m"]), 6_600_000),
        ("hard 13.1m", apply_bands(15_000_000, HARD_CAPS["13.1m"]), 13_100_000),
        ("cap-up 20% normal", apply_bands(720_000, SOFT_CAPS["normal"], 1.2), 534_000),
        ("aura example 2.53", columns({"normal": {"skills": 0.45, "auras": [1.2, 1.2]}})["normal"], 2.53),
        ("enmity M SL15 50%", enmity(10, 50), 10.0),
        ("enmity M SL15 25%", enmity(10, 25), 18.75),
    ]
    for name, kw, want, tol in BATTLE_CAPTURES:
        checks.append((f"battle {name}", battle(**kw)["final"], want, tol))
    for name, kw, want, tol in CA_CAPTURES:
        checks.append((f"battle {name}", battle(**kw)["final"], want, tol))
    checks.append(("amp after cap", cap(1_000_000, "normal", amp=1.2)["final"], 445_000 * 1.2 + 4_000 * 1.2))
    checks.append(("invert bands", invert_bands(apply_bands(700_000, SOFT_CAPS["normal"], 1.3),
                                               SOFT_CAPS["normal"], 1.3), 700_000))
    for name, spec, neu, adv, tol in ESTIMATE_CAPTURES:
        e = estimate(spec)
        if neu is not None:
            checks.append((f"estimate {name} neutral", e["neutral"], neu, tol))
        if adv is not None:
            checks.append((f"estimate {name} advantage", e["advantage"], adv, tol))
    ok = True
    for c in checks:
        name, got, want = c[:3]
        tol = c[3] if len(c) > 3 else None
        good = (abs(got / want - 1) <= tol) if tol else abs(got - want) < 1e-6 * max(1, want)
        ok &= good
        gap = f" ({got / want - 1:+.2%})" if tol else ""
        print(f"{'PASS' if good else 'FAIL'}  {name}: got {got:,.4f} want {want:,}{gap}")
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    cmd = argv[0]
    need = {"columns": 2, "enmity": 3, "cap": 3, "estimate": 2, "battle": 2}
    if len(argv) < need.get(cmd, 1):
        print(__doc__)
        return 1
    if cmd == "test":
        return test()
    if cmd == "columns":
        print(json.dumps(columns(json.loads(argv[1])), indent=2))
        return 0
    if cmd == "estimate":
        e = estimate(json.loads(argv[1]))
        print(f"neutral:   {e['neutral']:,.0f}\nadvantage: {e['advantage']:,.0f}")
        print(f"raw (pre-cap) neutral / advantage: {e['raw_neutral']:,.0f} / {e['raw_advantage']:,.0f}")
        print(f"soft cap starts at {e['cap_start']:,.0f}; amplify sum {e['amp_neutral']:.4f} / {e['amp_advantage']:.4f}")
        if e["raw_advantage"] > e["cap_start"]:
            print("note: the cap binds, so the result depends on cap_up. List every cap line "
                  "(grid, sub auras, mastery, class support skill) before trusting it.")
        return 0
    if cmd == "enmity":
        print(f"{enmity(float(argv[1]), float(argv[2])):.3f}%")
        return 0
    if cmd == "cap":
        raw, hit = float(argv[1]), argv[2]
        opts = {"--cap-up": 0.0, "--pen": 0.0, "--seraphic": 0.0, "--supp": 0.0,
                "--hard": "6.6m", "--special-ca-cap": 0.0, "--amp": 1.0}
        i = 3
        while i < len(argv):
            k, v = argv[i], argv[i + 1]
            opts[k] = v if k == "--hard" else float(v)
            i += 2
        steps = cap(raw, hit, opts["--cap-up"], opts["--pen"], opts["--seraphic"],
                    opts["--supp"], opts["--hard"], opts["--special-ca-cap"], opts["--amp"])
        for k, v in steps.items():
            print(f"{k:>20}: {v:,.0f}")
        return 0
    if cmd == "battle":
        o = {"--est-supp": 0.0, "--est-amp": 1.0, "--cap-up": 0.0, "--raw-mult": 1.0,
             "--extra-amp": 1.0, "--supp": None, "--ca-mult": 0.0, "--ca-dmg": 0.0,
             "--ca-amp": None, "--est-cap-up": None}
        for i in range(2, len(argv), 2):
            o[argv[i]] = float(argv[i + 1])
        s = battle(float(argv[1]), o["--est-supp"], o["--est-amp"], o["--cap-up"],
                   o["--raw-mult"], o["--extra-amp"], o["--supp"], o["--ca-mult"],
                   o["--ca-dmg"], o["--ca-amp"], o["--est-cap-up"])
        for k, v in s.items():
            print(f"{k:>20}: {v:,.0f}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
