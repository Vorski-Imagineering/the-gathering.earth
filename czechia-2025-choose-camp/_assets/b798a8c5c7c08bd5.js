(self["webpackChunk_canva_web"] = self["webpackChunk_canva_web"] || []).push([[21988],{

/***/ 980813:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(905716);self._5f74ec40302898c5a55451c9fbd04240 = self._5f74ec40302898c5a55451c9fbd04240 || {};(function(__c) {var $_=__webpack_require__(400770).computed;__c.a0=class{static D(a){__c.N(a,{pu:$_,YQ:$_,step:$_})}get kind(){return"band"}clone({Xb:a=this.Xb,mc:b=this.mc,Kg:c=this.Kg,Gd:d=this.Gd}){return new __c.a0({Xb:a,mc:b,Kg:c,Gd:d})}get(a){const b=this.Xb().indexOf(a);__c.u(b!==-1,`value ${a} must exist in domain`);const [c,d]=this.mc();return c+b*this.step*Math.sign(d-c)}get pu(){const [a,b]=this.mc(),c=Math.abs(b-a),d=this.Xb();if(d.length<=1)return c;const e=this.Kg(),f=(1-e)*d.length;return f/(f+e*(d.length-1))*c/d.length}get YQ(){const a=this.Xb();
if(a.length<=1)return 0;const [b,c]=this.mc(),d=this.Kg(),e=d*(a.length-1);return e/((1-d)*a.length+e)*Math.abs(c-b)/(a.length-1)}get step(){return this.pu+this.YQ}bca(a,b,c){__c.u(a.index!==b.index);var d=this.Kg(),e=b.index-a.index,f=b.index-a.index;const g=(1-d)*e;d*=f;e=g/(g+d)*(b.center-a.center)/e;f=e+d/(g+d)*(b.center-a.center)/f;return[a.center-e/2-f*a.index,b.center+e/2+f*(c-b.index-1)]}aca(a,b,c){const d=this.Kg();var e=.5+a.index;const f=(1-d)*e;e=f/(f+d*a.index)*(a.center-b)/e;return[b,
a.center+e/2+(e+e/(1-d)*d)*(c-a.index-1)]}$ba(a,b,c){const d=this.Kg(),e=.5+c-a.index-1,f=(1-d)*e;c=f/(f+d*(c-a.index-1))*(b-a.center)/e;return[a.center-c/2-(c+c/(1-d)*d)*a.index,b]}constructor({Xb:a,mc:b,Kg:c,Gd:d}){__c.a0.D(this);this.Xb=a;this.mc=b;this.Kg=c;this.Gd=d}};
}).call(self, self._5f74ec40302898c5a55451c9fbd04240);}

}])
//# sourceMappingURL=sourcemaps/b798a8c5c7c08bd5.js.map