// Mock-only tests: never connects to Google or sends mail.
const fs = require('node:fs');
const vm = require('node:vm');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
const source = fs.readFileSync(path.join(__dirname, 'Code.gs'), 'utf8');
function fixture() {
  const values = {FEEDBACK_ENABLED: 'true'};
  const mails = [];
  const env = {values, mails, quota: 100, failSend: false, lockAvailable: true};
  const store = {getProperty: k => values[k] || null, getProperties: () => ({...values}),
    setProperty: (k,v) => {values[k] = v;}, deleteProperty: k => {delete values[k];}};
  const context = vm.createContext({
    PropertiesService: {getScriptProperties: () => store},
    LockService: {getScriptLock: () => ({tryLock: () => env.lockAvailable, releaseLock: () => {}})},
    MailApp: {getRemainingDailyQuota: () => env.quota, sendEmail: mail => {if(env.failSend) throw Error('provider failed'); mails.push(mail);}},
    Utilities: {DigestAlgorithm: {SHA_256: 'sha256'}, Charset: {UTF_8: 'utf8'},
      computeDigest: (_a,text) => Array.from(crypto.createHash('sha256').update(text).digest())},
    ContentService: {MimeType: {JSON: 'json'}, createTextOutput: text => ({text, setMimeType(){return this;}})}
  });
  vm.runInContext(source, context);
  env.send = value => JSON.parse(context.doPost({postData: {contents: typeof value === 'string' ? value : JSON.stringify(value)}}).text);
  return env;
}
const payload = (id=1) => ({requestId: `00000000-0000-4000-8000-${String(id).padStart(12,'0')}`, category: 'BUG', message: 'Nội dung góp ý thử nghiệm.', email: 'reader@example.com'});
const cases = [];
function test(name, fn) {try{fn();cases.push({name,status:'PASS'});}catch(e){cases.push({name,status:'FAIL',error:e.message});}}
test('accepted mail targets only owner mailbox and receipt echoes exact request', () => {
  const f=fixture(),p=payload(),r=f.send(p);assert.equal(r.ok,true);assert.equal(r.receiptId,'NL-'+p.requestId);
  assert.equal(f.mails[0].to,'anhtt.coder@gmail.com');assert.equal(f.mails[0].body.includes(p.message),true);
  assert.equal(f.mails[0].replyTo,p.email);
});
test('same request retry sends exactly one email', () => {const f=fixture(),p=payload();assert.deepEqual(f.send(p),f.send(p));assert.equal(f.mails.length,1);});
test('changed payload with reused ID is rejected', () => {const f=fixture(),p=payload();f.send(p);assert.equal(f.send({...p,message:'Một nội dung khác đủ dài.'}).code,'CONFLICT');assert.equal(f.mails.length,1);});
test('recipient override and unknown fields are rejected', () => {const f=fixture();assert.equal(f.send({...payload(),to:'someone@example.com'}).code,'VALIDATION');assert.equal(f.mails.length,0);});
test('required contact is reply-to not mail recipient', () => {const f=fixture();f.send({...payload(),email:'reader@example.com'});assert.equal(f.mails[0].to,'anhtt.coder@gmail.com');assert.equal(f.mails[0].replyTo,'reader@example.com');});
test('missing blank and malformed email never send mail', () => {
  const f=fixture();for(const email of ['', ' ', 'reader', 'reader@', '@example.com']) assert.equal(f.send({...payload(),email}).code,'VALIDATION');
  assert.equal(f.mails.length,0);
});
test('empty short long invalid type and injected email are rejected', () => {
  const f=fixture();for(const p of [{...payload(),message:'  '},{...payload(),message:'x'.repeat(2001)},{...payload(),category:'OTHER'},{...payload(),email:'a@example.com\r\nBcc:b@example.com'}])assert.equal(f.send(p).code,'VALIDATION');assert.equal(f.mails.length,0);
});
test('disabled service sends nothing', () => {const f=fixture();f.values.FEEDBACK_ENABLED='false';assert.equal(f.send(payload()).code,'DISABLED');assert.equal(f.mails.length,0);});
test('provider exception and subsequent retry do not claim success or resend', () => {const f=fixture(),p=payload();f.failSend=true;assert.equal(f.send(p).code,'UNCERTAIN');f.failSend=false;assert.equal(f.send(p).code,'UNCERTAIN');assert.equal(f.mails.length,0);});
test('daily cap limits abuse without turning into an open mail relay', () => {const f=fixture();for(let i=1;i<=20;i++)assert.equal(f.send(payload(i)).ok,true);assert.equal(f.send(payload(21)).code,'LIMIT');assert.equal(f.mails.length,20);});
test('Google quota and concurrent lock protect service', () => {let f=fixture();f.quota=0;assert.equal(f.send(payload()).code,'LIMIT');f=fixture();f.lockAvailable=false;assert.equal(f.send(payload()).code,'BUSY');assert.equal(f.mails.length,0);});
test('server metadata does not persist message or contact text', () => {const f=fixture();f.send({...payload(),email:'reader@example.com'});const saved=JSON.stringify(f.values);assert.equal(saved.includes('reader@example.com'),false);assert.equal(saved.includes(payload().message),false);});
test('malformed JSON and excessive bodies are rejected', () => {const f=fixture();assert.equal(f.send('{').code,'VALIDATION');assert.equal(f.send('x'.repeat(16001)).code,'VALIDATION');});
const report = {status: cases.every(c=>c.status==='PASS')?'passed':'failed', scope:'Mock Google services only; no actual deployment,network or email delivery',
  source_sha256: crypto.createHash('sha256').update(source).digest('hex'), test_source_sha256: crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'), cases};
const index=process.argv.indexOf('--output');
const output=index<0?path.join(root,'reports/feedback/backend-tests-'+Date.now()+'.json'):path.resolve(root,process.argv[index+1]);
const allowed=path.relative(path.join(root,'reports'),output);
assert.ok(allowed && !allowed.startsWith('..') && !path.isAbsolute(allowed),'Report must stay under reports/');
assert.ok(!fs.existsSync(output),'Preserve existing report;choose a new output path');
fs.mkdirSync(path.dirname(output),{recursive:true});
fs.writeFileSync(output,JSON.stringify(report,null,2)+'\n');
process.stdout.write(JSON.stringify({status:report.status,cases:cases.length,failed:cases.filter(c=>c.status!=='PASS')})+'\n');
process.exitCode=report.status==='passed'?0:1;
