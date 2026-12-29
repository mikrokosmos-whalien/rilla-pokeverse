import {readFileSync} from 'node:fs';
for(const [file,key] of [['collection','id'],['evolution-candidates','snapshotId']]){
 const data=JSON.parse(readFileSync(`data/${file}.json`));
 if(!Array.isArray(data.records))throw Error(`${file}: records missing`);
 const ids=new Set();
 for(const r of data.records){
  if(!r[key]||ids.has(r[key]))throw Error(`${file}: missing or duplicate ID ${r[key]}`);
  ids.add(r[key]);
  if(!r.pokemon || !Number.isInteger(r.cp) || r.cp<10)throw Error(`${r[key]}: invalid Pokémon or CP`);
  if(file==='collection'){
   if(!['Keep','Review','Verify current','Transferred','Evolved','No longer owned'].includes(r.status))throw Error(`${r.id}: unknown status`);
   const ivs=[r.attack,r.defence,r.hpIV];
   for(const iv of ivs)if(iv!==null&&(!Number.isInteger(iv)||iv<0||iv>15))throw Error(`${r.id}: invalid IV`);
   if(ivs.every(v=>v!==null)&& (r.ivPercent===null||Math.abs(r.ivPercent-ivs.reduce((a,b)=>a+b,0)/45)>1e-8))throw Error(`${r.id}: IV percentage mismatch`);
  }
 }
 if(data.metadata.recordCount!==data.records.length)throw Error(`${file}: metadata count mismatch`);
 console.log(`${file}: ${ids.size} records validated`);
}
