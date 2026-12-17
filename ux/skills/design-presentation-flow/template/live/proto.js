// The prototype's screens, built only from the parts of the design system in live/ds. What app.js expects is listed at its top.
{
const h=React.createElement,{useState,useEffect}=React,W=window.NAMESPACE
const P=({children})=>h('div',{className:'scr'},children),Keys=({children})=>h('div',{className:'keys'},children)
window.PROTO={screens:{
 one:({go})=>h(P,null,h('h2',null,'…'),h(Keys,null,h(W.Button,{'data-next':'',onClick:()=>go('two')},'…')))
}}
}
