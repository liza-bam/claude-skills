// All the words of the boards and the wireframes. Fill every '…', copy a line to add one, delete what isn't needed.
// Pictures are names from kit/pics: camera card cloud db gear home mag phone pin quote rest scan tag target wait watch
import {photo,bell} from '../kit/sketch.mjs'
export default {
 name:'…',route:'…',journeyName:'Journey',blueprintName:'Blueprint',
 // likes: what the client likes, as [words, [colours]]. Leave it empty to show the audience: three numbers with their sources
 brief:{what:['…','phone'],why:['…','target'],functions:[['…','mag'],['…','watch'],['…','camera']],likes:[],audience:[['…','…'],['…','…'],['…','…']],source:'Sources: …',notIncluded:'…'},
 // two are enough
 profiles:[
  {title:'…',pic:'home',who:'…<br>…',asks:[['mag','…?'],['watch','…?'],['phone','…?']],numbers:[['…%','…'],['…%','…']],problem:'…',help:'…',source:'Source: ….'},
  {title:'…',pic:'rest',who:'…<br>…',asks:[['mag','…?'],['watch','…?'],['phone','…?']],numbers:[['…%','…'],['…%','…']],problem:'…',help:'…',source:'Source: ….'}],
 // One trip is one journey, even on two boards: from continues the numbers. today and app have one picture and sentence for each step.
 // {options:[[name,words],[name,words,true]]} shows a choice in place of a picture; true is the best one. feels: [today, with the app], 0 is bad, 1 is good
 journeys:[
  {title:'…',from:1,steps:['…','…','…'],today:[['home','…'],['mag','…'],['card','…']],app:[['phone','…'],['mag','…'],{options:[['…','…'],['…','…'],['…','…',true]]}],feels:[[.45,.3,.15],[.7,.85,.95]]},
  {title:'…',from:4,steps:['…','…','…'],today:[['wait','…'],['wait','…'],['watch','…']],app:[['rest','…'],['watch','…'],['camera','…']],feels:[[.4,.3,.1],[.8,.9,.97]]}],
 // One for each journey. arrows: for each step, the four gaps from top to bottom: d to the system, u from it, b both, - none.
 // net: null from the step where there is no internet, with the words for it in off. loop: [from step, to step, words], counted from 0
 blueprints:[
  {title:'…',note:'…',person:[['home','…'],['mag','…'],['card','…']],screen:[['phone','…'],['phone','…'],['phone','…']],app:[['gear','…'],['gear','…'],['gear','…']],phone:[['db','…'],['db','…'],['db','…']],net:[['cloud','…'],['cloud','…'],['cloud','…']],arrows:['dddu','uuuu','dddd']},
  {title:'…',note:'…',person:[['wait','…'],['watch','…'],['camera','…']],screen:[['phone','…'],['phone','…'],['phone','…']],app:[['gear','…'],['gear','…'],['gear','…']],phone:[['db','…'],['db','…'],['db','…']],net:[['cloud','…'],['cloud','…'],['cloud','…']],arrows:['dddu','uuuu','dddd']}],
 wire:{
  // everything that can change in the app; the wireframes show it as it is here
  state:{},
  // [state name, words]: something that happens to the app, as a key under the phone: no internet, no GPS
  switches:[],
  // screens on a dark ground
  dark:[],
  // flow: [screen, title, column, row]; columns from 0, halves stand between two. links: [from, to, words on the arrow]; add 'time' when nobody taps.
  // groups: [title, [screens]] for screens that are versions of one moment; a link can start or end at a group by its title. See kit/flow.mjs
  journeys:[
   {name:'…',pic:'home',flow:[['one','…'],['two','…'],['three','…']],links:[['one','two','…'],['two','three','…']]},
   {name:'…',pic:'rest',flow:[['four','…'],['five','…'],['six','…']],links:[['four','five','…','time'],['five','six','…']]}],
  // step: the number and name in the journey. hint: what to do here, in one sentence. html: the pieces are listed in kit/wire.mjs
  screens:{
   one:{step:'1 · …',hint:'…',html:u=>u.h('…')+u.pic(photo(),'pic')+u.p('…')+u.keys(u.key('…'))},
   two:{step:'2 · …',hint:'…',html:u=>u.head('…','…')+u.list([['…','…'],['…','…'],['…','…']])+u.keys(u.key('…'))},
   three:{step:'3 · …',hint:'…',html:u=>u.h('…')+u.keys(u.key('…'),u.key('…','plain'))},
   four:{step:'4 · …',hint:'…',html:u=>u.h('…')+u.keys(u.key('…'))},
   five:{step:'5 · …',hint:'…',html:u=>u.clock('…')+u.pic(bell,'bell')+u.head('…','…')+u.keys(u.key('…'))},
   six:{step:'6 · …',hint:'…',html:u=>u.h('…')+u.keys(u.key('…'))}}},
 // Only when they exist. links: [name, what is in it, address, picture in <project>/pics]
 links:[],
 redesign:['The first design','With the new logo']
}
