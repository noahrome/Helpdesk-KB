import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const modulePath = process.env.MARKED_MODULE || path.join(root,'publication/site/node_modules/marked/lib/marked.esm.js');
if (!fs.existsSync(modulePath)) throw new Error('Install website dependencies or set MARKED_MODULE to the marked ESM module path.');
const { Marked } = await import(pathToFileURL(modulePath).href);
const version = '1.0.0-dev.8';
const sources = [
  ['summary','Executive summary','publication/summary.md'],
  ['overview','Repository guide','README.md'],
  ['constitution','Project Constitution','GOVERNANCE.md'],
  ['governance','00 · Governance','.governance/rules/00-governance.md'],
  ['state','05 · Project state','.governance/rules/05-project-state.md'],
  ['architecture','10 · Architecture','.governance/rules/10-architecture.md'],
  ['product','20 · Product','.governance/rules/20-product.md'],
  ['development','30 · Development','.governance/rules/30-development.md'],
  ['testing','40 · QA and testing','.governance/rules/40-testing.md'],
  ['security','50 · Security and privacy','.governance/rules/50-security.md'],
  ['release','60 · Release and versioning','.governance/rules/60-release.md'],
  ['operations','70 · Operations and evolution','.governance/rules/70-operations.md'],
  ['bootstrap','Project Bootstrap Prompt','docs/bootstrap/project-bootstrap-prompt.md'],
  ['sprint','Sprint template','docs/planning/sprints/sprint-template.md'],
  ['contributing','Contributing and review','CONTRIBUTING.md'],
  ['future','Future Considerations','docs/planning/future-considerations.md'],
  ['references','Standards and reference links','publication/references.md'],
  ['bibliography','Source bibliography','publication/bibliography.md'],
];
const appendices = [
  ['appendix-a','Appendix A · NIST CSF 2.0','NIST.CSWP.29.pdf'],
  ['appendix-b','Appendix B · NIST SSDF 1.1','NIST.SP.800-218.pdf'],
  ['appendix-c','Appendix C · NIST Privacy Framework 1.0','NIST.CSWP.01162020.pdf'],
  ['appendix-d','Appendix D · NIST SP 800-218A','NIST.SP.800-218A.pdf'],
  ['appendix-e','Appendix E · NIST SP 800-204D','NIST.SP.800-204D.pdf'],
].map(([id,title,file],i)=>({id,title:title.replace(/Appendix [A-E] · /,''),file,source:`docs/appendices/nist/${file}`,url:[
  'https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final',
  'https://csrc.nist.gov/pubs/sp/800/218/final',
  'https://csrc.nist.gov/pubs/cswp/10/nist-privacy-framework-version-10/final',
  'https://csrc.nist.gov/pubs/sp/800/218/a/final',
  'https://csrc.nist.gov/pubs/sp/800/204/d/final'
][i]}));
const byPath = new Map([...sources.map(([id,,file])=>[file,id]),...appendices.map(a=>[a.source,a.id])]);
byPath.set('docs/appendices/nist/README.md','references');
const escape = s=>s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const chapters=sources.map(([id,title,source])=>{
  const markdown=fs.readFileSync(path.join(root,source),'utf8');
  const parser=new Marked({gfm:true});
  const seen=new Map();
  parser.use({renderer:{
    html({text}){return escape(text);},
    heading({tokens,depth,text}){let slug=text.toLowerCase().replace(/[`*]/g,'').replace(/[^a-z0-9 -]/g,'').replace(/\s+/g,'-');const n=seen.get(slug)||0;seen.set(slug,n+1);if(n)slug+='-'+n;return `<h${depth} id="${slug}">${this.parser.parseInline(tokens)}</h${depth}>`;},
    link({href,tokens}){let url=href;if(!/^(https?:|mailto:|#)/.test(href)){const [file,anchor]=href.split('#');const resolved=path.posix.normalize(path.posix.join(path.posix.dirname(source),file));const reference=appendices.find(a=>a.source===resolved);url=reference?reference.url:byPath.has(resolved)?`/read/${byPath.get(resolved)}${anchor?'#'+anchor:''}`:`https://github.com/dpiersol/sdlc-governance-kit/blob/codex/sgk-security-privacy-review/${resolved}${anchor?'#'+anchor:''}`;}if(!/^(https?:|mailto:|\/read\/|#)/.test(url))url='#';const external=/^https?:/.test(url)?' target="_blank" rel="noopener noreferrer"':'';return `<a href="${escape(url)}"${external}>${this.parser.parseInline(tokens)}</a>`;}
  }});
  return {id,title,source,sha256:createHash('sha256').update(markdown).digest('hex'),markdown,tokens:parser.lexer(markdown),html:parser.parse(markdown)};
});
const subjectIndex=Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync(path.join(root,'publication/index.json'),'utf8'))).sort(([a],[b])=>a.localeCompare(b,'en')).map(([term,ids])=>[term,[...new Set(ids.map(id=>id.startsWith('appendix-')?'references':id))]]));
const data={version,status:'Publication review edition · City adoption pending',sourceDate:'2026-09-11',chapters,appendices,subjectIndex};
for(const dir of ['publication/build','publication/site/app/data','publication/site/public/downloads'])fs.mkdirSync(path.join(root,dir),{recursive:true});
fs.writeFileSync(path.join(root,'publication/build/content.json'),JSON.stringify(data,null,2));
const websiteRoleName=html=>html.replaceAll('Enterprise AI Manager','AI Liaison');
fs.writeFileSync(path.join(root,'publication/site/app/data/library.json'),JSON.stringify({...data,chapters:chapters.map(({tokens,markdown,...chapter})=>({...chapter,html:websiteRoleName(chapter.html)}))},null,2));
// Remove only this build's old generated copies; retained repository originals are untouched.
for(const a of appendices)fs.rmSync(path.join(root,'publication/site/public/downloads',a.file),{force:true});
fs.copyFileSync(path.join(root,'.governance/schemas/project.schema.json'),path.join(root,'publication/site/public/downloads/project.schema.json'));
console.log(JSON.stringify({chapters:chapters.length,appendices:appendices.length,version,sourceWords:chapters.reduce((n,c)=>n+c.markdown.split(/\s+/).length,0)}));
