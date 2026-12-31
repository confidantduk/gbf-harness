// gbf-capture page script. Paste the whole file once per page load into the game tab (page JavaScript tool).
// It only observes responses the game already requested. It sends nothing, edits nothing, and never keeps request URLs.
// Then call: __gbf.status(), __gbf.page(n), __gbf.save('inv'), __gbf.out('weapons'), __gbf.clear().
// Parties: await __gbf.scan([211,212]), __gbf.index(), __gbf.party(), __gbf.items(), __gbf.check(plan). See references/build-party.md.
// scan() only opens party screens, one at a time at human pace, the same as tapping through them.
(() => {
  if (window.__gbf) return 'already installed';
  const lists = [], decks = [], rows = {};
  const keep = (text) => {
    try {
      if (!text || text[0] !== '{') return;
      const d = JSON.parse(text);
      if (Array.isArray(d.list)) {
        lists.push({ options: d.options || {}, current: +d.current, last: +d.last, count: +d.count, list: d.list });
        if (lists.length > 60) lists.shift();
      } else if (d.deck && d.deck.pc) {
        const p = d.deck.pc;
        decks.push({ slot: `${d.deck.group_name ?? ''} / ${d.deck.name ?? ''}`, npc: Object.values(d.deck.npc || {}).map((n) => n && n.master ? `${n.master.name} ${(n.param || {}).level ?? ''}` : '-'), weapons: p.weapons, summons: p.summons, sub_summons: p.sub_summons, param: p.param, damage_info: p.damage_info,
          mana: [d.deck.priority, d.deck.combination_group_id, d.deck.combination_id, ((p.job || {}).param || {}).id],
          job: ((p.job || {}).master || {}).name || '?', skills: Object.values(p.set_action || {}).map((x) => (x && x.name) || '-'), quick: p.quick_user_summon_id,
          npcIds: Object.fromEntries(Object.entries(d.deck.npc || {}).map(([k, n]) => [k, n && n.param ? String(n.param.id) : ''])) });
        if (decks.length > 40) decks.shift();
      }
    } catch (e) { /* not a list or deck response */ }
  };
  const send = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.send = function (...a) {
    this.addEventListener('loadend', () => {
      if (this.status === 200 && (this.responseType === '' || this.responseType === 'text')) keep(this.responseText);
    });
    return send.apply(this, a);
  };
  const activeFilter = (o) => {
    const on = {};
    for (const [k, v] of Object.entries(o.filter || {})) if (/[1-9]/.test(JSON.stringify(v))) on[k] = v;
    if (/[1-9]/.test(JSON.stringify(o.rarity ?? ''))) on.rarity = o.rarity;
    return on;
  };
  const augments = (x, out = []) => {               // befoulment entries, whatever the nesting
    if (Array.isArray(x)) x.forEach((i) => augments(i, out));
    else if (x && typeof x === 'object') {
      if (x.skill_id !== undefined) out.push(`${x.skill_id}:${x.show_value ?? ''}`);
      else Object.values(x).forEach((i) => augments(i, out));
    }
    return out;
  };
  const clean = (v) => String(v ?? '').replace(/[,\n\r]/g, ' ');
  const trim = (i, loc) => {
    const p = i.param || {}, m = i.master || {}, a = p.arousal || {}, o = p.odiant || {};
    return [p.id, m.id, p.level, p.evolution, p.phase, m.max_evolution_level, p.skill_level,
      a.form_name, a.level, o.exorcision_level, o.max_exorcision_level, o.reduction_effect_value,
      augments(p.augment_skill_info).join('|'), i.is_used ? 1 : 0, loc].map(clean).join(',');
  };
  const HEAD = 'instance_id,master_id,level,evolution,phase,max_evo,skill_level,awakening,awakening_level,exorcision,max_exorcision,reduction,befoulment,is_used,location';
  const latest = () => lists[lists.length - 1];
  window.__gbf = {
    // newest list response: page, total and which filters are on ({} = none)
    status() { const l = latest(); return l ? { page: l.current, last: l.last, count: l.count, rows: l.list.length, filter: activeFilter(l.options) } : 'no list response yet'; },
    // did page n arrive?
    page(n) { return lists.some((l) => l.current === n); },
    // file every buffered page under a location tag, then empty the buffer. ok=false means incomplete: do not use it
    save(loc) {
      if (!lists.length) return { ok: false, why: 'no pages captured' };
      const count = latest().count, seen = new Map(), filters = new Set();
      for (const l of lists) {
        if (l.count !== count) return { ok: false, why: 'pages from two different lists in the buffer: clear() and rescan' };
        filters.add(JSON.stringify(activeFilter(l.options)));
        for (const i of l.list) seen.set(String((i.param || {}).id), trim(i, loc));
      }
      if (filters.size > 1) return { ok: false, why: 'the filter changed mid-scan: clear() and rescan' };
      if (seen.size !== count) return { ok: false, why: `got ${seen.size} of ${count}`, missing: Array.from({ length: latest().last }, (_, k) => k + 1).filter((n) => !this.page(n)) };
      rows[loc] = [...seen.values()]; lists.length = 0;
      return { ok: true, location: loc, rows: count, filter: JSON.parse([...filters][0]) };
    },
    // write saved rows (part 1, 2, ...) into the page for the page-text tool to read
    out(kind, part = 1, size = 400) {
      this.hide();
      const all = Object.values(rows).flat(), parts = Math.max(1, Math.ceil(all.length / size));
      const el = document.createElement('pre'); el.id = '__gbfOut';
      el.textContent = ['GBFCAP_BEGIN', `kind=${kind} part=${part}/${parts} total=${all.length}`, HEAD, ...all.slice((part - 1) * size, part * size), 'GBFCAP_END'].join('\n');
      document.body.appendChild(el);
      return { parts, total: all.length };
    },
    // same, for the newest deck payload
    deck() {
      this.hide(); const d = decks[decks.length - 1]; if (!d) return 'no deck response yet';
      const el = document.createElement('pre'); el.id = '__gbfOut';
      el.textContent = 'GBFCAP_BEGIN\n' + JSON.stringify(d) + '\nGBFCAP_END'; document.body.appendChild(el);
      return { chars: el.textContent.length };
    },
    // short readout of a party (default: the newest)
    party(d = decks[decks.length - 1]) {
      if (!d) return 'no deck response yet';
      const i = d.damage_info || {}, nm = (x) => (x && x.master ? x.master.name : '-');
      return JSON.stringify({ slot: d.slot, class: d.job, skills: d.skills, hp: i.hp, vsAdvantage: i.assumed_advantage_damage, neutral: i.assumed_normal_damage, support: i.summon_name || 'none',
        weapons: Object.entries(d.weapons || {}).map(([k, w]) => { const p = (w && w.param) || {}, o = (p.odiant || {}).exorcision_level, a = p.arousal || {}; return `${k} ${nm(w)} L${p.level ?? ''}${a.form_name ? ` ${a.form_name}${a.level ?? ''}` : ''}${o ? ` exo${o} ${augments(p.augment_skill_info).join('|')}` : ''}`; }),
        members: d.npc, summons: Object.values(d.summons || {}).map(nm), subAuras: Object.values(d.sub_summons || {}).map(nm) });
    },
    // open up to 6 party screens in turn, e.g. await __gbf.scan([211,212,213,214,215,216])
    async scan(ids) {
      if (ids.length > 6) return 'at most 6 per call';
      const before = decks.length;
      for (const n of ids) { location.hash = `party/index/${n}/weapon/0`; await new Promise((ok) => setTimeout(ok, 3200 + Math.random() * 1300)); }
      return { asked: ids.length, buffered: decks.length, added: decks.length - before };
    },
    // one table row per scanned party, newest copy of each; read with the page-text tool
    index() {
      const nm = (x) => (x && x.master ? x.master.name : '-'), by = new Map();
      for (const d of decks) by.set(d.slot, d);
      const cut = (v) => String(v).replace(/[|\n\r]/g, ' ');
      const out = [...by.values()].map((d) => { const w = Object.values(d.weapons || {}), n = w.filter((x) => x && x.master).length;
        return `| ${[d.slot, d.job, d.npc.slice(0, 3).join(', '), d.npc.slice(3).join(', '), nm(w[0]), `${n} of ${w.length}`, nm(Object.values(d.summons || {})[0]), (d.damage_info || {}).hp ?? ''].map(cut).join(' | ')} |`; });
      return this.show(['| Slot | Class | Front | Back | Main weapon | Weapons | Main summon | MC HP |', '|---|---|---|---|---|---|---|---|', ...out].join('\n'));
    },
    // compare the newest party with a plan of copy ids: {w:{3:"id"},c:{},s:{},a:{}}. Only named slots are checked
    check(plan) {
      const d = decks[decks.length - 1]; if (!d) return 'no deck response yet';
      const id = (x) => (x && x.param ? String(x.param.id) : ''), src = { w: d.weapons, s: d.summons, a: d.sub_summons };
      const wrong = []; let n = 0;
      for (const [k, slots] of Object.entries(plan)) for (const [slot, want] of Object.entries(slots)) {
        n++; const got = k === 'c' ? d.npcIds[slot] : id((src[k] || {})[slot]);
        if (String(want) !== got) wrong.push(`${k}${slot} has ${got || 'nothing'}, plan ${want}`);
      }
      return { slot: d.slot, checked: n, ok: wrong.length === 0, wrong };
    },
    // which planned weapon ids are not on the list pages loaded so far. Load every page of one filter first: ok=false means incomplete
    missing(plan) {
      const l = latest(); if (!l) return 'no list response yet';
      const key = (x) => JSON.stringify(activeFilter(x.options)), same = lists.filter((x) => x.count === l.count && key(x) === key(l));
      const have = new Set(same.flatMap((x) => x.list.map((i) => String((i.param || {}).id))));
      if (have.size !== l.count) return { ok: false, why: `loaded ${have.size} of ${l.count}` };
      return { ok: true, filter: activeFilter(l.options), missing: Object.entries(plan.w || {}).filter(([, id]) => !have.has(String(id))).map(([slot, id]) => `w${slot} ${id}`) };
    },
    // open the newest party's Manatura page, to read which one is conjured. Opens a screen only
    manatura() {
      const d = decks[decks.length - 1]; if (!d) return 'no deck response yet';
      if (d.mana.some((x) => !x)) return 'this party has no manatura link: open it by hand';
      location.hash = `job/familiar/${d.mana.join('/')}`; return 'opening';
    },
    // full auto toggles on the open character or class page, e.g. ['Puppet Strings +: on', 'High Chaser: OFF']. Reads only
    autos() {
      return [...document.querySelectorAll('.btn-full-auto-switch')].filter((b) => b.offsetParent).map((b) => {
        let e = b, name = '';
        while ((e = e.parentElement) && !(name = e.innerText.split('\n').map((x) => x.trim()).find((x) => x && !/^(Full Auto|Effects|Cooldown|Ready|First)/i.test(x))));
        return `${name}: ${b.classList.contains('enabled') ? 'on' : 'OFF'}`;
      });
    },
    // the visible list, by position: 4 per row, left to right
    items() {
      const l = latest(); if (!l) return 'no list response yet';
      return `page ${l.current}/${l.last} count ${l.count} filter ${JSON.stringify(activeFilter(l.options))} ` + l.list.map((i, n) => {
        const p = i.param || {}, o = (p.odiant || {}).exorcision_level;
        const a = p.arousal || {};
        return `${n}(r${Math.floor(n / 4) + 1}c${n % 4 + 1}):${(i.master || {}).id} copy${p.id} L${p.level ?? ''}${a.form_name ? ` ${a.form_name}${a.level ?? ''}` : ''}${o ? ` exo${o} ${augments(p.augment_skill_info).join('|')}` : ''}`;
      }).join('; ');
    },
    // put any text in the page for the page-text tool
    show(t) { this.hide(); const el = document.createElement('pre'); el.id = '__gbfOut'; el.textContent = `GBFCAP_BEGIN\n${t}\nGBFCAP_END`; document.body.appendChild(el); return { chars: t.length }; },
    hide() { const e = document.getElementById('__gbfOut'); if (e) e.remove(); },
    clear() { lists.length = 0; },
    reset() { lists.length = 0; for (const k of Object.keys(rows)) delete rows[k]; this.hide(); },
  };
  return 'installed';
})();
