(self["webpackChunk_canva_web"] = self["webpackChunk_canva_web"] || []).push([[44868],{

/***/ 611076:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(813110);__web_req__(543471);self._7ccc7343da2ae983607b3819c7bc1f93 = self._7ccc7343da2ae983607b3819c7bc1f93 || {};(function(__c) {var PQb;
__c.TZ=function(a,b,...c){if(a==="COUNT"){const g=new Map;for(const k of b){var d;const l=(d=g.get(k))!==null&&d!==void 0?d:0;g.set(k,l+1)}g.delete("");const h=[...g.values()];return{groups:[...g.keys()],values:c.length>0?c.map(()=>h):[h]}}const e=[...(new Set(b)).values()],f=new Map(e.map(g=>[g,[]]));c.forEach(g=>{var h=new Map(e.map(k=>[k,[]]));for(let k=0;k<b.length;++k)__c.D(h.get(b[k]),"Group should exist").push(g[k]);for(const [k,l]of h)g=__c.D(f.get(k),"Grouped column should exist"),h=l.filter(m=>
m!=null&&Number.isFinite(m)),g.push(h.length>0?PQb(a,h):void 0)});return{groups:[...f.keys()],values:__c.tW([...f.values()])}};PQb=function(a,b){switch(a){case "AVERAGE":return b.reduce((c,d)=>c+d,0)/b.length;case "MIN":return Math.min(...b);case "MAX":return Math.max(...b);case "SUM":return b.reduce((c,d)=>c+d,0);case "MEDIAN":return a=[...b].sort((c,d)=>d-c),a.length%2===0?(a[a.length/2]+a[a.length/2-1])/2:a[Math.floor(b.length/2)];default:throw new __c.E(a);}};
}).call(self, self._7ccc7343da2ae983607b3819c7bc1f93);}

}])
//# sourceMappingURL=sourcemaps/77ee779e51e47c04.js.map