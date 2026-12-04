"use strict";
const fs=require("fs"),path=require("path"),vm=require("vm");
const htmlPath=path.join(__dirname,"index.html");
const html=fs.readFileSync(htmlPath,"utf8");
const scripts=[...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
if(scripts.length!==1)throw new Error("Expected one inline script");
const noop=()=>{};
const context=new Proxy({}, {get:(target,key)=>key in target?target[key]:noop,set:(target,key,value)=>(target[key]=value,true)});
const elements={};
function element(id){if(!elements[id])elements[id]={value:id==="phase"?"0":"0",textContent:"",innerHTML:"",width:500,height:380,addEventListener:noop,appendChild:noop,getBoundingClientRect:()=>({width:500,height:380}),getContext:()=>context};return elements[id];}
const sandbox={window:{devicePixelRatio:1,addEventListener:noop,requestAnimationFrame:noop},document:{getElementById:element,createElement:()=>({})},Math,Number,String,Set,Infinity};
vm.createContext(sandbox);vm.runInContext(scripts[0],sandbox,{timeout:5000});
const app=sandbox.window.BEAL_TRANSPORT_EXPLORER,checks=[];
function check(name,condition){if(!condition)throw new Error(name);checks.push(name);}
check("offline HTML has no external scripts",!/<script[^>]+src=/i.test(html));
check("two complex-plane canvases present",(html.match(/<canvas\b/g)||[]).length===2);
check("parameter and state labels present",html.includes("Parameter plane · t")&&html.includes("State plane · T"));
check("holomorphic transport equation present",html.includes("dr/dt = 1 / β′(r)"));
check("Newton multiplier distinction present",html.includes("Newton derivative at every simple root")&&html.includes("0 (superattracting fixed points)"));
check("exact failed divisibility card present",html.includes("3 divides 2 × 1")&&html.includes("(3,3,3)"));
check("continuation explicitly numerical",html.includes("finite numerical continuation samples"));
check("no Beal proof claim",html.includes("No Beal proof"));
check("at least two loop datasets",app.data.loops.length>=2);
const distance=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
function beta(z){let value=[6,0];for(const c of [-15,10,0,0,0])value=[value[0]*z[0]-value[1]*z[1]+c,value[0]*z[1]+value[1]*z[0]];return value;}
for(let k=0;k<app.data.loops.length;k++){
 const loop=app.data.loops[k],n=loop.parameters.length;
 check(loop.id+": sample count",n>=100&&loop.roots.length===n);
 check(loop.id+": five finite roots per sample",loop.roots.every(row=>row.length===5&&row.every(z=>z.length===2&&z.every(Number.isFinite))));
 check(loop.id+": parameter avoids branchvalues",loop.parameters.every(z=>distance(z,[0,0])>1e-6&&distance(z,[1,0])>1e-6));
 check(loop.id+": parameter loop closes",distance(loop.parameters[0],loop.parameters[n-1])<1e-10);
 check(loop.id+": permutation bijective",new Set(loop.permutation).size===5&&loop.permutation.every(j=>Number.isInteger(j)&&j>=0&&j<5));
 check(loop.id+": spectrum closes with declared permutation",loop.roots[n-1].every((z,j)=>distance(z,loop.roots[0][loop.permutation[j]])<1e-7));
 check(loop.id+": polynomial residual small",Number.isFinite(loop.max_residual)&&loop.max_residual<1e-8);
 check(loop.id+": independent root-equation check",loop.roots.every((row,i)=>row.every(z=>distance(beta(z),loop.parameters[i])<1e-8)));
 check(loop.id+": sampler endpoints",distance(app.getFrame(k,0).parameter,loop.parameters[0])===0&&distance(app.getFrame(k,1).parameter,loop.parameters[n-1])===0);
 check(loop.id+": sampler clamps",app.getFrame(k,-2).index===0&&app.getFrame(k,2).index===n-1);
 for(const progress of [0,.125,.5,.875,1]){element("loop-select").value=String(k);element("phase").value=String(progress*1000);app.render();}
 check(loop.id+": rendering at five phases completes",true);
}
check("cycle formatter",app.permutationCycles([1,2,0,3,4])==="(1 2 3)");
check("permutation order",app.permutationOrder([1,2,0,4,3])===6);
check("complex text finite",app.complexText([1,-2])==="1.00000 − 2.00000i");
const result={stage:"05_transport_beta_pullback",browser_rendered:false,method:"Node vm executes actual inline JavaScript with DOM/canvas stubs; this verifies logic, not browser layout.",checks_passed:checks.length,checks};
fs.writeFileSync(path.join(__dirname,"explorer_checks.json"),JSON.stringify(result,null,2)+"\n");
process.stdout.write(JSON.stringify({checks_passed:checks.length,browser_rendered:false})+"\n");
