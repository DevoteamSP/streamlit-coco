// Ask CoCo, part "diagrams": a finished ```mermaid block in an answer is drawn as a diagram. The renderer (coco.js) leaves a placeholder that keeps
// the source (`.ag-dg > pre > code`); this part fills it after every paint. A block still being written is never a placeholder, so a half-written
// diagram is never drawn. Mermaid is the string COCO_MERMAID appended to the script by streamlit_coco.assets (MIT, no request leaves the browser);
// it is run only when the first diagram appears. Mermaid's strict security level: no script and no HTML from the text runs. Each drawn
// diagram is kept by its source and its look, so a repaint inserts it again without drawing it again. A diagram that fails shows its code and the error.
part('diagrams', (C) => {
  const { esc, ic, L, E } = C.h;
  const S = C.state('diagrams');   // code: {source: true} when the block shows its code (the switch)
  S.code ||= {};
  const drawn = new Map();         // look + source -> {svg} | {error}
  const pending = new Map();       // look + source -> the drawing in progress
  let engine = null, queue = Promise.resolve(), n = 0, applied = '';

  // ---- Mermaid, run once, on the first diagram. It leaves `mermaid` on the page's global: it is taken and the page's own is put back.
  const load = () => (engine ||= new Promise((ok, no) => {
    try {
      if (typeof COCO_MERMAID !== 'string') throw new Error(L('diagram.unavailable'));
      const g = globalThis, had = Object.getOwnPropertyDescriptor(g, 'mermaid');
      (0, g.eval)(COCO_MERMAID.replace(/^"use strict";/, ''));   // in the page's global scope, not strict: the bundle declares its own namespace with `var`, which strict code keeps to itself
      const m = g.mermaid;
      if (had) Object.defineProperty(g, 'mermaid', had); else delete g.mermaid;
      delete g.__esbuild_esm_mermaid_nm;
      if (!m || typeof m.render !== 'function') throw new Error(L('diagram.unavailable'));
      ok(m);
    } catch (e) { engine = null; no(e); }
  }));

  // ---- the window's own look, read from the colours it shows, so a host theme and a dark mode are followed
  const colour = (x, name) => {
    const doc = x.root.ownerDocument, el = doc.createElement('span');
    el.style.color = `var(${name})`; x.root.appendChild(el);
    const c = doc.defaultView.getComputedStyle(el).color; el.remove();
    return c;
  };
  const rgbOf = (c) => (String(c).match(/[\d.]+/g) || []).slice(0, 3).map(Number);
  const mix = (a, b, t) => { const p = rgbOf(a), q = rgbOf(b); return p.length < 3 || q.length < 3 ? a : `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * t)).join(', ')})`; };
  const look = (x) => {
    const L3 = { ink: colour(x, '--ink'), ink2: colour(x, '--ink-2'), ink3: colour(x, '--ink-3'), surface: colour(x, '--surface'), line: colour(x, '--line') };
    const rgb = rgbOf(L3.surface);
    const dark = rgb.length >= 3 && (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255 < 0.5;   // the window is dark when its surface is
    const font = x.root.ownerDocument.defaultView.getComputedStyle(x.root).fontFamily;
    return { ...L3, dark, font, node: mix(L3.surface, L3.ink, 0.07), node2: mix(L3.surface, L3.ink, 0.13), sig: [...Object.values(L3), dark, font].join('|') };
  };
  const configure = (m, lk) => {
    if (applied === lk.sig) return;
    m.initialize({
      startOnLoad: false, securityLevel: 'strict', suppressErrorRendering: true, theme: 'base', fontFamily: lk.font,
      themeVariables: { darkMode: lk.dark, background: lk.surface, fontFamily: lk.font, primaryColor: lk.node, primaryTextColor: lk.ink, primaryBorderColor: lk.ink3, lineColor: lk.ink2, textColor: lk.ink, secondaryColor: lk.node2, tertiaryColor: lk.surface },
    });
    applied = lk.sig;
  };

  // ---- drawing: one at a time (Mermaid's configuration is global), kept by look + source
  const keyOf = (src, lk) => `${lk.sig}\u0000${src}`;
  const draw = (src, lk) => {
    const key = keyOf(src, lk);
    if (pending.has(key)) return pending.get(key);
    const job = queue.then(async () => {
      const id = `coco-dg-${++n}`;
      try {
        const m = await load();
        configure(m, lk);
        const { svg } = await m.render(id, src);
        return { svg };
      } catch (e) {
        const doc = globalThis.document;
        doc && ['', 'd', 'i'].forEach((p) => doc.getElementById(`${p}${id}`)?.remove());   // what a failed drawing left in the page
        return { error: String((e && e.message) || e).split('\n').filter((l) => l.trim() && !/^[-\s^]+$/.test(l)).join(' ').replace(/\s+/g, ' ').slice(0, 300) };
      }
    }).then((r) => {
      drawn.set(key, r); pending.delete(key);
      if (drawn.size > 80) drawn.delete(drawn.keys().next().value);
      return r;
    });
    queue = job.catch(() => {});
    pending.set(key, job);
    return job;
  };

  // ---- the block: a header (what it is, Diagram / Code, Copy) and the diagram or the code
  const fill = (block, x) => {
    const src = block._src, lk = block._lk, got = drawn.get(keyOf(src, lk));
    const failed = got && got.error != null;
    const asCode = failed || !!S.code[src];
    const switcher = failed ? '' : `<span class="ag-seg" role="group" aria-label="${E('diagram.switch')}">`
      + [['diagram', 'diagram.view_diagram'], ['code', 'diagram.view_code']].map(([v, key]) => `<button type="button" data-a="dg-view" data-v="${v}" aria-pressed="${(v === 'code') === asCode}">${E(key)}</button>`).join('') + '</span>';
    const head = `<div class="ag-cb"><span class="cap">${esc(L('diagram.label').toUpperCase())}</span><span class="ag-ta">${switcher}`
      + `<button type="button" class="ag-ib" data-a="dg-copy" aria-label="${E('diagram.copy')}">${ic('copy', 'i s')}</button></span></div>`;
    const note = failed ? `<p class="ag-dgn" role="status">${E('diagram.failed', { error: got.error })}</p>` : '';
    const body = asCode ? `${note}<pre><code>${esc(src)}</code></pre>`
      : got ? `<div class="ag-dgv" role="img" aria-label="${E('diagram.label')}">${got.svg}</div>`
        : `<p class="ag-dgn" role="status">${E('diagram.drawing')}</p>`;
    block.innerHTML = head + body;
    block.classList.toggle('ag-dgf', failed);
    if (!got) draw(src, lk).then(() => { if (block.isConnected && block._lk === lk && block._src === src) fill(block, x); });
  };

  // ---- after every paint: a fresh placeholder is filled (from the kept drawing when there is one); a changed look is drawn again
  C.after.push((view, x) => {
    const blocks = [...x.root.querySelectorAll('.ag-dg')];
    if (!blocks.length) return;
    const lk = look(x);
    blocks.forEach((block) => {
      if (block._src == null) block._src = (block.querySelector('pre code') || { textContent: '' }).textContent;
      if (block._lk && block._lk.sig === lk.sig) return;
      block._lk = lk;
      fill(block, x);
    });
  });

  const blockOf = (t) => t.closest('.ag-dg');
  C.on('dg-view', (t, x) => {
    const block = blockOf(t);
    if (!block) return true;
    if (t.dataset.v === 'code') S.code[block._src] = true; else delete S.code[block._src];
    fill(block, x);
    block.querySelector(`[data-v="${t.dataset.v}"]`)?.focus({ preventScroll: true });
    return true;
  });
  C.on('dg-copy', (t, x) => { const block = blockOf(t); if (block) x.copy(block._src, t); return true; });
});
