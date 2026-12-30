// Chat window. Uses the AI backend when data-api is set, and built-in answers otherwise or if the AI is unreachable.
(() => {
  const me = document.currentScript, root = me.dataset.root;
  const el = (tag, props, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
  const history = [];
  let topics, busy = false, opener;

  const log = el('div', { className: 'chat-log' });
  log.setAttribute('role', 'log');
  const box = el('input', { id: 'chat-box', maxLength: 500, autocomplete: 'off', placeholder: 'Type your question' });
  box.setAttribute('aria-label', 'Your question');
  const send = el('button', { className: 'btn small', textContent: 'Send' });
  const form = el('form', {}, box, send);
  const close = el('button', { type: 'button', className: 'chat-x', textContent: 'Close' });
  const panel = el('section', { className: 'chat', hidden: true },
    el('div', { className: 'chat-top' }, el('div', {}, el('strong', { textContent: 'Heartland assistant' }), el('span', { textContent: 'Automated, not Lindy' })), close),
    log, form, el('p', { className: 'chat-note', textContent: "Please don't share private health details here." }));
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', 'Chat assistant');

  const href = u => /^(https?:|tel:|mailto:)/.test(u) ? u : root + u;
  function say(who, text, link) {
    const m = el('div', { className: 'msg ' + who }, el('p', { textContent: text }));
    if (link) m.append(el('a', { textContent: link[0], href: href(link[1]) }));
    log.append(m);
    log.scrollTop = log.scrollHeight;
    return m;
  }

  function builtIn(q) {
    const t = ' ' + q.toLowerCase().replace(/\u2019/g, "'").replace(/[^a-z0-9$' -]/g, ' ').replace(/\s+/g, ' ') + ' ';
    const has = w => w === '$' ? t.includes('$') : t.includes(' ' + w + ' ');
    let best, top = 0;
    for (const x of topics) {
      const score = x.words.filter(has).reduce((n, w) => n + (w.includes(' ') ? 3 : 2), 0);
      if (score && (x.id === 'urgent' || x.id === 'caution')) return x;
      if (score > top) { top = score; best = x; }
    }
    if (best) return best;
    if (/ (hi|hello|hey|thanks|thank you) /.test(t)) return { a: 'Hello! Ask me about rates, hours, booking, or what to expect.' };
    return { a: "I'm not sure about that one. Lindy can help by phone at (913) 703-3707.", link: ['Contact page', 'contact/'] };
  }

  async function ask(q) {
    if (busy || !(q = q.trim())) return;
    busy = true;
    log.querySelector('.chips')?.remove();
    say('you', q);
    history.push({ role: 'user', content: q });
    const x = builtIn(q);
    let text = x.a, link = x.link;
    if (me.dataset.api && x.id !== 'urgent') {
      const wait = say('bot', 'Typing\u2026');
      try {
        const r = await fetch(me.dataset.api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: history.slice(-11) }), signal: AbortSignal.timeout(30000) });
        const d = await r.json();
        if (r.ok && d.reply) text = d.reply;
      } catch { /* keep the built-in answer */ }
      wait.remove();
    }
    history.push({ role: 'assistant', content: text });
    say('bot', text, link);
    busy = false;
  }

  async function open(e) {
    opener = e.currentTarget;
    panel.hidden = false;
    document.documentElement.classList.add('chatting');
    box.focus();
    if (topics) return;
    try { topics = await (await fetch(root + 'chat-data.json')).json(); } catch { topics = []; }
    say('bot', 'Hi! I can answer questions about rates, hours, booking, and what to expect.');
    log.append(el('div', { className: 'chips' }, ...topics.filter(t => t.chip).map(t => el('button', { type: 'button', textContent: t.chip, onclick: () => ask(t.chip) }))));
  }
  function shut() { panel.hidden = true; document.documentElement.classList.remove('chatting'); opener?.focus(); }

  form.addEventListener('submit', e => { e.preventDefault(); if (busy || !topics) return; const q = box.value; box.value = ''; ask(q); });
  close.onclick = shut;
  panel.addEventListener('keydown', e => { if (e.key === 'Escape') shut(); });
  document.body.append(el('button', { type: 'button', className: 'chat-open', textContent: 'Ask a question', onclick: open }), panel);
  document.querySelector('.bar a')?.after(el('button', { type: 'button', textContent: 'Chat', onclick: open }));
})();
