// Brief, profiles, journeys and blueprints: 1920 x 1080, drawn from the content file.
const W=1920,H=1080,M=48,TODAY='var(--c2)',APP='var(--c1)',HELP='var(--c3)',LINE='var(--soft)'
const pic=n=>`pics/${n}.webp`
const box=(x,y,w,h)=>`position:absolute;left:${Math.round(x)}px;top:${Math.round(y)}px;width:${Math.round(w)}px;height:${Math.round(h)}px;`
const T=(x,y,w,v,c,st='')=>`<div class="${c}" style="position:absolute;left:${Math.round(x)}px;top:${Math.round(y)}px;width:${Math.round(w)}px;${st}">${v}</div>`
const head=(kind,topic,cap)=>T(M,34,W-2*M,`<b>${kind}</b> · ${topic}`,'title')+T(M,H-46,W-2*M,cap,'cap')
const lane=(x,y,w,h,c,l)=>`<div class="lane ${c}" style="${box(x,y,w,h)}"></div>`+(l?T(x+22,y+h/2-24,190,l,'lab'):'')
const card=(x,y,w,h,im,t,c='row',px=96)=>`<div class="card ${c}" style="${box(x,y,w,h)}">${im?`<img src="${pic(im)}" alt="" style="width:${px}px;height:${px}px">`:''}<span>${t}</span></div>`
const svg=d=>`<svg viewBox="0 0 ${W} ${H}" style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;pointer-events:none" aria-hidden="true">${d}</svg>`
const cols=(n,L)=>{const g=n>5?16:26,w=(W-M-8-L-(n-1)*g)/n;return Array.from({length:n},(_,i)=>[L+i*(w+g),w])}
const num=i=>`<b class="n">${i+1}</b>`

export function brief(c){
 const fw=W-2*M-8,hw=(fw-28)/2,cw=(fw-56)/3,F=c.brief.functions.length,f4=F>3,fc=(fw-28*(F-1))/F;let b=head('Brief',c.name,c.brief.source||'Not included: '+c.brief.notIncluded)
 ;[['What it is',...c.brief.what],['What it’s for',...c.brief.why]].forEach(([h,v,im],i)=>{b+=`<div class="card lead" style="${box(M+i*(hw+28),122,hw,212)}"><img src="${pic(im)}" alt="" style="width:140px;height:140px"><span><em>${h}</em>${v}</span></div>`})
 b+=T(M,360,900,'Main functions','step');c.brief.functions.forEach(([v,im],i)=>{b+=card(M+i*(fc+28),420,fc,220,im,num(i)+v,f4?'fun four':'fun',f4?92:120)})
 const n=c.profiles.length,area=n==2?cw*1.5+14:fw*.56,pw=(area-28*(n-1))/n,x=M+n*(pw+28),lw=(M+fw-x-28*(c.brief.likes.length-1))/c.brief.likes.length
 b+=T(M,668,900,'Main profiles','step');c.profiles.forEach((p,i)=>{b+=card(M+i*(pw+28),728,pw,280,p.pic,num(i)+p.title,'col',130)})
 if(!c.brief.likes.length){const lw=(M+fw-x-56)/3;b+=T(x,668,900,'Target audience','step');c.brief.audience.forEach(([n,l],i)=>{b+=`<div class="stat" style="${box(x+i*(lw+28),728,lw,280)}"><b style="font-size:${n.length>4?52:84}px">${n}</b><span>${l}</span></div>`});return b}
 b+=T(x,668,900,'The client likes','step');c.brief.likes.forEach(([v,cs],i)=>{b+=`<div class="card like" style="${box(x+i*(lw+28),728,lw,280)}"><div class="sw">${cs.map(k=>`<i style="background:${k}"></i>`).join('')}</div><span>${v}</span></div>`})
 return b}
export function profile(p,i){
 const y=128,x=M+540,w=W-M-x-8,a=(w-56)/3,h=(w-28)/2
 return head('Profile '+(i+1),p.title,p.source+' The problem and what would help are assumptions.')+lane(M,y,500,890,'people')+`<img class="face" src="${pic(p.pic)}" alt="" style="${box(M+90,y+130,320,320)}">`+T(M+16,y+500,468,p.who,'who')
 +p.asks.map(([im,q],k)=>card(x+k*(a+28),y,a,300,im,q,'col',130)).join('')
 +p.numbers.map(([n,l],k)=>`<div class="stat" style="${box(x+k*(h+28),y+326,h,240)}"><b>${n}</b><span>${l}</span></div>`).join('')
 +[['The problem',p.problem,TODAY],['What would help',p.help,HELP]].map(([t,v,c],k)=>`<div class="card solid" style="${box(x+k*(h+28),y+590,h,300)}background:${c}"><em>${t}</em><span>${v}</span></div>`).join('')}
export function journey(j,c){
 const L=M+200,k=cols(j.steps.length,L),h=262,y1=184,yc=478,y2=748,ch=238,t=j.steps.length>3
 let b=head(c.journeyName,j.head||j.title,(c.route||'')+' The feelings are assumptions until real people try it.')
 k.forEach(([x,w],i)=>{b+=T(x,118,w,`${j.from+i} · ${j.steps[i]}`,'step')})
 ;[[y1,'With<br>the app',APP,j.app],[y2,'Today',TODAY,j.today]].forEach(([y,l,col,row])=>{b+=`<div class="tag" style="${box(M,y,176,h)}background:${col}">${l}</div>`
  row.forEach((r,i)=>{const [x,w]=k[i];if(r.options){const g=16,s=(w-(r.options.length-1)*g)/r.options.length;r.options.forEach(([a,v,best],q)=>{b+=`<div class="pick${best?' best':''}" style="${box(x+q*(s+g),y,s,h)}"><b>${a}</b><span>${v}</span></div>`})}else b+=card(x,y,w,h,r[0],r[1],j.steps.length>5?'col tight six':t?'col tight':'col',t?104:130)})})
 b+=lane(M,yc,W-2*M,ch,'system')+T(M+22,yc+20,220,'Feels good','lab')+T(M+22,yc+ch-66,220,'Feels bad','lab')
 return b+svg([[j.feels[0],'var(--from)'],[j.feels[1],'var(--to)']].map(([f,col])=>{const p=k.map(([x,w],i)=>[x+w/2,yc+ch-40-(ch-80)*f[i]]);return `<path d="M${p.map(q=>q.map(Math.round).join(' ')).join('L')}" style="stroke:${col}" stroke-width="8" fill="none" stroke-linejoin="round"></path>`+p.map(q=>`<circle cx="${Math.round(q[0])}" cy="${Math.round(q[1])}" r="18" style="fill:${col};stroke:var(--system)" stroke-width="6"></circle>`).join('')}).join(''))}
// Blue arrows go to the system, red ones come from it.
const TO='var(--to)',FROM='var(--from)',way=(x,y0,y1,c)=>{const v=y1>y0?1:-1;return `<path d="M${x} ${y0}V${y1-v*12}" style="stroke:${c}" stroke-width="5"></path><path d="M${x-11} ${y1-v*17}h22L${x} ${y1}z" style="fill:${c}"></path>`}
// net: the internet source of each step; an empty one means there is no internet any more. arrows: one letter per gap, up, down or both.
export function blueprint(p,j,c){
 const six=j.steps.length>5,L=M+(six?166:190),k=cols(j.steps.length,L),s=j.steps.length>3,LH=136,ys=[164,344,546,716,886],px=six?58:s?68:88,pad=six?4:14,rows=[p.person,p.screen,p.app,p.phone,p.net]
 let b=T(M,34,W-2*M,c.blueprintName+' · '+p.title,'title',p.loop?'font-size:46px':'')+T(M,H-44,W-2*M,p.note,'cap'),a=`<path d="M${L} 513H${W-M}" style="stroke:${LINE}" stroke-width="3" stroke-dasharray="16 12"></path>`
 k.forEach(([x,w],i)=>{b+=T(x,106,w,`${j.from+i} · ${j.steps[i]}`,'step')})
 ;(c.rows||['Person','Screen','App','Phone','Internet']).forEach((n,i)=>{b+=lane(M,ys[i],W-2*M,LH,i<2?'people':'system',n)})
 b+=T(M+22,481,200,'Frontstage','zone')+T(M+22,514,200,'Backstage','zone')
 rows.forEach((r,q)=>r.forEach((v,i)=>{if(v)b+=card(k[i][0],ys[q]+12,k[i][1]-pad,LH-24,v[0],v[1],six?'row small sm6':s?'row small':'row',px)}))
 const off=p.net.indexOf(null);if(off>0){const x=k[off][0],z=k[k.length-1];b+=`<div class="off" style="${box(x,ys[4]+12,z[0]+z[1]-pad-x,LH-24)}"><img src="${pic('nonet')}" alt="" style="width:72px;height:72px"><span>${p.off}</span></div>`}
 k.forEach(([x,w],i)=>{const m=Math.round(x+(w-pad)/2);[...p.arrows[i]].forEach((d,q)=>{if(d=='-')return
  const t=ys[q]+LH-12+5,e=ys[q+1]+12-5;if(d!='u')a+=way(d=='b'?m-18:m,t,e,TO);if(d!='d')a+=way(d=='b'?m+18:m,e,t,FROM)})})
 a+=way(1330,H-48,H-10,TO)+way(1610,H-10,H-48,FROM);b+=T(1354,H-48,230,'To the system','key')+T(1634,H-48,240,'From the system','key')
 if(p.loop){const [f,t,l]=p.loop,x=i=>Math.round(k[i][0]+(k[i][1]-pad)/2);a+=`<path d="M${x(t)} 104V66H${x(f)}V90" style="stroke:${LINE}" stroke-width="4" fill="none" stroke-linejoin="round"></path><path d="M${x(f)-11} 87h22L${x(f)} 104z" style="fill:${LINE}"></path>`;b+=`<div class="key loop" style="left:${(x(f)+x(t))/2}px;top:47px">${l}</div>`}
 return `<div class="bp">${b}${svg(a)}</div>`}
// Links to the brand book and the design system
export const links=c=>head('Brand',c.name,'')+c.links.map(([t,what,url,im],i)=>`<a class="card link" href="${url}" style="${box(M+i*926,130,898,440)}"><img src="${pic(im)}" alt=""><span><b>${t}</b><i>${what}</i><u>Open</u><small>${url.replace("/artifact/","/artifact/<wbr>")}</small></span></a>`).join('')
export const live=(c,url)=>head('Prototype',c.name,'')+`<a class="card link" href="${url}" style="${box(M,122,W-2*M,740)}"><img class="shot" src="${pic('live')}" alt="The prototype: the flow in the middle, the working app on the right"><span><b>Try the app</b><i>The flows step by step, and all the screens on one map</i><u>Open</u><small>${url.replace('/artifact/','/artifact/<wbr>')}</small></span></a>`
// The same prototype in the first design and after the redesign: two pictures, before.webp and live.webp
export const before=c=>head('Redesign',c.name,'')+[['before',c.redesign[0]],['live',c.redesign[1]]].map(([im,t],i)=>T(M+i*926,124,898,t,'step')+`<img class="shot" src="${pic(im)}" alt="${t}" style="${box(M+i*926,190,898,505)}">`).join('')
