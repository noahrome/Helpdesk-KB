import { LibraryShell } from '../library-shell';
import { getChatGPTUser,chatGPTSignInPath } from '../chatgpt-auth';
import { Suggestions } from './suggestions';
import { siteBase,sitePath } from '@/lib/site-path';
export const dynamic='force-dynamic';
export default async function SuggestionsPage(){const user=await getChatGPTUser();return <LibraryShell active="suggestions"><p className="eyebrow">Controlled revision process</p><h1>Suggest a revision</h1><p>Propose a change to the SGK wording, controls, or supporting guidance. The AI Liaison reviews suggestions before any governed revision begins.</p><p className="edition-notice">Available on the internal City network. Your name and cabq.gov email are required and accompany the proposal. Do not include personal, confidential, production, credential, or security-incident information. Suggestions are not approvals and do not change the guidance. Records are retained pending the owner’s authorized disposition.</p>{user?<Suggestions basePath={siteBase}/>:<p><a href={sitePath(chatGPTSignInPath('/suggestions'))} target="_top">Sign in to view and submit suggestions</a></p>}</LibraryShell>;}
