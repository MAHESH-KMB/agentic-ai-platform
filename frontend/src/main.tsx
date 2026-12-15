import React, {useState} from "react";
import {createRoot} from "react-dom/client";
import "./style.css";
type Message={role:string;content:string};
type Result={route:string;result:string;statistics:Record<string,number>|null;history:Message[]};
function App(){
 const [request,setRequest]=useState("");
 const [numbers,setNumbers]=useState("");
 const [history,setHistory]=useState<Message[]>([]);
 const [result,setResult]=useState<Result|null>(null);
 const [busy,setBusy]=useState(false);
 const [error,setError]=useState("");
 async function run(e:React.FormEvent){
 e.preventDefault();setError("");setBusy(true);
 try{
 const values=numbers.trim()?numbers.split(",").map(v=>v.trim()?Number(v):NaN):undefined;
 if(values?.some(v=>!Number.isFinite(v)))throw new Error("Enter comma-separated finite numbers.");
 const response=await fetch("/api/run",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({request,history,values})});
 if(!response.ok)throw new Error("Execution failed ("+response.status+"). Check backend configuration.");
 const data:Result=await response.json();setResult(data);setHistory(data.history);setRequest("");
 }catch(e){setError(e instanceof Error?e.message:"Unexpected error");}finally{setBusy(false);}
 }
 return <main><header><small>AI ENGINEERING / WORKSPACE</small><h1>Agentic AI Platform</h1><p>Research, analytics and review orchestration.</p></header><section><h2>New request</h2><form onSubmit={run}><label>Business question<textarea required maxLength={4000} value={request} onChange={e=>setRequest(e.target.value)} placeholder="Analyze the supplied metrics..."/></label><label>Optional numeric data<input value={numbers} onChange={e=>setNumbers(e.target.value)} placeholder="10, 20, 30"/></label><button disabled={busy||!request.trim()}>{busy?"Executing…":"Run agents"}</button><button type="button" disabled={busy} onClick={()=>{setHistory([]);setResult(null);setError("");}}>Clear conversation</button></form>{error&&<p role="alert">{error}</p>}</section>{result&&<section><small>SELECTED AGENT: {result.route}</small><h2>Reviewed response</h2><div className="answer">{result.result}</div>{result.statistics&&<dl>{Object.entries(result.statistics).map(([k,v])=><React.Fragment key={k}><dt>{k}</dt><dd>{v}</dd></React.Fragment>)}</dl>}</section>}<section><h2>Conversation</h2>{history.length===0?<p>No messages yet.</p>:history.map((m,i)=><article key={i}><strong>{m.role}</strong><p className="answer">{m.content}</p></article>)}</section></main>;
}
createRoot(document.getElementById("root")!).render(<App/>);