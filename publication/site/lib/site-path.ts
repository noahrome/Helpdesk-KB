const configured=(import.meta.env.BASE_URL||'/').trim();
export const siteBase=configured==='/'?'':configured.replace(/\/$/,'');
export const sitePath=(path:string)=>`${siteBase}${path.startsWith('/')?path:'/'+path}`;
export const siteHtml=(html:string)=>siteBase?html.replace(/href="\//g,`href="${siteBase}/`):html;
