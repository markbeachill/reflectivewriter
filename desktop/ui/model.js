"use strict";
const guides={
  three:[["What?","Choose one moment. What happened, and what did you notice?"],
    ["So what?","What mattered to you? Which observation supports your interpretation?"],
    ["Now what?","What would you try next time? Give yourself a way to check it."]],
  gibbs:[["Description","What happened? Keep only the details needed to understand the situation."],
    ["Feelings","What were you thinking or feeling, if you want to explore that?"],
    ["Evaluation","What helped and what got in the way?"],
    ["Analysis","What could explain this? Consider another perspective or an idea from your reading."],
    ["Conclusion","What can you conclude? What remains uncertain?"],
    ["Action","What will you do, and how will you recognise a difference? Add it to your action plan."]],
  kolb:[["Experience","Describe a particular experience in your own words."],
    ["Observation","Looking back, what surprised you?"],
    ["Concept","Which idea could explain what you saw? Where might it fall short?"],
    ["Experiment","How might you test this idea the next time?"]],
  free:[["Free writing","Start wherever it makes sense. A question you cannot answer yet is a useful place to begin."]]
};
function risks(text){
  const checks=[
    [/[\w.+-]+@[\w.-]+\.\w+/i,"email address"],
    [/(?:\+?\d[\s().-]*){7,}/,"phone or ID number"],
    [/\b(?:Mr|Ms|Miss|Mrs|Dr|Prof|Sister|Nurse|Patient)\.?\s+[A-Z][a-z]+/,"name or title"],
    [/\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:Ward|Hospital|School|Clinic|Road|Street|Centre|University)\b/,"named location"],
    [/\b(?:\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}|\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*)\b/i,"specific date"],
    [/\b[A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2}\b/i,"postcode"]];
  return checks.filter(([pattern])=>pattern.test(text)).map(([,label])=>label);
}
function compose(template,text,confirmed){
  if(!text.trim() || risks(text).length || !confirmed)throw Error("Check the excerpt before sharing.");
  if(template.split("[[EXCERPT]]").length!==2)throw Error("Invalid template.");
  return template.replace("[[EXCERPT]]",()=>text);
}
function blank(){
  return {id:crypto.randomUUID(),title:"",text:"",action:"",review:"",date:"",record:"",
    model:"three",step:0,updated:new Date().toISOString(),versions:[],feedback:[]};
}
function stage(e){
  if(e.review.trim())return "done";
  const today=new Date();
  const day=new Date(today.getTime()-today.getTimezoneOffset()*60000).toISOString().slice(0,10);
  return e.date && e.date<=day ? "due" : e.action.trim() || e.date ? "open" : "all";
}
function markdown(e){
  return [["",e.text],["Action plan",e.action],["Review date",e.date],["Follow-up",e.review],["AI-use record",e.record]]
    .filter(([,s])=>s.trim()).map(([h,s])=>(h?"## "+h+"\n\n":"")+s).join("\n\n");
}
if(typeof module==="object")module.exports={risks,compose,stage,markdown,guides};
