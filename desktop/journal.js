"use strict";
const fs = require("node:fs");
const path = require("node:path");
const {writeFileSafe} = require("./platform/safe-write");
const ai = require("./platform/ai");

function validate(data) {
  const bad = () => {throw Error("This is not a valid Reflective Desktop journal.");};
  if (!data || data.format !== "reflective-desktop/1" || !Array.isArray(data.entries)) bad();
  const ids = new Set();
  for (const e of data.entries) {
    if (!e || typeof e.id !== "string" || !e.id || ids.has(e.id)) bad();
    ids.add(e.id);
    for (const key of ["title","text","action","date","review","model","updated","record"]) {
      if (typeof e[key] !== "string") bad();
    }
    if (!["three","gibbs","kolb","free"].includes(e.model) || !Number.isFinite(Date.parse(e.updated))) bad();
    for (const key of ["versions","feedback"]) {
      if (!Array.isArray(e[key]) || e[key].some(v => !v || typeof v.text !== "string" ||
        typeof v.label !== "string" || !Number.isFinite(Date.parse(v.when)))) bad();
    }
  }
  return data;
}

function journal(folder) {
  fs.mkdirSync(folder,{recursive:true});
  const file=path.join(folder,"journal.json");
  const previous=path.join(folder,"previous.json");
  const read = f => validate(JSON.parse(fs.readFileSync(f,"utf8")));
  function load() {
    if (fs.existsSync(file)) return read(file);
    if (fs.existsSync(previous)) throw Error("Missing main journal. Choose recovery.");
    return {format:"reflective-desktop/1",entries:[]};
  }
  function save(data) {
    const bytes=JSON.stringify(validate(data));
    if (fs.existsSync(file)) {
      const prior = JSON.stringify(read(file));
      if (prior === bytes) return;
      writeFileSafe(previous,prior);
    }
    writeFileSafe(file,bytes);
  }
  function recover() {
    const copy=read(previous);
    if (fs.existsSync(file)) fs.copyFileSync(file,file+"."+Date.now()+".damaged",fs.constants.COPYFILE_EXCL);
    writeFileSafe(file,JSON.stringify(copy));
    return copy;
  }
  return {load,save,recover};
}

async function ask(model,prompt,request=fetch,provider="ollama",key="") {
  if(!["ollama","openai","anthropic","google","openrouter"].includes(provider))
    throw Error("Unknown provider");
  if(provider!=="ollama" && !key)throw Error("Missing API key");
  if (typeof model !== "string" || !/^[a-zA-Z0-9_.:/-]{1,100}$/.test(model) ||
      typeof prompt !== "string" || !prompt.trim()) throw Error("Check the Ollama model name and passage.");
  const req=ai.buildRequest(provider,{key,base:"http://127.0.0.1:11434",model,
    messages:[{role:"user",content:prompt}]});
  if(!ai.hostAllowed(req.url))throw Error("Provider unavailable");
  const res=await request(req.url,{method:req.method,headers:req.headers,body:req.body,redirect:"error",signal:AbortSignal.timeout(120000)});
  if(!res.ok) throw Error("Service did not accept the request. Check the model and connection.");
  const reply=ai.readResponse(provider,await res.json());
  return reply.text+(reply.stop ? "\n\n[Response incomplete]" : "");
}
module.exports={validate,journal,ask};
