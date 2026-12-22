"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),os=require("node:os");
const {journal,ask,validate}=require("./journal");
const {compose,risks,stage,markdown}=require("./ui/model");
const {createHash}=require("node:crypto");
const {JSDOM}=require("jsdom");

async function test(){
  const folder=fs.mkdtempSync(path.join(os.tmpdir(),"rw-journal-"));
  try {
    const db=journal(folder);
    const data=db.load();
    assert.equal(data.entries.length,0);
    assert.throws(()=>validate({format:"draft-desk",entries:[]}));
    assert.throws(()=>db.save({entries:[]}));
    const text="One anonymised moment.";
    for(const example of ["Dr John","North Ward","17/02/2026","X1 4AZ","foo@example.org","07123 123456"]){
      assert.ok(risks(example).length,example);
      assert.throws(()=>compose("[[EXCERPT]]",example,true));
    }
    assert.throws(()=>compose("[[EXCERPT]]",text,false));
    assert.equal(compose("A [[EXCERPT]]","$& literal",true),"A $& literal");
    assert.equal(await ask("model:1",text,async(url,req)=>{
      assert.equal(url,"http://127.0.0.1:11434/api/chat");
      assert.equal(req.redirect,"error");
      assert.deepEqual(JSON.parse(req.body).messages,[{role:"user",content:text}]);
      return {ok:true,json:async()=>({message:{content:"Reflect again."}})};
    }),"Reflect again.");
    const html=fs.readFileSync(path.join(__dirname,"ui/index.html"),"utf8");
    const dom=new JSDOM(html,{url:"https://reflective.example/",runScripts:"outside-only"});
    const w=dom.window,doc=w.document,$=id=>doc.getElementById(id);
    let close,backup,exported,clipboard,helped=0;
    w.structuredClone=structuredClone;w.TextEncoder=TextEncoder;
    w.HTMLDialogElement.prototype.showModal=function(){this.open=true;};
    w.HTMLDialogElement.prototype.close=function(){this.open=false;};
    w.navigator.clipboard={writeText:t=>{clipboard=t;}};
    w.desktop={version:()=>"9.8.7",aiHelp:()=>{helped++;},copy:t=>{clipboard=t;},load:db.load,save:db.save,onClose:f=>{close=f;},backup:d=>{backup=structuredClone(d);return true;},
      restore:()=>structuredClone(backup),exportFile:(kind,bytes)=>{exported={kind,bytes};return true;},
      ask:async(model,prompt)=>{assert.ok(prompt.endsWith(text+"\n"));return "Feedback";}};
    for(const script of doc.querySelectorAll("script[src]")){
      require("node:vm").runInContext(fs.readFileSync(path.join(__dirname,"ui",script.getAttribute("src")),"utf8"),dom.getInternalVMContext());
    }
    await w.journalReady;
    for(const tpl of Object.values(w.templates))assert.equal(tpl.sha256,createHash("sha256").update(tpl.text).digest("hex"));
    const input=(id,value)=>{$(id).value=value;$(id).dispatchEvent(new w.Event("input"));};
    const change=(id,value)=>{$(id).value=value;$(id).dispatchEvent(new w.Event("change"));};
    const click=async el=>{(typeof el==="string"?$(el):el).click();await new Promise(r=>setTimeout(r,10));};
    const find=title=>{const b=[...doc.querySelectorAll("button")].find(x=>x.textContent===title);assert.ok(b,title);return b;};
    input("title","Private title");input("draft",text+" Private remainder");
    change("model","gibbs");assert.equal($("steps").children.length,6);
    await click("snapshot");input("draft",text+" Later version");
    await click(find("Compare"));assert.ok(doc.querySelector(".compare ins"));
    await click(find("Restore this version"));await click(find("Restore"));
    assert.equal($("draft").value,text+" Private remainder");
    $("draft").setSelectionRange(0,text.length);await click("use");
    assert.equal($("excerpt").value,text);
    input("excerpt","Dr John");assert.ok($("preview").disabled);
    input("excerpt",text);await click("preview");
    assert.ok(find("Copy prompt").disabled);
    await click(doc.querySelector("#content input"));await click(find("Copy prompt"));
    assert.ok(clipboard.includes(text));assert.ok(!clipboard.includes("Private"));
    await click("dismiss");input("excerpt",text);change("delivery","direct");input("llm","my-model");
    await click("preview");await click(doc.querySelector("#content input"));await click(find("Ask Ollama"));
    assert.equal($("reply").value,"Feedback");await click("addReply");
    input("next","Try one change");input("due","2020-01-01");
    assert.equal(await close(),true);
    let e=db.load().entries[0];assert.equal(stage(e),"due");
    assert.equal(e.feedback[0].text,"Feedback");assert.ok(!markdown(e).includes("Feedback"));
    assert.equal(e.versions.length,2);
    await click("export");await click(find("Word (.docx)"));assert.equal(exported.bytes[0],80);
    await click("backup");await click(find("Choose location"));await click("dismiss");
    await click("aiHelp");assert.equal(helped,1);
    await click("settings");
    assert.equal(doc.querySelector("#content h3").textContent,"How to use AI");
    assert.equal(doc.querySelector("#content h3"),$("content").firstElementChild);
    assert.match($("content").textContent,/ 9\.8\.7 /);
    await click(doc.querySelector("#content button"));assert.equal(helped,2);
    await click(find("Restore backup…"));await click(find("Import"));
    await close();assert.equal(db.load().entries.length,2);
    await click("settings");await click(find("Open temporary journal"));await click(find("Switch"));
    w.confirm=()=>true;input("draft","Do not persist");await close();assert.ok(!JSON.stringify(db.load()).includes("Do not persist"));
    dom.window.close();
    fs.writeFileSync(path.join(folder,"journal.json"),"broken");
    assert.throws(()=>db.load());assert.throws(()=>db.save(data));
    assert.equal(db.recover().entries.length,1);
    console.log("Journal, restore, private mode, guided writing, comparison, sharing, direct adapter, feedback and Word export passed.");
  } finally {fs.rmSync(folder,{recursive:true,force:true});}
}
test().catch(e=>{console.error(e);process.exitCode=1;});
