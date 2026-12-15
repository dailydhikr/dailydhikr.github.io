/* Offline pronunciation: Arabic -> Latin (English / Indonesian), Bangla -> Devanagari (Hindi) */
var DDTR=(function(){
var H={"َ":"a","ِ":"i","ُ":"u"},TN={"ً":"an","ٍ":"in","ٌ":"un"};
var SH="ّ",SK="ْ",DAG="ٰ";
var C={en:{"ب":"b","ت":"t","ث":"th","ج":"j","ح":"h","خ":"kh","د":"d","ذ":"dh","ر":"r","ز":"z","س":"s","ش":"sh","ص":"s","ض":"d","ط":"t","ظ":"z","ع":"'","غ":"gh","ف":"f","ق":"q","ك":"k","ل":"l","م":"m","ن":"n","ه":"h","و":"w","ي":"y"},
       id:{"ب":"b","ت":"t","ث":"ts","ج":"j","ح":"h","خ":"kh","د":"d","ذ":"dz","ر":"r","ز":"z","س":"s","ش":"sy","ص":"sh","ض":"dh","ط":"th","ظ":"zh","ع":"'","غ":"gh","ف":"f","ق":"q","ك":"k","ل":"l","م":"m","ن":"n","ه":"h","و":"w","ي":"y"}};
var HAMZA="ءأإؤئ";
function isMark(c){return /[ً-ٰٟۖ-ۭ]/.test(c)}
// split a word into letters with their marks
function letters(w){var a=[];for(var i=0;i<w.length;i++){var c=w[i];if(isMark(c)){if(a.length)a[a.length-1].m+=c}else if(c!=="ـ")a.push({c:c,m:""})}return a}
function vowelOf(m){for(var k in H)if(m.indexOf(k)>=0)return H[k];for(k in TN)if(m.indexOf(k)>=0)return TN[k];return ""}
function word(w,map,pause){
 var L=letters(w),out="",prevV="",wasl=false,i=0;
 if(L.length&&L[0].c==="ا"&&!vowelOf(L[0].m)){wasl=true;i=1}
 if(L.length&&L[0].c==="ٱ"){wasl=true;i=1}
 for(;i<L.length;i++){
  var x=L[i],c=x.c,m=x.m,v=vowelOf(m),sh=m.indexOf(SH)>=0,last=i===L.length-1,nx=L[i+1];
  if(pause&&last){ if(v==="an"&&c!=="ة")v="a"; else if(v.length) v=""; }
  var dag=m.indexOf(DAG)>=0;
  if(c==="ا"||c==="ى"){ if(!v){ if(prevV!=="a"&&out.length&&!(c==="ا"&&i===1&&wasl))out+=""; if(c==="ى"&&prevV!=="a")out+="a"; prevV="a"; continue } }
  var afterArt=wasl&&i===2&&L[1].c==="ل";
  if(c==="آ"){out+=(out&&!afterArt?"'":"")+"a";prevV="a";continue}
  if((c==="و"||c==="ي")&&!sh){
   if(!v&&m.indexOf(SK)<0&&((c==="و"&&prevV==="u")||(c==="ي"&&prevV==="i"))){continue}
   if(!v&&m.indexOf(SK)>=0&&c==="ي"&&prevV==="i"){continue}
  }
  if(c==="ل"&&!v&&m.indexOf(SK)<0&&nx&&nx.m.indexOf(SH)>=0){continue}
  var cons;
  if(HAMZA.indexOf(c)>=0) cons=(out&&!afterArt)?"'":"";
  else if(c==="ة") cons=(v&&!(pause&&last))?"t":"h";
  else cons=map[c];
  if(cons===undefined){continue}
  if(c==="ة"&&!v){out+=pause&&last?"h":"h";prevV="";continue}
  if(sh&&cons&&(out||wasl))cons=cons.charAt(0)==="'"?cons:cons.charAt(0)+cons;
  out+=cons+v;
  if(dag&&v!=="a")out+="a";
  prevV=v?v.charAt(0):"";
  if(dag)prevV="a";
  if(v==="an"||v==="in"||v==="un")prevV="";
 }
 return {s:out,wasl:wasl,art:wasl&&L[1]&&L[1].c==="ل"};
}
function arToLatin(text,lang){
 var map=C[lang]||C.en,res=[];
 text=text.replace(/﴿([٠-٩]+)﴾/g,function(_,n){return " ⟨"+n.replace(/[٠-٩]/g,function(d){return d.charCodeAt(0)-1632})+"⟩ "});
 var segs=text.split(/([،؛.!?ۚۖۗ]|⟨\d+⟩)/);
 var out="";
 for(var s=0;s<segs.length;s++){
  var seg=segs[s];if(!seg)continue;
  if(/^⟨\d+⟩$/.test(seg)){out=out.replace(/\s+$/,"")+" ("+seg.slice(1,-1)+") ";continue}
  if(/^[،؛.!?]$/.test(seg)){out=out.replace(/\s+$/,"")+", ";continue}
  if(/^[ۚۖۗ]$/.test(seg)){out=out.replace(/\s+$/,"")+", ";continue}
  var ws=seg.trim().split(/\s+/).filter(Boolean),line="";
  ws.forEach(function(w,k){
   var r=word(w,map,k===ws.length-1),t=r.s;
   if(!t)return;
   if(r.wasl){
    if(!line){ if(r.art&&t.charAt(0)===t.charAt(1)&&!/^llah/.test(t)) t="a"+t.charAt(0)+" "+t.slice(1); else t=(r.art?"a":"i")+t; line=t; return }
    if(r.art&&/^ll?ah/.test(t)){ line+=t; return }          // Allah joins fully: bismillah
    if(r.art){ line+=t.charAt(0)+" "+t.slice(t.charAt(0)===t.charAt(1)?1:1); return } // rabbil 'alamin, rahmanir rahim
    line+=t; return
   }
   line+=(line?" ":"")+t;
  });
  if(line){line=line.charAt(0).toUpperCase()+line.slice(1);out+=line+" "}
 }
 return out.replace(/\s+,/g,",").replace(/,\s*,/g,",").replace(/[,\s]+$/,"").replace(/\s{2,}/g," ").trim();
}
function bnToHi(t){
 var o="";for(var i=0;i<t.length;i++){var c=t.charCodeAt(i);
  if(c===0x09CE){o+="त्";continue}
  if(c===0x09DF){o+="य";continue}
  if(c>=0x0981&&c<=0x09FB)o+=String.fromCharCode(c-0x80);else o+=t[i]}
 return o.replace(/।/g,"।");
}
return {ar:arToLatin,hi:bnToHi};
})();
if(typeof module!=="undefined")module.exports=DDTR;
