// gbf-capture page script. Paste the whole file once per page load into the game tab (page JavaScript tool).
// It only observes responses the game already requested. It sends nothing, edits nothing, and never keeps request URLs.
// Then call: __gbf.status(), __gbf.page(n), __gbf.save('inv'), __gbf.out('weapons'), __gbf.clear().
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
        decks.push({ weapons: p.weapons, summons: p.summons, sub_summons: p.sub_summons, param: p.param, damage_info: p.damage_info });
        if (decks.length > 5) decks.shift();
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
    hide() { const e = document.getElementById('__gbfOut'); if (e) e.remove(); },
    clear() { lists.length = 0; },
    reset() { lists.length = 0; for (const k of Object.keys(rows)) delete rows[k]; this.hide(); },
  };
  return 'installed';
})();
