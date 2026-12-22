'use client';
import { useEffect,useState } from 'react';
import { LibraryShell } from '../library-shell';
import data from '../data/library.json';
import { searchHandbook } from '@/lib/search';
import { tutorialSearch } from '@/lib/tutorial';
import { sitePath } from '@/lib/site-path';
export default function Search(){
 const [query,setQuery]=useState('');
 useEffect(()=>setQuery(new URLSearchParams(window.location.search).get('q')?.trim().slice(0,160)||''),[]);
 const index={id:'index',title:'Subject index',html:Object.keys(data.subjectIndex).join(' · ')};
 const results=searchHandbook([...data.chapters,index,...tutorialSearch,{id:'start',title:'Start a project with SGK',href:'/start',html:'Starter prompt guide: initialize project folders, rules, project.json, versioning, security, and bounded agent reviews. Supply project identity and obtain human authorization before implementation.'}],query);
 return <LibraryShell active="search" query={query}><h1>Search SGK</h1><p>Search the full handbook, rules, starting prompt, subject index, and bibliography. External publication text and reviewer suggestions are not included.</p>{!query?<p>Enter a topic or phrase in the search above, such as “release authorization” or “identity preflight”.</p>:<><p role="status">{results.length} {results.length===1?'result':'results'} for <strong>{query}</strong>{results.length>50?' · Showing the first 50; refine your search for a narrower result.':''}</p>{results.length===0?<p>No matching content. Try fewer words or a related term.</p>:<ol className="search-results">{results.slice(0,50).map((r,i)=><li key={r.href+i}><p className="eyebrow">{r.chapter}</p><h2><a href={sitePath(r.href)}>{r.title}</a></h2><p>{r.snippet}</p></li>)}</ol>}</>}</LibraryShell>;
}
