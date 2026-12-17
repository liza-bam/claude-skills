// The prototype page, the same for every app: the flows step by step, the working phone, and a map of all the screens.
// It knows nothing about the app. proto.js sets window.PROTO = {
//  screens: {name: component}, each gets {go, S, set, still}
//    go(screen, {changes}) moves on; S is the state; set({changes}) keeps a change without moving; still: a small picture in a flow, nothing may run
//  and, only when needed:
//  resolve(screen, S): the real screen, when it depends on the state      skip(S): where Next goes from a screen that waits
//  jump(screen, S): changes to the state when a screen is opened from a flow      say(S): {step, hint} in place of the texts in content.mjs
//  ring: [screens that shake]      logo: an element      icon(name): an element for a flow's menu key }
{
const A=window.APP,X=window.PROTO,$=id=>document.getElementById(id),el=React.createElement,J=A.journeys,ALL=J.length
const S={...A.state,at:J[0].start},flowOf=n=>J.findIndex(j=>j.flow.screens.some(s=>s.id===n)),keep=()=>Object.fromEntries(A.switches.map(([k])=>[k,S[k]]))
let view=0,past=[],root,slots=[],turn=0
// A flow as a drawing, 1920 wide
const px=n=>Math.round(n)+'px',at=(x,y,w,h)=>`left:${px(x)};top:${px(y)};width:${px(w)}${h?`;height:${px(h)}`:''}`
function board(f){
 const k=f.k,tip=({pts,dir,kind})=>{const [x,y]=pts.at(-1),[u,v]={r:[-1,0],l:[1,0],d:[0,-1],u:[0,1]}[dir];return `<path class="${kind} tip" d="M${x+u*16-v*12} ${y+v*16-u*12}L${x} ${y}L${x+u*16+v*12} ${y+v*16+u*12}"/>`}
 return `<h2 class="ttl">${f.title}</h2>`+f.groups.map(g=>`<div class="grp" style="${at(g.x,g.y,g.w,g.h)}"><b>${g.title}</b></div>`).join('')
 +f.screens.map(s=>`<div class="name" style="${at(s.x-70,s.y-46,390*k+140)}">${s.title}</div><div class="slot" data-n="${s.id}" inert style="${at(s.x,s.y,390*k,800*k)}"><div style="transform:scale(${k})"></div></div><button type="button" class="node" data-n="${s.id}" aria-label="${s.title}" style="${at(s.x,s.y,390*k,800*k)};border-radius:${px(56*k)}"></button>`).join('')
 +f.lines.map(l=>`<div class="lab ${l.kind}" style="left:${px(l.x)};bottom:calc(100% - ${px(l.y)});width:${px(l.w)}${l.left?';text-align:left':''}">${l.label}</div>`).join('')
 +`<svg viewBox="0 0 1920 ${f.h}" aria-hidden="true">${f.lines.map(l=>`<circle class="${l.kind}" cx="${l.pts[0][0]}" cy="${l.pts[0][1]}" r="7"/><path class="${l.kind}" d="M${l.pts.map(p=>p.join(' ')).join('L')}"/>`+tip(l)).join('')}</svg>`}
const Phone=({n,...p})=>el(X.screens[n],p)
function go(n,set,back){
 n=X.resolve?.(n,S)||n
 if(!back)past.push({...S})
 if(n===J[0].start&&!back)Object.assign(S,A.state,keep())
 Object.assign(S,set,{at:n});if(view<ALL&&flowOf(n)>=0)view=flowOf(n)
 turn++;draw()}
function draw(){
 const i={...A.screens[S.at],...X.say?.(S)},my=turn;$('step').textContent=i.step;$('hint').textContent=i.hint;$('back').disabled=!past.length
 root=root||ReactDOM.createRoot($('phone'))
 // a screen that has been left can't move the app on
 root.render(view===ALL?null:el(Phone,{key:turn,n:S.at,S:{...S},set:x=>Object.assign(S,x),go:(n,s)=>my===turn&&go(n,s)}))
 $('phone').className=X.ring?.includes(S.at)&&view<ALL?'ring':''
 if($('map').dataset.view!==String(view)){$('map').dataset.view=view;slots.forEach(r=>r.unmount())
  $('map').innerHTML=(view<ALL?[J[view].flow]:J.map(j=>j.map)).map(f=>`<div class="frame" data-h="${f.h}"><div class="b" style="height:${f.h}px">${board(f)}</div></div>`).join('')
  slots=[...document.querySelectorAll('.slot')].map(e=>{const r=ReactDOM.createRoot(e.firstChild);r.render(el(Phone,{n:e.dataset.n,S:{...A.state},still:true,go(){},set(){}}));return r})}
 document.body.classList.toggle('all',view===ALL)
 document.querySelectorAll('.node').forEach(n=>n.classList.toggle('on',view<ALL&&n.dataset.n===S.at))
 $('nav').querySelectorAll('button').forEach((b,k)=>b.setAttribute('aria-current',String(k===view)));size()}
function size(){
 const wide=innerWidth>600,side=matchMedia('(max-width:900px),(max-width:1200px) and (orientation:portrait)').matches,fit=!side||wide&&view===ALL,f=$('fit'),m=$('map'),fr=[...m.children],top=wide?(innerHeight-90)*.52:1e9
 f.classList.add('sizing');$('phone').style.zoom=.1
 const tall=fr.reduce((s,e)=>s+ +e.dataset.h,0),k=Math.min((m.clientWidth-32)/1920,(fit?m.clientHeight-32-16*(fr.length-1):top)/tall)
 fr.forEach(e=>{e.style.width=1920*k+'px';e.style.height=e.dataset.h*k+'px';e.firstChild.style.transform=`scale(${k})`})
 $('phone').style.zoom=Math.min(1,f.clientWidth/390,wide?f.clientHeight/800:1)
 // a new size must not start anything moving
 $('phone').querySelectorAll('*').forEach(e=>getComputedStyle(e).transform);f.classList.remove('sizing')}
$('nav').innerHTML=[...J.map(j=>j.name),'All screens'].map(t=>`<button type="button"><span></span>${t}</button>`).join('')
$('nav').querySelectorAll('button').forEach((b,k)=>{b.addEventListener('click',()=>{view=k;k<ALL?go(J[k].start,{...A.state,...keep()}):(turn++,draw())});const i=X.icon?.(k<ALL?J[k].pic:'all');i&&ReactDOM.createRoot(b.firstChild).render(i)})
if(X.logo)ReactDOM.createRoot($('logo')).render(X.logo)
$('map').addEventListener('click',e=>{const n=e.target.closest('.node')?.dataset.n;if(!n)return;view=flowOf(n);go(n,X.jump?.(n,S))})
// Next presses the main key of the screen: the one inside data-next, or the first key
$('next').addEventListener('click',()=>{const to=X.skip?.(S);if(to)return go(to);const p=$('phone'),q=p.querySelector('[data-next]');(q?.matches('button')?q:q?.querySelector('button')||p.querySelector('button:not([disabled])'))?.click()})
$('back').addEventListener('click',()=>{const p=past.pop();if(p)go(p.at,{...p,...keep()},true)})
// switches: [state name, label]: something that happens to the app, to try it: no internet, no GPS
A.switches.forEach(([k,label])=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.setAttribute('aria-pressed','false');b.onclick=()=>{S[k]=!S[k];b.setAttribute('aria-pressed',String(S[k]))};document.querySelector('.bar').append(b)})
addEventListener('resize',size)
draw()
}
