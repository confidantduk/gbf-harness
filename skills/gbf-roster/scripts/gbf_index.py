#!/usr/bin/env python3
"""gbf_index.py - ask the roster file small questions, so it never has to be read into context.

  python3 -I gbf_index.py find   STATE.json NAME_OR_ID [more ...] [--aliases aliases.md]
  python3 -I gbf_index.py routes STATE.json PLAN.txt --deck 215 --element fire [--aliases aliases.md]
  python3 -I gbf_index.py docs   ROUTER.md DOCLIST.txt

find    one line per owned copy: copy id, name, level, uncap, awakening, befoulment, date seen.
routes  turns a planned party into direct item links and the plan object for __gbf.check().
        PLAN.txt, one line per slot:  w3 Colossus Bomber Ira | Defense
        w1-w13 weapons (1 = main), c1-c5 characters (4 and 5 = back), s1-s5 summons (1 = main), a1-a2 sub auras.
        --element is the party's element: it settles names that exist in several elements.
        Text after | narrows the copy (awakening, befoulment value, copy id ...).
docs    lists notes the router doesn't mention, and router entries whose note is gone. DOCLIST has one path per line.

It prints only what was asked. "NOT IN FILE" means look in the game, not "not owned": exports miss stashes and new items.
"""
import argparse, html, json, re, sys

ARCARUM = {"2040313000": "Justice", "2040314000": "The Hanged Man", "2040315000": "Death", "2040316000": "Temperance",
           "2040317000": "The Devil", "2040318000": "The Tower", "2040319000": "The Star", "2040320000": "The Moon",
           "2040321000": "The Sun", "2040322000": "Judgement"}  # nameless in exports; see gbf-capture references/ids.md

KIND = {"w": "weapons", "c": "characters", "s": "summons", "a": "summons"}
SLOTS = {"w": 13, "c": 5, "s": 5, "a": 2}


def norm(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip().lower().replace("\u2019", "'")


def load(path):
    items = json.load(open(path, encoding="utf-8"))["items"]
    rows = [dict(r, copy=k[1:]) for k, r in items.items()]
    for r in rows:
        if r["kind"] == "summons" and r["master_id"] in ARCARUM:
            r["name"] = ARCARUM[r["master_id"]]
    return rows


def load_aliases(path):
    """Any other-language or shorthand cell in the alias tables -> the first cell (the roster name)."""
    out = {}
    if not path:
        return out
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 3 or set(cells[0]) <= set("- ") or cells[0].startswith("EN "):
            continue
        for cell in cells[1:-1]:
            for part in re.split(r"[;,]", re.sub(r"\([^)]*\)", "", cell)):
                if part.strip():
                    out.setdefault(norm(part), set()).add(cells[0])
    return out


def match(rows, query, aliases):
    q = norm(query)
    for test in (lambda r: q in (r["copy"], r["master_id"]),
                 lambda r: r["page"] and q == norm(r["page"]),
                 lambda r: q == norm(r["name"]),
                 lambda r: any(norm(a) in (norm(r["name"]), norm(r["page"])) for a in aliases.get(q, ())),
                 lambda r: len(q) > 3 and (q in norm(r["name"]) or q in norm(r["page"]))):
        hit = [r for r in rows if test(r)]
        if hit:
            return hit
    return []


def describe(r):
    bits = [r["page"] or r["name"], r["element"], f"Lv{r['level']}", r["uncap"]]
    if r.get("skill_level"):
        bits.append("SL" + r["skill_level"])
    bits += [r[k] for k in ("awakening", "befoulment") if r.get(k)]
    if r.get("ring"):
        bits.append("ring")
    return " | ".join(bits + [f"seen {r.get('seen', '?')}"])


def find(a):
    rows, al = load(a.state), load_aliases(a.aliases)
    for q in a.names:
        hit = match(rows, q, al)
        print(f"## {q}: " + (f"{len(hit)} in file" if hit else "NOT IN FILE (check the game list)"))
        for r in hit[:12]:
            print(f"{r['kind'][0]}{r['copy']} | {describe(r)}")
        if len(hit) > 12:
            print(f"... {len(hit) - 12} more: narrow the name")


def route(kind, deck, slot, copy):
    return {"w": f"#party/list/detail_weapon/{deck}/{slot}/{copy}/1", "c": f"#party/list/detail_npc/{deck}/{slot}/{copy}/1",
            "s": f"#party/list/detail_summon/{deck}/{slot}/0/{copy}/1", "a": f"#party/list/detail_summon/{deck}/0/{slot}/{copy}/1"}[kind]


def routes(a):
    if not re.fullmatch(r"\d{1,2}[1-6]", a.deck):
        sys.exit("--deck is <slot><party>, e.g. 215 for slot 21 party 5")
    rows, al = load(a.state), load_aliases(a.aliases)
    used, seen, plan, bad = set(), set(), {}, 0
    for line in open(a.plan, encoding="utf-8"):
        line = line.split("#")[0].strip()
        if not line:
            continue
        m = re.fullmatch(r"([wcsa])(\d+)\s+(.+?)(?:\s*\|\s*(.+))?", line)
        if not m or not 1 <= int(m[2]) <= SLOTS[m[1]] or m[1] + m[2] in seen:
            print(f"BAD LINE   {line}"); bad += 1; continue
        k, slot, name, narrow = m.groups()
        seen.add(k + slot)
        hit = [r for r in match([r for r in rows if r["kind"] == KIND[k]], name, al) if (r["kind"], r["copy"]) not in used]
        # one name can cover several elements or variants (e.g. a champion weapon per element): prefer the party's element
        same = [r for r in hit if r["element"] == a.element]
        if same and not narrow and norm(name) not in {norm(r["page"]) for r in hit}:
            hit = same
        if narrow:
            hit = [r for r in hit if norm(narrow) in norm(describe(r)) or narrow == r["copy"]]
        if not hit:
            print(f"NOT IN FILE {k}{slot} {line.split(None, 1)[1]}: find it in the game list"); bad += 1; continue
        # copies that look the same are interchangeable; different ones need a choice
        if len({describe(r).rsplit(" | ", 1)[0] for r in hit}) > 1:
            print(f"PICK ONE   {k}{slot} {name}:")
            for r in hit[:12]:
                print(f"             {r['copy']} | {describe(r)}")
            bad += 1; continue
        r = hit[0]
        used.add((r["kind"], r["copy"]))
        plan.setdefault(k, {})[slot] = r["copy"]
        print(f"{k}{slot:<3} {route(k, a.deck, slot, r['copy'])}  {describe(r)}")
    print("\nplan = " + json.dumps(plan, separators=(",", ":")))
    print(f"{bad} line(s) still open" if bad else "All lines resolved. Saved data: confirm each copy in the game before equipping.")
    return 1 if bad else 0


def docs(a):
    router = open(a.router, encoding="utf-8").read()
    have = [l.strip() for l in open(a.doclist, encoding="utf-8") if l.strip()]
    pats = re.findall(r"`([^`\s]+\.(?:md|json|py)|[^`\s]+/)`", router)
    rx = [re.compile(re.sub(r"\\\*|<[^>]*>", "[^/]*", re.escape(p)) + (".*" if p.endswith("/") else "")) for p in pats]
    lost = [d for d in have if not any(r.fullmatch(d) for r in rx)]
    gone = [p for p, r in zip(pats, rx) if not any(r.fullmatch(d) for d in have)]
    print("\n".join([f"NOT LISTED {d}" for d in lost] + [f"MISSING    {p}" for p in dict.fromkeys(gone)]) or f"OK: {len(have)} notes covered")
    return 1 if lost or gone else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    f = s.add_parser("find"); f.add_argument("state"); f.add_argument("names", nargs="+"); f.add_argument("--aliases"); f.set_defaults(fn=find)
    r = s.add_parser("routes"); r.add_argument("state"); r.add_argument("plan"); r.add_argument("--deck", required=True); r.add_argument("--element", required=True, choices=("fire", "water", "earth", "wind", "light", "dark")); r.add_argument("--aliases"); r.set_defaults(fn=routes)
    d = s.add_parser("docs"); d.add_argument("router"); d.add_argument("doclist"); d.set_defaults(fn=docs)
    a = p.parse_args()
    return a.fn(a) or 0


if __name__ == "__main__":
    sys.exit(main())
