"use strict";
const {app, clipboard, BrowserWindow, dialog, Menu, ipcMain, nativeTheme, protocol, session, net, shell} = require("electron");
const path = require("node:path"), fs=require("node:fs"), os=require("node:os");
const {journal,validate,ask}=require("./journal");
const platform=require("./platform/desktop-shell");
const {writeFileSafe}=require("./platform/safe-write");
const smoke=process.env.REFLECTIVE_SMOKE==="1";
const profile=smoke ? fs.mkdtempSync(path.join(os.tmpdir(),"reflective-smoke-")) :
  path.join(app.getPath("appData"),"Reflective Desktop");
fs.mkdirSync(profile,{recursive:true});
app.setPath("userData",profile);
app.setAppUserModelId("io.github.markbeachill.reflectivedesktop");
protocol.registerSchemesAsPrivileged([{scheme:"app",privileges:{standard:true,secure:true,supportFetchAPI:true}}]);
const url="app://local/index.html";
let win, closing=false;
if(!app.requestSingleInstanceLock()) app.quit();
else {
 app.on("second-instance",()=>{ if(win){win.restore();win.focus();} });
 app.whenReady().then(start).catch(e=>{console.error(e);app.exit(1);});
}
async function start(){
  const folder=path.join(profile,"journal");
  const db=journal(folder);
  const ses=session.defaultSession;
  ses.setPermissionRequestHandler((_wc,_permission,cb)=>cb(false));
  platform.serveWebFiles(protocol,path.join(__dirname,"ui"),net);
  Menu.setApplicationMenu(null);
  win=platform.createWindow({BrowserWindow,nativeTheme,ses,title:"Reflective Desktop",minWidth:750,
    preload:path.join(__dirname,"preload.js"),spellcheck:false});
  win.webContents.setWindowOpenHandler(()=>({action:"deny"}));
  win.webContents.on("will-navigate",event=>event.preventDefault());
  const handle=(name,fn)=>ipcMain.handle("reflection:"+name,(e,...args)=>{
    if(e.sender!==win.webContents || e.senderFrame!==win.webContents.mainFrame ||
       e.senderFrame.url!==url) throw Error("Unknown window");
    return fn(...args);
  });
  handle("updates",async()=>{
    const {compareVersions,versionFromTag}=require("./ui/platform/updates");
    const res=await fetch("https://api.github.com/repos/markbeachill/reflectivewriter/releases?per_page=100",{
      redirect:"error",headers:{"User-Agent":"Reflective-Desktop"},signal:AbortSignal.timeout(15000)
    });
    if(!res.ok)throw Error("The release list is unavailable.");
    const versions=(await res.json()).filter(r=>!r.draft && !r.prerelease && /^desktop-v/.test(r.tag_name))
      .map(r=>versionFromTag(r.tag_name)).filter(Boolean).sort((a,b)=>compareVersions(b,a));
    if(!versions.length)return "No published Reflective Desktop releases found.";
    return compareVersions(app.getVersion(),versions[0])<0 ?
      "Version "+versions[0]+" is available from the ReflectiveWriter releases page." : "No newer stable release found.";
  });
  handle("version",()=>app.getVersion());
  // The page cannot open links itself. This opens one fixed page of the website.
  handle("aiHelp",()=>shell.openExternal("https://markbeachill.github.io/reflectivewriter/desktop/how-to-use-ai.html"));
  handle("load",db.load);
  handle("save",db.save);
  handle("recover",db.recover);
  handle("copy",text=>clipboard.writeText(String(text)));
  handle("ask",async(model,text,provider,key)=>{
    try{return await ask(model,text,fetch,provider,key);}
    catch{throw Error("Could not get feedback. Check the model, connection and service credentials.");}
  });
  handle("purge",()=>{
    for(const file of ["journal.json","previous.json"]) fs.rmSync(path.join(folder,file),{force:true});
  });

  async function saveFile(title,defaultPath,data){
    const {canceled,filePath}=await dialog.showSaveDialog(win,{title,defaultPath});
    if(canceled)return false;
    if(path.resolve(filePath).toLowerCase().startsWith(path.resolve(profile).toLowerCase()+path.sep))
      throw Error("Choose a location outside the application data folder.");
    writeFileSafe(filePath,data);
    return true;
  }
  handle("backup",data=>saveFile("Back up this journal","Reflective-journal.json",JSON.stringify(validate(data))));
  handle("exportFile",(format,content)=>{
    if(format==="docx")return saveFile("Save for Word","Reflection.docx",Buffer.from(content));
    if(format==="md")return saveFile("Save as Markdown","Reflection.md",String(content));
    throw Error("Unknown export format");
  });
  async function open(title,extensions){
    const {canceled,filePaths}=await dialog.showOpenDialog(win,{title,properties:["openFile"],filters:[{name:title,extensions}]});
    if(canceled)return null;
    const file=filePaths[0];
    if(fs.statSync(file).size>100*1024*1024)throw Error("File exceeds 100 MB.");
    return fs.readFileSync(file,"utf8");
  }
  handle("restore",async()=>{const data=await open("Open a Reflective Desktop backup",["json"]);
    return data===null ? null : validate(JSON.parse(data));});
  handle("importText",()=>open("Open plain text or Markdown",["txt","md"]));
  win.on("close",e=>{
    if(closing || smoke || win.webContents.isCrashed())return;
    e.preventDefault();
    win.webContents.send("closing");
  });
  ipcMain.on("closed-ready",(e,ok)=>{
    if(e.sender!==win.webContents || ok==="cancel")return;
    if(ok || dialog.showMessageBoxSync(win,{message:"Some changes could not be saved.",buttons:["Keep editing","Discard unsaved changes"],cancelId:0})===1){
      closing=true;win.close();
    }
  });
  await win.loadURL(url);
  if(smoke){
    const result=await win.webContents.executeJavaScript("window.journalReady.then(()=>document.querySelector('#draft')!==null)");
    console.log("Reflective Desktop smoke:",result);
    app.exit(result?0:1);
  } else win.show();
}
app.on("window-all-closed",()=>app.quit());
