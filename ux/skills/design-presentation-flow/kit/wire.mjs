// Wireframes: each screen is written once in content.mjs and drawn by hand in the wireflow.
import {arrow,P,BLUE} from './sketch.mjs'
import {flow} from './flow.mjs'
const same=v=>String(v).split(' ').join('').toUpperCase()
// The helpers a screen is written with.
export function ui(state){
 const u={state,
  h:(t,c='')=>`<h2 class="${c}">${t}</h2>`,
  p:(t,c='')=>`<p class="${c}">${t}</p>`,
  head:(t,s)=>`<div><h2>${t}</h2>${s?`<p>${s}</p>`:''}</div>`,
  pic:(s,c='')=>`<div class="${c}">${s}</div>`,
  note:t=>`<div class="note">${t}</div>`,
  clock:t=>`<div class="clock">${t}</div>`,
  text:k=>state[k],
  key:(t,c='')=>`<div class="k ${c}">${t}</div>`,
  keys:(...k)=>`<div class="keys">${k.join('')}</div>`,
  pair:(...k)=>`<div class="pair">${k.join('')}</div>`,
  done:t=>`<div class="k done">${t}</div>`,
  // shown only while state[name] is (or, with not, isn't) the value
  when:(k,v,h,not)=>(same(state[k])==same(v))!=!!not?h:'',
  field:(label,k)=>`<label class="f"><span>${label}</span><div class="in">${state[k]}</div></label>`,
  list:(rows,o={})=>`<div class="list${o.tall?' tall':''}">${rows.map((r,i)=>`<div class="li${o.hot===i?' hot':''}${i<(o.past||0)?' past':''}"><b>${r[0]}</b>${r[2]?`<s>${r[2]}</s>`:''}<span>${r[1]}</span></div>`).join('')}</div>`,
  // options that set state[name]: [value, title, small text]
  chips:(k,opts)=>`<div class="three" style="grid-template-columns:repeat(${opts.length},1fr)">${opts.map(([v,t,s])=>`<div class="chip ${u.on(k,v)}"><b>${t}</b><span>${s}</span></div>`).join('')}</div>`,
  // two pictures side by side; the chosen one is bigger
  sides:(k,opts)=>`<div class="two">${opts.map(([v,t,s])=>`<div class="side ${u.on(k,v)}"><div class="w">${s}</div><b>${t}</b></div>`).join('')}</div>`,
  shutter:()=>'<i class="shot"></i>',
  toggle:(k,t,s)=>`<div class="sw"><span><b>${t}</b><span>${s}</span></span><i class="t ${u.on(k,true)}"><em></em></i></div>`,
  on:(k,v)=>same(state[k])==same(v)?'on':''}
 return u}
const phone=(c,n,st='')=>`<div class="ph${c.wire.dark?.includes(n)?' dark':''}" style="${st}">${c.wire.screens[n].html(ui(c.wire.state))}</div>`
const tip=(x,y,d,col)=>{const [u,v]={r:[-1,0],l:[1,0],d:[0,-1],u:[0,1]}[d];return P(`M${x+u*20-v*14} ${y+v*20-u*14}L${x} ${y}L${x+u*20+v*14} ${y+v*20+u*14}`,{stroke:col,strokeWidth:5,roughness:.6})}
const at=(x,y,w,st='')=>`left:${Math.round(x)}px;top:${Math.round(y)}px;width:${Math.round(w)}px;${st}`
// One board for each journey, 1920 wide: [width, height, html]
export function wireflow(c,j){
 const f=flow(j),k=f.k,col=l=>l.kind=='time'?'#222':BLUE
 return [1920,f.h,`<div class="title" style="left:48px;top:30px">Wireflow · ${j.name}</div>`+f.groups.map(g=>`<div class="grp" style="${at(g.x,g.y,g.w)}height:${Math.round(g.h)}px"><div class="hand">${g.title}</div></div>`).join('')
 +f.screens.map(s=>`<div class="hand" style="${at(s.x-60,s.y-50,390*k+120)}text-align:center;font-size:${k<1?27:32}px;line-height:42px;white-space:nowrap">${s.title}</div><div style="${at(s.x,s.y,390*k)}height:${800*k}px">${phone(c,s.id,`transform:scale(${k});transform-origin:0 0`)}</div>`).join('')
 +`<svg viewBox="0 0 1920 ${f.h}" style="left:0;top:0;width:1920px;height:${f.h}px;pointer-events:none" aria-hidden="true">${f.lines.map(l=>arrow('M'+l.pts.map(p=>p.join(' ')).join('L'),col(l))+tip(...l.pts.at(-1),l.dir,col(l))).join('')}</svg>`
 +f.lines.map(l=>`<div class="hand" style="left:${Math.round(l.x)}px;bottom:${Math.round(f.h-l.y)}px;width:${Math.round(l.w)}px;text-align:${l.left?'left':'center'};font-size:28px;line-height:32px;color:${col(l)};text-wrap:balance">${l.label}</div>`).join('')]}
