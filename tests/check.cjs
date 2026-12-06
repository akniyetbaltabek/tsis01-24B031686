const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const root = path.resolve(__dirname, '../src')
const read = name => fs.readFileSync(path.join(root,name),'utf8')
const html = read('index.html')
const content = read('content.js')
const app = read('app.js')
const translations = vm.runInNewContext(content+'\nportfolioContent')
const values = attr => [...html.matchAll(new RegExp('\\b'+attr+'="([^"]+)"','g'))].map(m=>m[1])
function test(name,fn) {
  try { fn(); console.log('PASS '+name) }
  catch(e) { console.error('FAIL '+name+' '+e.message); process.exitCode=1 }
}
test('T-11 section markers and internal links',()=>{
  const sections='intro education subjects activities projects plans contact privacy'.split(' ')
  assert.deepEqual(values('data-section').sort(),sections.sort())
  const ids=values('id')
  assert.equal(new Set(ids).size,ids.length)
  for(const id of sections) assert.ok(values('href').includes('#'+id))
  for(const url of values('href').filter(x=>x.startsWith('#'))) assert.ok(ids.includes(url.slice(1)))
})
test('T-12 grading controls',()=>{
  for(const id of ['menu','lang-en','lang-kk','lang-ru']) assert.equal(values('data-testid').filter(x=>x===id).length,1)
})
test('T-13 translations and metadata',()=>{
  assert.deepEqual(Object.keys(translations).sort(),['en','kk','ru'])
  for(const dict of Object.values(translations)) {
    assert.deepEqual(Object.keys(dict).sort(),Object.keys(translations.en).sort())
    for(const key of [...values('data-i18n'),...values('data-label'),'title','description']) assert.ok(dict[key]?.trim(),key)
  }
  assert.match(html,/<meta charset="utf-8"/i)
  assert.match(html,/name="viewport"/)
  assert.match(html,/<title[^>]*data-i18n="title"/)
})
test('T-14 asset paths and HTTPS links',()=>{
  for(const url of [...values('src'),...values('href')]) {
    if(url.startsWith('#')||url.startsWith('data:image/')) continue
    if(url.startsWith('https://')) continue
    assert.ok(fs.existsSync(path.join(root,url)),url)
  }
  assert.ok(values('href').includes('https://github.com/akniyetbaltabek'))
})
test('T-15 release size below 1 MB',()=>{
  const bytes=['index.html','styles.css','content.js','app.js'].reduce((n,f)=>n+Buffer.byteLength(read(f)),0)
  console.log('Four source files: '+bytes+' bytes')
  assert.ok(bytes<1000000)
})
test('T-16 JavaScript syntax',()=>{ new vm.Script(content); new vm.Script(app) })
