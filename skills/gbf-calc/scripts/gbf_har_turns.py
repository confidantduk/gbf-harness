#!/usr/bin/env python3
"""GBF battle HAR -> compact per-turn summary (~2-3k chars per run).
Usage: python3 -I gbf_har_turns.py run1.har [run2.har ...]
Per turn: actions (auto flag, char slot, skill), boss HP, omen readied (name + cancel text),
hits on boss from skills/other vs NA, player damage taken, deaths, player debuff ids.
Never prints request URLs (they carry session data).
"""
import json, sys, re, collections

def fl(x):
    for i in x:
        if isinstance(i, list): yield from fl(i)
        elif isinstance(i, dict): yield i

def run(path):
    h = json.load(open(path))
    E = [e for e in h['log']['entries']
         if e['request']['url'].split('?')[0].endswith(('ability_result.json', 'normal_attack_result.json',
                                                         'summon_result.json', 'start.json'))]
    print(f"### {path}  ({len(E)} battle calls)")
    if not any(e['request']['url'].split('?')[0].endswith('start.json') for e in E):
        print("  WARN: no start.json, recording began mid-fight")
    T = collections.OrderedDict()
    for e in E:
        url = e['request']['url'].split('?')[0]
        try:
            rq = json.loads(e['request'].get('postData', {}).get('text') or '{}')
            r = json.loads(e['response']['content']['text'])
        except Exception:
            continue
        t = rq.get('turn', 0)
        d = T.setdefault(t, dict(acts=[], omen=[], sk=0, skd=0, deaths=[], taken=[], deb={}, hp=None, auto=set()))
        if url.endswith('ability_result.json'):
            d['acts'].append(f"c{rq.get('ability_character_num')}:{rq.get('abilityName')}")
        elif url.endswith('summon_result.json'):
            d['acts'].append('summon')
        elif url.endswith('normal_attack_result.json'):
            d['acts'].append('ATTACK')
        if rq.get('is_by_auto'): d['auto'].add(True)
        s = list(fl(r.get('scenario', [])))
        for c in s:
            cmd = c.get('cmd')
            if c.get('to') == 'boss' and cmd in ('loop_damage', 'damage'):
                v = [x for x in fl(c.get('list', [])) if 'value' in x]
                d['sk'] += len(v); d['skd'] += sum(int(x['value']) for x in v)
            if cmd == 'super':
                d['omen'].append('FIRED:' + str(c.get('name')))
            if cmd == 'die' and c.get('to') == 'player':
                d['deaths'].append(c.get('pos'))
            if cmd == 'damage' and c.get('to') == 'player':
                d['taken'] += [(x.get('pos'), x.get('value')) for x in c.get('list', []) if isinstance(x, dict)]
            if cmd == 'condition' and c.get('to') == 'player' and (c.get('condition') or {}).get('debuff') is not None:
                d['deb'][c['pos']] = [x['status'] for x in c['condition']['debuff']]
            if cmd == 'boss_gauge':
                d['hp'] = c.get('hp')
        for o in (r.get('status') or {}).get('special_skill_indicate') or []:
            cm = re.sub('<[^>]+>', ' ', o.get('special_skill_comment', ''))
            m = re.search(r'To cancel:(.*)', cm)
            tag = f"READY:{o.get('special_skill_name')}" + (f" [cancel:{m.group(1).strip()[:120]}]" if m else ' [no cancel]')
            if tag not in d['omen']: d['omen'].append(tag)
    for t, d in T.items():
        print(f"T{t}{' AUTO' if d['auto'] else ''} hp={d['hp']}")
        print("  acts: " + ', '.join(d['acts']))
        print(f"  boss hits from skills/other: {d['sk']} ({d['skd']:,} dmg)")
        if d['omen']: print("  omen: " + ' | '.join(d['omen']))
        if d['taken']: print(f"  taken: {d['taken'][:12]}")
        if d['deaths']: print(f"  DEATHS slots: {d['deaths']}")
        if d['deb']: print(f"  debuffs: {d['deb']}")

for p in sys.argv[1:]:
    run(p)
