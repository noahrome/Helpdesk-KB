import fs from 'node:fs';
import path from 'node:path';
import data from '../app/data/library.json' with {type:'json'};
const origin=process.env.SGK_EXPORT_ORIGIN||'http://127.0.0.1:5190';
const output=path.resolve('dist-static');
fs.rmSync(output,{recursive:true,force:true});fs.mkdirSync(output,{recursive:true});
fs.cpSync('dist/client',output,{recursive:true});
const routes=['/', '/start','/search','/suggestions',...['planning','specialists','requirements','architecture','sprints','release'].map(x=>`/learn/${x}`),...data.chapters.map(x=>`/read/${x.id}`),'/read/index'];
for(const route of [...new Set(routes)]){const response=await fetch(origin+route,{headers:route==='/suggestions'?{'oai-authenticated-user-id':'COA\\a25347'}:{}});if(!response.ok)throw new Error(`${route}: ${response.status}`);const dir=route==='/'?output:path.join(output,route.slice(1));fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'index.html'),await response.text());}
console.log(`Exported ${new Set(routes).size} SGK routes to ${output}`);
