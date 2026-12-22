// Bounded local functional checks. Never connects to a published Site.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { createHash } from 'node:crypto';
const results=[];
const child=process.env.SGK_PREVIEW_URL?null:spawn(process.execPath,['scripts/run-framework.mjs','dev'],{stdio:['ignore','pipe','pipe'],env:process.env});
let output='';
const url=process.env.SGK_PREVIEW_URL||await new Promise((resolve,reject)=>{
 const timeout=setTimeout(()=>reject(new Error('Local preview did not become ready.')),45000);
 child.on('exit',code=>{clearTimeout(timeout);reject(new Error('Preview exited before readiness: '+code+' '+output.slice(-1500)));});
 for(const stream of [child.stdout,child.stderr])stream.on('data',chunk=>{output+=chunk.toString();const match=output.match(/Local:\s+(http:\/\/(?:localhost|127\.0\.0\.1):\d+)\//);if(match){clearTimeout(timeout);resolve(match[1]);}});
});
const check=(name,ok)=>{assert.ok(ok,name);results.push({name,passed:true});};
try{
 for(const route of ['/','/read/constitution','/read/state','/read/bootstrap','/read/index','/read/bibliography','/suggestions','/read/references','/read/appendix-a','/search']){const r=await fetch(url+route);check('Route '+route,r.status===200);await r.arrayBuffer();}
 const search=await (await fetch(url+'/search?q=identity%20preflight')).text();
 check('Full-text search returns anchored matches',search.includes('/read/')&&search.includes('#')&&search.includes('result'));
 const empty=await (await fetch(url+'/search?q=zzznomatch987654321')).text();
 check('Search has a clear no-results state',empty.includes('No matching content'));
 const reference=await (await fetch(url+'/read/appendix-a')).text();
 check('Official reference opens separately',reference.includes('https://csrc.nist.gov/')&&reference.includes('target="_blank"')&&reference.includes('noopener noreferrer'));
 check('No embedded external publication',!reference.includes('<iframe')&&(await fetch(url+'/downloads/NIST.CSWP.29.pdf')).status===404);
 check('Unknown chapter is 404',(await fetch(url+'/read/unknown-chapter')).status===404);
 for(const file of ['SGK-1.0-Handbook.pdf','SGK-1.0-Handbook.docx']){
  const r=await fetch(url+'/downloads/'+file);const bytes=Buffer.from(await r.arrayBuffer());
  check('Exact verified handbook download '+file,r.status===200&&createHash('sha256').update(bytes).digest('hex')===createHash('sha256').update(fs.readFileSync('../output/'+file)).digest('hex'));
 }
 check('Anonymous read denied',(await fetch(url+'/api/suggestions')).status===401);
 check('Anonymous write denied',(await fetch(url+'/api/suggestions',{method:'POST'})).status===401);
 const sign=await fetch(url+'/signin-with-chatgpt?return_to=/suggestions',{redirect:'manual'});
 const cookie=sign.headers.get('set-cookie')?.split(';')[0];assert.ok(cookie,'Local mock sign-in cookie');
 const headers={Cookie:cookie,Origin:url,'Content-Type':'application/json'};
 const post=async(value,extra={})=>fetch(url+'/api/suggestions',{method:'POST',headers:{...headers,...extra},body:JSON.stringify(value)});
 const id=randomUUID();const body='LOCAL QA ONLY: Please clarify the wording in this section. <script>alert(1)</script>';
 check('Cross-origin request denied',(await post({id,section:'general',body},{Origin:'https://untrusted.example'})).status===403);
 check('Unknown section denied',(await post({id,section:'not-a-section',body})).status===400);
 check('Short input denied',(await post({id,section:'general',body:'short'})).status===400);
 check('Unexpected fields denied',(await post({id,section:'general',body,owner:true})).status===400);
 check('Oversized body denied',(await post({id,section:'general',body:'x'.repeat(17000)})).status===413);
 check('Authenticated submission stored',(await post({id,section:'general',body})).status===201);
 check('Retry is idempotent',(await post({id,section:'general',body})).status===200);
 const get=await fetch(url+'/api/suggestions',{headers:{Cookie:cookie}});const records=await get.json();const found=records.items.filter(x=>x.id===id);
 check('Stored text read back once',found.length===1&&found[0].body===body&&found[0].version==='1.0.0-dev.8');
 check('No identity disclosed in response',found[0].own===1&&!('user_id' in found[0])&&!('email' in found[0]));
 check('Feedback is not cached',get.headers.get('cache-control')==='no-store');
 check('Invalid pagination denied',(await fetch(url+'/api/suggestions?offset=-1',{headers:{Cookie:cookie}})).status===400);
 console.log(JSON.stringify({result:'passed',checks:results,limitations:['Local mock identity, not a production sign-in audit.','Browser checks are recorded separately from HTTP checks.'],localTestRecord:id},null,2));
 fs.writeFileSync('../build/site-functional-checks.json',JSON.stringify({timestamp:new Date().toISOString(),results,localTestRecord:id},null,2));
}finally{child?.kill('SIGINT');}
