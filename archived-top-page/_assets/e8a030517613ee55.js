(globalThis["webpackChunk_canva_web"] = globalThis["webpackChunk_canva_web"] || []).push([[77828],{

/***/ 358958:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(905716);globalThis._5f74ec40302898c5a55451c9fbd04240 = globalThis._5f74ec40302898c5a55451c9fbd04240 || {};(function(__c) {var aDc=async function(a,b,c){const d=$Cc()();try{const e=__c.y(a.Dm.context),f=d.r(await d.s(a.fetch(b.url,{signal:c})));if(!f.ok)throw Error(`Audio file fetch failed with ${f.status}`);const g=d.r(await d.s(f.arrayBuffer()));return new Promise((h,k)=>{e.decodeAudioData(g,h,k)})}finally{d.s()}},cDc=function(a,b,c,d){if(d){var e=a.cache.get(b);e||(e={buffer:c,dQa:new Set},c.catch(bDc.wrap(()=>{a.cache.delete(b)})),a.cache.set(b,e));e.dQa.add(d);d.addEventListener("abort",()=>{e?.dQa.delete(d);e&&
e.dQa.size===0&&a.cache.delete(b);e=void 0},{once:!0})}},bDc=__webpack_require__(245307).Fm;var $Cc=__webpack_require__(75402)._;var dDc,eDc;dDc=(...a)=>fetch(...a);
eDc=class{async ec(a,b,c){const d=$Cc()();try{__c.u(b.fa>=0&&b.K>=0);const m=__c.No(this.vl,a);if(m){var e=this.cache.get(a)?.buffer||aDc(this,m,c);cDc(this,a,e,c);var f=d.r(await d.s(e)),g=b.K-f.duration*1E6;if(b.fa===0&&(g>=0||Math.abs(g)<=100))return f;var h=b.K/1E6*f.sampleRate;if(h<=0)return f;var k=new AudioBuffer({length:h,numberOfChannels:f.numberOfChannels,sampleRate:f.sampleRate}),l=Math.floor(f.sampleRate*b.fa/1E6);for(a=0;a<f.numberOfChannels;a++){const n=f.getChannelData(a).subarray(l,
l+h);k.copyToChannel(n,a)}return k}}finally{d.s()}}constructor(a,b,c=dDc){this.Dm=a;this.vl=b;this.fetch=c;this.cache=new Map}};__c.Qya={};__c.Qya.Zob=eDc;
}).call(globalThis, globalThis._5f74ec40302898c5a55451c9fbd04240);}

}])
//# sourceMappingURL=sourcemaps/e8a030517613ee55.js.map