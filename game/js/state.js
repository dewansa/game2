// The saved game: one plain object, kept in this browser only.
const KEY='hlspro.save.1',SET='hlspro.set.1';
export const fresh=()=>({v:1,money:500,hp:100,food:80,energy:90,t:150,day:1,look:{skin:'#e0ac85',hair:'short',hairC:'#2a1d16',top:'#5a2f92',pants:'#3a4a66',wear:'',gender:'x'},x:null,y:null,home:'home',homes:['home'],cars:[],inv:[],store:[],fur:{},job:null,jobsDone:{},loan:null,contacts:['911'],msgs:[],photos:[],seen:null,flags:{},stats:{km:0,earned:0,jobs:0,places:0},pets:[],biz:[],apps:1,paint:{},w:'sunny',orders:[]});
export let G=fresh(); export const has=()=>{try{return !!localStorage.getItem(KEY)}catch{return false}};
export function save(){try{localStorage.setItem(KEY,JSON.stringify(G));return true}catch(e){return false}}
export function load(){try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&s.v===1){G=Object.assign(fresh(),s);return true}}catch{}return false}
export function reset(){G=fresh();try{localStorage.removeItem(KEY)}catch{}}
const coarse=typeof matchMedia!=='undefined'&&matchMedia('(pointer:coarse)').matches;
export const DEFKEYS={up:'KeyW',down:'KeyS',left:'KeyA',right:'KeyD',use:'KeyX',use2:'KeyV',sprint:'KeyN',phone:'KeyC',bag:'KeyZ',menu:'Escape',sigL:'KeyQ',sigR:'KeyE',brake:'Space',horn:'KeyH'};
export const O={gfx:'med',units:'mph',country:'USA',flat:false,shake:1,help:true,vol:{master:.9,sfx:1,ambient:.8,music:.55},keys:{...DEFKEYS},touch:coarse};
try{const s=JSON.parse(localStorage.getItem(SET));if(s){Object.assign(O,s,{keys:{...DEFKEYS,...s.keys},vol:{...O.vol,...s.vol}})}}catch{}
export const saveOpt=()=>{try{localStorage.setItem(SET,JSON.stringify(O))}catch{}};
