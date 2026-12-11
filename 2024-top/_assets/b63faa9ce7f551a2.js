(self["webpackChunk_canva_web"] = self["webpackChunk_canva_web"] || []).push([[58441],{

/***/ 18513:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(813110);self._7ccc7343da2ae983607b3819c7bc1f93 = self._7ccc7343da2ae983607b3819c7bc1f93 || {};(function(__c) {var f_=__webpack_require__(519427).computed;__c.g_=class{static A(a){__c.Q(a,{mu:f_,GP:f_,step:f_})}get kind(){return"band"}clone({bc:a=this.bc,uc:b=this.uc,Kg:c=this.Kg,Bd:d=this.Bd}){return new __c.g_({bc:a,uc:b,Kg:c,Bd:d})}get(a){const b=this.bc().indexOf(a);__c.v(b!==-1,`value ${a} must exist in domain`);const [c,d]=this.uc();return c+b*this.step*Math.sign(d-c)}get mu(){const [a,b]=this.uc(),c=Math.abs(b-a),d=this.bc();if(d.length<=1)return c;const e=this.Kg(),f=(1-e)*d.length;return f/(f+e*(d.length-1))*c/d.length}get GP(){const a=this.bc();
if(a.length<=1)return 0;const [b,c]=this.uc(),d=this.Kg(),e=d*(a.length-1);return e/((1-d)*a.length+e)*Math.abs(c-b)/(a.length-1)}get step(){return this.mu+this.GP}s$(a,b,c){__c.v(a.index!==b.index);var d=this.Kg(),e=b.index-a.index,f=b.index-a.index;const g=(1-d)*e;d*=f;e=g/(g+d)*(b.center-a.center)/e;f=e+d/(g+d)*(b.center-a.center)/f;return[a.center-e/2-f*a.index,b.center+e/2+f*(c-b.index-1)]}r$(a,b,c){const d=this.Kg();var e=.5+a.index;const f=(1-d)*e;e=f/(f+d*a.index)*(a.center-b)/e;return[b,
a.center+e/2+(e+e/(1-d)*d)*(c-a.index-1)]}q$(a,b,c){const d=this.Kg(),e=.5+c-a.index-1,f=(1-d)*e;c=f/(f+d*(c-a.index-1))*(b-a.center)/e;return[a.center-c/2-(c+c/(1-d)*d)*a.index,b]}constructor({bc:a,uc:b,Kg:c,Bd:d}){__c.g_.A(this);this.bc=a;this.uc=b;this.Kg=c;this.Bd=d}};
}).call(self, self._7ccc7343da2ae983607b3819c7bc1f93);}

}])
//# sourceMappingURL=sourcemaps/b63faa9ce7f551a2.js.map