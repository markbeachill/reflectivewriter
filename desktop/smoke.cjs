const {spawnSync}=require("node:child_process");
const electron=process.argv[2] || require("electron");
const r=spawnSync(electron,process.argv[2]?[]:[__dirname],{
  timeout:60000,encoding:"utf8",env:{...process.env,REFLECTIVE_SMOKE:"1"}
});
console.log(r.stdout,r.stderr);
if(r.error)throw r.error;
if(r.status!==0)throw Error("Reflective Desktop failed to start. Exit "+r.status);
