// Where everything in a flow goes. The canvas board and the prototype page draw the same flow from this.
// j.flow: [screen, title, column, row] · columns may be halves, to stand between two screens
// j.links: [from, to, label, 'time'] · from and to are screens or group titles; 'time': nobody taps, time passes
// j.groups: [title, [screens side by side in one row]]
const W=1920,M=48,PW=390,PH=800,GAP=164,IN=24
export function flow(j,max=1){
 const F=j.flow.map(([id,title,col,row=0],i)=>({id,title,col:col??i,row})),G=(j.groups||[]).map(([title,ids])=>({title,ids})),N=Math.ceil(Math.max(...F.map(f=>f.col)))+1,R=Math.max(...F.map(f=>f.row))+1
 const of=id=>G.find(g=>g.ids.includes(id)),at=c=>F.filter(f=>f.col==c).map(f=>of(f.id)).find(Boolean)
 const gaps=Array.from({length:N-1},(_,c)=>{const a=at(c),b=at(c+1);return a&&a==b?[IN,0]:[GAP+(a?IN:0)+(b?IN:0),1]}),sum=gaps.reduce((s,g)=>s+g[0],0),pad=at(0)?M+IN:M,end=at(N-1)?M+IN:M
 const k=Math.min(max,R>1?.7:1,(W-pad-end-sum)/(N*PW));if(k<.5)console.warn(`"${j.name}": ${N} columns make the screens small. Use two rows.`)
 const w=PW*k,h=PH*k,wide=gaps.filter(g=>g[1]).length,more=wide?(W-pad-end-sum-N*w)/wide:0,X=[pad+w/2];gaps.forEach(([g,x],c)=>X.push(X[c]+w+g+(x?more:0)))
 const cx=c=>{const a=Math.floor(c);return X[a]+(c-a)*((X[a+1]??X[a])-X[a])},row=id=>F.find(f=>f.id==id)?.row??F.find(f=>f.id==G.find(g=>g.title==id).ids[0]).row
 const L=(j.links||[]).map(([from,to,label,kind='tap'])=>({from,to,label,kind}))
 const head=G.length?66:0,pos=id=>F.find(f=>f.id==id)
 const node=id=>{const g=G.find(g=>g.title==id),f=pos(id),s=g||of(id),ids=s?s.ids:[id],xs=ids.map(i=>cx(pos(i).col));return {g:s,row:row(id),cx:f?cx(f.col):(Math.min(...xs)+Math.max(...xs))/2,l:Math.min(...xs)-w/2-(s?IN:0),r:Math.max(...xs)+w/2+(s?IN:0)}}
 const between=(a,b)=>F.some(f=>f.row==a.row&&cx(f.col)>Math.min(a.r,b.r)+1&&cx(f.col)<Math.max(a.l,b.l)-1)
 const over=L.filter(l=>{const a=node(l.from),b=node(l.to);return a.row==b.row&&between(a,b)})
 const y0=118+over.length*62+head+52,Y=r=>y0+r*(h+(head?24:0)+158)
 const top=n=>Y(n.row)-(n.g?head+56:58),bottom=n=>Y(n.row)+h+(n.g?24:0)
 const lines=L.map(l=>{const a=node(l.from),b=node(l.to),mid=Y(a.row)+h/2,o={label:l.label,kind:l.kind}
  if(over.includes(l)){const y=118+over.indexOf(l)*62;return {...o,pts:[[a.cx,top(a)],[a.cx,y],[b.cx,y],[b.cx,top(b)-12]],dir:'d',x:(a.cx+b.cx)/2-200,y:y-10,w:400}}
  if(a.row==b.row){const right=b.l>a.r,back=L.some(m=>m.from==l.to&&m.to==l.from),y=mid+(back?(right?-1:1)*h*.14:0),x0=right?a.r+14:a.l-14,x1=right?b.l-14:b.r+14;return {...o,pts:[[x0,y],[x1,y]],dir:right?'r':'l',x:Math.min(x0,x1)-8,y:y-14,w:Math.abs(x1-x0)+16}}
  const down=b.row>a.row
  if(Math.abs(a.cx-b.cx)<40){const p0=down?bottom(a)+14:top(a),p1=down?top(b):bottom(b)+16;return {...o,pts:[[a.cx,p0],[a.cx,p1]],dir:down?'d':'u',x:a.cx+22,y:(p0+p1)/2+16,w:320,left:true}}
  const left=b.cx<a.cx,x0=left?a.l-14:a.r+14;return {...o,pts:[[x0,mid],[b.cx,mid],[b.cx,down?top(b):bottom(b)+16]],dir:down?'d':'u',x:Math.min(x0,b.cx)+14,y:mid-14,w:Math.abs(x0-b.cx)-28}})
 return {h:Math.max(R>1?0:Math.min(1080,h+y0+60),Math.round(Y(R-1)+h+44)),k,title:j.name,screens:F.map(f=>({id:f.id,title:f.title,x:cx(f.col)-w/2,y:Y(f.row)})),groups:G.map(g=>{const n=node(g.title);return {title:g.title,x:n.l,y:Y(n.row)-head-46,w:n.r-n.l,h:h+head+70}}),lines}}
