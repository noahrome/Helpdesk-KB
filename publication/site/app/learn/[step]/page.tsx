import { notFound } from 'next/navigation';
import { LibraryShell } from '../../library-shell';
import { lessons } from '@/lib/tutorial';
import { sitePath } from '@/lib/site-path';
export default async function Lesson({params}:{params:Promise<{step:string}>}) {
 const {step}=await params;const index=lessons.findIndex(l=>l.id===step);if(index<0)notFound();const lesson=lessons[index];
 return <LibraryShell active="learn"><p className="eyebrow">Practical tutorial · Step {index+1} of 6</p><h1>{lesson.title}</h1><p className="lede">{lesson.intro}</p><figure className="tutorial-flow"><ol>{lesson.flow.map((item,i)=><li key={item}><span>{i+1}</span><strong>{item}</strong></li>)}</ol><figcaption>The progression for this step. Required human approvals remain with the designated authority.</figcaption></figure><section className="prose"><h2>Put it into practice</h2><ol>{lesson.actions.map(a=><li key={a}>{a}</li>)}</ol><h2>What you should have</h2><p>{lesson.output}</p><aside className="tutorial-check"><h2>Before moving on</h2><p>{lesson.checkpoint}</p></aside><h2>Supporting SGK guidance</h2><ul>{lesson.links.map(([path,title])=><li key={path}><a href={sitePath(`/read/${path}`)}>{title}</a></li>)}</ul></section><nav className="action-links" aria-label="Tutorial pages"><a href={sitePath(index?`/learn/${lessons[index-1].id}`:'/start')}>{index?'← Previous step':'← Starter prompt guide'}</a>{index<5?<a href={sitePath(`/learn/${lessons[index+1].id}`)}>Next: {lessons[index+1].title} →</a>:<a href={sitePath("/start")}>Start your project →</a>}</nav></LibraryShell>;
}
