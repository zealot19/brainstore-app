/* Listes déroulantes recherchables et recherche de clients existants.
   Le <select> natif reste dans le formulaire (valeur envoyée, validation, scripts
   existants) ; un bouton affiche la sélection et ouvre une liste filtrable. */
(function () {
  'use strict';
  const T = s => (window.BS && window.BS.T ? window.BS.T(s) : s);
  const esc = v => String(v == null ? '' : v).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const fold = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const VALUE = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value');
  const INDEX = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'selectedIndex');
  let current = null;

  function place(pop, anchor) {
    const r = anchor.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = document.documentElement.clientHeight;
    const width = Math.min(Math.max(r.width, 240), vw - 16);
    const below = vh - r.bottom - 12, above = r.top - 12, up = below < 220 && above > below;
    pop.style.width = width + 'px';
    pop.style.left = Math.max(8, Math.min(vw - width - 8, r.left)) + 'px';
    pop.style.maxHeight = Math.max(160, Math.min(360, up ? above : below)) + 'px';
    pop.style.top = up ? '' : (r.bottom + 4) + 'px';
    pop.style.bottom = up ? (vh - r.top + 4) + 'px' : '';
  }

  function close() {
    if (!current) return;
    const c = current; current = null;
    c.pop.remove();
    window.removeEventListener('scroll', c.follow, true);
    window.removeEventListener('resize', c.follow);
    document.removeEventListener('mousedown', c.outside, true);
    if (c.onClose) c.onClose();
  }

  /* ---------------- listes déroulantes ---------------- */
  function eligible(sel) {
    return !sel._ss && !sel.multiple && !(sel.size > 1) && !sel.closest('[data-no-search],.pop,.ss-pop');
  }

  function enhance(sel) {
    if (!eligible(sel)) return;
    sel._ss = true;
    const wrap = document.createElement('span');
    wrap.className = 'ss-wrap';
    if (sel.getAttribute('style')) wrap.setAttribute('style', sel.getAttribute('style'));
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = (sel.className || 'in') + ' ss-btn';
    btn.setAttribute('aria-haspopup', 'listbox');
    btn.setAttribute('aria-expanded', 'false');
    if (sel.getAttribute('aria-label')) btn.setAttribute('aria-label', sel.getAttribute('aria-label'));
    if (sel.id) {
      btn.id = sel.id + '-ss';
      document.querySelectorAll(`label[for="${CSS.escape(sel.id)}"]`).forEach(l => {
        if (!l.id) l.id = sel.id + '-label';
        btn.setAttribute('aria-labelledby', l.id + ' ' + btn.id);
      });
    }
    const text = document.createElement('span');
    text.className = 'ss-text';
    btn.appendChild(text);
    sel.parentNode.insertBefore(wrap, sel);
    wrap.appendChild(sel);
    wrap.appendChild(btn);
    sel.classList.add('ss-native');
    sel.tabIndex = -1;

    const sync = () => {
      const o = sel.options[sel.selectedIndex];
      text.textContent = o ? o.text : '';
      btn.disabled = sel.disabled;
      btn.title = o ? o.text : '';
      btn.classList.toggle('err', sel.classList.contains('err'));
    };
    // Scripts often set `select.value` without an event: keep the label in step.
    Object.defineProperty(sel, 'value', { configurable: true, get() { return VALUE.get.call(this); }, set(v) { VALUE.set.call(this, v); sync(); } });
    Object.defineProperty(sel, 'selectedIndex', { configurable: true, get() { return INDEX.get.call(this); }, set(v) { INDEX.set.call(this, v); sync(); } });
    new MutationObserver(sync).observe(sel, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['disabled', 'class', 'selected', 'label'] });
    sel.addEventListener('change', sync);
    sel.addEventListener('focus', () => btn.focus());
    sel.addEventListener('invalid', () => { btn.classList.add('err'); setTimeout(() => btn.focus(), 0); });
    if (sel.form) sel.form.addEventListener('reset', () => setTimeout(sync, 0));

    const choose = option => {
      if (!option || option.disabled) return;
      const changed = VALUE.get.call(sel) !== option.value;
      VALUE.set.call(sel, option.value);
      sync(); close(); btn.focus();
      if (changed) {
        btn.classList.remove('err');
        sel.dispatchEvent(new Event('input', { bubbles: true }));
        sel.dispatchEvent(new Event('change', { bubbles: true }));
      }
    };

    const openList = initial => {
      if (btn.disabled) return;
      close();
      const pop = document.createElement('div');
      pop.className = 'ss-pop';
      const listId = 'ss-list-' + Math.random().toString(36).slice(2);
      pop.innerHTML = `<input class="in ss-q" type="search" autocomplete="off" spellcheck="false" placeholder="${esc(T('Rechercher'))}" aria-label="${esc(T('Rechercher'))}" aria-controls="${listId}"><div class="ss-list" role="listbox" id="${listId}"></div>`;
      document.body.appendChild(pop);
      const q = pop.querySelector('.ss-q'), list = pop.querySelector('.ss-list');
      let shown = [], active = -1;
      const mark = i => {
        active = i;
        shown.forEach((el, k) => el.classList.toggle('on', k === i));
        if (shown[i]) { shown[i].scrollIntoView({ block: 'nearest' }); q.setAttribute('aria-activedescendant', shown[i].id); }
      };
      const render = () => {
        const terms = fold(q.value).split(/\s+/).filter(Boolean);
        const html = []; let group = null, n = 0;
        [...sel.options].forEach((o, i) => {
          const label = o.text, hay = fold(label + ' ' + (o.parentNode.label || ''));
          if (terms.length && !terms.every(t => hay.includes(t))) return;
          const g = o.parentNode.tagName === 'OPTGROUP' ? o.parentNode.label : null;
          if (g !== group) { group = g; if (g) html.push(`<div class="ss-group">${esc(g)}</div>`); }
          html.push(`<div class="ss-opt${o.disabled ? ' off' : ''}${i === sel.selectedIndex ? ' sel' : ''}" role="option" id="${listId}-${i}" data-i="${i}" aria-selected="${i === sel.selectedIndex}"${o.disabled ? ' aria-disabled="true"' : ''}>${esc(label) || '&nbsp;'}</div>`);
          n++;
        });
        list.innerHTML = n ? html.join('') : `<div class="ss-empty">${esc(T('Aucun résultat'))}</div>`;
        shown = [...list.querySelectorAll('.ss-opt')];
        const selected = shown.findIndex(el => el.classList.contains('sel'));
        mark(terms.length ? shown.findIndex(el => !el.classList.contains('off')) : selected);
      };
      const step = d => {
        if (!shown.length) return;
        let i = active;
        for (let k = 0; k < shown.length; k++) { i = (i + d + shown.length) % shown.length; if (!shown[i].classList.contains('off')) break; }
        mark(i);
      };
      q.addEventListener('input', render);
      q.addEventListener('keydown', e => {
        if (e.key === 'ArrowDown') { e.preventDefault(); step(1); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); step(-1); }
        else if (e.key === 'Enter') { e.preventDefault(); if (shown[active]) choose(sel.options[+shown[active].dataset.i]); }
        else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); btn.focus(); }
        else if (e.key === 'Tab') { close(); }
      });
      list.addEventListener('mousedown', e => e.preventDefault());
      list.addEventListener('click', e => { const el = e.target.closest('.ss-opt'); if (el && !el.classList.contains('off')) choose(sel.options[+el.dataset.i]); });
      const follow = () => { if (!btn.isConnected) close(); else place(pop, btn); };
      const outside = e => { if (!pop.contains(e.target) && !wrap.contains(e.target)) close(); };
      current = { pop, follow, outside, onClose: () => btn.setAttribute('aria-expanded', 'false') };
      btn.setAttribute('aria-expanded', 'true');
      window.addEventListener('scroll', follow, true);
      window.addEventListener('resize', follow);
      document.addEventListener('mousedown', outside, true);
      place(pop, btn);
      q.value = initial || '';
      render();
      q.focus();
    };

    btn.addEventListener('click', () => { if (current && current.pop.isConnected && btn.getAttribute('aria-expanded') === 'true') { close(); return; } openList(''); });
    btn.addEventListener('keydown', e => {
      if (['ArrowDown', 'ArrowUp', 'Enter', ' '].includes(e.key)) { e.preventDefault(); openList(''); }
      else if (e.key.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); openList(e.key); }
    });
    sync();
  }

  /* ---------------- recherche de clients existants ---------------- */
  // <input data-client-search="URL" data-client-fill='{"name":"champ",...}'> : une recherche part
  // pendant la saisie ; choisir un client remplit les champs indiqués du formulaire.
  function clientSearch(input) {
    if (input._cs) return;
    input._cs = true;
    input.setAttribute('autocomplete', 'off');
    let fill = {};
    try { fill = JSON.parse(input.dataset.clientFill || '{}'); } catch (_) { /* champ seul */ }
    let timer = null, version = 0, rows = [], active = -1, quiet = false, pop = null;
    const form = input.form;
    const hide = () => { if (current && current.pop === pop) close(); pop = null; };
    const apply = row => {
      quiet = true;
      Object.entries(fill).forEach(([key, name]) => {
        const field = form && form.elements.namedItem(name);
        if (!field || row[key] == null || row[key] === '') return;
        field.value = row[key];
        field.dispatchEvent(new Event('input', { bubbles: true }));
        field.dispatchEvent(new Event('change', { bubbles: true }));
      });
      quiet = false;
      hide();
      input.focus();
    };
    const show = () => {
      if (!input.isConnected || document.activeElement !== input) return;
      if (!pop || !pop.isConnected) {
        close();
        pop = document.createElement('div');
        pop.className = 'ss-pop cs-pop';
        pop.innerHTML = '<div class="ss-list" role="listbox"></div>';
        document.body.appendChild(pop);
        const list = pop.querySelector('.ss-list');
        list.addEventListener('mousedown', e => e.preventDefault());
        list.addEventListener('click', e => { const el = e.target.closest('.ss-opt'); if (el) apply(rows[+el.dataset.i]); });
        const follow = () => { if (!input.isConnected) close(); else place(pop, input); };
        const outside = e => { if (pop && !pop.contains(e.target) && e.target !== input) hide(); };
        current = { pop, follow, outside };
        window.addEventListener('scroll', follow, true);
        window.addEventListener('resize', follow);
        document.addEventListener('mousedown', outside, true);
      }
      place(pop, input);
      const list = pop.querySelector('.ss-list');
      list.innerHTML = rows.length ? rows.map((r, i) => {
        const meta = [r.phone, r.code, r.points != null ? T('{n} point(s)').replace('{n}', r.points) : '', r.gift ? T('Cadeau disponible') : ''].filter(Boolean).join(' · ');
        return `<div class="ss-opt cs-opt" role="option" data-i="${i}"><b>${esc(r.name)}</b><span>${esc(meta)}</span></div>`;
      }).join('') : `<div class="ss-empty">${esc(T('Aucun client trouvé'))}</div>`;
      active = -1;
    };
    const mark = i => {
      if (!pop) return;
      const items = [...pop.querySelectorAll('.ss-opt')];
      active = items.length ? (i + items.length) % items.length : -1;
      items.forEach((el, k) => el.classList.toggle('on', k === active));
      if (items[active]) items[active].scrollIntoView({ block: 'nearest' });
    };
    const search = async () => {
      const q = input.value.trim(), mine = ++version;
      if (q.replace(/\s/g, '').length < 2) { rows = []; hide(); return; }
      try {
        const r = await fetch(input.dataset.clientSearch + '?q=' + encodeURIComponent(q), { headers: { 'X-Requested-With': 'fetch' } });
        if (!r.ok) throw new Error('search');
        const data = await r.json();
        if (mine !== version) return;
        rows = data.results || [];
        show();
      } catch (_) { if (mine === version) hide(); }
    };
    input.addEventListener('input', () => { if (quiet) return; clearTimeout(timer); timer = setTimeout(search, 250); });
    input.addEventListener('keydown', e => {
      if (!pop || !pop.isConnected) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(active + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark(active - 1); }
      else if (e.key === 'Enter' && active >= 0) { e.preventDefault(); apply(rows[active]); }
      else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); hide(); }
    });
    input.addEventListener('blur', () => setTimeout(() => { if (document.activeElement !== input) hide(); }, 150));
  }

  function scan(root) {
    if (root.nodeType !== 1) return;
    if (root.tagName === 'SELECT') enhance(root); else root.querySelectorAll('select').forEach(enhance);
    if (root.matches('input[data-client-search]')) clientSearch(root); else root.querySelectorAll('input[data-client-search]').forEach(clientSearch);
  }
  scan(document.body);
  new MutationObserver(records => records.forEach(r => r.addedNodes.forEach(scan))).observe(document.body, { childList: true, subtree: true });
})();
