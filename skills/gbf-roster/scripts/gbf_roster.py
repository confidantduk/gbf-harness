#!/usr/bin/env python3
"""gbf_roster.py - import a GBF Roster extension export as the player's roster (replace, with drop guard).

Usage:
  python3 gbf_roster.py merge --roster R.json --db D.json --state STATE.json --out DIR [--baseline B.json] [--accept-drops] [--all-rarities] [--dry-run]

Inputs (both from the "GBF Roster" Chrome extension):
  R.json  gbf_roster_<date>.json   inventory, keyed by instance_id / master_id, no names
  D.json  gbf_database_<date>.json gbf.wiki DB cache: id -> name, element, type, series

Outputs:
  STATE.json             source of truth, keyed by instance_id (machine readable)
  DIR/gbf_roster_<element>.md  human-readable roster per element, regenerated from state
  stdout                 change report only (coverage / added / removed / changed)

Rules:
  - Match on instance_id (one row per owned copy); master_id joins to the DB.
  - Replace: each import is the whole new state. The previous state is used only to diff and to guard.
  - Drop guard: if any kind/element count falls >10% vs the previous roster, nothing is written
    unless --accept-drops (the drop is real) is passed.
  - Copies: each owned copy is its own row; a per-weapon copies table is rendered for stacking.
  - No guessing: unmapped fields stay raw and are labelled as such.
"""
import argparse, html, json, os, re, sys
from datetime import date

KINDS = ("characters", "weapons", "summons")
ELEMENTS = ("fire", "water", "earth", "wind", "light", "dark")
COVERAGE_WARN = 0.9
TRACKED = ("name", "element", "level", "uncap", "awakening", "ring", "skill_level", "odious", "befoulment")

# Ids without names in the export. Sources and confidence: gbf-capture references/ids.md
BEFOULMENT = {"2873": "ATK down", "2874": "skill DMG down", "2875": "C.A. DMG down", "2877": "multiattack down",
              "2878": "debuff success down", "2879": "HP down", "2880": "DEF down", "2881": "turn DMG"}
ARCARUM = {"2040313000": ("Justice", "water"), "2040314000": ("The Hanged Man", "earth"), "2040315000": ("Death", "dark"),
           "2040316000": ("Temperance", "wind"), "2040317000": ("The Devil", "fire"), "2040318000": ("The Tower", "earth"),
           "2040319000": ("The Star", "light"), "2040320000": ("The Moon", "water"), "2040321000": ("The Sun", "fire"),
           "2040322000": ("Judgement", "wind")}
ARCARUM_CONFIRMED = {"2040315000", "2040320000"}


def arcarum_name(mid):
    return ARCARUM[mid][0] + ("" if mid in ARCARUM_CONFIRMED else " (inferred from id)")


def befoulment_label(value, skill_id, depth):
    kind = BEFOULMENT.get(str(skill_id), f"unknown type, skill_id {skill_id}")
    return f"{value} {kind} (Prm {depth})"


def upgrade_old(rec):
    """Rewrite labels stored by versions before 1.6.1, so relabelling is not reported as a change."""
    if rec["kind"] == "weapons" and "type unmapped" in (rec.get("befoulment") or ""):
        parts = re.findall(r"(\S+) \(skill_id (\w+), permeation (\w+), type unmapped\)", rec["befoulment"])
        rec["befoulment"] = "; ".join(befoulment_label(*p) for p in parts) if rec.get("odious") else ""
    if rec["kind"] == "summons" and rec["name"].startswith("[?]") and rec["master_id"] in ARCARUM:
        rec["name"], rec["element"] = arcarum_name(rec["master_id"]), ARCARUM[rec["master_id"]][1]
    return rec


def load_db(path):
    d = json.load(open(path))
    idx = {}
    for kind in KINDS:
        for row in d.get(kind, []):
            rid = str(row.get("id", ""))
            if not rid or not rid.isdigit():
                continue  # annotation rows (e.g. *_note)
            idx[rid] = row
    return idx


def uncap_label(kind, evo, max_evo, level):
    if evo is None:
        return "unknown"
    if max_evo is not None and max_evo < 4:
        return f"{evo}-star (max {max_evo})"
    if evo < 3:
        return f"unclear (raw evolution {evo})"
    if evo == 3:
        return "3-star"
    if evo == 4:
        return "4-star"
    if evo == 5:
        return "5-star (FLB)"
    if evo == 6:
        threshold = {"weapons": 150, "summons": 210, "characters": 101}[kind]
        return "Transcended" if level >= threshold else "Transcending"
    return f"raw evolution {evo}"


def norm(kind, r, db):
    mid = str(r.get("master_id") or r.get("image_id") or "")
    dbrow = db.get(mid, {})
    name = dbrow.get("name") or dbrow.get("link")
    name = html.unescape(name) if name else f"[?] master_id {mid}"
    page = html.unescape(dbrow.get("_pageName", "") or "")
    el = (r.get("element") or "").lower()
    if el not in ELEMENTS:
        el = (dbrow.get("element") or "unknown").lower()
    if not dbrow and kind == "summons" and mid in ARCARUM:
        name, el = arcarum_name(mid), ARCARUM[mid][1]
    level = int(r.get("level") or 0)
    evo = r.get("evolution")
    max_evo = r.get("max_evo")
    rec = {
        "kind": kind, "master_id": mid, "name": name, "page": page if page and page != name else "",
        "element": el, "rarity": str(r.get("rarity", "")), "level": level,
        "uncap": uncap_label(kind, evo, max_evo, level), "in_use": bool(r.get("is_used")),
        "type": dbrow.get("type") or "", "series": dbrow.get("series") or "",
    }
    if kind == "characters":
        rec["ring"] = bool(r.get("has_npcaugment"))
    if kind == "weapons":
        rec["skill_level"] = str(r.get("skill_level", ""))
        rec["awakening"] = (f"{r.get('arousal_form_name')} Lvl {r.get('arousal_level')}/{r.get('arousal_max_level')}"
                            if r.get("arousal_unlocked") else "")
        rec["odious"] = bool(r.get("is_odiant"))
        # augment[] also holds AX skills on other weapons; it is a Befoulment only on Odious weapons
        aug = (r.get("augment") or []) if rec["odious"] else []
        rec["befoulment"] = "; ".join(befoulment_label(a.get("show_value"), a.get("skill_id"), a.get("depth")) for a in aug)
    if kind == "summons":
        rec["mypage_flag"] = bool(r.get("is_mypage"))
    return str(r["instance_id"]), rec


def build(args, db):
    roster = json.load(open(args.roster))
    stamp = (roster.get("exported_at") or str(date.today()))[:10]
    items, skipped = {}, 0
    for kind in KINDS:
        for r in roster.get(kind, []):
            if not args.all_rarities and str(r.get("rarity")) != "4":
                continue
            if str(r.get("instance_id")) == str(r.get("master_id")):
                skipped += 1  # not an owned copy (seen in a non-inventory view, e.g. support summon list)
                continue
            iid, rec = norm(kind, r, db)
            rec["seen"] = stamp
            items[f"{kind[0]}{iid}"] = rec
    if skipped:
        print(f"Skipped {skipped} records with instance_id == master_id (not owned copies).")
    return stamp, items


def counts_of(items):
    c = {}
    for r in items.values():
        c.setdefault(r["kind"], {}).setdefault(r["element"], 0)
        c[r["kind"]][r["element"]] += 1
    return c


def merge(args):
    """Each import REPLACES the state. The previous state is only used to diff and to guard against drops."""
    db = load_db(args.db)
    stamp, items = build(args, db)
    prev = json.load(open(args.state)) if os.path.exists(args.state) else None
    old = {k: upgrade_old(r) for k, r in prev["items"].items()} if prev else {}
    prev_counts = counts_of(old) if prev else {}
    if args.baseline:
        for kind, els in json.load(open(args.baseline)).items():
            for el, n in els.items():
                cur = prev_counts.setdefault(kind, {})
                cur[el] = max(cur.get(el, 0), n)
    now_counts = counts_of(items)
    cov, blocked = [], False
    for kind in KINDS:
        for el in ELEMENTS:
            now = now_counts.get(kind, {}).get(el, 0)
            was = prev_counts.get(kind, {}).get(el, 0)
            ok = was == 0 or now >= was * COVERAGE_WARN
            blocked |= not ok
            cov.append((kind, el, now, was, ok))
    added = [r for k, r in items.items() if k not in old]
    removed = [r for k, r in old.items() if k not in items]
    changed = []
    for k, r in items.items():
        if k in old:
            diffs = [(f, old[k].get(f), r.get(f)) for f in TRACKED if f in r and old[k].get(f) != r.get(f)]
            if diffs:
                changed.append((r, diffs))
    report(stamp, added, changed, removed, cov, prev is not None)
    if blocked and not args.accept_drops:
        print("\nBLOCKED: counts dropped more than 10% somewhere. This import would replace the roster and lose those items.")
        print("Re-export after opening the short tabs, or re-run with --accept-drops if the drop is real (sold/fused). Nothing written.")
        return 2
    if args.dry_run:
        print("\n(dry run: nothing written)")
        return 0
    json.dump({"export_date": stamp, "items": items}, open(args.state, "w"), separators=(",", ":"), ensure_ascii=False)
    os.makedirs(args.out, exist_ok=True)
    for el in ELEMENTS:
        render(el, items, stamp, os.path.join(args.out, f"gbf_roster_{el}.md"))
    return 0


def report(stamp, added, changed, removed, cov, has_prev):
    print(f"# Roster import, export {stamp} (replaces previous state)")
    print("\n## Coverage (SSR items: this export vs previous roster)")
    print("| Kind | Element | This export | Previous | Status |\n|---|---|---|---|---|")
    for kind, el, now, was, ok in cov:
        print(f"| {kind} | {el} | {now} | {was or '-'} | {'ok' if ok else 'DROP, check export'} |")
    if not has_prev:
        print(f"\nFirst import: {len(added)} items.")
        return
    def line(r):
        return f"- {r['kind'][:-1]} | {r['element']} | {r['name']} | {r['uncap']} | lvl {r['level']}"
    print(f"\n## Added ({len(added)})")
    print("\n".join(line(r) for r in sorted(added, key=lambda r: (r['kind'], r['element'], r['name']))))
    print(f"\n## Removed ({len(removed)}) - not in this export")
    print("\n".join(line(r) for r in sorted(removed, key=lambda r: (r['kind'], r['element'], r['name']))))
    print(f"\n## Changed ({len(changed)})")
    for r, diffs in changed:
        print(f"- {r['kind'][:-1]} | {r['element']} | {r['name']}: " + "; ".join(f"{k}: {a} -> {b}" for k, a, b in diffs))


def yn(b):
    return "Yes" if b else "No"


def render(el, items, stamp, path):
    rows = {k: sorted([r for r in items.values() if r["kind"] == k and r["element"] == el],
                      key=lambda r: (r["name"], -r["level"])) for k in KINDS}
    L = [f"# Roster - {el.title()}", "",
         f"Generated by gbf_roster.py from the export of {stamp}. Each import replaces the whole roster. Do not hand-edit.", ""]
    L += ["## Characters", "", "| Name | Lvl | Uncap | In Party | Ring |", "|---|---|---|---|---|"]
    L += [f"| {r['name']}{' ('+r['page']+')' if r['page'] else ''} | {r['level']} | {r['uncap']} | {yn(r['in_use'])} | {yn(r.get('ring'))} |" for r in rows["characters"]]
    groups = {}
    for r in rows["weapons"]:
        groups.setdefault(r["name"], []).append(r)
    L += ["", "## Weapon copies", "", "| Weapon | Copies | Uncaps | SL |", "|---|---|---|---|"]
    for n, g in sorted(groups.items()):
        L.append(f"| {n} | {len(g)} | {', '.join(x['uncap'] for x in g)} | {', '.join(str(x.get('skill_level','')) for x in g)} |")
    L += ["", "## Weapons", "", "| Name | Type | Lvl | Uncap | SL | Awakening | Odious / befoulment | In Grid* |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['name']} | {r['type']} | {r['level']} | {r['uncap']} | {r.get('skill_level','')} | {r.get('awakening','')} | {('Odious ' + r.get('befoulment','')).strip() if r.get('odious') else ''} | {yn(r['in_use'])} |" for r in rows["weapons"]]
    L += ["", "*In Grid comes from the export's is_used flag, which has been unreliable. Confirm in game.", ""]
    L += ["## Summons", "", "| Name | Lvl | Uncap | Equipped |", "|---|---|---|---|"]
    L += [f"| {r['name']} | {r['level']} | {r['uncap']} | {yn(r['in_use'])} |" for r in rows["summons"]]
    open(path, "w").write("\n".join(L) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--roster", required=True); m.add_argument("--db", required=True)
    m.add_argument("--state", required=True); m.add_argument("--out", required=True)
    m.add_argument("--baseline", help="JSON {kind: {element: count}} of known prior counts, for coverage on a first run")
    m.add_argument("--accept-drops", action="store_true", help="replace even if counts dropped >10%%")
    m.add_argument("--all-rarities", action="store_true"); m.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    return merge(a)


if __name__ == "__main__":
    sys.exit(main())
