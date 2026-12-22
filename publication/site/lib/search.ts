type Chapter = {id:string;title:string;html:string;href?:string};
const plain=(html:string)=>html.replace(/<[^>]*>/g,' ').replace(/&(?:amp|lt|gt|quot|#39|nbsp);/g,e=>({'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'",'&nbsp;':' '}[e]||e)).replace(/\s+/g,' ').trim();
export function searchHandbook(chapters:Chapter[],query:string) {
 const terms=query.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
 if(!terms.length)return [];
 return chapters.flatMap(chapter=>chapter.html.split(/(?=<h[1-6] id=")/g).flatMap(part=>{
   const heading=part.match(/^<h[1-6] id="([^"]+)">([\s\S]*?)<\/h[1-6]>/);
   const text=plain(part);const lower=text.toLocaleLowerCase();
   if(!terms.every(term=>(chapter.title.toLocaleLowerCase()+' '+lower).includes(term)))return [];
   const at=Math.max(0,lower.indexOf(terms[0]));const start=Math.max(0,at-75);
   return [{chapter:chapter.title,title:heading?plain(heading[2]):chapter.title,href:`${chapter.href || '/read/'+chapter.id}${heading?'#'+heading[1]:''}`,snippet:(start?'…':'')+text.slice(start,start+300)+(text.length>start+300?'…':''),score:terms.filter(t=>(heading?plain(heading[2]):chapter.title).toLocaleLowerCase().includes(t)).length}];
 })).sort((a,b)=>b.score-a.score);
}
