import { tools } from "./tools.config";
type Input = Record<string, unknown>;
const num=(input:Input,key:string)=>{const value=Number(input[key]);if(!Number.isFinite(value)||value<0)throw new Error(`${key} must be a non-negative number.`);return value;};
const bool=(input:Input,key:string)=>input[key]===true||input[key]==="true"||input[key]===1;
const clamp=(v:number,min:number,max:number)=>Math.min(max,Math.max(min,v));
const round=(v:number,digits=2)=>Number(v.toFixed(digits));
const pct=(a:number,b:number)=>b===0?0:round(a/b*100,1);
const scale=(input:Input,key:string)=>{const v=num(input,key);if(v<1||v>5)throw new Error(`${key} must be between 1 and 5.`);return v;};
export function runDomainTool(key:string,input:Input){
  if(!tools.some(tool=>tool.key===key))throw new Error("Unknown tool.");
  switch(key){
    case "candidate_fit": {
      const experienceYears = num(input,"experienceYears"); const requiredYears = Math.max(1,num(input,"requiredYears"));
      const skills = clamp(num(input,"skillsMatchPct"),0,100); const interview = clamp(num(input,"interviewScorePct"),0,100);
      const experienceFit = clamp(experienceYears/requiredYears,0,1)*100;
      const score = Math.round(experienceFit*0.30 + skills*0.45 + interview*0.25);
      return {score,recommendation:score>=82?"Strong shortlist":score>=65?"Review with hiring team":"Needs further screening",breakdown:{experienceFit:Math.round(experienceFit),skillsMatch:skills,interviewScore:interview}};
    }
    default: throw new Error("Tool is not implemented.");
  }
}
