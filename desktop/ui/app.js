"use strict";
const $=id=>document.getElementById(id), api=window.desktop;
const ui=ProductLabels.select(window.PRODUCT_CATALOGUE,"reflective-desktop");
ui.bind(document);
document.title=ui.label("app-name");
const toolName=id=>ui.tools[id].code+" · "+ui.tools[id].title;
for(const option of $("tool").options) option.textContent=toolName(option.value);
const fields={title:"title",next:"action",due:"date",review:"review",record:"record"};
const editor=DraftDeskEditor.textareaEditor($("writing"),{
  label:ui.label("document-name"),placeholder:"Begin with one moment. Leave out names, locations and details that could identify someone.",
  onChange:text=>{entry.text=text;words();change();},
  onCommand:cmd=>{if(cmd==="snapshot")$("snapshot").click();else return false;}
});
editor.contentDOM.id="draft";
editor.contentDOM.spellcheck=false;
const now=()=>new Date().toISOString();
const date=s=>new Date(s).toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"});
let state,entry,timer,revision=0,written=0,queue=Promise.resolve(),volatile=false,ready=false;
function node(tag,text,cls){
  const el=document.createElement(tag);
  el.textContent=text;
  if(cls)el.className=cls;
  return el;
}
function btn(text,fn,cls){
  const b=node("button",text,cls);
  b.onclick=async()=>{try{await fn();}catch(e){error(e);}};
  return b;
}
function modal(title,...children){
  $("dialogTitle").textContent=title;
  $("content").replaceChildren(...children);
  if(!$("dialog").open)$("dialog").showModal();
}
function closeDialog(){$("dialog").close();$("content").replaceChildren();}
$("dismiss").onclick=closeDialog;
$("dialog").onclose=()=>{if(!$("dialog").open)$("content").replaceChildren();};
function error(e){modal("Could not complete this action",node("p",e.message||String(e)));}
function confirmAction(title,hint,label,fn){
  modal(title,node("p",hint),btn(label,async()=>{closeDialog();await fn();},"primary"),btn("Cancel",closeDialog));
}
function status(text){$("status").textContent=text;}
function flush(){
  clearTimeout(timer);
  if(!ready || volatile || revision===written)return queue;
  const n=revision, data=structuredClone(state);
  queue=queue.then(async()=>{
    try{
      await api.save(data);written=n;
      if(revision===n)status("Saved locally");
      return true;
    }catch(e){status("Unsaved · check storage");error(e);return false;}
  });
  return queue;
}
function change(){
  entry.updated=now();revision++;
  if(!volatile){status("Saving…");clearTimeout(timer);timer=setTimeout(flush,400);}
  list();
}
function list(){
  const nav=$("entries"),q=$("find").value.trim().toLowerCase(),f=$("filter").value;
  $("count").textContent=state.entries.length;nav.replaceChildren();
  for(const e of state.entries){
    if((f!=="all" && stage(e)!==f)||!(e.title+" "+e.text+" "+e.action).toLowerCase().includes(q))continue;
    const item=btn("",()=>choose(e),e===entry?"active":"");
    const badge={due:"Due",done:"Reviewed",open:"Action",all:""}[stage(e)];
    item.append(node("b",e.title.trim()||"Untitled reflection"),node("small",date(e.updated)+(badge?" · "+badge:"")));
    nav.append(item);
  }
  if(!nav.children.length)nav.append(node("p","No matches. Clear your filters or start a new reflection."));
}
function tab(name){
  for(const b of document.querySelectorAll("[data-tab]")){
    const on=b.dataset.tab===name;
    $(b.dataset.tab).hidden=!on;
    b.classList.toggle("active",on);
    b.setAttribute("aria-pressed",String(on));
  }
  $("panel").scrollTop=0;
  if(name==="history")historyList();
}
function steps(){
  const choices=guides[entry.model];
  const index=Number.isInteger(entry.step)&&choices[entry.step]?entry.step:0;
  $("steps").replaceChildren(...choices.map(([label],i)=>btn(label,()=>{
    entry.step=i;steps();change();$("draft").focus();
  },i===index?"active":"")));
  $("question").textContent=choices[index][1];
}
function words(){
  const n=entry.text.trim().split(/\s+/).filter(Boolean).length;
  $("words").textContent=n+" word"+(n===1?"":"s");
}
function openEntry(e){
  entry=e;editor.setText(e.text);
  for(const [id,k] of Object.entries(fields))$(id).value=e[k];
  $("model").value=e.model;
  $("excerpt").value=$("reply").value=$("key").value="";
  $("draft").scrollTop=0;
  if(innerWidth<=1020)$("layout").classList.add("fold");
  steps();words();list();feedback();checkExcerpt();tab("tutor");
}
function leave(fn){
  if($("reply").value.trim() || $("excerpt").value.trim())
    confirmAction("Leave this reflection?","The temporary excerpt and any unkept reply will be cleared.","Continue",fn);
  else return fn();
}
function choose(e){if(e!==entry)leave(()=>openEntry(e));}
function create(text=""){
  const e=blank();e.text=text;
  state.entries.unshift(e);
  $("find").value="";$("filter").value="all";
  openEntry(e);change();$("title").focus();
}
function feedback(){
  $("responses").replaceChildren(...entry.feedback.map((v,i)=>{
    const item=node("div","","note");
    item.append(node("small",v.label+" · "+date(v.when)),node("div",v.text),
      btn("Remove",()=>confirmAction("Remove feedback?","Your draft is unchanged.","Remove",()=>{
        entry.feedback.splice(i,1);feedback();change();
      })));
    return item;
  }));
}
function snapshot(label){
  if(!entry.text.trim() && label==="Saved version")return false;
  if(entry.versions[0]?.text===entry.text)return false;
  entry.versions.unshift({label,text:entry.text,when:now()});
  change();return true;
}
function historyList(){
  const holder=$("versions");holder.replaceChildren();
  if(!entry.versions.length)holder.append(node("p","No saved versions yet."));
  entry.versions.forEach((v,i)=>{
    const item=node("div","","note");
    item.append(node("small",v.label+" · "+new Date(v.when).toLocaleString("en-GB")),
      node("div",v.text.slice(0,120)),btn("Compare",()=>{
        const diff=node("div","","compare");
        diff.innerHTML=DraftDeskDiff.diffHtml(DraftDeskDiff.diffWords(v.text,entry.text));
        modal("Version "+(entry.versions.length-i),node("p","Removed words are struck through. Additions are underlined."),diff,
          btn("Restore this version",()=>confirmAction("Restore this version?","Your current writing will be kept as a version.","Restore",()=>{
            snapshot("Before restore");entry.text=v.text;editor.setText(v.text);words();change();historyList();
          })));
      }));
    holder.append(item);
  });
}
function checkExcerpt(){
  const text=$("excerpt").value,found=risks(text);
  $("preview").disabled=!text.trim()||!!found.length;
  $("warning").textContent=found.length?"Remove possible identifiers before continuing — "+found.join(", ")+"."
    :"Check names, dates, rare roles and combinations of details. Automatic checks can miss people and places.";
}
function preview(){
  const tool=$("tool").value,delivery=$("delivery").value,passage=$("excerpt").value,model=$("llm").value.trim();
  const direct=delivery!=="chat",owner=entry,local=delivery==="direct";
  const provider=local?"ollama":delivery;
  const endpoint=$("delivery").selectedOptions[0].textContent;
  if(direct && !local && !$("key").value.trim())throw Error("Enter a key for the selected service.");
  if(direct && $("reply").value.trim())throw Error("Keep or clear the previous reply before sending another request.");
  if(direct && !model)throw Error("Enter a model name for this service.");
  const template=templates[tool+"-"+(direct?"direct":"chat")];
  const prompt=compose(template.text,passage,true);
  const label=node("label"," I have removed identifying details and am allowed to share this excerpt.");
  const box=node("input","");box.type="checkbox";label.prepend(box);
  const send=btn(direct?(local?"Ask Ollama":"Send to "+endpoint):"Copy prompt",async()=>{
    if(!box.checked || owner!==entry)return;
    const approved=compose(template.text,passage,box.checked);
    send.disabled=true;
    if(direct){
      send.textContent="Waiting for response…";
      const key=local?"":$("key").value.trim();$("key").value="";
      const result=await api.ask(model,approved,provider,key);
      if(owner===entry && send.isConnected){
        $("reply").value=result;$("excerpt").value="";checkExcerpt();closeDialog();$("reply").focus();
      }
    }else{
      await api.copy(approved);
      $("excerpt").value="";checkExcerpt();
      modal("Prompt copied",node("p","Paste into your AI chat. Remove any identifying details from the response before keeping it. Clear the clipboard when finished."),btn("Done",closeDialog));
    }
  },"primary");
  send.disabled=true;box.onchange=()=>send.disabled=!box.checked;
  modal(toolName(tool)+" · Check the whole prompt",node("p",direct?"Send the full text below to "+endpoint+". Closing this preview cannot recall the request. Check your organisation’s rules and the service’s retention settings.":"Copies to the system clipboard. Your AI service may retain what you paste."),
    node("pre",prompt),label,send);
}
async function settings(){
  const version=await api.version();
  modal("Journal settings",node("h3","How to use AI"),
    node("p","Choose an AI under How to ask, on the Tutor tab. Copy into my AI chat is the simplest way to start."),
    btn("Help: which should I choose?",()=>api.aiHelp()),node("hr"),
    node("p",ui.label("app-name")+" "+version+" · "+ui.label("library-name")+" "+templates["rf6-chat"].version),
    node("p","Use anonymised writing. Saved journals and previous copies are plain files in this user's Reflective Desktop profile. Backups include feedback and versions. Protect exports and backups separately."),
    btn("Check GitHub for updates",async()=>modal(ui.label("app-name"),node("p",await api.updates()))),
    btn("Toggle light / dark",()=>{document.body.classList.toggle("dark");localStorage.setItem("reflective.theme",document.body.classList.contains("dark")?"dark":"light");}),
    btn(volatile?"Return to saved journal":"Open temporary journal",()=>confirmAction("Switch journals?",volatile?"Temporary reflections will be discarded.":"Saved entries stay on this device. Temporary entries are held in memory until you switch back or close. Exports and clipboard copies remain.","Switch",async()=>{
      if(!await flush())return;
      const data=volatile?await api.load():{format:"reflective-desktop/1",entries:[]};
      volatile=!volatile;start(data);
    })),
    btn("Restore backup…",async()=>{
      const data=await api.restore();if(!data)return;
      confirmAction("Import "+data.entries.length+" reflections?","These will be added as new entries. Existing work stays in the journal.","Import",()=>{
        const copies=data.entries.map(e=>({...e,id:crypto.randomUUID()}));
        state.entries.unshift(...copies);openEntry(copies[0]||entry);change();
      });
    }),
    btn("Clear this journal",()=>confirmAction("Clear all entries?",volatile?"All temporary entries will be lost.":"Deletes this journal and its previous copy. Exported files and separate backups remain.","Delete all",async()=>{
      await flush();if(!volatile)await api.purge();start({format:"reflective-desktop/1",entries:[]});
    })));
}
function start(data){
  state=data;ready=true;written=revision=0;queue=Promise.resolve(true);
  $("find").value="";$("filter").value="all";
  if(!state.entries.length)state.entries.push(blank());
  status(volatile?"Temporary · memory only":"Local journal");openEntry(state.entries[0]);
  $("layout").inert=false;
}
async function init(){
  $("layout").inert=true;
  if(localStorage.getItem("reflective.theme")==="dark")document.body.classList.add("dark");
  for(const [id,k] of Object.entries(fields))$(id).oninput=()=>{
    entry[k]=$(id).value;words();change();
  };
  for(const b of document.querySelectorAll("[data-tab]"))b.onclick=()=>tab(b.dataset.tab);
  for(const [id,fn] of Object.entries({
    new:()=>leave(()=>create()),toggle:()=>$("layout").classList.toggle("fold"),
    remove:()=>confirmAction("Delete this reflection?","Removes writing, versions and feedback. The previous local copy or exported files may still contain this entry.","Delete",()=>{
      state.entries=state.entries.filter(e=>e!==entry);if(!state.entries.length)state.entries.push(blank());
      openEntry(state.entries[0]);change();
    }),
    import:()=>leave(async()=>{const text=await api.importText();if(text!==null)create(text);}),
    use:()=>{
      const s=editor.getSelection().text;
      if(!s.trim())return modal("Select a passage",node("p","Highlight the words you want to review, then choose Review selection. You can also paste a redacted passage into the tutor panel."));
      tab("tutor");$("excerpt").value=s;checkExcerpt();$("excerpt").focus();
    },
    aiHelp:()=>api.aiHelp(),preview,snapshot:()=>{snapshot("Saved version");tab("history");},
    addReply:()=>{
      const text=$("reply").value.trim();if(!text)return;
      if(risks(text).length)throw Error("Remove possible identifying details before keeping feedback.");
      entry.feedback.unshift({text,label:toolName($("tool").value),when:now()});
      $("reply").value="";feedback();change();
    },
    export:()=>{
      const title=entry.title||"Reflection",body=markdown(entry);
      const save=async format=>{
        const data=format==="md"?"# "+title+"\n\n"+body:DraftDeskDocx.markdownToDocx(body,title);
        if(await api.exportFile(format,data))closeDialog();
      };
      modal("Export reflection",node("p","Includes your draft, action plan, review and AI-use record. Private feedback and version history stay in the journal."),btn("Word (.docx)",()=>save("docx")),btn("Markdown (.md)",()=>save("md")));
    },
    backup:()=>confirmAction("Back up the entire journal?","This plain JSON file contains all entries, feedback and earlier versions. Choose a private location.","Choose location",async()=>{
      if(await api.backup(state))modal("Backup saved",node("p","Use Journal settings to restore it as additional entries."));
    }),settings
  }))$(id).onclick=async()=>{if(!ready)return;try{await fn();}catch(e){error(e);}};
  $("model").onchange=()=>{entry.model=$("model").value;entry.step=0;steps();change();};
  $("find").oninput=list;$("filter").onchange=list;$("excerpt").oninput=checkExcerpt;
  $("delivery").onchange=()=>{
    const d=$("delivery").value;
    $("key").value=$("llm").value="";
    $("local").hidden=d==="chat";$("credentials").hidden=d==="direct";
    $("endpoint").hidden=d!=="direct";
  };
  api.onClose(async()=>{
    if(volatile && state.entries.some(e=>e.text||e.title||e.action||e.record||e.feedback.length||e.review))
      return window.confirm("Close and discard this temporary journal?") || "cancel";
    return flush();
  });
  try{start(await api.load());}
  catch(e){status("Could not open journal");modal("Journal unavailable",
    node("p","The journal could not be read. It has not been overwritten. Recover from the previous copy or close and check your storage."),
    btn("Recover previous copy",async()=>{start(await api.recover());closeDialog();}));}
}
window.journalReady=init();
