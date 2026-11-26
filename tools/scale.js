/* scaling engine: shared by the page and the node test */
const FR={'½':.5,'⅓':1/3,'⅔':2/3,'¼':.25,'¾':.75,'⅛':.125,'⅜':.375,'⅝':.625,'⅞':.875};
const NUM='(?:\\d+\\s?[½⅓⅔¼¾⅛⅜⅝⅞]|\\d+(?:\\.\\d+)?|[½⅓⅔¼¾⅛⅜⅝⅞])';
const UNIT='(?:tbsp|tsp|cups?|lbs?|oz|g|kg|mL|L)\\b';
const pnum=s=>{s=s.replace(/\s/g,'');let v=0,m=s.match(/^(\d+(?:\.\d+)?)?([½⅓⅔¼¾⅛⅜⅝⅞])?$/);if(!m)return NaN;if(m[1])v+=+m[1];if(m[2])v+=FR[m[2]];return v};
const FRS=[[0,''],[.125,'⅛'],[.25,'¼'],[1/3,'⅓'],[.5,'½'],[2/3,'⅔'],[.75,'¾'],[1,'']];
function nice(v,step){
  if(v>=10&&step!=='g')return String(Math.round(v));
  const w=Math.floor(v),f=v-w;let best=FRS[0],d=9;
  for(const fr of FRS){const dd=Math.abs(f-fr[0]);if(dd<d){d=dd;best=fr}}
  let whole=w+(best[0]===1?1:0),s=best[0]===1?'':best[1];
  if(!whole&&!s)return v>0?'⅛':'0';
  return (whole?String(whole):'')+s;
}
const SING={onions:'onion',bags:'bag',eggs:'egg',breasts:'breast',thighs:'thigh',chops:'chop',steaks:'steak',potatoes:'potato',tomatoes:'tomato',bananas:'banana',apples:'apple',pears:'pear',peaches:'peach',onions:'onion',lemons:'lemon',tortillas:'tortilla',buns:'bun',slices:'slice',patties:'patty',sausages:'sausage',cobs:'cob',peppers:'pepper',cans:'can',avocados:'avocado',mangoes:'mango',drumsticks:'drumstick',cutlets:'cutlet',burritos:'burrito',skewers:'skewer',balls:'ball',meatballs:'meatball',strips:'strip',rings:'ring',spears:'spear',waffles:'waffle',crusts:'crust',hens:'hen',cups:'cup'};
const PLUR=Object.fromEntries(Object.entries(SING).map(([p,s])=>[s,p]));
const ADJ=/^(large|small|medium|big|ripe|thin|thick|boneless|bone-in|frozen|fresh|cooked|cold|plain|GF|sweet|skinless|soft|green|red|whole)$/i;
function fixNoun(rest,val){
  const m=rest.match(/^\s+[^,.;:()+]*/);if(!m)return rest;
  const seg=m[0];const words=seg.split(/(\s+)/);let seen=0;
  for(let i=0;i<words.length;i++){
    const w=words[i];if(!w.trim())continue;seen++;if(seen>4)break;
    const lw=w.toLowerCase();
    let rep=null;
    if(val<=1&&SING[lw])rep=SING[lw];
    else if(val>1&&PLUR[lw])rep=PLUR[lw];
    else if(SING[lw]||PLUR[lw])break;
    if(rep){words[i]=w[0]===w[0].toUpperCase()?rep[0].toUpperCase()+rep.slice(1):rep;return words.join('')+rest.slice(seg.length)}
  }
  return rest;
}
function fmtUnit(v,unit){
  const u=unit.toLowerCase();
  if(u==='cup'||u==='cups'){if(v<.25){v*=16;unit='tbsp'}else return [nice(v),v>1?'cups':'cup']}
  if(unit==='tbsp'){if(v<.99){v*=3;unit='tsp'}else if(v>=8){return [nice(v/16),v/16>1?'cups':'cup']}else return [nice(Math.round(v*2)/2),'tbsp']}
  if(unit==='tsp'){if(v>=3){return [nice(Math.round(v/3*2)/2),'tbsp']}return [nice(v),'tsp']}
  if(u==='lb'||u==='lbs')return [nice(Math.round(v*4)/4),'lb'];
  if(u==='oz')return [nice(Math.round(v*2)/2),'oz'];
  if(u==='kg'&&v<1){v*=1000;return [String(Math.round(v/25)*25),'g']}
  if(u==='kg')return [String(Math.round(v*10)/10),'kg'];
  if(u==='g'){const r=v>200?25:5;return [String(Math.max(r,Math.round(v/r)*r)),'g']}
  if(u==='ml'){return [String(Math.max(5,Math.round(v/5)*5)),'mL']}
  return [nice(v),unit];
}
const EXCL=/^\s?(?:°|-inch|inch|%|min\b|minutes|hours?|seconds|x\b|-bone|-quart|qt|per basket|each)/i;
const COUNTN='(?:patties|balls|meatballs|skewers|burritos|tortillas|eggs?|cutlets|chops|steaks|thighs|breasts|drumsticks|sausages|hot dogs|potatoes|cups|rolls|pizzas|wraps|nests|muffins|cookies|slices)';
// String.replace can't return objects; implement manually
function scale(t,f,mode){
  if(f===1)return t;
  const re=new RegExp(`(^|[\\s(,+:/])(${NUM})(\\s?[–-]\\s?(${NUM}))?(?=(\\s|$|\\)))`,'g');
  let out='',last=0,m;
  while((m=re.exec(t))){
    const [all,pre,a,rng,b]=m,off=m.index,rest=t.slice(off+all.length);
    out+=t.slice(last,off);last=off+all.length;
    const keep=()=>{out+=all};
    if(EXCL.test(rest)){keep();continue}
    const unitM=rest.match(new RegExp('^\\s('+UNIT+')'));
    const before=t.slice(Math.max(0,off-12),off+pre.length);
    if(mode==='step'){
      const cnt=rest.match(new RegExp('^\\s(?:[A-Za-z-]+\\s){0,3}?'+COUNTN+'\\b'));
      if(!unitM&&!cnt){keep();continue}
      const clause=rest.split(/[.;]/)[0];
      if(unitM&&/\b(each|per|every)\b|near the bottom|in the middle|on each/i.test(clause)){keep();continue}
      if(!unitM&&/per basket|in each|apart|each\b/i.test(rest.slice(0,40).split(/[.;]/)[0])){keep();continue}
      if(/(Step|basket|at|for|every|into)\s$/i.test(before)&&!unitM){keep();continue}
    }else{
      if(!(off===0||/[(,+:]/.test(pre)||/(,|\+|:|of|and|or|with)\s?$/i.test(before))){keep();continue}
    }
    let va=pnum(a)*f,vb=b?pnum(b)*f:null;
    if(isNaN(va)){keep();continue}
    if(unitM){
      const [na,u]=fmtUnit(va,unitM[1]);const nb=vb!=null?fmtUnit(vb,unitM[1])[0]:null;
      out+=pre+na+(nb!=null?'–'+nb:'')+' '+u;last+=unitM[0].length;re.lastIndex=last;continue;
    }
    const isEgg=/^\s(?:large\s|small\s)?(?:egg|eggs)\b/i.test(rest);
    if(isEgg){va=Math.max(1,Math.round(va));if(vb!=null)vb=Math.max(1,Math.round(vb))}
    else if(va>=3){va=Math.round(va);if(vb!=null)vb=Math.round(vb)}
    else{va=Math.max(.25,Math.round(va*4)/4);if(vb!=null)vb=Math.max(.25,Math.round(vb*4)/4)}
    out+=pre+nice(va)+(vb!=null?'–'+nice(vb):'');
    const fixed=fixNoun(rest,vb??va);
    if(fixed!==rest){t=t.slice(0,last)+fixed;re.lastIndex=last}
  }
  out+=t.slice(last);
  return out;
}
function plan(r,target){
  const f=target/r.base;
  const sync=r.steps.some(s=>/SYNC/.test(s));
  const both=r.both||sync;
  const free=r.buttons[0]==='No cooking'||r.buttons[0]==='Microwave'||(r.appl&&r.appl!=='Air fryer');
  const cap=free?Infinity:(both?r.base:r.base*2);
  const rounds=Math.max(1,Math.ceil(target/cap-1e-9));
  const one=!free&&!sync&&r.both&&target<=r.base/2;
  return {f,rounds,one,sync};
}
function adaptStep(s,p){
  if(p.one){
    s=s.replace(/Split between both baskets/gi,'Put it all in one basket').replace(/(in|across) both baskets/gi,'in one basket')
       .replace(/\s*and press MATCH\.?/gi,'.').replace(/[;,]?\s*press MATCH\.?/gi,'.').replace(/\s*Press MATCH( so both baskets cook)?\.?/gi,'').replace(/\.\./g,'.').replace(/\s+\./g,'.')
;
  }
  return s;
}
if(typeof module!=='undefined')module.exports={scale,plan,adaptStep,nice};
