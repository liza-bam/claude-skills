// Hand-drawn pictures, made once as plain SVG paths.
import rough from './rough.cjs.js'
const g=rough.generator()
let seed=7
const INK='#222',GREY='#9aa3ad',BLUE='#0b5cad'
const P=(d,o={})=>g.toPaths(g.path(d,{seed:seed++,roughness:1.3,bowing:1,stroke:INK,strokeWidth:2.6,...o})).map(p=>`<path d="${p.d.replace(/-?\d+\.\d+/g,n=>(+n).toFixed(1))}" stroke="${p.stroke}" stroke-width="${p.strokeWidth}" fill="${p.fill||'none'}" stroke-linecap="round"></path>`).join('')
const fill=(d,c)=>`<path d="${d}" fill="${c}"></path>`
const hatch=(d,c=GREY,gap=9,angle=-50)=>P(d,{fill:c,fillStyle:'hachure',hachureGap:gap,hachureAngle:angle,fillWeight:1.6,stroke:'none',strokeWidth:0})
const svg=(w,h,b,st='')=>`<svg viewBox="0 0 ${w} ${h}" style="display:block;width:100%;height:auto;${st}" aria-hidden="true">${b}</svg>`
// A picture that isn't drawn yet, and an alarm bell. Draw the project's own pictures the same way, with P(path), in its sketches.mjs.
export const photo=(w=300,h=200)=>svg(w,h,P(`M4 4H${w-4}V${h-4}H4Z`,{strokeWidth:3.2})+P(`M4 ${h-40}L${w*.35} ${h*.4} ${w*.55} ${h*.7} ${w*.72} ${h*.5} ${w-4} ${h-50}`)+P(`M${w*.74} ${h*.2}a16 16 0 1 0 .1 0`,{strokeWidth:2}))
export const bell=svg(120,120,P('M22 86C34 76 32 60 34 48C38 20 82 20 86 48C88 60 86 76 98 86Z',{strokeWidth:4,fill:'#fff',fillStyle:'solid'})+P('M50 96C54 106 66 106 70 96',{strokeWidth:4})+P('M14 40Q10 26 22 16M106 40Q110 26 98 16',{strokeWidth:3}))
export const arrow=(d,c=BLUE,dash)=>P(d,{stroke:c,strokeWidth:5,roughness:.9,...(dash?{strokeLineDash:[1]}:{})})
export {P,fill,hatch,svg,BLUE,INK,GREY}
