(self["webpackChunk_canva_web"] = self["webpackChunk_canva_web"] || []).push([[58441],{

/***/ 18513:
function(_, __, __webpack_require__) {__webpack_require__.n_x = __webpack_require__.n;const __web_req__ = __webpack_require__;__web_req__(813110);self._7ccc7343da2ae983607b3819c7bc1f93 = self._7ccc7343da2ae983607b3819c7bc1f93 || {};(function(__c) {var UZ=__webpack_require__(519427).computed;__c.VZ=class{static A(a){__c.P(a,{Vs:UZ,qO:UZ,step:UZ})}get kind(){return"band"}clone({Rb:a=this.Rb,fc:b=this.fc,mg:c=this.mg,pd:d=this.pd}){return new __c.VZ({Rb:a,fc:b,mg:c,pd:d})}get(a){const b=this.Rb().indexOf(a);__c.u(b!==-1,`value ${a} must exist in domain`);const [c,d]=this.fc();return c+b*this.step*Math.sign(d-c)}get Vs(){const [a,b]=this.fc(),c=Math.abs(b-a),d=this.Rb();if(d.length<=1)return c;const e=this.mg(),f=(1-e)*d.length;return f/(f+e*(d.length-1))*c/d.length}get qO(){const a=this.Rb();
if(a.length<=1)return 0;const [b,c]=this.fc(),d=this.mg(),e=d*(a.length-1);return e/((1-d)*a.length+e)*Math.abs(c-b)/(a.length-1)}get step(){return this.Vs+this.qO}F9(a,b,c){__c.u(a.index!==b.index);var d=this.mg(),e=b.index-a.index,f=b.index-a.index;const g=(1-d)*e;d*=f;e=g/(g+d)*(b.center-a.center)/e;f=e+d/(g+d)*(b.center-a.center)/f;return[a.center-e/2-f*a.index,b.center+e/2+f*(c-b.index-1)]}E9(a,b,c){const d=this.mg();var e=.5+a.index;const f=(1-d)*e;e=f/(f+d*a.index)*(a.center-b)/e;return[b,
a.center+e/2+(e+e/(1-d)*d)*(c-a.index-1)]}D9(a,b,c){const d=this.mg(),e=.5+c-a.index-1,f=(1-d)*e;c=f/(f+d*(c-a.index-1))*(b-a.center)/e;return[a.center-c/2-(c+c/(1-d)*d)*a.index,b]}constructor({Rb:a,fc:b,mg:c,pd:d}){__c.VZ.A(this);this.Rb=a;this.fc=b;this.mg=c;this.pd=d}};
}).call(self, self._7ccc7343da2ae983607b3819c7bc1f93);}

}])
//# sourceMappingURL=sourcemaps/9aa75554fccc6624.js.map