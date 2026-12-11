(globalThis["webpackChunk_canva_web"] = globalThis["webpackChunk_canva_web"] || []).push([[97668],{

/***/ 636410:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(905716);globalThis._5f74ec40302898c5a55451c9fbd04240 = globalThis._5f74ec40302898c5a55451c9fbd04240 || {};(function(__c) {var Nnc=__webpack_require__(186901).EW;__c.G_=class{static G(a){__c.K(a,{step:Nnc})}get kind(){return"point"}clone({Xb:a=this.Xb,ec:b=this.ec,mi:c=this.mi,ve:d=this.ve,inverse:e=this.inverse}){return new __c.G_({Xb:a,ec:b,mi:c,ve:d,inverse:e})}snapshot(){const a=this.Xb(),b=this.ec();return new __c.G_({Xb:()=>a,ec:()=>b,mi:this.mi,ve:this.ve,inverse:this.inverse})}get(a){const b=this.Xb();var c=b.indexOf(a);c=this.inverse?b.length-1-c:c;__c.u(c!==-1,`value ${a} must exist in domain`);const [d,e]=this.ec();a=b.length===1?.5:this.mi();return d+
(a*this.step+c*this.step)*Math.sign(e-d)}get step(){const a=this.Xb().length+2*this.mi(),[b,c]=this.ec();return Math.abs(c-b)/Math.max(a-1,1)}NT(a,b,c){__c.u(a.index!==b.index);const d=this.mi(),e=(b.center-a.center)/(b.index-a.index);return[a.center-(d+a.index)*e,b.center+(d+c-b.index-1)*e]}MT(a,b,c){const d=this.mi();return[b,a.center+(a.center-b)/(a.index+d)*(d+c-a.index-1)]}LT(a,b,c){const d=this.mi();return[a.center-(b-a.center)/(c-a.index-1+d)*(d+a.index),b]}constructor({Xb:a,ec:b,mi:c,ve:d,
inverse:e=!1}){__c.G_.G(this);this.Xb=a;this.ec=b;this.mi=c;this.ve=d;this.inverse=e}};
}).call(globalThis, globalThis._5f74ec40302898c5a55451c9fbd04240);}

}])
//# sourceMappingURL=sourcemaps/f0bc8f1e9c59f964.js.map