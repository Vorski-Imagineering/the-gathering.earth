(self["webpackChunk_canva_web"] = self["webpackChunk_canva_web"] || []).push([[21988],{

/***/ 980813:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(905716);self._5f74ec40302898c5a55451c9fbd04240 = self._5f74ec40302898c5a55451c9fbd04240 || {};(function(__c) {var b0=__webpack_require__(186901).EW;__c.c0=class{static D(a){__c.N(a,{vu:b0,uR:b0,step:b0})}get kind(){return"band"}clone({Yb:a=this.Yb,oc:b=this.oc,Ng:c=this.Ng,Hd:d=this.Hd}){return new __c.c0({Yb:a,oc:b,Ng:c,Hd:d})}get(a){const b=this.Yb().indexOf(a);__c.u(b!==-1,`value ${a} must exist in domain`);const [c,d]=this.oc();return c+b*this.step*Math.sign(d-c)}get vu(){const [a,b]=this.oc(),c=Math.abs(b-a),d=this.Yb();if(d.length<=1)return c;const e=this.Ng(),f=(1-e)*d.length;return f/(f+e*(d.length-1))*c/d.length}get uR(){const a=this.Yb();
if(a.length<=1)return 0;const [b,c]=this.oc(),d=this.Ng(),e=d*(a.length-1);return e/((1-d)*a.length+e)*Math.abs(c-b)/(a.length-1)}get step(){return this.vu+this.uR}sca(a,b,c){__c.u(a.index!==b.index);var d=this.Ng(),e=b.index-a.index,f=b.index-a.index;const g=(1-d)*e;d*=f;e=g/(g+d)*(b.center-a.center)/e;f=e+d/(g+d)*(b.center-a.center)/f;return[a.center-e/2-f*a.index,b.center+e/2+f*(c-b.index-1)]}rca(a,b,c){const d=this.Ng();var e=.5+a.index;const f=(1-d)*e;e=f/(f+d*a.index)*(a.center-b)/e;return[b,
a.center+e/2+(e+e/(1-d)*d)*(c-a.index-1)]}qca(a,b,c){const d=this.Ng(),e=.5+c-a.index-1,f=(1-d)*e;c=f/(f+d*(c-a.index-1))*(b-a.center)/e;return[a.center-c/2-(c+c/(1-d)*d)*a.index,b]}constructor({Yb:a,oc:b,Ng:c,Hd:d}){__c.c0.D(this);this.Yb=a;this.oc=b;this.Ng=c;this.Hd=d}};
}).call(self, self._5f74ec40302898c5a55451c9fbd04240);}

}])
//# sourceMappingURL=sourcemaps/34391e3c9ca78059.js.map