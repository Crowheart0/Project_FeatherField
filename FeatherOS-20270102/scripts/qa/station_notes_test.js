// Optional Node.js verification of the offline companion. No user drive is required.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const page=fs.readFileSync('docs/station-notes.html','utf8');
const code=page.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements={};
function elem(){return {children:[],style:{},append(x){this.children.push(x)},replaceChildren(){this.children=[]},
 setAttribute(n,v){this[n]=v}}}
const document={createElement:elem,getElementById(id){return elements[id]??=elem()}};
const {catalog,tips,inspect}=vm.runInNewContext(code+'\n;({catalog,tips,inspect})',{document});
assert.equal(elements.regions.children.length,12);
assert(page.includes('id="slots"'));
assert.equal(document.getElementById("slots").children.length,0);
let checks=0;
for(let m=0;m<12;m++){
 elements.regions.children[m].onclick();
 assert.equal(elements.regions.children[m]['aria-pressed'],'true');
 for(const mode of ['start','end','first','second','delivered','to-deliver']){
  const bit=1<<m,values={unlocked:11};
  if(mode==='end')Object.assign(values,{request_done:bit,trail_marks:bit,behavior:15,seasonal:bit,hide_found:bit});
  if(mode==='first'||mode==='second'||mode==='to-deliver')values.request_on=bit;
  if(mode==='second')values.request_alt=bit;
  if(mode==='to-deliver')values.request_ready=bit;
  if(mode==='delivered')values.request_done=bit;
  const rows=tips({field:k=>values[k]||0},m);
  if(mode==='end')assert.deepEqual(Array.from(rows,x=>x[0]),['回信']);
  if(mode==='start')assert(rows.find(x=>x[0]==='本站地方章'));
  if(mode==='first'||mode==='second')assert(rows[0][1].includes(catalog.maps[m].rows[catalog.maps[m].targets[+(mode==='second')]][1]));
  if(mode==='to-deliver')assert.equal(rows[0][0],'照片已备好');
  if(mode==='delivered')assert.equal(rows.at(-1)[0],'回信');
  checks++;
 }
}
assert.throws(()=>inspect(new ArrayBuffer(10)),/截断/);
assert.throws(()=>inspect(new ArrayBuffer(0x80000)),/无有效/);
console.log('PASS',checks,'station states, route selection, short and blank slots');
if(process.argv.length===4){
 const read=(path,i)=>{
  const f=fs.openSync(path,'r'),a=new Uint8Array(0x80000);
  try{assert.equal(fs.readSync(f,a,0,a.length,0x1000000+i*a.length),a.length)}
  finally{fs.closeSync(f)}
  return a.buffer
 };
 const old=inspect(read(process.argv[2],0)),done=inspect(read(process.argv[2],1));
 assert(old.old&&done.old);assert.equal(tips(old,0)[0][0],'照片已备好');assert.equal(tips(done,0).at(-1)[0],'回信');
 const raw=read(process.argv[3],1),actual=inspect(raw);assert(!actual.old);assert(tips(actual,0).length>0);
 new Uint8Array(raw)[200]^=1;
 assert.throws(()=>inspect(raw),/校验失败/);
 new DataView(raw).setUint32(12,7,true);assert.throws(()=>inspect(raw),/其他卡带/);
 console.log('PASS 2 old slots, 1 new slot, rejected checksum mismatch and wrong cartridge')
}
