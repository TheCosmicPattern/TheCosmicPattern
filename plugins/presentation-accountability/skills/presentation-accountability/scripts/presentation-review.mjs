#!/usr/bin/env node
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

export function review(sources, occurrences, groups){
  const fail=m=>{throw new Error(m)};
  if (!isSourceMap(sources)) fail('Expected a sources object');
  const ids=new Map(), gs=new Set(), linked=new Set(), changes=[], gaps=[], affected=new Set(), impacted=new Set();
  const coverage=new Map();
  for(const [name,s] of Object.entries(sources)){
    if(!s||!['before','after'].every(k=>s[k]===null||s[k] instanceof Uint8Array))fail(`Bad snapshot: ${name}`);
    for(const k of ['before','after'])coverage.set(JSON.stringify([name,k]),[]);
  }
  for(const o of occurrences){
    if(typeof o.id!=='string'||!o.id||ids.has(o.id)||!Object.hasOwn(sources,o.source))fail(`Invalid or duplicate occurrence: ${o.id}`);
    ids.set(o.id,o);
    const s=sources[o.source];
    if(o.before===null&&o.after===null)fail(`No anchored occurrence: ${o.id}`);
    for(const k of ['before','after']){
      const p=o[k];
      if(p===null)continue;
      if(!Array.isArray(p)||p.length!==2||!p.every(Number.isSafeInteger)||s[k]===null||p[0]<0||p[0]>p[1]||p[1]>s[k].length)fail(`Invalid byte span: ${o.id} ${k}`);
      coverage.get(JSON.stringify([o.source,k])).push(p);
    }
    let kind;
    if(o.before===null)kind='introduced';
    else if(o.after===null)kind='removed';
    else {
      const a=s.before.subarray(...o.before),b=s.after.subarray(...o.after);
      if(a.length!==b.length||a.some((v,i)=>v!==b[i]))kind='different bytes';
      else if(o.before[0]!==o.after[0])kind='different offset';
    }
    if(kind){changes.push({id:o.id,kind});impacted.add(o.id)}
  }
  for(const [name,s] of Object.entries(sources)) for(const k of ['before','after']){
    if(s[k]===null)continue;
    const spans=coverage.get(JSON.stringify([name,k])).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
    let end=0;
    for(const [a,b] of spans){if(a===b)continue;if(a>end)gaps.push({source:name,side:k,span:[end,a]});end=Math.max(end,b)}
    if(end<s[k].length)gaps.push({source:name,side:k,span:[end,s[k].length]});
  }
  for(const g of groups){
    if(typeof g.id!=='string'||!g.id||gs.has(g.id)||typeof g.reason!=='string'||!g.reason.trim()||
       !Array.isArray(g.members)||!g.members.length||new Set(g.members).size!==g.members.length||g.members.some(m=>!ids.has(m)))fail(`Invalid relation group: ${g.id}`);
    gs.add(g.id);for(const m of g.members)linked.add(m);
  }
  let grew=true;
  while(grew){
    grew=false;
    for(const g of groups)if(!affected.has(g.id)&&g.members.some(m=>impacted.has(m))){
      affected.add(g.id);for(const m of g.members)impacted.add(m);grew=true;
    }
  }
  return {inspectionOnly:true,uncovered:gaps,changes,relatedOccurrences:[...impacted],affectedGroups:groups.filter(g=>affected.has(g.id)),unlinkedOccurrences:[...ids.keys()].filter(x=>!linked.has(x)),otherOccurrences:[...ids.keys()].filter(x=>!impacted.has(x))};
}

function isSourceMap(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}

function sourceReport(sources, declared) {
  return Object.entries(sources).map(([name, snapshots]) => {
    const side = key => ({
      revision: declared[name][key + 'Revision'],
      bytes: snapshots[key] === null ? null : snapshots[key].byteLength
    });
    return { name, before: side('before'), after: side('after') };
  });
}
function check(review){
 const B=s=>Uint8Array.from(s.split('').map(c=>c.charCodeAt(0)));
 const a={a:{before:B('A B'),after:B('AB ')},b:{before:B('same'),after:B('same')},c:{before:Uint8Array.of(0xc2,0xa0,10),after:Uint8Array.of(0x20,10)}};
 const os=[{id:'A',source:'a',before:[0,1],after:[0,1]},{id:'space',source:'a',before:[1,2],after:[2,3]},{id:'B',source:'a',before:[2,3],after:[1,2]},{id:'same',source:'b',before:[0,4],after:[0,4]},{id:'NBSP',source:'c',before:[0,2],after:[0,1]},{id:'lf',source:'c',before:[2,3],after:[1,2]},{id:'site',source:'a',before:[1,1],after:[1,1]}];
 const edges=[{id:'one',members:['space','A','B'],reason:'spacing'},{id:'two',members:['A','same','site'],reason:'shared claim'}];
 let tests=0;const eq=(cond,msg)=>{tests++;if(!cond)throw Error(msg)};
 let r=review(a,os,edges);eq(r.uncovered.length===0,'raw coverage');
 eq(r.changes.length===4,'actual changed or moved literals');
 eq(r.relatedOccurrences.includes('same')&&r.relatedOccurrences.includes('site'),'nonlocal incidence');
 eq(r.affectedGroups.length===2,'arbitrary group closure');
 eq(r.unlinkedOccurrences.includes('NBSP'),'unlinked not ignored');
 r=review(a,os.filter(o=>o.id!=='NBSP'),edges);eq(r.uncovered.length===2,'unread bytes not zero');
 const zero={x:{before:null,after:B('')}};r=review(zero,[],[]);eq(r.uncovered.length===0,'empty file');
 const [entry]=sourceReport(zero,{x:{beforeRevision:'v1',afterRevision:'v2'}});
 eq(entry.before.bytes===null && entry.after.bytes===0 && entry.before.revision==='v1' && entry.after.revision==='v2','absent and present empty sources retain their revision labels');
 const growth={x:{before:B('a'),after:B('abc')}};r=review(growth,[{id:'whole',source:'x',before:[0,1],after:[0,3]},{id:'new',source:'x',before:null,after:[1,3]}],[]);eq(r.uncovered.length===0&&r.changes.length===2,'overlap and new occurrence');
 for(const bad of [
  ()=>review(42,[],[]),
  ()=>review(a,[...os,os[0]],edges),
  ()=>review(a,[{id:'x',source:'no',before:null,after:[0,1]}],[]),
  ()=>review(a,[{id:'x',source:'a',before:[0,9],after:null}],[]),
  ()=>review(a,os,[{id:'bad',members:['missing'],reason:'x'}])
 ]){let rejected=false;try{bad()}catch{rejected=true}eq(rejected,'malformed input rejected')}
 return tests
}
function spacingTest(){
let cases=0;
for (let b=2;b<=7;b++) for(let n=2;n<=8;n++){
 const k=n-1; const rep=m=>{let r=0;for(let i=0;i<m;i++)r=r*b+1;return r};
 for(let c=0;c<3**k;c++){
 let x=c;const g=Array.from({length:k},()=>{let d=x%3;x=Math.floor(x/3);return d-1});let A=g.map((v,i)=>v===-1?i:-1).filter(x=>x>=0);if(!A.length)continue;
 let D=0;for(let h=0;h<2**A.length;h++){
 const z=g.slice();let pop=0;A.forEach((p,j)=>{z[p]=(h>>j)&1;pop+=z[p]});
 let s=0,cur=1;for(let p of z){if(p)cur=cur*b+1;else{s+=cur;cur=1}}s+=cur;
 D+=(-1)**(A.length-pop)*s;
 }
 let a=A[0],z=A[A.length-1],left=0,right=0;
 while(a-left-1>=0&&g[a-left-1]===1)left++;
 while(z+right+1<k&&g[z+right+1]===1)right++;
 const expected=g.slice(a,z+1).includes(0)?0:(b-1)*b**(z-a)*rep(left+1)*rep(right+1);
 if(D!==expected)throw Error(JSON.stringify({b,g,A,D,expected}));cases++;
 }
}
return cases
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) {
  try {
    const arg=process.argv[2];
    if(arg==='--self-test' && process.argv.length===3){
      console.log(JSON.stringify({mechanicalChecks:check(review),spacingContexts:spacingTest()}));
    } else {
      if(!arg||process.argv.length!==3)throw new Error('Usage: presentation-review.mjs MANIFEST.json | --self-test');
      const p=resolve(arg), m=JSON.parse(readFileSync(p,'utf8'));
      if(!isSourceMap(m.sources)||!Array.isArray(m.occurrences)||!Array.isArray(m.groups))throw new Error('Expected sources object, occurrences array, groups array');
      const sources=Object.create(null);
      for(const [id,s] of Object.entries(m.sources)){
        const source={};
        for(const k of ['before','after']){
          if(typeof s[k+'Revision']!=='string'||!s[k+'Revision'].trim())throw new Error('Supply revision labels for '+id);
          if(s[k]===null)source[k]=null;
          else if(typeof s[k]==='string'&&s[k])source[k]=readFileSync(resolve(dirname(p),s[k]));
          else throw new Error('Supply a path or explicit null for '+id);
        }
        sources[id]=source;
      }
      const r=review(sources,m.occurrences,m.groups);
      console.log(JSON.stringify({...r,sources:sourceReport(sources,m.sources)},null,2));
      if(r.uncovered.length)process.exitCode=1;
    }
  } catch(e) { console.error(e.message); process.exitCode=2; }
}
