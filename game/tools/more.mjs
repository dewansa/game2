// Run after map.mjs: adds the phone booths and leaf piles in more.json, and the skate spot, to map.json.
import fs from 'fs'; const d=new URL('.',import.meta.url).pathname,m=JSON.parse(fs.readFileSync(d+'../map.json')); m.objs=m.objs.filter(o=>!/^m\d+$/.test(o.id)); JSON.parse(fs.readFileSync(d+'more.json')).forEach((o,i)=>m.objs.push({id:'m'+i,...o}));
const slab=[566,1092,606,1116],path=[584.4,1067,587.6,1092],box=(id,b)=>({id,sp:'w',m:id==='sk1'?'t09':'t22',p:[[b[0],b[1]],[b[2],b[1]],[b[2],b[3]],[b[0],b[3]]],o:1});
m.areas=m.areas.filter(a=>!/^sk/.test(a.id)); m.areas.push(box('sk1',slab),box('sk2',path)); m.objs=m.objs.filter(o=>![slab,path].some(b=>/^[gps]/.test(o.k)&&o.x>b[0]-2.2&&o.x<b[2]+2.2&&o.y>b[1]-2&&o.y<b[3]+2.2&&!/^p16$/.test(o.k)));
[['p20',570.6,1117.6,180],['p20',579,1117.6,180],['p16',565,1091,0],['p16',607,1117,0]].forEach(([k,x,y,r],i)=>m.objs.push({id:'m9'+i,k,x,y,r}));
fs.writeFileSync(d+'../map.json',JSON.stringify(m)); console.log(m.objs.length)
