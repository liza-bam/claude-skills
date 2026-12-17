// The look chosen in the diagram-maker panel, as variables for boards.css. project.json: {look:1-4, primary, secondary, font:'sans'|'serif'}
const soft={bg:'#ffffff',on:'#1f2d38',ink:'#1f2d38',soft:'#4a5963',card:'#ffffff',line:'#d3dee4',lw:'2px',r:'18px',shadow:'0 4px 14px rgba(31,45,56,.08)',people:'#e6f3f5',system:'#f1f5f7',lane:'0',c1:'#2a6f9e',c2:'#b9523d',c3:'#2c7a68',to:'#1c78bd',from:'#d9432b',grid:'none',plate:'none',font:'Figtree'}
const LOOKS={1:soft,
 2:{...soft,bg:'#1b4c88',on:'#ffffff',ink:'#0d2a4f',soft:'#e4eefb',card:'#eef5ff',line:'#ffffff',shadow:'none',people:'#20599b',system:'#1e5394',lane:'2px dashed #a9c9ef',c1:'#0f6fc4',c2:'#a8432f',c3:'#1f7a62',to:'#9fdcff',from:'#ffb3a3',grid:'linear-gradient(rgba(255,255,255,.1) 1px,transparent 1px) 0 0/40px 40px,linear-gradient(90deg,rgba(255,255,255,.1) 1px,transparent 1px) 0 0/40px 40px',plate:'#eef5ff',font:'IBM Plex Sans'},
 3:{...soft,on:'#111111',ink:'#111111',soft:'#333333',line:'#111111',lw:'3.5px',r:'6px',shadow:'7px 7px 0 #111111',people:'#dfe8f3',system:'#eceff3',c1:'#2f5fc0',c2:'#c23b2a',font:'Space Grotesk'},
 4:{...soft,people:'#e9f3f3',system:'#faf2ef',c1:'#197979',c2:'#b0532f',to:'#197979',from:'#b0532f',font:'Source Serif 4'}}
const mix=(h,k)=>'#'+[1,3,5].map(i=>Math.round(parseInt(h.slice(i,i+2),16)*k+255*(1-k)).toString(16).padStart(2,'0')).join('')
const lum=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.03928?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0)
// white words go on these colours, so a light one is darkened until they read
const deep=h=>{while(1.05/(lum(h)+.05)<4.5)h='#'+[1,3,5].map(i=>Math.round(parseInt(h.slice(i,i+2),16)*.94).toString(16).padStart(2,'0')).join('');return h}
export function look(m){
 const v={...LOOKS[m.look||1]}
 if(m.primary){v.c1=deep(m.primary);if(m.look!=2){v.people=mix(m.primary,.12);v.to=v.c1}}
 if(m.secondary)v.c3=deep(m.secondary)
 if(m.font)v.font=m.font=='serif'?'Source Serif 4':m.look==2?'IBM Plex Sans':m.look==3?'Space Grotesk':'Figtree'
 return {font:v.font,css:`:root{${Object.entries(v).map(([k,x])=>`--${k}:${k=='font'?`"${x}",sans-serif`:x}`).join(';')}}\n`}}
