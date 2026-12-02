#!/usr/bin/env node
'use strict';
// Executes the actual included inline script. No browser-rendering claim.
const fs=require('fs');
const vm=require('vm');
const path=require('path');
const assert=require('assert');
const filename=path.join(__dirname,'index.html');
const html=fs.readFileSync(filename,'utf8');
assert(!/<script[^>]+src=/i.test(html),'Explorer must have no external scripts');
const scripts=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
assert.equal(scripts.length,1);
const context={__BEAL_STAGE04_TEST__:true,document:{getElementById(){throw Error('UI initialization must be disabled for core tests');}},Uint8ClampedArray,setTimeout(){throw Error('No asynchronous canvas rendering in the core tests');}};
vm.createContext(context);
vm.runInContext(scripts[0],context,{filename:'index.html:inline',timeout:10000});
const lab=context.BealStage04Lab;
assert(lab);
const checks=[];
function test(name,body){body();checks.push(name);}
function lift(key){const p=lab.PRESETS[key];return lab.primitiveLift(p.a,p.c,p.x,p.y,p.z);}
test('all-bases-positive primitive control 1331/51984, (3,3,2)',()=>{const r=lift('allbases33z2');assert.equal(r.status,'PRIMITIVE_LIFT');assert.equal(String(r.primitive.A),'11');assert.equal(String(r.primitive.B),'37');assert.equal(String(r.primitive.C),'228');});
test('same all-bases control with z=5 has no primitive lift',()=>{const r=lift('allbases33z5');assert.equal(r.status,'NO_PRIMITIVE_LIFT');assert(r.gates[0].exact&&r.gates[1].exact&&!r.gates[2].exact);assert.equal(2508n**3n+8436n**3n,228n**5n);assert.equal(lab.gcd(lab.gcd(2508n,8436n),228n),228n);});
test('primitive t=1/9, signature (3,3,2)',()=>{const r=lift('same33z2');assert.equal(r.status,'PRIMITIVE_LIFT');assert.equal(String(r.primitive.A),'1');assert.equal(String(r.primitive.B),'2');assert.equal(String(r.primitive.C),'3');});
test('same t and x,y, z=5 fails denominator',()=>{const r=lift('same33z5');assert.equal(r.status,'NO_PRIMITIVE_LIFT');assert(r.gates[0].exact&&r.gates[1].exact&&!r.gates[2].exact);});
test('primitive t=4913/5041, signature (3,7,2)',()=>{const r=lift('same37z2');assert.equal(r.status,'PRIMITIVE_LIFT');assert.equal(String(r.primitive.A),'17');assert.equal(String(r.primitive.B),'2');assert.equal(String(r.primitive.C),'71');});
test('same t=4913/5041 with z=5 fails denominator',()=>{const r=lift('same37z5');assert.equal(r.status,'NO_PRIMITIVE_LIFT');assert(r.gates[0].exact&&r.gates[1].exact&&!r.gates[2].exact);});
test('primitive exponent-two control 169/512',()=>{const r=lift('exp2');assert.equal(r.status,'PRIMITIVE_LIFT');assert.equal(String(r.primitive.A),'13');assert.equal(String(r.primitive.B),'7');assert.equal(String(r.primitive.C),'2');});
test('nonprimitive control 1/8 fails complement',()=>{const r=lift('nonprimitive');assert.equal(r.status,'NO_PRIMITIVE_LIFT');assert.equal(String(r.b),'7');assert(!r.gates[1].exact);});
test('near miss keeps complement 218 and exact remainder 2',()=>{const r=lift('near');assert.equal(String(r.b),'218');assert.equal(String(r.gates[1].root),'6');assert.equal(String(r.gates[1].remainder),'2');assert.equal(r.status,'NO_PRIMITIVE_LIFT');});
test('negative cycle parameter rejected by positive arithmetic layer',()=>assert.equal(lift('cycle').status,'OUTSIDE_POSITIVE_INTERVAL'));
test('fraction reduced before all gates',()=>{const q=lab.normalizeRational('338','1024');assert.equal(String(q.a),'169');assert.equal(String(q.c),'512');assert.equal(lab.primitiveLift('338','1024',2,3,9).status,'PRIMITIVE_LIFT');});
test('negative denominator normalized',()=>{const q=lab.normalizeRational('-1','-9');assert.equal(String(q.a),'1');assert.equal(String(q.c),'9');});
test('zero denominator rejected',()=>assert.throws(()=>lab.normalizeRational('1','0')));
test('zero and one outside positive arithmetic interval',()=>{assert.equal(lab.primitiveLift('0','1',3,3,3).status,'OUTSIDE_POSITIVE_INTERVAL');assert.equal(lab.primitiveLift('1','1',3,3,3).status,'OUTSIDE_POSITIVE_INTERVAL');});
test('integer roots at zero and one',()=>{assert.equal(lab.integerRoot(0n,12),0n);assert.equal(lab.integerRoot(1n,12),1n);});
test('large exact powers and adjacent values use no float root',()=>{for(const k of [2,3,5,7,12]){const root=10n**20n+123456789n;const power=root**BigInt(k);assert.equal(lab.integerRoot(power,k),root);assert.equal(lab.integerRoot(power-1n,k),root-1n);assert.equal(lab.integerRoot(power+1n,k),root);}});
test('invalid exponents rejected',()=>{assert.throws(()=>lab.primitiveLift('1','9',1,3,2));assert.throws(()=>lab.primitiveLift('1','9',3,3,2.5));assert.throws(()=>lab.primitiveLift('1','9',3,3,13));});
test('invalid and oversized decimal input rejected',()=>{assert.throws(()=>lab.parseInteger('1.5'));assert.throws(()=>lab.parseInteger('1e10'));assert.throws(()=>lab.parseInteger('1'.repeat(121)));});
let sameFlowerHash;
test('z-blind geometry key and actual sample raster',()=>{const first=lab.PRESETS.same33z2,second=lab.PRESETS.same33z5;assert.equal(lab.geometryKey(first.x,first.y,first.a,first.c),lab.geometryKey(second.x,second.y,second.a,second.c));const a=lab.sampleRaster(first.x,first.y,first.a,first.c);const b=lab.sampleRaster(second.x,second.y,second.a,second.c);assert.equal(a.hash,b.hash);assert.equal(Array.from(a.bytes).join(','),Array.from(b.bytes).join(','));sameFlowerHash=a.hash;});
test('all-bases shared-parameter raster is likewise z-blind',()=>{const first=lab.PRESETS.allbases33z2,second=lab.PRESETS.allbases33z5;const a=lab.sampleRaster(first.x,first.y,first.a,first.c);const b=lab.sampleRaster(second.x,second.y,second.a,second.c);assert.equal(a.key,b.key);assert.equal(a.hash,b.hash);assert.equal(Array.from(a.bytes).join(','),Array.from(b.bytes).join(','));});
test('scaling fraction does not change model',()=>assert.equal(lab.geometryKey(2,3,'169','512'),lab.geometryKey(2,3,'338','1024')));
test('sample statuses use only finite numerical labels',()=>{const model=lab.buildBetaModel(3,3,'1','9');for(const p of [[0,0],[1,0],[.5,.2],[-.5,.7]])assert(['ROOT_CANDIDATE','ITERATION_LIMIT','NUMERICAL_FAILURE'].includes(lab.classifySample(model,p).status));});
test('Newton beta model genuinely omits third exponent',()=>{const model=lab.buildBetaModel(3,3,'1','9');assert(!Object.hasOwn(model,'z'));assert.equal(model.coeffs.join(','),'0,0,0,10,-15,6');});
const result={status:'PASS',checks:checks.length,tests:checks,actual_inline_javascript_executed:true,exact_arithmetic:'BigInt',z_blind_sample_raster_hash:sameFlowerHash,browser_rendered:false,scope:'Core arithmetic, numerical sampler, and z-invariant key tested. No browser layout/rendering or global Beal claim.'};
fs.writeFileSync(path.join(__dirname,'explorer_checks.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));
