(() => {
  'use strict';
  const root = document.getElementById('nl-mockup'), data = window.NGOI_LOI_DATA;
  if (!root || !data) return;
  const STORAGE_KEY = 'ngoi-loi-prototype-v1';
  const device = root.querySelector('#nl-device'), body = root.querySelector('#nl-body'), overlay = root.querySelector('#nl-overlay'), nav = root.querySelector('#nl-chapter-nav');
  const icon = name => `<i data-lucide="${name}" aria-hidden="true"></i>`;
  const esc = value => String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const norm = (value, fold = true) => { const s = String(value).toLocaleLowerCase('vi').normalize('NFC'); return fold ? s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd') : s; };
  const words = (value, fold = true) => norm(value, fold).match(/[\p{L}\p{N}]+/gu) || [];
  const bookToken = value => norm(value).replace(/[^\p{L}\p{N}]/gu, '');
  const all = data.chapters.flatMap(c => c.verses.map(v => ({ ...v, bookId: c.bookId, bookName: c.bookName, chapter: c.chapter })));
  const settingsVerse = all[Math.floor(Math.random() * all.length)];
  const feedbackDraft = { type: 'idea', message: '', email: '' };
  const feedbackTypes = { idea: 'Góp ý cải tiến', bug: 'Báo lỗi', content: 'Nội dung Kinh Thánh' };
  const key = verse => `${verse.bookId}:${verse.chapter}:${verse.number}`;
  const savedDefault = [all.find(v => v.bookId === 'source-book-019' && v.number === 1), all.find(v => v.bookId === 'source-book-043' && v.number === 1)].filter(Boolean).map(key);
  let restored = {}, initialReadError = false;
  try { restored = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') || {}; } catch { initialReadError = true; }
  const state = { tab: 'reader', bookId: 'source-book-001', chapter: 1, verse: 1, readerOffset: null, focusedVerse: null, searchScroll: 0, font: 20, theme: 'system', query: '', fold: true, saved: [...savedDefault], hintDismissed: false, ...restored };
  if (!Array.isArray(state.saved)) state.saved = [...savedDefault];
  state.saved = [...new Set(state.saved.filter(k => typeof k === 'string' && all.some(v => key(v) === k)))];
  state.font = Math.max(16, Math.min(40, Number(state.font) || 20));
  if (!['light', 'dark', 'system'].includes(state.theme)) state.theme = 'system';
  if (!data.chapters.some(c => c.bookId === state.bookId && c.chapter === state.chapter)) Object.assign(state, { bookId: 'source-book-001', chapter: 1, verse: 1, readerOffset: null });
  state.query = typeof state.query === 'string' ? state.query : ''; state.tab = 'reader';
  let picker = { step: 0, bookId: state.bookId, chapter: state.chapter, filter: '' }, toastTimer, returnFocus = null, pendingWrite = null, quietErrorDismissed = false;
  const storageAlert = document.createElement('div');
  storageAlert.id = 'nl-storage-alert'; storageAlert.className = 'nl-storage-alert'; storageAlert.setAttribute('role', 'alert'); storageAlert.hidden = true; device.appendChild(storageAlert);
  const current = () => data.chapters.find(c => c.bookId === state.bookId && c.chapter === state.chapter) || data.chapters[0];
  const refreshIcons = () => { if (globalThis.lucide) lucide.createIcons({ attrs: { 'stroke-width': 1.6 } }); };
  const applyTheme = () => { device.dataset.theme = state.theme; device.style.setProperty('--nl-font', `${state.font}px`); };
  function applyHostState(saved) {
    if (!saved) return; const m = saved.modelContent || {}, p = saved.privateContent || {};
    if (['light', 'dark', 'system'].includes(m.theme)) state.theme = m.theme;
    if (Number(m.font) >= 16 && Number(m.font) <= 40) state.font = Number(m.font);
    if (data.chapters.some(c => c.bookId === p.bookId && c.chapter === p.chapter)) Object.assign(state, { bookId: p.bookId, chapter: p.chapter, verse: Number(p.verse) || 1 });
  }
  applyHostState(window.openai?.widgetState);
  function notifyHost() { if (window.openai?.setWidgetState) window.openai.setWidgetState({ modelContent: { screen: state.tab, theme: state.theme, font: state.font }, privateContent: { bookId: state.bookId, chapter: state.chapter, verse: state.verse } }).catch(() => {}); }
  function snapshot(c) { return { tab: c.tab, bookId: c.bookId, chapter: c.chapter, verse: c.verse, readerOffset: c.readerOffset, focusedVerse: c.focusedVerse, searchScroll: c.searchScroll, font: c.font, theme: c.theme, query: '', fold: c.fold, saved: [...c.saved], hintDismissed: Boolean(c.hintDismissed) }; }
  function mountStorageAlert() {
    const activeSheet = !overlay.hidden && overlay.querySelector('.nl-sheet');
    if (activeSheet) { const footer = [...activeSheet.children].findLast(el => el.matches('.nl-primary,.nl-confirm-actions')); if (footer) activeSheet.insertBefore(storageAlert, footer); else activeSheet.appendChild(storageAlert); }
    else if (storageAlert.parentElement !== device) device.appendChild(storageAlert);
  }
  function showStorageError(message) {
    clearTimeout(toastTimer); root.querySelector('#nl-toast').hidden = true;
    storageAlert.innerHTML = `<p>${esc(message)}</p><div class="nl-storage-alert-actions"><button type="button" class="nl-secondary" data-action="retry-save">Thử lại</button><button type="button" class="nl-secondary" data-action="dismiss-save-error">Đóng thông báo</button></div>`;
    storageAlert.hidden = false; mountStorageAlert();
  }
  function clearStorageError() { storageAlert.hidden = true; storageAlert.innerHTML = ''; }
  function writeSnapshot(candidate) { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(snapshot(candidate))); return { ok: true }; } catch (error) { return { ok: false, error }; } }
  function persist({ quiet = true } = {}) {
    if (pendingWrite?.kind === 'transaction') return false;
    if (!writeSnapshot(state).ok) { pendingWrite = { kind: 'passive' }; if (!quiet || !quietErrorDismissed) showStorageError('Chưa lưu được vị trí đọc hoặc cài đặt. Bạn vẫn có thể đọc trong phiên này; hãy thử lưu lại.'); return false; }
    pendingWrite = null; quietErrorDismissed = false; clearStorageError(); notifyHost(); return true;
  }
  function commitPatch(patch, options = {}) {
    if (!writeSnapshot({ ...state, ...patch }).ok) { pendingWrite = { kind: 'transaction', patch, options }; quietErrorDismissed = false; showStorageError(options.failure || 'Chưa lưu được thay đổi. Dữ liệu đã lưu trước đó vẫn được giữ lại.'); return false; }
    Object.assign(state, patch); pendingWrite = null; quietErrorDismissed = false; clearStorageError(); notifyHost(); options.onSuccess?.(); if (options.success) toast(options.success); return true;
  }
  function retrySave() { const pending = pendingWrite; if (!pending) return; if (pending.kind === 'transaction') commitPatch(pending.patch, pending.options); else if (persist({ quiet: false })) toast('Đã lưu lại vị trí đọc và cài đặt'); }
  function toast(message) { const el = root.querySelector('#nl-toast'); el.textContent = message; el.hidden = false; clearTimeout(toastTimer); toastTimer = setTimeout(() => { el.hidden = true; }, 3100); }
  function setBackgroundInert(value) { for (const el of [body, nav, root.querySelector('.nl-header'), root.querySelector('.nl-bottom-nav')]) if (el) el.inert = value; }
  function closeSheet({ restoreFocus = true } = {}) {
    if (storageAlert.parentElement !== device) device.appendChild(storageAlert);
    overlay.hidden = true; overlay.innerHTML = ''; setBackgroundInert(false);
    if (restoreFocus && returnFocus?.isConnected) returnFocus.focus({ preventScroll: true });
    returnFocus = null; if (!storageAlert.hidden) mountStorageAlert();
  }
  function sheet(title, content, type = 'generic', extra = '') {
    if (overlay.hidden) returnFocus = document.activeElement;
    if (storageAlert.parentElement !== device) device.appendChild(storageAlert);
    overlay.hidden = false;
    overlay.innerHTML = `<section class="nl-sheet" role="dialog" aria-modal="true" aria-labelledby="nl-sheet-title" data-sheet-type="${esc(type)}"><div class="nl-sheet-handle"></div><div class="nl-sheet-heading"><h2 id="nl-sheet-title">${esc(title)}</h2><button type="button" class="nl-icon-button" data-action="close" aria-label="Đóng">${icon('x')}</button></div>${extra}${content}</section>`;
    mountStorageAlert(); refreshIcons(); overlay.querySelector('button')?.focus({ preventScroll: true }); setBackgroundInert(true);
  }
  function rememberReading() {
    const sc = body.querySelector('#nl-reader-scroll'); if (!sc) return; const top = sc.getBoundingClientRect().top;
    const anchor = [...sc.querySelectorAll('[data-verse-id]')].find(v => v.getBoundingClientRect().bottom > top + 8);
    if (anchor) { state.verse = Number(anchor.dataset.verseId); state.readerOffset = anchor.getBoundingClientRect().top - top; }
  }
  function rememberScreen() { rememberReading(); const sc = body.querySelector('#nl-search-results'); if (sc) state.searchScroll = sc.scrollTop; }
  function openVerse(number) {
    const c = current(), v = c.verses.find(v => v.number === number); if (!v) return;
    rememberReading(); state.focusedVerse = number; const has = state.saved.includes(key({ ...v, ...c }));
    sheet(`${c.bookName} ${c.chapter}:${number}`, `<div class="nl-scroll"><p class="nl-selected-verse">${esc(v.text)}</p></div><button type="button" class="nl-primary" data-action="toggle-save" data-number="${number}">${icon(has ? 'bookmark-minus' : 'bookmark-plus')}${has ? 'Bỏ dấu trang' : 'Lưu dấu trang'}</button>`, 'verse');
  }
  function showVerseActions() {
    const c = current(); rememberReading();
    sheet('Chọn câu để lưu', `<p class="nl-sheet-sub">${esc(c.bookName)} ${c.chapter}. Chọn số câu để xem nội dung và lưu dấu trang.</p><div class="nl-scroll"><div class="nl-number-grid">${c.verses.map(v => `<button type="button" class="nl-number-button" data-action="pick-save-verse" data-number="${v.number}" aria-label="Chọn câu ${v.number}">${v.number}</button>`).join('')}</div></div>`, 'verse-actions');
  }
  function verseContent(c, v) {
    const section = (c.sections || []).find(s => s.withinVerse === v.number && s.placement === 'after_first_sentence'), stop = v.text.indexOf('.') + 1;
    if (!section || !stop) return `<span class="nl-verse-text">${esc(v.text)}</span>`;
    return `<span class="nl-verse-text">${esc(v.text.slice(0, stop))}</span><span class="nl-section-break nl-inline-section">${esc(section.title)}</span><span class="nl-verse-text">${esc(v.text.slice(stop))}</span>`;
  }
  function renderReader() {
    const c = current(); body.classList.add('nl-reading-body');
    body.innerHTML = `<div class="nl-reader-tools"><button type="button" class="nl-location" data-action="picker" aria-label="Chọn sách, chương và câu">${esc(c.bookName)} ${c.chapter}${icon('chevron-down')}</button><div class="nl-verse-toolbar"><button type="button" class="nl-icon-button nl-save-entry" data-action="verse-actions" aria-label="Lưu câu">${icon('bookmark-plus')}<span>Lưu câu</span></button><button type="button" class="nl-aa" data-action="appearance" aria-label="Tùy chỉnh hiển thị">Aa</button></div></div><div class="nl-scroll" id="nl-reader-scroll"><article class="nl-reader"><h1 class="nl-chapter-title">${esc(c.title)}</h1>${!state.hintDismissed ? `<p class="nl-reading-hint">${icon('bookmark')}<span>Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”.</span><button type="button" class="nl-icon-button" data-action="dismiss-reading-hint" aria-label="Ẩn hướng dẫn lưu câu">${icon('x')}</button></p>` : ''}${c.verses.map(v => `${(c.sections || []).filter(s => s.beforeVerse === v.number).map(s => `<h2 class="nl-section-break">${esc(s.title)}</h2>`).join('')}<p class="nl-verse${state.focusedVerse === v.number && state.focusedVerse !== 1 ? ' nl-highlighted' : ''}" data-action="verse" data-number="${v.number}" data-verse-id="${v.number}"><span class="nl-verse-number">${v.number}</span>${verseContent(c, v)}${state.saved.includes(key({ ...v, ...c })) ? '<span class="nl-verse-saved" aria-label="Đã lưu"></span>' : ''}</p>`).join('')}</article></div>`;
    nav.hidden = false;
    const b = data.books.find(b => b.id === state.bookId), first = b === data.books[0] && state.chapter === 1, last = b === data.books.at(-1) && state.chapter === b.chapters;
    nav.innerHTML = `<button type="button" data-action="previous" ${first ? 'disabled' : ''}>${icon('arrow-left')} Chương trước</button><span class="nl-chapter-small">Chương ${c.chapter}</span><button type="button" data-action="next" ${last ? 'disabled' : ''}>Chương sau ${icon('arrow-right')}</button>`;
    requestAnimationFrame(() => {
      const sc = body.querySelector('#nl-reader-scroll'), anchor = body.querySelector(`[data-verse-id="${state.verse}"]`);
      if (sc && anchor) { if (Number.isFinite(state.readerOffset)) sc.scrollTop += anchor.getBoundingClientRect().top - sc.getBoundingClientRect().top - state.readerOffset; else if (state.verse > 1) anchor.scrollIntoView({ block: 'center', behavior: 'instant' }); }
      sc?.addEventListener('scroll', () => { rememberReading(); clearTimeout(sc._saveTimer); sc._saveTimer = setTimeout(() => persist({ quiet: true }), 400); }, { passive: true });
    });
  }
  const sampleAliases = { 'source-book-001': ['stk', 'sangthe', 'genesis', 'gen'], 'source-book-019': ['tt', 'thi', 'thithien', 'ps', 'psalm', 'psalms'], 'source-book-043': ['gi', 'giang', 'john', 'jn'] };
  function lookupBooks(value) {
    const token = bookToken(value), exact = data.books.filter(b => bookToken(b.name) === token); if (exact.length) return exact;
    const aliases = data.books.filter(b => (sampleAliases[b.id] || []).some(alias => bookToken(alias) === token)); if (aliases.length) return aliases;
    if (token.length === 1) return data.books.filter(b => bookToken(b.name).startsWith(token));
    return [];
  }
  function highlightedText(text) {
    if (state.tab !== 'search' || state.query.includes(':')) return esc(text);
    const matched = new Set(words(state.query, state.fold));
    return String(text).split(/([\p{L}\p{N}]+)/gu).map(part => matched.has(norm(part, state.fold)) && /[\p{L}\p{N}]/u.test(part) ? `<mark class="nl-highlight">${esc(part)}</mark>` : esc(part)).join('');
  }
  function resultMarkup(v) { return `<button type="button" class="nl-result" data-action="open-result" data-key="${key(v)}"><span class="nl-result-top"><span class="nl-ref">${esc(v.bookName)} ${v.chapter}:${v.number}</span>${icon('chevron-right')}</span><p class="nl-result-text">${highlightedText(v.text)}</p></button>`; }
  function getSearch() {
    const q = state.query.trim(); if (!q) return { kind: 'start', results: [] };
    const ref = q.match(/^(.+?)\s*(\d+)\s*:\s*(\d+)\s*$/);
    if (ref) {
      const books = lookupBooks(ref[1]), n = Number(ref[2]), v = Number(ref[3]);
      if (!books.length) return { kind: 'invalid', message: 'Chưa nhận ra tên sách. Hãy dùng tên đầy đủ hoặc tên viết tắt như STK, TT, Gi.', results: [] };
      if (n < 1 || v < 1) return { kind: 'invalid', message: 'Địa chỉ không hợp lệ. Số chương và số câu phải bắt đầu từ 1.', results: [] };
      if (books.length > 1) return { kind: 'ambiguous', books, chapterNumber: n, verseNumber: v, results: [] };
      if (n > books[0].chapters) return { kind: 'invalid', message: 'Địa chỉ không hợp lệ. Hãy kiểm tra chương và câu.', results: [] };
      const c = data.chapters.find(c => c.bookId === books[0].id && c.chapter === n); if (!c) return { kind: 'sample', results: [] };
      const verse = c.verses.find(x => x.number === v);
      if (!verse) return { kind: 'invalid', message: `${books[0].name} ${n} không có câu ${v}. Hãy kiểm tra địa chỉ.`, results: [] };
      return { kind: 'results', results: [{ ...verse, bookId: c.bookId, bookName: c.bookName, chapter: c.chapter }] };
    }
    if (q.includes(':')) return { kind: 'invalid', message: 'Hãy nhập theo dạng Tên sách chương:câu, ví dụ STK 1:1.', results: [] };
    const tokens = words(q, state.fold); if (!tokens.length) return { kind: 'empty', results: [] };
    const results = all.filter(v => { const values = new Set(words(v.text, state.fold)); return tokens.every(t => values.has(t)); });
    return { kind: results.length ? 'results' : 'empty', results };
  }
  function renderSearch() {
    body.classList.remove('nl-reading-body'); nav.hidden = true;
    body.innerHTML = `<div class="nl-page-head"><h1 class="nl-page-title">Tìm kiếm</h1><p class="nl-page-sub">Tìm bằng địa chỉ hoặc những từ bạn nhớ.</p><div class="nl-search-box">${icon('search')}<input id="nl-query" type="search" value="${esc(state.query)}" placeholder="Ví dụ: STK 1:1 hoặc ban đầu" aria-label="Tìm địa chỉ hoặc từ khóa" autocomplete="off"><button type="button" class="nl-icon-button" data-action="clear-search" aria-label="Xóa tìm kiếm" ${state.query ? '' : 'hidden'}>${icon('x')}</button></div><div class="nl-search-option"><label class="nl-check"><input type="checkbox" id="nl-fold" ${state.fold ? 'checked' : ''}>Tìm không dấu</label><span>Tiếng Việt</span></div></div><div id="nl-search-results" class="nl-scroll" aria-live="polite"></div>`;
    renderSearchResults(true); body.querySelector('#nl-search-results').addEventListener('scroll', e => { state.searchScroll = e.target.scrollTop; }, { passive: true });
  }
  function renderSearchResults(restore = false) {
    const s = getSearch(), el = body.querySelector('#nl-search-results'); if (!el) return;
    const clear = body.querySelector('[data-action="clear-search"]'); if (clear) clear.hidden = !state.query;
    if (s.kind === 'start') el.innerHTML = `<div class="nl-result-summary">GỢI Ý TÌM KIẾM</div><div class="nl-suggested"><button type="button" data-action="suggest" data-query="ban dau">ban dau</button><button type="button" data-action="suggest" data-query="TT 23:1">TT 23:1</button><button type="button" data-action="suggest" data-query="Giăng 1:1">Giăng 1:1</button></div><div class="nl-empty"><span class="nl-empty-icon">${icon('search')}</span><h3>Một câu bạn đang tìm</h3><p>Nhập địa chỉ như “STK 1:1” hoặc vài từ bạn nhớ.</p></div>`;
    else if (s.kind === 'results') el.innerHTML = `<div class="nl-result-summary">${s.results.length} kết quả · Tiếng Việt · Bản nội dung đang thẩm định</div><div class="nl-results">${s.results.map(resultMarkup).join('')}</div>`;
    else if (s.kind === 'ambiguous') el.innerHTML = `<div class="nl-results"><p class="nl-page-sub">Tên viết tắt này có thể chỉ nhiều sách. Bạn muốn mở sách nào?</p>${s.books.map(b => `<button type="button" class="nl-book-row" data-action="resolve-reference" data-book="${b.id}" data-chapter="${s.chapterNumber}" data-number="${s.verseNumber}"><span>${esc(b.name)}</span>${icon('chevron-right')}</button>`).join('')}</div>`;
    else {
      const title = s.kind === 'invalid' ? 'Kiểm tra địa chỉ' : s.kind === 'sample' ? 'Đoạn ngoài bản mẫu' : 'Chưa tìm thấy câu phù hợp';
      const message = s.message || (s.kind === 'sample' ? 'Bản mẫu minh họa Sáng Thế Ký 1–2, Thi Thiên 23 và Giăng 1.' : state.fold ? 'Thử đổi từ khóa, dùng ít từ hơn hoặc kiểm tra lại chính tả.' : 'Thử một từ ngắn hơn hoặc bật Tìm không dấu.');
      el.innerHTML = `<div class="nl-empty"><span class="nl-empty-icon">${icon(s.kind === 'invalid' ? 'map-pin-off' : 'search-x')}</span><h3>${title}</h3><p ${s.kind === 'invalid' ? 'role="alert"' : ''}>${esc(message)}</p><button type="button" class="nl-secondary" data-action="edit-search">Sửa tìm kiếm</button></div>`;
    }
    refreshIcons(); el.scrollTop = restore ? (state.searchScroll || 0) : 0; if (!restore) state.searchScroll = 0;
  }
  function renderSaved() {
    body.classList.remove('nl-reading-body'); nav.hidden = true;
    const verses = state.saved.map(k => all.find(v => key(v) === k)).filter(Boolean);
    body.innerHTML = `<div class="nl-page-head"><h1 class="nl-page-title">Đã lưu</h1><p class="nl-page-sub">Mở lại những câu bạn muốn ghi nhớ.</p></div>${verses.length ? `<div class="nl-result-summary">${verses.length} dấu trang · Lưu trên thiết bị</div><div class="nl-scroll nl-results">${verses.map(v => `<div class="nl-saved-item">${resultMarkup(v)}<button type="button" class="nl-icon-button" data-action="remove-save" data-key="${key(v)}" aria-label="Bỏ dấu trang ${esc(v.bookName)} ${v.chapter}:${v.number}">${icon('bookmark-minus')}</button></div>`).join('')}</div>` : `<div class="nl-scroll"><div class="nl-empty"><span class="nl-empty-icon">${icon('bookmark')}</span><h3>Giữ lại một lời ý nghĩa</h3><p>Chạm vào một câu khi đọc, hoặc chọn “Lưu câu”, rồi lưu dấu trang để tìm lại ở đây.</p><button type="button" class="nl-primary" data-action="start-reading">Bắt đầu đọc ${icon('arrow-right')}</button></div></div>`}`;
  }
  function settingRow(action, glyph, title, detail) { return `<button type="button" class="nl-setting-row" data-action="${action}">${icon(glyph)}<span class="nl-setting-text"><span class="nl-setting-title">${esc(title)}</span><span class="nl-setting-detail">${esc(detail)}</span></span><span class="nl-chevron">${icon('chevron-right')}</span></button>`; }
  function renderSettings() {
    body.classList.remove('nl-reading-body'); nav.hidden = true;
    body.innerHTML = `<div class="nl-page-head"><h1 class="nl-page-title">Cài đặt</h1><p class="nl-page-sub">Không gian đọc theo cách của bạn.</p></div><div class="nl-scroll nl-settings-content"><p class="nl-settings-label">TRẢI NGHIỆM ĐỌC</p>${settingRow('appearance', 'type', 'Hiển thị', `${state.font} px · ${state.theme === 'system' ? 'Theo hệ thống' : state.theme === 'dark' ? 'Giao diện tối' : 'Giao diện sáng'}`)}<p class="nl-settings-label">DỮ LIỆU & THÔNG TIN</p>${settingRow('privacy', 'shield-check', 'Dữ liệu cá nhân', 'Dấu trang được lưu trên thiết bị')}${settingRow('feedback', 'message-square', 'Góp ý', 'Cùng cải tiến Ngôi lời mỗi ngày')}${settingRow('about', 'info', 'Về Ngôi lời', 'Bible Kinh Thánh')}${settingRow('delete', 'trash-2', 'Xóa dữ liệu cá nhân', 'Xóa dấu trang và vị trí đọc')}<footer class="nl-settings-verse" aria-label="Một câu Kinh Thánh"><blockquote><p>${esc(settingsVerse.text)}</p></blockquote><cite>${esc(settingsVerse.bookName)} ${settingsVerse.chapter}:${settingsVerse.number}</cite></footer></div>`;
  }
  function showFeedback() {
    sheet('Góp ý', `<form id="nl-feedback-form" class="nl-feedback-form"><div class="nl-scroll nl-feedback-fields"><p class="nl-sheet-sub">Góp ý của bạn giúp Ngôi lời dễ dùng hơn mỗi ngày.</p><label class="nl-field-label" for="nl-feedback-type">Bạn muốn chia sẻ điều gì?</label><select id="nl-feedback-type" name="type">${Object.entries(feedbackTypes).map(([value, label]) => `<option value="${value}" ${feedbackDraft.type === value ? 'selected' : ''}>${label}</option>`).join('')}</select><label class="nl-field-label" for="nl-feedback-message">Nội dung góp ý</label><textarea id="nl-feedback-message" name="message" rows="4" required minlength="10" maxlength="2000" placeholder="Bạn mong muốn cải thiện điều gì?" aria-describedby="nl-feedback-hint nl-feedback-count">${esc(feedbackDraft.message)}</textarea><div class="nl-feedback-caption"><span id="nl-feedback-hint">Từ 10 đến 2.000 ký tự</span><span id="nl-feedback-count">${feedbackDraft.message.length}/2.000</span></div><label class="nl-field-label" for="nl-feedback-email">Email <span>(không bắt buộc)</span></label><input id="nl-feedback-email" name="email" type="email" inputmode="email" autocomplete="email" maxlength="254" placeholder="email@vidu.com" value="${esc(feedbackDraft.email)}" aria-describedby="nl-feedback-email-hint"><p class="nl-field-hint" id="nl-feedback-email-hint">Để lại email nếu bạn muốn nhận phản hồi.</p><p class="nl-feedback-demo">Bản mẫu: nội dung chỉ được xem trước, chưa gửi ra ngoài.</p></div><button type="submit" class="nl-primary" data-action="feedback-submit">Gửi góp ý ${icon('send')}</button></form>`, 'feedback');
  }
  function previewFeedback(form) {
    const message = form.querySelector('#nl-feedback-message');
    message.setCustomValidity(message.value.trim().length < 10 ? 'Hãy viết ít nhất 10 ký tự để chúng tôi hiểu góp ý của bạn.' : '');
    if (!form.reportValidity()) return;
    Object.assign(feedbackDraft, { type: form.querySelector('#nl-feedback-type').value, message: message.value, email: form.querySelector('#nl-feedback-email').value });
    sheet('Xem trước góp ý', `<div class="nl-scroll nl-feedback-preview"><p class="nl-feedback-demo" role="status">Bản mẫu: góp ý chưa được gửi.</p><p class="nl-sheet-sub">Nội dung vẫn được giữ trong phiên này để bạn chỉnh sửa.</p><dl><dt>Loại góp ý</dt><dd>${esc(feedbackTypes[feedbackDraft.type])}</dd><dt>Nội dung</dt><dd class="nl-feedback-copy">${esc(feedbackDraft.message.trim())}</dd>${feedbackDraft.email.trim() ? `<dt>Email nhận phản hồi</dt><dd>${esc(feedbackDraft.email.trim())}</dd>` : ''}</dl></div><div class="nl-confirm-actions"><button type="button" class="nl-secondary" data-action="feedback-edit">Chỉnh sửa</button><button type="button" class="nl-primary" data-action="close">Đóng</button></div>`, 'feedback-preview');
  }
  function render() {
    applyTheme();
    if (state.tab === 'reader') renderReader(); else if (state.tab === 'search') renderSearch(); else if (state.tab === 'saved') renderSaved(); else renderSettings();
    root.querySelectorAll('[data-tab]').forEach(b => { if (b.dataset.tab === state.tab) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
    refreshIcons(); if (!storageAlert.hidden) mountStorageAlert();
  }
  function goTo(v) { rememberScreen(); Object.assign(state, { readerOffset: null, focusedVerse: v.number || 1, bookId: v.bookId, chapter: v.chapter, verse: v.number || 1, tab: 'reader' }); closeSheet({ restoreFocus: false }); render(); persist(); }
  function goChapter(direction) {
    const b = data.books.find(b => b.id === state.bookId); let id = b.id, n = state.chapter + direction;
    if (n < 1) { const previous = data.books[data.books.indexOf(b) - 1]; if (!previous) return; id = previous.id; n = previous.chapters; }
    else if (n > b.chapters) { const next = data.books[data.books.indexOf(b) + 1]; if (!next) return; id = next.id; n = 1; }
    if (!data.chapters.some(c => c.bookId === id && c.chapter === n)) { toast('Bản mẫu có Sáng Thế Ký 1–2, Thi Thiên 23 và Giăng 1. Dùng bộ chọn để xem các chương này.'); return; }
    goTo({ bookId: id, chapter: n, number: 1 });
  }
  function bookRows() {
    const filter = picker.filter.trim(), aliases = filter ? lookupBooks(filter).map(b => b.id) : [];
    const books = data.books.filter(b => !filter || norm(b.name).includes(norm(filter)) || aliases.includes(b.id));
    if (!books.length) return '<p class="nl-page-sub">Chưa tìm thấy sách. Thử tên đầy đủ hoặc viết tắt như STK, TT, Gi.</p>';
    return books.map(b => `<button type="button" class="nl-book-row ${picker.bookId === b.id ? 'selected' : ''}" data-action="pick-book" data-book="${b.id}"><span>${esc(b.name)}</span><span><small>${b.chapters} chương</small> ${icon(picker.bookId === b.id ? 'check' : 'chevron-right')}</span></button>`).join('');
  }
  function renderPicker() {
    const b = data.books.find(b => b.id === picker.bookId), c = data.chapters.find(c => c.bookId === picker.bookId && c.chapter === picker.chapter);
    const steps = `<div class="nl-picker-steps">${['Sách', 'Chương', 'Câu'].map((s, i) => `<span class="nl-picker-step ${i === picker.step ? 'active' : ''}"><em>${i + 1}</em>${s}</span>`).join('')}</div>`;
    let content;
    if (picker.step === 0) content = `<div class="nl-search-box">${icon('search')}<input id="nl-book-filter" placeholder="Tìm tên sách" aria-label="Tìm tên sách" value="${esc(picker.filter)}"></div><div class="nl-scroll" id="nl-book-list">${bookRows()}</div>`;
    else if (picker.step === 1) content = `<p class="nl-sheet-sub">${esc(b.name)} · ${b.chapters} chương</p><div class="nl-scroll"><div class="nl-number-grid">${Array.from({ length: b.chapters }, (_, i) => `<button type="button" class="nl-number-button ${picker.chapter === i + 1 ? 'selected' : ''}" data-action="pick-chapter" data-number="${i + 1}" aria-label="Chương ${i + 1}">${i + 1}</button>`).join('')}</div></div>`;
    else content = `<p class="nl-sheet-sub">${esc(b.name)} ${picker.chapter} · ${c.verses.length} câu</p><div class="nl-scroll"><div class="nl-number-grid">${c.verses.map(v => `<button type="button" class="nl-number-button ${state.bookId === b.id && state.chapter === picker.chapter && state.verse === v.number ? 'selected' : ''}" data-action="pick-verse" data-number="${v.number}" aria-label="Câu ${v.number}">${v.number}</button>`).join('')}</div></div>`;
    const back = picker.step > 0 ? `<button type="button" class="nl-sheet-back" data-action="picker-back">${icon('arrow-left')} ${picker.step === 1 ? 'Chọn sách khác' : 'Chọn chương khác'}</button>` : '';
    sheet(picker.step === 0 ? 'Chọn đoạn' : picker.step === 1 ? 'Chọn chương' : 'Chọn câu', content, 'picker', back + steps);
  }
  function showAppearance() {
    rememberReading();
    sheet('Hiển thị', `<div class="nl-scroll"><p class="nl-sheet-sub">Dễ đọc hơn, theo cách của bạn.</p><div class="nl-font-preview"><p>Ban đầu, Đức Chúa Trời sáng tạo trời và đất.</p><span>SÁNG THẾ KÝ 1:1</span></div><div class="nl-control-label"><span>Cỡ chữ</span><span id="nl-font-value">${state.font} px</span></div><div class="nl-font-control"><button type="button" class="nl-icon-button" data-action="font-minus" aria-label="Giảm cỡ chữ">A−</button><input id="nl-font" type="range" min="16" max="40" step="1" value="${state.font}" aria-label="Cỡ chữ"><button type="button" class="nl-icon-button" data-action="font-plus" aria-label="Tăng cỡ chữ">A+</button></div><div class="nl-control-label"><span>Giao diện</span></div><div class="nl-theme-options">${[['light', 'sun', 'Sáng'], ['dark', 'moon', 'Tối'], ['system', 'monitor', 'Theo máy']].map(([id, glyph, label]) => `<button type="button" class="nl-theme-option" data-action="theme" data-theme="${id}" aria-pressed="${state.theme === id}">${icon(glyph)}${label}</button>`).join('')}</div></div><button type="button" class="nl-primary" data-action="done-appearance">Xong ${icon('check')}</button>`, 'appearance');
  }
  function setFont(value) {
    rememberReading(); const font = Math.max(16, Math.min(40, Number(value)));
    const ok = commitPatch({ font }, { failure: 'Chưa lưu được cỡ chữ. Mức chữ đã lưu trước đó được giữ lại; hãy thử lại.', onSuccess: applyTheme });
    const range = root.querySelector('#nl-font'), label = root.querySelector('#nl-font-value');
    if (range) range.value = state.font; if (label) label.textContent = `${state.font} px`; return ok;
  }
  function showInfo(which) {
    if (which === 'privacy') sheet('Dữ liệu của bạn', '<div class="nl-scroll nl-information"><p>Dấu trang, cỡ chữ và vị trí đọc được lưu trên thiết bị này khi lưu thành công.</p><p>Bạn có thể đọc mà không cần tài khoản. Khi gỡ ứng dụng hoặc đổi thiết bị, dữ liệu cục bộ có thể không được khôi phục.</p><p>Không cần cấp quyền danh bạ, vị trí hoặc micro để đọc.</p></div>', 'info');
    else sheet('Về Ngôi lời', '<div class="nl-scroll nl-information"><p class="nl-about-wordmark">Ngôi lời.</p><p>Bible Kinh Thánh</p><p>Đọc Kinh Thánh tiếng Việt thuận tiện, ngay cả khi không có mạng.</p></div>', 'info');
  }
  function saveVerse(number) {
    const c = current(), v = c.verses.find(v => v.number === number); if (!v) return;
    const k = key({ ...v, ...c }), has = state.saved.includes(k), saved = has ? state.saved.filter(x => x !== k) : [k, ...state.saved];
    commitPatch({ saved, hintDismissed: true }, { failure: has ? 'Chưa bỏ được dấu trang. Dấu trang cũ vẫn được giữ; hãy thử lại.' : 'Chưa lưu được dấu trang này. Nội dung câu vẫn ở đây; hãy thử lại.', success: has ? 'Đã bỏ dấu trang' : 'Đã lưu dấu trang trên thiết bị', onSuccess: () => { closeSheet(); render(); } });
  }
  function removeSaved(k) { commitPatch({ saved: state.saved.filter(x => x !== k) }, { failure: 'Chưa bỏ được dấu trang. Mục đã lưu trước đó vẫn được giữ; hãy thử lại.', success: 'Đã bỏ dấu trang', onSuccess: render }); }
  root.addEventListener('click', e => {
    const tab = e.target.closest('[data-tab]');
    if (tab) { rememberScreen(); state.tab = tab.dataset.tab; closeSheet({ restoreFocus: false }); render(); persist(); return; }
    const b = e.target.closest('[data-action]'); if (!b) return; const a = b.dataset.action;
    if (a === 'close') closeSheet();
    else if (a === 'retry-save') retrySave();
    else if (a === 'dismiss-save-error') { pendingWrite = null; quietErrorDismissed = true; clearStorageError(); }
    else if (a === 'picker') { picker = { step: 0, bookId: state.bookId, chapter: state.chapter, filter: '' }; renderPicker(); }
    else if (a === 'picker-back') { picker.step--; renderPicker(); }
    else if (a === 'pick-book') { Object.assign(picker, { bookId: b.dataset.book, chapter: 1, step: 1 }); renderPicker(); }
    else if (a === 'pick-chapter') {
      const n = Number(b.dataset.number);
      if (!data.chapters.some(c => c.bookId === picker.bookId && c.chapter === n)) { toast('Chương này chưa có trong bản mẫu. Bạn có thể xem Sáng Thế Ký 1–2, Thi Thiên 23 và Giăng 1.'); return; }
      Object.assign(picker, { chapter: n, step: 2 }); renderPicker();
    } else if (a === 'pick-verse') goTo({ bookId: picker.bookId, chapter: picker.chapter, number: Number(b.dataset.number) });
    else if (a === 'verse-actions') showVerseActions();
    else if (a === 'pick-save-verse') openVerse(Number(b.dataset.number));
    else if (a === 'verse') { if (!window.getSelection()?.toString()) openVerse(Number(b.dataset.number)); }
    else if (a === 'toggle-save') saveVerse(Number(b.dataset.number));
    else if (a === 'dismiss-reading-hint') commitPatch({ hintDismissed: true }, { failure: 'Chưa lưu được tùy chọn ẩn hướng dẫn. Bạn có thể thử lại.', onSuccess: render });
    else if (a === 'appearance') showAppearance();
    else if (a === 'done-appearance') { closeSheet(); render(); persist(); }
    else if (a === 'font-minus') setFont(state.font - 1);
    else if (a === 'font-plus') setFont(state.font + 1);
    else if (a === 'theme') commitPatch({ theme: b.dataset.theme }, { failure: 'Chưa lưu được giao diện. Lựa chọn đã lưu trước đó vẫn được giữ; hãy thử lại.', onSuccess: () => { applyTheme(); overlay.querySelectorAll('[data-action="theme"]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.theme === state.theme))); } });
    else if (a === 'previous') goChapter(-1);
    else if (a === 'next') goChapter(1);
    else if (a === 'open-result') { const v = all.find(v => key(v) === b.dataset.key); if (v) goTo(v); }
    else if (a === 'remove-save') removeSaved(b.dataset.key);
    else if (a === 'edit-search') { const input = body.querySelector('#nl-query'); input?.focus(); input?.select(); }
    else if (a === 'clear-search') { state.query = ''; state.searchScroll = 0; renderSearch(); body.querySelector('#nl-query')?.focus(); }
    else if (a === 'suggest') { state.query = b.dataset.query; state.searchScroll = 0; renderSearch(); }
    else if (a === 'resolve-reference') { const book = data.books.find(x => x.id === b.dataset.book); state.query = `${book.name} ${Number(b.dataset.chapter)}:${Number(b.dataset.number)}`; state.searchScroll = 0; renderSearch(); }
    else if (a === 'start-reading') { state.tab = 'reader'; render(); }
    else if (['privacy', 'about'].includes(a)) showInfo(a);
    else if (a === 'feedback' || a === 'feedback-edit') showFeedback();
    else if (a === 'delete') sheet('Xóa dữ liệu cá nhân?', '<p class="nl-sheet-sub">Dấu trang và vị trí đọc trên thiết bị này sẽ bị xóa. Nội dung Kinh Thánh được giữ lại.</p><div class="nl-confirm-actions"><button type="button" class="nl-secondary" data-action="close">Giữ lại</button><button type="button" class="nl-secondary nl-danger" data-action="confirm-delete">Xóa dữ liệu</button></div>', 'delete');
    else if (a === 'confirm-delete') commitPatch({ saved: [], bookId: 'source-book-001', chapter: 1, verse: 1, readerOffset: null, focusedVerse: null }, { failure: 'Chưa xóa được dữ liệu. Dấu trang và vị trí đã lưu trước đó vẫn được giữ; hãy thử lại.', success: 'Đã xóa dấu trang và vị trí đọc', onSuccess: () => { closeSheet(); render(); } });
  });
  overlay.addEventListener('click', e => { if (e.target === overlay) closeSheet(); });
  root.addEventListener('submit', e => { if (e.target.id === 'nl-feedback-form') { e.preventDefault(); previewFeedback(e.target); } });
  root.addEventListener('input', e => {
    if (e.target.id === 'nl-query') { state.query = e.target.value; renderSearchResults(); }
    else if (e.target.id === 'nl-book-filter') { picker.filter = e.target.value; root.querySelector('#nl-book-list').innerHTML = bookRows(); refreshIcons(); }
    else if (e.target.id === 'nl-font') setFont(e.target.value);
    else if (e.target.id === 'nl-feedback-message') { feedbackDraft.message = e.target.value; e.target.setCustomValidity(''); const count = root.querySelector('#nl-feedback-count'); if (count) count.textContent = `${e.target.value.length}/2.000`; }
    else if (e.target.id === 'nl-feedback-email') feedbackDraft.email = e.target.value;
  });
  root.addEventListener('change', e => {
    if (e.target.id === 'nl-fold') { state.fold = e.target.checked; renderSearchResults(); persist(); }
    else if (e.target.id === 'nl-preview') preview(e.target.value);
    else if (e.target.id === 'nl-feedback-type') feedbackDraft.type = e.target.value;
  });
  root.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !overlay.hidden) { e.preventDefault(); closeSheet(); }
    if (e.key !== 'Tab' || overlay.hidden) return;
    const focusable = [...overlay.querySelectorAll('button,input,select,textarea,a[href]')].filter(el => !el.disabled && !el.closest('[hidden]') && el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden');
    const first = focusable[0], last = focusable.at(-1);
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last?.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first?.focus(); }
  });
  function preview(id) {
    Object.assign(state, { searchScroll: 0, readerOffset: null, focusedVerse: null, theme: id === 'dark' ? 'dark' : 'light' });
    clearTimeout(toastTimer); root.querySelector('#nl-toast').hidden = true; closeSheet({ restoreFocus: false });
    state.tab = ['search', 'empty'].includes(id) ? 'search' : id === 'saved' ? 'saved' : ['settings', 'feedback'].includes(id) ? 'settings' : 'reader';
    if (id === 'search') state.query = 'ban dau'; if (id === 'empty') state.query = 'hoa hướng dương';
    // Changing the review screen must never replace the reviewer's real bookmarks.
    render();
    if (id === 'picker') { picker = { step: 1, bookId: state.bookId, chapter: state.chapter, filter: '' }; renderPicker(); }
    if (id === 'appearance') showAppearance();
    if (id === 'feedback') showFeedback();
  }
  root.NGOI_LOI_PROTOTYPE = { state, preview, goTo, openVerse, render, showAppearance, renderPicker, closeSheet, data, getSearch, persist, showVerseActions };
  window.addEventListener('openai:set_globals', e => { const saved = e.detail?.globals?.widgetState; if (saved) { applyHostState(saved); render(); } });
  render();
  if (initialReadError) { pendingWrite = { kind: 'passive' }; showStorageError('Chưa đọc được dữ liệu đã lưu trong trình duyệt. Bạn có thể tiếp tục xem bản mẫu và thử lưu lại.'); }
  if (globalThis.Tweak) {
    const edit = { font: state.font, leading: 1.78 };
    const tweak = new Tweak({ container: device, onChange: () => { setFont(edit.font); device.style.setProperty('--nl-leading', edit.leading); } });
    tweak.addSlider(edit, 'font', { label: 'Cỡ chữ đọc', min: 16, max: 40, step: 1, unit: 'px' });
    tweak.addSlider(edit, 'leading', { label: 'Khoảng cách dòng', min: 1.5, max: 2, step: .05 });
  }
})();
