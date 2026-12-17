// node kit/build.mjs <project folder> <output folder>
// Reads <project>/content.mjs. Writes out/project (the canvas) and out/live (the live prototype page).
import fs from 'fs';import path from 'path';import {fileURLToPath,pathToFileURL} from 'url'
import * as ux from './ux.mjs';import * as wire from './wire.mjs';import {flow} from './flow.mjs';import {look} from './looks.mjs'
const K=path.dirname(fileURLToPath(import.meta.url)),SRC=path.resolve(process.argv[2]),OUT=path.resolve(process.argv[3])
const c=(await import(pathToFileURL(SRC+'/content.mjs'))).default,read=f=>fs.readFileSync(f,'utf8')
const meta=fs.existsSync(SRC+'/project.json')?JSON.parse(read(SRC+'/project.json')):{}
fs.mkdirSync(OUT+'/project/pics',{recursive:true});fs.cpSync(K+'/pics',OUT+'/project/pics',{recursive:true})
if(fs.existsSync(SRC+'/pics'))fs.cpSync(SRC+'/pics',OUT+'/project/pics',{recursive:true})
const skin=look(meta),css={ux:'body{margin:0}a{color:inherit}a:hover{color:inherit}\n'+skin.css+read(K+'/boards.css'),wire:'body{margin:0}a{color:#0b5cad}a:hover{color:#083f78}\n'+read(K+'/wire.css')}
const boards={},order=[],steps={}
const add=(step,file,title,x,y,w,h,body,kind,extra={})=>{
 fs.writeFileSync(`${OUT}/project/${file}.dc.html`,`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>${title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shantell+Sans:wght@500;600;700;800&amp;family=Figtree:wght@400;500;600;700${skin.font=='Figtree'?'':`&amp;family=${skin.font.replaceAll(' ','+')}:wght@400;500;600;700`}&amp;display=swap">
<style>
${css[kind]}</style>
</helmet>
<div class="${kind=='ux'?'dg-board':'b'}" style="position:relative;width:${w}px;height:${h}px;${kind=='ux'?'':'background:#ffffff;'}overflow:hidden">
${body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":${w},"height":${h}}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>
`)
 boards[file+'.dc.html']={x,y,w,h,title,page:'presentation',...extra};order.push(file+'.dc.html');(steps[step]??=[]).push(file+'.dc.html')}
const R=2000,low=t=>t.toLowerCase();let y=4800
add('1-brief','Main','Brief',0,0,1920,1080,ux.brief(c),'ux')
if(c.links?.length)add('6-brand','Links','Brand book and design system',R,0,1920,620,ux.links(c),'ux',{is_interactive:true})
c.profiles.forEach((p,i)=>add('2-profiles','Profile-'+(i+1),`Profile ${i+1}: ${low(p.title)}`,i*R,1200,1920,1080,ux.profile(p,i),'ux'))
c.journeys.forEach((j,i)=>add('3-journeys','Journey-'+(i+1),`${c.journeyName}: ${low(j.title)}`,i*R,2400,1920,1080,ux.journey(j,c),'ux'))
c.blueprints.forEach((p,i)=>add('4-blueprints','Blueprint-'+(i+1),`${c.blueprintName}: ${low(c.journeys[i].title)}`,i*R,3600,1920,1080,ux.blueprint(p,c.journeys[i],c),'ux'))
c.wire.journeys.forEach((j,i)=>{const [w,h,b]=wire.wireflow(c,j);add('5-wireflow','Wireflow-'+(i+1),'Wireflow: '+low(j.name),i*R,4800,w,h,b,'wire');y=Math.max(y,4800+h+120)})
// The links appear when their addresses are in content.mjs and project.json, so the steps before them build without them
if(meta.live){fs.cpSync(SRC+'/live.webp',OUT+'/project/pics/live.webp');add('7-prototype','Live-prototype','Prototype',0,y,1920,900,ux.live(c,meta.live),'ux',{is_interactive:true})}
if(meta.live&&fs.existsSync(SRC+'/before.webp')){fs.cpSync(SRC+'/before.webp',OUT+'/project/pics/before.webp');add('8-redesign','Redesign','The redesign',R,y,1920,740,ux.before(c),'ux')}
const notes={'t-process':{x:0,y:-280,text:c.name,kind:'title1',maxW:3920,w:240,page:'presentation'}}
const index=upto=>{const files=order.filter(f=>Object.entries(steps).some(([s,l])=>s<=upto&&l.includes(f)))
 return JSON.stringify({v:3,createdOnFiles:{v:1,at:meta.createdAt||new Date().toISOString().slice(0,19)+'Z'},title:'Canvas: '+c.name,launch:{view:'canvas'},attachments:{},pages:[{id:'presentation',name:'Presentation'}],boards:Object.fromEntries(files.map(f=>[f,boards[f]])),order:files,notes,designSystems:[]})}
fs.writeFileSync(OUT+'/project/canvas.json',index('9'))
for(const s of Object.keys(steps))fs.writeFileSync(`${OUT}/canvas-${s}.json`,index(s))
// The text of the Brief, for its own tab
const B=c.brief,ol=l=>l.map((v,i)=>`${i+1}. ${v}`).join('\n')
fs.writeFileSync(OUT+'/brief.md',`# Brief: ${c.name}

## What it is

${B.what[0]}.

## What it’s for

${B.why[0]}

## Main functions

${ol(B.functions.map(f=>f[0]))}

## Main profiles

${ol(c.profiles.map(p=>p.title))}

## Target audience

${(B.audience||[]).map(a=>`- ${a[0]} ${a[1]}`).join('\n')}
`)
// The prototype page: the kit's page, the project's screens (live/proto.js), its design system and pictures, and the flows
if(fs.existsSync(SRC+'/live/ds')){const L=OUT+'/live';fs.rmSync(L,{recursive:true,force:true});fs.cpSync(K+'/live',L,{recursive:true});fs.cpSync(SRC+'/live',L,{recursive:true})
 const w=c.wire;fs.writeFileSync(L+'/flows.js',`window.APP=${JSON.stringify({state:w.state,switches:w.switches||[],journeys:w.journeys.map(j=>({name:j.name,pic:j.pic,start:j.flow[0][0],flow:flow(j),map:flow(j,.62)})),screens:Object.fromEntries(Object.entries(w.screens).map(([k,v])=>[k,{step:v.step,hint:v.hint}]))})};\n`)
 fs.writeFileSync(L+'/index.html',read(K+'/live/index.html').replaceAll('{{NAME}}',c.name))}
// Ready file lists for publish_files, one per step
const list=(dir,base)=>fs.readdirSync(dir,{recursive:true,withFileTypes:true}).filter(e=>e.isFile()).map(e=>{const p=path.join(e.parentPath||e.path,e.name);return {as:base+path.relative(dir,p),path:p}})
const pub={};for(const s of Object.keys(steps).sort())pub[s]=[...steps[s].map(f=>({as:'project/'+f,path:`${OUT}/project/${f}`})),...(s<'6'?s=='1-brief'?list(OUT+'/project/pics','project/pics/').filter(f=>!/(live|before)\.webp$/.test(f.as)):[]:list(OUT+'/project/pics','project/pics/')),{as:'project/canvas.json',path:`${OUT}/canvas-${s}.json`}]
if(fs.existsSync(OUT+'/live'))pub.prototype=list(OUT+'/live','')
fs.writeFileSync(OUT+'/publish.json',JSON.stringify(pub))
console.log(Object.entries(pub).map(([s,l])=>`${s}: ${l.length} files`).join('\n'))
