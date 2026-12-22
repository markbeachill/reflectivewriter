"use strict";
// Test the product code on either side of the Electron boundary with in-process doubles.
// This does not substitute for smoke.cjs on a Windows runner.
const fs=require("node:fs"),path=require("node:path"),os=require("node:os"),vm=require("node:vm");
const {createRequire}=require("node:module"),{EventEmitter}=require("node:events");
const assert=require("node:assert/strict");
const root=path.resolve(process.argv[2]||__dirname);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"reflective-test-"));
const handlers=new Map();
let init,win,bridge,route,profile,copied,opened;
const ipcMain=new EventEmitter();
ipcMain.handle=(name,fn)=>handlers.set(name,fn);
const electron={
  app:Object.assign(new EventEmitter(),{requestSingleInstanceLock:()=>true,getPath:()=>tmp,
    setPath:(_,p)=>profile=p, getVersion:()=>"1.2.3",setAppUserModelId:id=>assert.ok(id.endsWith("reflectivedesktop")),
    whenReady:()=>({then:fn=>init=fn()}),exit:code=>{throw Error("Startup failed: "+code);}}),
  shell:{openExternal:async url=>{opened=url;}},
  clipboard:{writeText:t=>copied=t},Menu:{setApplicationMenu(){}},nativeTheme:{},ipcMain,
  protocol:{registerSchemesAsPrivileged(){},handle:(_,f)=>route=f},net:{fetch:url=>url},
  session:{defaultSession:{setPermissionRequestHandler(){}}},
  BrowserWindow:class extends EventEmitter {
    constructor(opts){
      super();win=this;assert.ok(opts.webPreferences.sandbox);
      assert.equal(opts.webPreferences.nodeIntegration,false);
      this.webContents=Object.assign(new EventEmitter(),{setWindowOpenHandler(){},mainFrame:{}});
    }
    loadURL(url){this.webContents.mainFrame.url=url;}
    show(){this.shown=true;}
  },
  contextBridge:{exposeInMainWorld:(name,api)=>{assert.equal(name,"desktop");bridge=api;}},
  ipcRenderer:{invoke:(name,...args)=>handlers.get(name)({sender:win.webContents,senderFrame:win.webContents.mainFrame},...args)}
};
function run(file){
  const filename=path.join(root,file);
  const load=createRequire(filename);
  const code=fs.readFileSync(filename,"utf8");
  vm.runInThisContext("(function(require,__dirname){"+code+"\n})")(s=>s==="electron"?electron:load(s),root);
}
async function test(){
  run("main.js");await init;run("preload.js");
  assert.equal(profile,path.join(tmp,"Reflective Desktop"));
  assert.ok(win.shown);
  assert.equal(win.webContents.mainFrame.url,"app://local/index.html");
  assert.ok(fs.existsSync(new URL(route({url:win.webContents.mainFrame.url}))));
  const original=await bridge.load();assert.equal(original.format,"reflective-desktop/1");
  await bridge.save(original);await bridge.copy("fictional example");
  assert.equal(copied,"fictional example");
  assert.equal(await bridge.version(),"1.2.3");
  await bridge.aiHelp("https://example.org");
  assert.equal(opened,"https://markbeachill.github.io/reflectivewriter/desktop/how-to-use-ai.html");
  assert.throws(()=>handlers.get("reflection:load")({sender:{}}));
  assert.throws(()=>handlers.get("reflection:load")({sender:win.webContents,senderFrame:{url:"https://example.org"}}));
  const {ask}=require(path.join(root,"journal.js"));
  const responses={openai:{output_text:"OK"},anthropic:{content:[{type:"text",text:"OK"}]},
    google:{candidates:[{content:{parts:[{text:"OK"}]}}]},openrouter:{choices:[{message:{content:"OK"}}]}};
  for(const [provider,data] of Object.entries(responses)){
    const result=await ask("model","fictional example",async(url,opts)=>{
      assert.ok(url.startsWith("https://"));
      assert.equal(opts.redirect,"error");
      assert.ok(opts.body.includes("fictional example"));
      return {ok:true,json:async()=>data};
    },provider,"dummy");
    assert.equal(result,"OK");
  }
  console.log("Product startup, main/preload calls, origin checks, profile and four simulated cloud adapters passed.");
}
test().catch(err=>{console.error(err);process.exitCode=1;}).finally(()=>fs.rmSync(tmp,{recursive:true,force:true}));
