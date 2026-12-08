// Ngôi lời feedback relay. Mail destination is fixed on the server, never supplied by the APK.
const FEEDBACK_RECIPIENT = 'anhtt.coder@gmail.com';
const DAILY_SEND_LIMIT = 20;
const RECEIPT_TTL_MS = 24 * 60 * 60 * 1000;

function jsonReply(value) {
  return ContentService.createTextOutput(JSON.stringify(value)).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return jsonReply({service: 'ngoi-loi-feedback', enabled: PropertiesService.getScriptProperties().getProperty('FEEDBACK_ENABLED') === 'true'});
}

function validateFeedback(raw) {
  if (typeof raw !== 'string' || raw.length > 16000) throw new Error('VALIDATION');
  let p;
  try { p = JSON.parse(raw); } catch (_) { throw new Error('VALIDATION'); }
  if (!p || Array.isArray(p) || Object.keys(p).sort().join(',') !== 'category,email,message,requestId') throw new Error('VALIDATION');
  if (typeof p.requestId !== 'string' || !/^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/.test(p.requestId)) throw new Error('VALIDATION');
  if (!['IMPROVEMENT', 'BUG', 'CONTENT'].includes(p.category)) throw new Error('VALIDATION');
  if (typeof p.message !== 'string' || p.message !== p.message.trim() || p.message.length < 10 || p.message.length > 2000) throw new Error('VALIDATION');
  if (typeof p.email !== 'string' || p.email.length > 254 || !/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(p.email)) throw new Error('VALIDATION');
  return p;
}

function payloadDigest(p) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256,
    JSON.stringify([p.category, p.message, p.email]), Utilities.Charset.UTF_8)
    .map(b => ((b + 256) % 256).toString(16).padStart(2, '0')).join('');
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  let held = false;
  try {
    const p = validateFeedback(e && e.postData && e.postData.contents);
    const store = PropertiesService.getScriptProperties();
    if (store.getProperty('FEEDBACK_ENABLED') !== 'true') return jsonReply({ok: false, code: 'DISABLED'});
    if (!lock.tryLock(5000)) return jsonReply({ok: false, code: 'BUSY'});
    held = true;
    const now = Date.now();
    const all = store.getProperties();
    Object.keys(all).filter(k => k.startsWith('receipt:')).forEach(k => {
      const receipt = JSON.parse(all[k]);
      if (now - receipt.time >= RECEIPT_TTL_MS) store.deleteProperty(k);
    });
    const key = 'receipt:' + p.requestId;
    const digest = payloadDigest(p);
    const previous = store.getProperty(key);
    if (previous) {
      const saved = JSON.parse(previous);
      if (saved.digest !== digest) return jsonReply({ok: false, code: 'CONFLICT'});
      if (saved.status !== 'sent') return jsonReply({ok: false, code: 'UNCERTAIN'});
      return jsonReply({ok: true, requestId: p.requestId, receiptId: 'NL-' + p.requestId, acceptedAt: saved.acceptedAt});
    }
    const today = new Date(now).toISOString().slice(0, 10);
    const daily = JSON.parse(store.getProperty('daily') || '{}');
    const used = daily.date === today ? daily.count : 0;
    if (used >= DAILY_SEND_LIMIT || MailApp.getRemainingDailyQuota() < 1) return jsonReply({ok: false, code: 'LIMIT'});
    // Reserve quota and request ID before sending. If execution stops after MailApp
    // accepts the mail, a retry must not send a duplicate or claim an unknown success.
    store.setProperty('daily', JSON.stringify({date: today, count: used + 1}));
    store.setProperty(key, JSON.stringify({time: now, digest, status: 'pending'}));
    const titles = {IMPROVEMENT: 'Góp ý cải tiến', BUG: 'Báo lỗi', CONTENT: 'Nội dung Kinh Thánh'};
    const mail = {
      to: FEEDBACK_RECIPIENT,
      name: 'Ngôi lời Bible Kinh Thánh',
      subject: '[Ngôi lời] ' + titles[p.category] + ' — ' + p.requestId,
      body: 'Loại: ' + titles[p.category] + '\nMã: NL-' + p.requestId +
        '\nEmail phản hồi: ' + p.email + '\n\n' + p.message,
      replyTo: p.email
    };
    try { MailApp.sendEmail(mail); }
    catch (_) { return jsonReply({ok: false, code: 'UNCERTAIN'}); }
    const acceptedAt = new Date().toISOString();
    store.setProperty(key, JSON.stringify({time: now, digest, status: 'sent', acceptedAt}));
    return jsonReply({ok: true, requestId: p.requestId, receiptId: 'NL-' + p.requestId, acceptedAt});
  } catch (error) {
    return jsonReply({ok: false, code: error && error.message === 'VALIDATION' ? 'VALIDATION' : 'UNAVAILABLE'});
  } finally { if (held) lock.releaseLock(); }
}

// Run manually once in Google's editor to authorize only the mail-sending scope.
// This checks quota; it does not send a test message.
function authorizeMailService() { return MailApp.getRemainingDailyQuota(); }
