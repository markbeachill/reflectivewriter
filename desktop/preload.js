"use strict";
const {contextBridge,ipcRenderer}=require("electron");
const api={};
for(const name of ["version","aiHelp","updates","copy","load","save","backup","restore","recover","exportFile","ask","importText","purge"]) {
  api[name]=(...args)=>ipcRenderer.invoke("reflection:"+name,...args);
}
api.onClose=fn=>ipcRenderer.on("closing",async()=>ipcRenderer.send("closed-ready",await fn()));
contextBridge.exposeInMainWorld("desktop",api);
