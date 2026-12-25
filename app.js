/* hash-wasm 4.12.0 argon2 UMD (MIT, https://github.com/Daninet/hash-wasm) — 외부 CDN 없이 로컬 번들 */
/*!
 * hash-wasm (https://www.npmjs.com/package/hash-wasm)
 * (c) Dani Biro
 * @license MIT
 */

!function(A,I){"object"==typeof exports&&"undefined"!=typeof module?I(exports):"function"==typeof define&&define.amd?define(["exports"],I):I((A="undefined"!=typeof globalThis?globalThis:A||self).hashwasm=A.hashwasm||{})}(this,(function(A){"use strict";function I(A,I,i,C){return new(i||(i=Promise))((function(g,Q){function B(A){try{e(C.next(A))}catch(A){Q(A)}}function h(A){try{e(C.throw(A))}catch(A){Q(A)}}function e(A){var I;A.done?g(A.value):(I=A.value,I instanceof i?I:new i((function(A){A(I)}))).then(B,h)}e((C=C.apply(A,I||[])).next())}))}"function"==typeof SuppressedError&&SuppressedError;var i,C={name:"argon2",data:"AGFzbQEAAAABKQVgAX8Bf2AAAX9gEH9/f39/f39/f39/f39/f38AYAR/f39/AGACf38AAwYFAAECAwQFBgEBAoCAAgYIAX8BQZCoBAsHQQQGbWVtb3J5AgASSGFzaF9TZXRNZW1vcnlTaXplAAAOSGFzaF9HZXRCdWZmZXIAAQ5IYXNoX0NhbGN1bGF0ZQAECvEyBVgBAn9BACEBAkAgAEEAKAKICCICRg0AAkAgACACayIAQRB2IABBgIB8cSAASWoiAEAAQX9HDQBB/wHADwtBACEBQQBBACkDiAggAEEQdK18NwOICAsgAcALcAECfwJAQQAoAoAIIgANAEEAPwBBEHQiADYCgAhBACgCiAgiAUGAgCBGDQACQEGAgCAgAWsiAEEQdiAAQYCAfHEgAElqIgBAAEF/Rw0AQQAPC0EAQQApA4gIIABBEHStfDcDiAhBACgCgAghAAsgAAvcDgECfiAAIAQpAwAiECAAKQMAIhF8IBFCAYZC/v///x+DIBBC/////w+DfnwiEDcDACAMIBAgDCkDAIVCIIkiEDcDACAIIBAgCCkDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgBCAQIAQpAwCFQiiJIhA3AwAgACAQIAApAwAiEXwgEEL/////D4MgEUIBhkL+////H4N+fCIQNwMAIAwgECAMKQMAhUIwiSIQNwMAIAggECAIKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACAEIBAgBCkDAIVCAYk3AwAgASAFKQMAIhAgASkDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgDSAQIA0pAwCFQiCJIhA3AwAgCSAQIAkpAwAiEXwgEUIBhkL+////H4MgEEL/////D4N+fCIQNwMAIAUgECAFKQMAhUIoiSIQNwMAIAEgECABKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACANIBAgDSkDAIVCMIkiEDcDACAJIBAgCSkDACIRfCAQQv////8PgyARQgGGQv7///8fg358IhA3AwAgBSAQIAUpAwCFQgGJNwMAIAIgBikDACIQIAIpAwAiEXwgEUIBhkL+////H4MgEEL/////D4N+fCIQNwMAIA4gECAOKQMAhUIgiSIQNwMAIAogECAKKQMAIhF8IBFCAYZC/v///x+DIBBC/////w+DfnwiEDcDACAGIBAgBikDAIVCKIkiEDcDACACIBAgAikDACIRfCAQQv////8PgyARQgGGQv7///8fg358IhA3AwAgDiAQIA4pAwCFQjCJIhA3AwAgCiAQIAopAwAiEXwgEEL/////D4MgEUIBhkL+////H4N+fCIQNwMAIAYgECAGKQMAhUIBiTcDACADIAcpAwAiECADKQMAIhF8IBFCAYZC/v///x+DIBBC/////w+DfnwiEDcDACAPIBAgDykDAIVCIIkiEDcDACALIBAgCykDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgByAQIAcpAwCFQiiJIhA3AwAgAyAQIAMpAwAiEXwgEEL/////D4MgEUIBhkL+////H4N+fCIQNwMAIA8gECAPKQMAhUIwiSIQNwMAIAsgECALKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACAHIBAgBykDAIVCAYk3AwAgACAFKQMAIhAgACkDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgDyAQIA8pAwCFQiCJIhA3AwAgCiAQIAopAwAiEXwgEUIBhkL+////H4MgEEL/////D4N+fCIQNwMAIAUgECAFKQMAhUIoiSIQNwMAIAAgECAAKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACAPIBAgDykDAIVCMIkiEDcDACAKIBAgCikDACIRfCAQQv////8PgyARQgGGQv7///8fg358IhA3AwAgBSAQIAUpAwCFQgGJNwMAIAEgBikDACIQIAEpAwAiEXwgEUIBhkL+////H4MgEEL/////D4N+fCIQNwMAIAwgECAMKQMAhUIgiSIQNwMAIAsgECALKQMAIhF8IBFCAYZC/v///x+DIBBC/////w+DfnwiEDcDACAGIBAgBikDAIVCKIkiEDcDACABIBAgASkDACIRfCAQQv////8PgyARQgGGQv7///8fg358IhA3AwAgDCAQIAwpAwCFQjCJIhA3AwAgCyAQIAspAwAiEXwgEEL/////D4MgEUIBhkL+////H4N+fCIQNwMAIAYgECAGKQMAhUIBiTcDACACIAcpAwAiECACKQMAIhF8IBFCAYZC/v///x+DIBBC/////w+DfnwiEDcDACANIBAgDSkDAIVCIIkiEDcDACAIIBAgCCkDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgByAQIAcpAwCFQiiJIhA3AwAgAiAQIAIpAwAiEXwgEEL/////D4MgEUIBhkL+////H4N+fCIQNwMAIA0gECANKQMAhUIwiSIQNwMAIAggECAIKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACAHIBAgBykDAIVCAYk3AwAgAyAEKQMAIhAgAykDACIRfCARQgGGQv7///8fgyAQQv////8Pg358IhA3AwAgDiAQIA4pAwCFQiCJIhA3AwAgCSAQIAkpAwAiEXwgEUIBhkL+////H4MgEEL/////D4N+fCIQNwMAIAQgECAEKQMAhUIoiSIQNwMAIAMgECADKQMAIhF8IBBC/////w+DIBFCAYZC/v///x+DfnwiEDcDACAOIBAgDikDAIVCMIkiEDcDACAJIBAgCSkDACIRfCAQQv////8PgyARQgGGQv7///8fg358IhA3AwAgBCAQIAQpAwCFQgGJNwMAC98aAQN/QQAhBEEAIAIpAwAgASkDAIU3A5AIQQAgAikDCCABKQMIhTcDmAhBACACKQMQIAEpAxCFNwOgCEEAIAIpAxggASkDGIU3A6gIQQAgAikDICABKQMghTcDsAhBACACKQMoIAEpAyiFNwO4CEEAIAIpAzAgASkDMIU3A8AIQQAgAikDOCABKQM4hTcDyAhBACACKQNAIAEpA0CFNwPQCEEAIAIpA0ggASkDSIU3A9gIQQAgAikDUCABKQNQhTcD4AhBACACKQNYIAEpA1iFNwPoCEEAIAIpA2AgASkDYIU3A/AIQQAgAikDaCABKQNohTcD+AhBACACKQNwIAEpA3CFNwOACUEAIAIpA3ggASkDeIU3A4gJQQAgAikDgAEgASkDgAGFNwOQCUEAIAIpA4gBIAEpA4gBhTcDmAlBACACKQOQASABKQOQAYU3A6AJQQAgAikDmAEgASkDmAGFNwOoCUEAIAIpA6ABIAEpA6ABhTcDsAlBACACKQOoASABKQOoAYU3A7gJQQAgAikDsAEgASkDsAGFNwPACUEAIAIpA7gBIAEpA7gBhTcDyAlBACACKQPAASABKQPAAYU3A9AJQQAgAikDyAEgASkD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",hash:"e4cdc523"};class g{constructor(){this.mutex=Promise.resolve()}lock(){let A=()=>{};return this.mutex=this.mutex.then((()=>new Promise(A))),new Promise((I=>{A=I}))}dispatch(A){return I(this,void 0,void 0,(function*(){const I=yield this.lock();try{return yield Promise.resolve(A())}finally{I()}}))}}const Q="undefined"!=typeof globalThis?globalThis:"undefined"!=typeof self?self:"undefined"!=typeof window?window:global,B=null!==(i=Q.Buffer)&&void 0!==i?i:null,h=Q.TextEncoder?new Q.TextEncoder:null;function e(A,I){return(15&A)+(A>>6|A>>3&8)<<4|(15&I)+(I>>6|I>>3&8)}function w(A,I){const i=I.length>>1;for(let C=0;C<i;C++){const i=C<<1;A[C]=e(I.charCodeAt(i),I.charCodeAt(i+1))}}const t="a".charCodeAt(0)-10,o="0".charCodeAt(0);function E(A,I,i){let C=0;for(let g=0;g<i;g++){let i=I[g]>>>4;A[C++]=i>9?i+t:i+o,i=15&I[g],A[C++]=i>9?i+t:i+o}return String.fromCharCode.apply(null,A)}const n=null!==B?A=>{if("string"==typeof A){const I=B.from(A,"utf8");return new Uint8Array(I.buffer,I.byteOffset,I.length)}if(B.isBuffer(A))return new Uint8Array(A.buffer,A.byteOffset,A.length);if(ArrayBuffer.isView(A))return new Uint8Array(A.buffer,A.byteOffset,A.byteLength);throw new Error("Invalid data type!")}:A=>{if("string"==typeof A)return h.encode(A);if(ArrayBuffer.isView(A))return new Uint8Array(A.buffer,A.byteOffset,A.byteLength);throw new Error("Invalid data type!")},r="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",D=new Uint8Array(256);for(let A=0;A<r.length;A++)D[r.charCodeAt(A)]=A;function F(A,I=!0){const i=A.length,C=i%3,g=[],Q=i-C;for(let I=0;I<Q;I+=3){const i=(A[I]<<16&16711680)+(A[I+1]<<8&65280)+(255&A[I+2]),C=r.charAt(i>>18&63)+r.charAt(i>>12&63)+r.charAt(i>>6&63)+r.charAt(63&i);g.push(C)}if(1===C){const C=A[i-1],Q=r.charAt(C>>2),B=r.charAt(C<<4&63);g.push(`${Q}${B}`),I&&g.push("==")}else if(2===C){const C=(A[i-2]<<8)+A[i-1],Q=r.charAt(C>>10),B=r.charAt(C>>4&63),h=r.charAt(C<<2&63);g.push(`${Q}${B}${h}`),I&&g.push("=")}return g.join("")}function f(A){let I=Math.floor(.75*A.length);const i=A.length;return"="===A[i-1]&&(I-=1,"="===A[i-2]&&(I-=1)),I}function k(A){const I=f(A),i=A.length,C=new Uint8Array(I);let g=0;for(let I=0;I<i;I+=4){const i=D[A.charCodeAt(I)],Q=D[A.charCodeAt(I+1)],B=D[A.charCodeAt(I+2)],h=D[A.charCodeAt(I+3)];C[g]=i<<2|Q>>4,g+=1,C[g]=(15&Q)<<4|B>>2,g+=1,C[g]=(3&B)<<6|63&h,g+=1}return C}const a=16384,s=new g,S=new Map;function U(A,i){return I(this,void 0,void 0,(function*(){let C=null,g=null,Q=!1;if("undefined"==typeof WebAssembly)throw new Error("WebAssembly is not supported in this environment!");const B=()=>new DataView(C.exports.memory.buffer).getUint32(C.exports.STATE_SIZE,!0),h=s.dispatch((()=>I(this,void 0,void 0,(function*(){if(!S.has(A.name)){const I=k(A.data),i=WebAssembly.compile(I);S.set(A.name,i)}const I=yield S.get(A.name);C=yield WebAssembly.instantiate(I,{})})))),t=(A=null)=>{Q=!0,C.exports.Hash_Init(A)},o=A=>{if(!Q)throw new Error("update() called before init()");(A=>{let I=0;for(;I<A.length;){const i=A.subarray(I,I+a);I+=i.length,g.set(i),C.exports.Hash_Update(i.length)}})(n(A))},r=new Uint8Array(2*i),D=(A,I=null)=>{if(!Q)throw new Error("digest() called before init()");return Q=!1,C.exports.Hash_Final(I),"binary"===A?g.slice(0,i):E(r,g,i)},F=A=>"string"==typeof A?A.length<4096:A.byteLength<a;let f=F;switch(A.name){case"argon2":case"scrypt":f=()=>!0;break;case"blake2b":case"blake2s":f=(A,I)=>I<=512&&F(A);break;case"blake3":f=(A,I)=>0===I&&F(A);break;case"xxhash64":case"xxhash3":case"xxhash128":case"crc64":f=()=>!1}return yield(()=>I(this,void 0,void 0,(function*(){C||(yield h);const A=C.exports.Hash_GetBuffer(),I=C.exports.memory.buffer;g=new Uint8Array(I,A,a)})))(),{getMemory:()=>g,writeMemory:(A,I=0)=>{g.set(A,I)},getExports:()=>C.exports,setMemorySize:A=>{C.exports.Hash_SetMemorySize(A);const I=C.exports.Hash_GetBuffer(),i=C.exports.memory.buffer;g=new Uint8Array(i,I,A)},init:t,update:o,digest:D,save:()=>{if(!Q)throw new Error("save() can only be called after init() and before digest()");const I=C.exports.Hash_GetState(),i=B(),g=C.exports.memory.buffer,h=new Uint8Array(g,I,i),e=new Uint8Array(4+i);return w(e,A.hash),e.set(h,4),e},load:I=>{if(!(I instanceof Uint8Array))throw new Error("load() expects an Uint8Array generated by save()");const i=C.exports.Hash_GetState(),g=B(),h=4+g,w=C.exports.memory.buffer;if(I.length!==h)throw new Error(`Bad state length (expected ${h} bytes, got ${I.length})`);if(!function(A,I){if(A.length!==2*I.length)return!1;for(let i=0;i<I.length;i++){const C=i<<1;if(I[i]!==e(A.charCodeAt(C),A.charCodeAt(C+1)))return!1}return!0}(A.hash,I.subarray(0,4)))throw new Error("This state was written by an incompatible hash implementation");const t=I.subarray(4);new Uint8Array(w,i,g).set(t),Q=!0},calculate:(A,I=null,Q=null)=>{if(!f(A,I))return t(I),o(A),D("hex",Q);const B=n(A);return g.set(B),C.exports.Hash_Calculate(B.length,I,Q),E(r,g,i)},hashLength:i}}))}var c={name:"blake2b",data:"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",hash:"c6f286e6"};function G(A){return!Number.isInteger(A)||A<8||A>512||A%8!=0?new Error("Invalid variant! Valid values: 8, 16, ..., 512"):null}function p(A=512,I=null){if(G(A))return Promise.reject(G(A));let i=null,C=A;if(null!==I){if(i=n(I),i.length>64)return Promise.reject(new Error("Max key length is 64 bytes"));g=A,Q=i.length,C=g|Q<<16}var g,Q;const B=A/8;return U(c,B).then((A=>{C>512&&A.writeMemory(i),A.init(C);const I={init:C>512?()=>(A.writeMemory(i),A.init(C),I):()=>(A.init(C),I),update:i=>(A.update(i),I),digest:I=>A.digest(I),save:()=>A.save(),load:i=>(A.load(i),I),blockSize:128,digestSize:B};return I}))}new g;const y=new DataView(new ArrayBuffer(4));function J(A){return y.setInt32(0,A,!0),new Uint8Array(y.buffer)}function l(A,i,C){return I(this,void 0,void 0,(function*(){if(C<=64){const A=yield p(8*C);return A.update(J(C)),A.update(i),A.digest("binary")}const I=Math.ceil(C/32)-2,g=new Uint8Array(C);A.init(),A.update(J(C)),A.update(i);let Q=A.digest("binary");g.set(Q.subarray(0,32),0);for(let i=1;i<I;i++)A.init(),A.update(Q),Q=A.digest("binary"),g.set(Q.subarray(0,32),32*i);const B=C-32*I;let h;return 64===B?(h=A,h.init()):h=yield p(8*B),h.update(Q),Q=h.digest("binary"),g.set(Q.subarray(0,B),32*I),g}))}function u(A){return I(this,void 0,void 0,(function*(){var I;const{parallelism:i,iterations:g,hashLength:Q}=A,B=n(A.password),h=n(A.salt),e=function(A){switch(A){case"d":return 0;case"i":return 1;default:return 2}}(A.hashType),{memorySize:t}=A,o=n(null!==(I=A.secret)&&void 0!==I?I:""),[r,D]=yield Promise.all([U(C,1024),p(512)]);r.setMemorySize(1024*t+1024);const f=new Uint8Array(24),k=new DataView(f.buffer);k.setInt32(0,i,!0),k.setInt32(4,Q,!0),k.setInt32(8,t,!0),k.setInt32(12,g,!0),k.setInt32(16,19,!0),k.setInt32(20,e,!0),r.writeMemory(f,1024*t),D.init(),D.update(f),D.update(J(B.length)),D.update(B),D.update(J(h.length)),D.update(h),D.update(J(o.length)),D.update(o),D.update(J(0));const a=4*Math.floor(t/(4*i)),s=new Uint8Array(72),S=D.digest("binary");s.set(S);for(let A=0;A<i;A++){s.set(J(0),64),s.set(J(A),68);let I=A*a,i=yield l(D,s,1024);r.writeMemory(i,1024*I),I+=1,s.set(J(1),64),i=yield l(D,s,1024),r.writeMemory(i,1024*I)}const c=new Uint8Array(1024);w(c,r.calculate(new Uint8Array([]),t));const G=yield l(D,c,Q);if("hex"===A.outputType){return E(new Uint8Array(2*Q),G,Q)}return"encoded"===A.outputType?function(A,I,i){const C=[`m=${I.memorySize}`,`t=${I.iterations}`,`p=${I.parallelism}`].join(",");return`$argon2${I.hashType}$v=19$${C}$${F(A,!1)}$${F(i,!1)}`}(h,A,G):G}))}const H=A=>{var I;if(!A||"object"!=typeof A)throw new Error("Invalid options parameter. It requires an object.");if(!A.password)throw new Error("Password must be specified");if(A.password=n(A.password),A.password.length<1)throw new Error("Password must be specified");if(!A.salt)throw new Error("Salt must be specified");if(A.salt=n(A.salt),A.salt.length<8)throw new Error("Salt should be at least 8 bytes long");if(A.secret=n(null!==(I=A.secret)&&void 0!==I?I:""),!Number.isInteger(A.iterations)||A.iterations<1)throw new Error("Iterations should be a positive number");if(!Number.isInteger(A.parallelism)||A.parallelism<1)throw new Error("Parallelism should be a positive number");if(!Number.isInteger(A.hashLength)||A.hashLength<4)throw new Error("Hash length should be at least 4 bytes.");if(!Number.isInteger(A.memorySize))throw new Error("Memory size should be specified.");if(A.memorySize<8*A.parallelism)throw new Error("Memory size should be at least 8 * parallelism.");if(void 0===A.outputType&&(A.outputType="hex"),!["hex","binary","encoded"].includes(A.outputType))throw new Error(`Insupported output type ${A.outputType}. Valid values: ['hex', 'binary', 'encoded']`)};A.argon2Verify=function(A){return I(this,void 0,void 0,(function*(){(A=>{if(!A||"object"!=typeof A)throw new Error("Invalid options parameter. It requires an object.");if(void 0===A.hash||"string"!=typeof A.hash)throw new Error("Hash should be specified")})(A);const I=((A,I,i)=>{const C=I.match(/^\$argon2(id|i|d)\$v=([0-9]+)\$((?:[mtp]=[0-9]+,){2}[mtp]=[0-9]+)\$([A-Za-z0-9+/]+)\$([A-Za-z0-9+/]+)$/);if(!C)throw new Error("Invalid hash");const[,g,Q,B,h,e]=C;if("19"!==Q)throw new Error(`Unsupported version: ${Q}`);const w={},t={m:"memorySize",p:"parallelism",t:"iterations"};for(const A of B.split(",")){const[I,i]=A.split("=");w[t[I]]=Number(i)}return Object.assign(Object.assign({},w),{password:A,secret:i,hashType:g,salt:k(h),hashLength:f(e),outputType:"encoded"})})(A.password,A.hash,A.secret);H(I);const i=A.hash.lastIndexOf("$")+1;return(yield u(I)).substring(i)===A.hash.substring(i)}))},A.argon2d=function(A){return I(this,void 0,void 0,(function*(){return H(A),u(Object.assign(Object.assign({},A),{hashType:"d"}))}))},A.argon2i=function(A){return I(this,void 0,void 0,(function*(){return H(A),u(Object.assign(Object.assign({},A),{hashType:"i"}))}))},A.argon2id=function(A){return I(this,void 0,void 0,(function*(){return H(A),u(Object.assign(Object.assign({},A),{hashType:"id"}))}))}}));

/* GoatCounter 방문 통계 — count.js(ISC License) 원문을 외부 CDN 호출 없이 이 파일에 직접 번들.
   자동 전송을 끄고(no_onload) 아래 앱 코드가 정해진 경로(/web|/app + 탭)와 이벤트 이름만 보냅니다. */
window.goatcounter={endpoint:'https://dku-briefing.goatcounter.com/count',no_onload:true,allow_local:false,allow_frame:true,title:'D:briefing'};
// GoatCounter: https://www.goatcounter.com
// This file is released under the ISC license: https://opensource.org/licenses/ISC
;(function() {
	'use strict';

	window.goatcounter = window.goatcounter || {}

	// Load settings from data-goatcounter-settings.
	var s = document.querySelector('script[data-goatcounter]')
	if (s && s.dataset.goatcounterSettings) {
		try         { var set = JSON.parse(s.dataset.goatcounterSettings) }
		catch (err) { console.error('invalid JSON in data-goatcounter-settings: ' + err) }
		for (var k in set)
			if (['no_onload', 'no_events', 'allow_local', 'allow_frame', 'path', 'title', 'referrer', 'event'].indexOf(k) > -1)
				window.goatcounter[k] = set[k]
	}

	var enc = encodeURIComponent

	// Get all data we're going to send off to the counter endpoint.
	window.goatcounter.get_data = function(vars) {
		vars = vars || {}
		var data = {
			p: (vars.path     === undefined ? goatcounter.path     : vars.path),
			r: (vars.referrer === undefined ? goatcounter.referrer : vars.referrer),
			t: (vars.title    === undefined ? goatcounter.title    : vars.title),
			e: !!(vars.event || goatcounter.event),
			s: window.screen.width,
			b: is_bot(),
			q: location.search,
		}

		var rcb, pcb, tcb  // Save callbacks to apply later.
		if (typeof(data.r) === 'function') rcb = data.r
		if (typeof(data.t) === 'function') tcb = data.t
		if (typeof(data.p) === 'function') pcb = data.p

		if (is_empty(data.r)) data.r = document.referrer
		if (is_empty(data.t)) data.t = document.title
		if (is_empty(data.p)) data.p = get_path()
		if (vars.no_session) data.ns = (typeof(vars.no_session) === 'function' ? vars.no_session(false) : vars.no_session)

		if (rcb) data.r = rcb(data.r)
		if (tcb) data.t = tcb(data.t)
		if (pcb) data.p = pcb(data.p)
		return data
	}

	// Check if a value is "empty" for the purpose of get_data().
	var is_empty = function(v) { return v === null || v === undefined || typeof(v) === 'function' }

	// See if this looks like a bot; there is some additional filtering on the
	// backend, but these properties can't be fetched from there.
	var is_bot = function() {
		// Headless browsers are probably a bot.
		var w = window, d = document
		if (w.callPhantom || w._phantom || w.phantom)
			return 150
		if (w.__nightmare)
			return 151
		if (d.__selenium_unwrapped || d.__webdriver_evaluate || d.__driver_evaluate)
			return 152
		if (navigator.webdriver)
			return 153
		return 0
	}

	// Object to urlencoded string, starting with a ?.
	var urlencode = function(obj) {
		var p = []
		for (var k in obj)
			if (obj[k] !== '' && obj[k] !== null && obj[k] !== undefined && obj[k] !== false)
				p.push(enc(k) + '=' + enc(obj[k]))
		return '?' + p.join('&')
	}

	// Show a warning in the console.
	var warn = function(msg) {
		if (console && 'warn' in console)
			console.warn('goatcounter: ' + msg)
	}

	// Get the endpoint to send requests to.
	var get_endpoint = function() {
		var s = document.querySelector('script[data-goatcounter]')
		return (s && s.dataset.goatcounter) ? s.dataset.goatcounter : goatcounter.endpoint
	}

	// Get current path.
	var get_path = function() {
		var loc = location,
			c = document.querySelector('link[rel="canonical"][href]')
		if (c) {  // May be relative or point to different domain.
			var a = document.createElement('a')
			a.href = c.href
			if (a.hostname.replace(/^www\./, '') === location.hostname.replace(/^www\./, ''))
				loc = a
		}
		return (loc.pathname + loc.search) || '/'
	}

	// Run function after DOM is loaded.
	var on_load = function(f) {
		if (document.body === null)
			document.addEventListener('DOMContentLoaded', function() { f() }, false)
		else
			f()
	}

	// Filter some requests that we (probably) don't want to count.
	window.goatcounter.filter = function() {
		if ('visibilityState' in document && document.visibilityState === 'prerender')
			return 'visibilityState'
		if (!goatcounter.allow_frame && location !== parent.location)
			return 'frame'
		if (!goatcounter.allow_local && location.hostname.match(/(localhost$|^127\.|^10\.|^172\.(1[6-9]|2[0-9]|3[0-1])\.|^192\.168\.|^0\.0\.0\.0$)/))
			return 'localhost'
		if (!goatcounter.allow_local && location.protocol === 'file:')
			return 'localfile'
		if (localStorage && localStorage.getItem('skipgc') === 't')
			return 'disabled with #toggle-goatcounter'
		return false
	}

	// Get URL to send to GoatCounter.
	window.goatcounter.url = function(vars) {
		var data = window.goatcounter.get_data(vars || {})
		if (data.p === null)  // null from user callback.
			return
		data.rnd = Math.random().toString(36).substr(2, 5)  // Browsers don't always listen to Cache-Control.

		var endpoint = get_endpoint()
		if (!endpoint)
			return warn('no endpoint found')

		return endpoint + urlencode(data)
	}

	// Count a hit.
	window.goatcounter.count = function(vars) {
		var f = goatcounter.filter()
		if (f)
			return warn('not counting because of: ' + f)
		var url = goatcounter.url(vars)
		if (!url)
			return warn('not counting because path callback returned null')

		if (!navigator || !navigator.sendBeacon || !navigator.sendBeacon(url)) {
			// This mostly fails due to being blocked by CSP; try again with an
			// image-based fallback.
			var img = document.createElement('img')
			img.src = url
			img.style.position = 'absolute'  // Affect layout less.
			img.style.bottom = '0px'
			img.style.width = '1px'
			img.style.height = '1px'
			img.loading = 'eager'
			img.setAttribute('alt', '')
			img.setAttribute('aria-hidden', 'true')

			var rm = function() { if (img && img.parentNode) img.parentNode.removeChild(img) }
			img.addEventListener('load', rm, false)
			document.body.appendChild(img)
		}
	}

	// Get a query parameter.
	window.goatcounter.get_query = function(name) {
		var s = location.search.substr(1).split('&')
		for (var i = 0; i < s.length; i++)
			if (s[i].toLowerCase().indexOf(name.toLowerCase() + '=') === 0)
				return s[i].substr(name.length + 1)
	}

	// Track click events.
	window.goatcounter.bind_events = function() {
		if (!document.querySelectorAll)  // Just in case someone uses an ancient browser.
			return

		var send = function(elem) {
			return function() {
				goatcounter.count({
					event:      true,
					path:       (elem.dataset.goatcounterClick || elem.name || elem.id || ''),
					title:      (elem.dataset.goatcounterTitle || elem.title || (elem.innerHTML || '').substr(0, 200) || ''),
					referrer:   (elem.dataset.goatcounterReferrer || elem.dataset.goatcounterReferral || ''),
					no_session: ['1', 't', 'true'].indexOf((elem.dataset.goatcounterNoSession || '').toLowerCase()) !== -1,
				})
			}
		}

		Array.prototype.slice.call(document.querySelectorAll("*[data-goatcounter-click]")).forEach(function(elem) {
			if (elem.dataset.goatcounterBound)
				return
			var f = send(elem)
			elem.addEventListener('click', f, false)
			elem.addEventListener('auxclick', f, false)  // Middle click.
			elem.dataset.goatcounterBound = 'true'
		})
	}

	// Add a "visitor counter" frame or image.
	window.goatcounter.visit_count = function(opt) {
		on_load(function() {
			opt        = opt        || {}
			opt.type   = opt.type   || 'html'
			opt.append = opt.append || 'body'
			opt.path   = opt.path   || get_path()
			opt.attr   = opt.attr   || {width: '200', height: (opt.no_branding ? '60' : '80')}

			opt.attr['src'] = get_endpoint() + 'er/' + enc(opt.path) + '.' + enc(opt.type) + '?'
			if (opt.no_branding) opt.attr['src'] += '&no_branding=1'
			if (opt.style)       opt.attr['src'] += '&style=' + enc(opt.style)
			if (opt.start)       opt.attr['src'] += '&start=' + enc(opt.start)
			if (opt.end)         opt.attr['src'] += '&end='   + enc(opt.end)

			var tag = {png: 'img', svg: 'img', html: 'iframe'}[opt.type]
			if (!tag)
				return warn('visit_count: unknown type: ' + opt.type)

			if (opt.type === 'html') {
				opt.attr['frameborder'] = '0'
				opt.attr['scrolling']   = 'no'
			}

			var d = document.createElement(tag)
			for (var k in opt.attr)
				d.setAttribute(k, opt.attr[k])

			var p = document.querySelector(opt.append)
			if (!p)
				return warn('visit_count: element to append to not found: ' + opt.append)
			p.appendChild(d)
		})
	}

	// #nocount(집계 제외)·#count(다시 집계)는 이 페이지의 GC 모듈에서 처리합니다(알림 대화상자 없음).

	if (!goatcounter.no_onload)
		on_load(function() {
			// 1. Page is visible, count request.
			// 2. Page is not yet visible; wait until it switches to 'visible' and count.
			// See #487
			if (!('visibilityState' in document) || document.visibilityState === 'visible')
				goatcounter.count()
			else {
				var f = function(e) {
					if (document.visibilityState !== 'visible')
						return
					document.removeEventListener('visibilitychange', f)
					goatcounter.count()
				}
				document.addEventListener('visibilitychange', f)
			}

			if (!goatcounter.no_events)
				goatcounter.bind_events()
		})
})();
/* 프라이버시 고정: 제목은 항상 'D:briefing', 쿼리(q)와 이전 주소(r)는 보내지 않습니다. */
(function(){var g=window.goatcounter;if(!g||typeof g.get_data!=='function')return;var o=g.get_data;g.get_data=function(v){var d=o(v||{});d.t='D:briefing';delete d.q;delete d.r;return d};})();


(function(){var el=document.getElementById('splash'),r=document.documentElement,q=window.matchMedia,
rm=!!(q&&q('(prefers-reduced-motion: reduce)').matches),
 drop=function(){r.classList.remove('splashing');if(el&&el.parentNode)el.parentNode.removeChild(el)};
try{
 if(!((q&&q('(pointer: coarse)').matches)||window.innerWidth<=768||(q&&q('(display-mode: standalone)').matches))){drop();return}
 /* 세션 첫 진입에서만: 새로고침(reload)이거나 이 세션에서 이미 한 번 보여줬으면 띄우지 않고 바로 걷어냅니다. */
 var seen=false,reload=false;
 try{seen=sessionStorage.getItem('dku.splash.shown')==='1'}catch(e){}
 try{var nv=performance.getEntriesByType&&performance.getEntriesByType('navigation');reload=!!(nv&&nv[0]&&nv[0].type==='reload')}catch(e){}
 if(seen||reload){drop();return}
 try{sessionStorage.setItem('dku.splash.shown','1')}catch(e){}
 el.style.display='flex';r.classList.add('splashing');
 /* 2026-12-25 #14807: 첫 화면이 떠 있는 동안 뒤에서 status.json과 캠퍼스 자료를 미리 받아 둡니다(넘어간 뒤 바로 표시). */
 try{var pc=/[?&]c=cheonan(?:&|$)/.test(location.search)?'cheonan':'jukjeon';
  var sp=fetch('status.json',{cache:'no-cache'}).then(function(x){return x.ok?x.json():null}).catch(function(){return null});
  window.__dkuStatusP=sp;
  sp.then(function(j){var v=j&&j.data_v?String(j.data_v):'';var l=document.createElement('link');l.rel='preload';l.as='script';l.href='data-'+pc+'.js'+(v?'?v='+v:'');document.head.appendChild(l)});
 }catch(e){}
 var t1,t2,t3,done=false,revealed=false;
 var remove=function(){clearTimeout(t1);clearTimeout(t2);clearTimeout(t3);r.classList.remove('splashing');if(el&&el.parentNode)el.parentNode.removeChild(el)};
 var hide=function(){if(done)return;done=true;clearTimeout(t3);el.classList.add('out');if(rm)remove();else t2=setTimeout(remove,480)};
 var reveal=function(){if(revealed)return;revealed=true;clearTimeout(t3);el.classList.add('ready');if(!done)t1=setTimeout(hide,2200)};
 el.addEventListener('click',function(){clearTimeout(t1);hide()});
 if(rm){reveal()}
 else{t3=setTimeout(reveal,400);
 if(document.fonts&&document.fonts.load){document.fonts.load('600 24px "Noto Serif KR"').then(reveal,reveal)}else reveal()}
}catch(e){if(el&&el.parentNode)el.parentNode.removeChild(el)}
})();

{
const $=s=>document.querySelector(s),E=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';'),safe=u=>/^https:\/\//.test(u)?E(u):'#';
/* ── 2026-12-25 천안캠퍼스 1단계: 캠퍼스 상태·주소(?c=cheonan)·테마(data-campus) ── */
const CAMPUS_Q=/[?&]c=cheonan(?:&|$)/.test(location.search);
let CAMPUS=CAMPUS_Q?'cheonan':'jukjeon';
const CAMPUS_KO={jukjeon:'죽전',cheonan:'천안'};
const campusKo=()=>CAMPUS_KO[CAMPUS]||'죽전';
const campusLabel=()=>campusKo()+'캠퍼스';
const soon=()=>!!(M&&M.coming_soon);
/* 2026-12-25 천안캠퍼스 2단계: 자료가 아직 없는 탭은 빈 달력·필터·검색창을 그리지 않고 안내 상자 하나만 보여 줍니다(죽전 화면은 그대로). */
const cheoC=()=>CAMPUS==='cheonan';
/* 2026-12-25 3단계: 빈 탭 안내의 첫 반영 예정 시각(meta.soon_eta)은 실제 예약 작업이 있을 때만 쓰고, 그 시각이 30분 넘게 지나면 화면에서 시각을 감춘다. */
const soonEta=()=>{const m=/^(\d{1,2}):(\d{2})$/.exec(String((M&&M.soon_eta)||'').trim());if(!m)return '';const n=new Date(),cur=n.getHours()*60+n.getMinutes(),eta=+m[1]*60+ +m[2];return cur-eta>30?'':(m[1].length<2?'0'+m[1]:m[1])+':'+m[2]};
const soonTxt=()=>'천안캠퍼스 자료를 모으는 중입니다'+(soonEta()?' · 첫 반영 예정 '+soonEta():'');
const soonMsg=()=>soon()?'천안캠퍼스 자료 준비 중':soonTxt();
const APP_VER=(()=>{try{const s=document.querySelector('script[src*="app.js"]'),m=s&&/[?&]v=([^&#]+)/.exec(s.getAttribute('src')||'');return m?m[1]:''}catch(e){return ''}})();
document.documentElement.setAttribute('data-campus',CAMPUS);

/* 2026-12-21 #12455 재학생 수 기준값(meta.enrollment) — ① 학생팀 확인값(staff)이 있으면 항상 ①, 없으면 ② 공시값(public)을 씁니다.
   숫자·비율은 이 값에서 계산하고 코드·문장에 박지 않습니다. */
const enr=()=>{const e=(M&&M.enrollment&&typeof M.enrollment==='object')?M.enrollment:{},p=(e.public&&typeof e.public==='object')?e.public:{},s=(e.staff&&typeof e.staff==='object'&&e.staff.undergrad)?e.staff:null,pu=p.undergrad||{},pg=p.grad||{},su=s?(s.undergrad||{}):{},sg=(s&&s.grad)||{};
 const pk=(sd,pd,k)=>(sd&&sd[k]!=null)?(+sd[k]||0):(+pd[k]||0),j=pk(su,pu,'jukjeon'),c=pk(su,pu,'cheonan'),kind=s?((s.kind==='재적')?'재적':'재학'):'재학';
 return{jukjeon:j,cheonan:c,total:s?(j+c):(+pu.total||j+c),gjukjeon:pk(sg,pg,'jukjeon'),gcheonan:pk(sg,pg,'cheonan'),source_kind:s?'staff':'public',kind:kind,as_of:String(s?(s.as_of||s.given_at||''):(p.as_of||'')),given_at:String(s?(s.given_at||''):''),checked_at:String(p.checked_at||''),source:String(s?(s.source||'학생팀 확인(포털)'):(p.source||''))}};
const enrLabel=(basis,e)=>{const a=e||enr(),k=a.kind==='재적'?'재적':'재학';return({jukjeon:`죽전 학부 ${k}생`,cheonan:`천안 학부 ${k}생`,total:`양 캠퍼스 학부 ${k}생`,gjukjeon:'죽전 대학원 재학생',gcheonan:'천안 대학원 재학생'})[basis]||`죽전 학부 ${k}생`};
const enrLabelBasis=seg=>{const t=String(seg||'');if(/대학원/.test(t))return /천안/.test(t)?'gcheonan':'gjukjeon';if(/(두|양)\s*캠퍼스|양캠|학부\s*합계|전체\s*학부/.test(t))return 'total';if(/천안/.test(t))return 'cheonan';if(/죽전/.test(t))return 'jukjeon';if(/학부/.test(t))return 'total';return ''};
const enrBasis=(txt,def='jukjeon')=>{const t=String(txt||'');if(/대학원/.test(t))return /천안/.test(t)?'gcheonan':'gjukjeon';if(/천안/.test(t)&&!/죽전/.test(t))return 'cheonan';if(/(두|양)\s*캠퍼스|양캠|학부\s*합계|전체\s*학부/.test(t))return 'total';return def};
const enrPct=(n,basis='jukjeon')=>{const d=enr()[basis]||0,v=Number(String(n).replace(/,/g,''));return d&&v>0?(v/d*100).toFixed(1):''};
const enrCap=(n,basis='jukjeon')=>{const p=enrPct(n,basis);return p?`${enrLabel(basis)}의 약 ${p}%`:''};
const ENR_CTX=/(참여|참석|서명|투표|응답|참가|동의|희망|총의조사|수요조사|설문|개회\s*기준)/,ENR_SKIP=/(학칙|규정|제\s*\d+\s*조|집회\s*시)/;
const ENR_FULL=/^(?:(?:죽전|천안|양\s*캠퍼스)\s+)?(?:학부|대학원)\s*(?:재학|재적)생의\s*약\s*\d+(?:\.\d+)?\s*%$/,ENR_SHORT=/^약\s*\d+(?:\.\d+)?\s*%$/;
/* 참여·서명·참석·투표·응답 인원 'N명'의 비율을 meta.enrollment(활성 기준값)로 맞춥니다.
   - 비율이 없으면 계산해 붙이고, 이미 있으면 기준값이 바뀐 만큼 다시 계산합니다(전체형 '죽전 학부 재학생의 약 8.4%'·짧은형 '약 6.2%').
   - 다른 출처의 퍼센트(찬성률 등)는 그대로 둡니다. */
const enrEnsure=(s,basis)=>{const t=String(s??'');if(!t)return t;let last=basis||'jukjeon';
 return t.replace(/(\d[\d,]*)(?:\s*\/\s*\d[\d,]*)?\s*명(\s*\([^()]*\))?/g,(m,num,par,off,str)=>{const b4=str.slice(Math.max(0,off-18),off),af=str.slice(off+m.length,off+m.length+30);if(ENR_SKIP.test(b4)||!(ENR_CTX.test(b4)||ENR_CTX.test(af.slice(0,30))))return m;const head=par?m.slice(0,m.length-par.length):m,b=enrBasis(b4,enrBasis(af.slice(0,30),last));
  if(par){const seg=((par.match(/\(([^()]*)\)/)||['',''])[1]||'').trim();if(seg.includes('%')){
    if(ENR_FULL.test(seg)){const k=enrLabelBasis(seg)||b,capv=enrCap(num.replace(/,/g,''),k);last=k;return capv?head+'('+capv+')':m}
    if(ENR_SHORT.test(seg)){const p=enrPct(num.replace(/,/g,''),last||b);return p?head+'(약 '+p+'%)':m}
    return m}return m}
  if(af.split('(')[0].includes('%'))return m;
  const c=enrCap(num.replace(/,/g,''),b);if(c)last=b;return c?m+'('+c+')':m})};
/* PC 3단 요약 칸 맨 아래 기준 줄 — ① 있으면 '죽전 학부 재학생 N명 · 학생팀 확인(YYYY.MM.DD 기준)',
   ①이 없을 때만 '죽전 학부 재학생 N명 · YYYY.M.D 공시 기준' (meta.enrollment에서 읽음, 숫자를 코드에 박지 않음) */
const enrStamp=d=>{const s=String(d||''),m=/^(\d{4})-(\d{2})-(\d{2})/.exec(s);return m?`${m[1]}.${m[2]}.${m[3]}`:s};
const enrBaseLine=()=>{const e=enr();if(!e.jukjeon)return '';const lab=enrLabel('jukjeon',e);
 if(e.source_kind==='staff'){const st=enrStamp(e.as_of||e.given_at);return `${lab} ${e.jukjeon.toLocaleString('en-US')}명${st?` · 학생팀 확인(${st} 기준)`:''}`}
 const d=/^(\d{4})-(\d{2})-(\d{2})/.exec(e.as_of);return `${lab} ${e.jukjeon.toLocaleString('en-US')}명${d?` · ${+d[1]}.${+d[2]}.${+d[3]} 공시 기준`:''}`};
const enrRefHtml=()=>{const l=enrBaseLine();return l?`<p class="enr-ref">${E(l)}</p>`:''};
/* 이용 안내 한 줄 — 활성 기준값의 출처에 따라 바뀝니다(공시 / 학생팀 확인(포털)). */
const enrAboutLine=()=>{const e=enr();if(e.source_kind==='staff'){const st=enrStamp(e.as_of||e.given_at),lab=e.kind==='재적'?'학부 재적생':'학부 재학생';return `인원 비율은 학생팀 확인(포털)의 ${lab} 수${st?`(${st} 기준)`:''}로 계산합니다.`}return '인원 비율은 단국대 홈페이지 대학현황의 학부 재학생 수(고등교육통계 기준)로 계산합니다.'};
const enrAboutApply=()=>{const el=$('#ab-enr');if(el)el.textContent=enrAboutLine()};
/* 규정 실제 수치 — 활성 기준값(죽전 학부)으로 환산한 회원 1/10(소집 요구)·1/8(개회)·33.3%(선거)·출석 2/3 예시와 공지 기준 비교. */
const enrQuorum=()=>{const e=enr(),n=e.jukjeon||0,cd=Math.ceil;if(!n)return null;
 const sosip=cd(n/10),gaehui=cd(n/8),election=cd(n*333/1000),ex=cd(1000*2/3),gex=cd(gaehui*2/3),chn=e.cheonan||0,cref=chn?cd(chn/8):0;
 return{members:n,basis:enrLabel('jukjeon',e),sosip:sosip,gaehui:gaehui,election:election,chulseok:{ex_att:1000,ex:ex,gaehui_att:gaehui,gaehui_yes:gex},
  notice:[{label:'죽전 소집 조건',notice:1000,rule:'회원 1/10',ref:sosip,diff:sosip-1000,pct:enrPct(1000,'jukjeon')},{label:'천안 개회 기준',notice:1250,rule:'천안 회원 1/8',ref:cref,diff:cref-1250,pct:enrPct(1250,'cheonan')}]}};
/* 규정 조문 요지(회원 1/10·1/8·33.3%·출석인원 2/3)에 활성 기준값으로 계산한 실제 인원을 덧붙입니다. */
const enrRuleNote=txt=>{const t=String(txt??'');if(!t||/명 기준:/.test(t))return t;const q=enrQuorum();if(!q)return t;const add=[],k=`죽전 학부 ${enr().kind==='재적'?'재적생':'재학생'}`;
 if(/회원\s*1\/10/.test(t))add.push(`회원 1/10 약 ${q.sosip.toLocaleString('en-US')}명`);
 if(/회원\s*1\/8/.test(t))add.push(`회원 1/8 약 ${q.gaehui.toLocaleString('en-US')}명`);
 if(/33\.3\s*%/.test(t))add.push(`33.3% 약 ${q.election.toLocaleString('en-US')}명`);
 if(/출석인원\s*2\/3|출석\s*2\/3/.test(t))add.push(`1,000명 출석 시 2/3는 ${q.chulseok.ex.toLocaleString('en-US')}명`);
 return add.length?`${t} (${k} ${q.members.toLocaleString('en-US')}명 기준: ${add.join(' · ')})`:t};
/* 규정 쟁점 표 아래 기준 줄 — 이 사안이 인용한 조문에 관련된 실제 인원과 공지 기준 차이를 활성 기준값으로 계산해 보여 줍니다. */
const enrRuleRef=t=>{const q=enrQuorum();if(!q||!t)return '';const D=(t.report&&t.report.detail)||{},RT=Array.isArray(D.ruleTable)?D.ruleTable:[],RD=Array.isArray(t.rule_detail)?t.rule_detail:[];const hay=JSON.stringify([RT,RD.map(x=>(x&&x.articles)||[])]),all=JSON.stringify(t),out=[];
 if(/1\/10/.test(hay))out.push(`회원 1/10 약 ${q.sosip.toLocaleString('en-US')}명`);
 if(/1\/8/.test(hay))out.push(`회원 1/8 약 ${q.gaehui.toLocaleString('en-US')}명`);
 if(/33\.3\s*%/.test(hay))out.push(`33.3% 약 ${q.election.toLocaleString('en-US')}명`);
 if(/1\/10/.test(hay)&&/1,000명/.test(all)&&/소집/.test(all)){const x=q.notice[0];out.push(`죽전 소집 조건 1,000명은 ${x.rule}(약 ${x.ref.toLocaleString('en-US')}명)보다 ${Math.abs(x.diff).toLocaleString('en-US')}명 ${x.diff>0?'적음':'많음'}`)}
 if(/1\/8/.test(hay)&&/1,250명/.test(all)){const x=q.notice[1];if(x.ref)out.push(`천안 개회 기준 1,250명은 ${x.rule}(약 ${x.ref.toLocaleString('en-US')}명)보다 ${Math.abs(x.diff).toLocaleString('en-US')}명 ${x.diff>0?'적음':'많음'}`)}
 return out.length?`기준: ${q.basis} ${q.members.toLocaleString('en-US')}명 — ${out.join(' · ')}`:''};
let P=[],M={accounts:[]},A={},cat='전체',hit=null,hitUrl='',day='',sel='',mon=null,shown=[];
let ST_=[];/* 2026-12-20 스토리·하이라이트 시험 운영: 공개 data.js stories[](요약 글·게시 시각·계정만) */
let T_=[];let etP='all';let prCat='전체';let selSp='',selPost=null,deOpen=false;const LV=['긴급','주의','관심','평시'],news=p=>(p.news||[]).length?`<div class="nl"><b>관련 언론 보도</b>${p.news.map(n=>`<a href="${safe(n.u)}" target="_blank" rel="noopener">${E(n.t)}<span>${E([n.s,n.d].filter(Boolean).join(' · '))}</span></a>`).join('')}</div>`:'';

/* ── GoatCounter 방문 통계(2026-12-19) ────────────────────────────────────────
   - 보내는 페이지 경로는 환경 접두어(웹 github.io=/web, 피클 미니앱 등 그 밖=/app)와
     아래 5개 탭 이름만으로 만든다. 게시물 id(#p-…), 사안 이름, 업무 참고 내용,
     주소 # 뒤 내용, 검색어(q)·이전 주소(r)는 절대 보내지 않는다.
   - 제목(t)은 항상 'D:briefing'으로 고정한다. 이벤트(e=true)는 정해진 이름 4개만 보낸다.
   - 주소 해시가 #nocount면 localStorage.skipgc='t'로 이 기기 집계를 제외하고,
     #count면 지우고 다시 집계한다. skipgc==='t'이면 페이지뷰·이벤트 모두 보내지 않는다.
   - 화면·이용 안내에는 통계 관련 문구를 두지 않는다. */
const GC_TITLE='D:briefing';
const GC_TABS=['feed','schedule','special','press','everytime'];
const GC_ENV=location.hostname==='vfminbae-code.github.io'?'web':'app';
const GC_EVENTS={unlock:'관계자 잠금 해제',kakao:'카카오톡 보고 복사',link:'링크 복사',about:'이용 안내 열기'};
let gcFirst=true,gcForceNext=false;
const gcSkip=()=>{try{return localStorage.getItem('skipgc')==='t'}catch(e){return false}};
function gcHash(){
 try{
  const h=location.hash;
  if(h==='#nocount'){try{localStorage.setItem('skipgc','t')}catch(e){};gcForceNext=false;return 'nocount'}
  if(h==='#count'){try{localStorage.removeItem('skipgc')}catch(e){};gcForceNext=true;return 'count'}
 }catch(e){}
 return '';
}
/* 경로는 환경 접두어(/web 또는 /app) + 탭 이름 화이트리스트로만 만든다. */
const gcPath=tab=>GC_TABS.includes(tab)?'/'+GC_ENV+'/'+tab:null;
function gcRaw(path,event){
 if(!path||gcSkip())return;
 try{const g=window.goatcounter;if(!g||typeof g.count!=='function')return;g.count(event?{path:path,title:GC_TITLE,event:true}:{path:path,title:GC_TITLE})}catch(e){}
}
const gcPage=tab=>{const p=gcPath(tab);if(p)gcRaw(p,false)};
const gcEvent=name=>{if(Object.values(GC_EVENTS).includes(name))gcRaw(name,true)};const C={'행사':'#1d458f','공간·생활':'#1f6b60','모집':'#69408f','회계·의결':'#545c6d','학사':'#8a4b12','시국선언':'#a8281f'},tc=c=>C[c]||'var(--mute)',EC={'학업·시험':'#8a4b12','캠퍼스 생활':'#1f6b60','학교 위상':'#1d458f','학생회·회비':'#69408f','시설·서비스':'#545c6d','정치·사회':'#a8281f','시설·학사행정':'#545c6d','대외·집단행동':'#a8281f'},SEVC={'긴급':'l0','주의':'l1','관심':'l3','평시':'l2'},sev=t=>SEVC[t]||'l2',modeLabel=m=>m||'평시',etc=t=>EC[t]||'var(--mute)',ar=d=>`<svg viewBox="0 0 24 24"><path d="${d}"/></svg>`,L_='m15 5-7 7 7 7',R_='m9 5 7 7-7 7',X_='M6 6l12 12M18 6 6 18',dd=k=>{const n=Math.round((dt(k)-dt(today()))/864e5);return n==0?'오늘':n==1?'내일':'D-'+n};
/* ── 행정 보고 문체 자동 정리 ── 기준은 WRITING-GUIDE.md. 새 글이 옛 문체(…습니다, 4.3천, 지켜보면 됨)로 들어와도 화면과 복사 문구는 여기서 개조식으로 맞춥니다. */
const ADM_V=[[/(24시간|야간과 주말에|주말에|강의실을) 엽니다/g,'$1 개방함'],[/엽니다/g,'개최함'],[/(?:나눠 줍니다|나눠 줬습니다|나눕니다|나눴습니다|배부합니다)/g,'배부함'],[/뒤풀이합니다|뒷풀이합니다/g,'뒤풀이 진행함'],[/뽑습니다/g,'선발함'],[/찍습니다/g,'촬영함'],[/폼으로 받습니다/g,'폼으로 접수함'],[/링크로 신청받습니다/g,'링크로 신청 접수함']];
const ADM_P=[[/(?:만)?\s*(?:지켜보면|확인하면)\s*(?:됨|된다|됩니다)/g,' 추가 확인'],[/(?:만)?\s*참고하면\s*(?:됨|된다|됩니다)/g,' 참고 필요'],[/(?:학교(?:가|에서| 차원의| 차원에서)?\s*)?(?:직접\s*)?대응(?:할|해야 할)?\s*사안은\s*아님/g,'학교 차원의 별도 대응 필요성은 현 단계에서 낮은 것으로 판단됨'],[/사과대/g,'사회과학대학'],[/미커학부/g,'미디어커뮤니케이션학부'],[/공감이 확산됨/g,'게시물 반응 다수 확인'],[/(\d+(?:\.\d+)?)천(?=[)\s·,.]|$)/g,(m,n)=>'약 '+Math.round(+n*1000).toLocaleString('ko-KR')+'건'],[/뒷풀이/g,'뒤풀이'],[/타단과대학생/g,'타 단과대학 학생']];
const admEnd=s=>s.replace(/([가-힣])니다(?=[.!?)\s'"’”]|$)/g,(m,c)=>{const n=c.charCodeAt(0)-44032;if(c=='습')return '\u0001';return n%28==17?String.fromCharCode(44032+n-1):m})
 .replace(/([가-힣])\u0001/g,(m,c)=>{const n=c.charCodeAt(0)-44032,j=n%28;if(j!=20)return c+'음';const i=Math.floor(n/588),v=Math.floor(n%588/28);
  if(c=='었'||c=='았'||c=='였')return '\u0002';if(c=='있')return '있음';
  const V={6:20,14:13,9:8,1:0,10:11}[v]??v;return String.fromCharCode(44032+i*588+V*28+16)}).replace(/([가-힣])\u0002/g,(m,c)=>{const j=(c.charCodeAt(0)-44032)%28;return j?c+'음':String.fromCharCode(c.charCodeAt(0)+16)});
/* 따옴표 안 글(행사명·선언문 제목·인용 발언)은 원문 그대로 둡니다(WRITING-GUIDE 3장). */
const ADM_Q=/(「[^」]*」|『[^』]*』|“[^”]*”|‘[^’]*’|"[^"]*"|'[^']*')/g;
const adm=s=>{if(typeof s!='string'||!s)return s;const keep=[];let x=s.replace(ADM_Q,m=>{keep.push(m);return '\u0003'+(keep.length-1)+'\u0003'});ADM_V.forEach(([a,b])=>x=x.replace(a,b));x=admEnd(x);ADM_P.forEach(([a,b])=>x=x.replace(a,b));return x.replace(/\u0003(\d+)\u0003/g,(m,i)=>keep[+i]).replace(/[ \t]{2,}/g,' ').trim()};
const admKeys=(o,ks)=>{if(!o)return o;ks.forEach(k=>{if(typeof o[k]=='string')o[k]=adm(o[k]);else if(Array.isArray(o[k]))o[k]=o[k].map(x=>typeof x=='string'?adm(x):Array.isArray(x)?x.map(adm):x)});return o};
const admSp=m=>{(m.special?.topics||[]).forEach(t=>{admKeys(t,['title','short','gist','spread','impact','note','brief','rows']);admKeys(t.verdict,['judgment','action','next_check']);(t.deep?.sec||[]).forEach(s=>admKeys(s,['p','li','tl']));});};
const admAll=(p,m)=>{p.forEach(x=>{admKeys(x,['sum']);(x.news||[]).forEach(n=>admKeys(n,['t']));(x.ev||[]).forEach(e=>admKeys(e,['t']))});admSp(m);(m.press?.items||[]).forEach(x=>admKeys(x,['summary','points']))};
const admEt=d=>{if(!d)return d;admKeys(d,['summary','lead','exec_summary','brief']);if(d.summary_by_period&&typeof d.summary_by_period==='object')Object.keys(d.summary_by_period).forEach(k=>{if(Array.isArray(d.summary_by_period[k]))d.summary_by_period[k]=d.summary_by_period[k].map(x=>adm(x))});(d.topics||[]).forEach(t=>{if(!t)return;admKeys(t,['judgment','title','situation','gist','spread','action_note','confirm']);if(Array.isArray(t.situation))t.situation.forEach(s=>{if(s&&typeof s.text==='string')s.text=adm(s.text)});['brief3','facts_list'].forEach(k=>{(t[k]||[]).forEach(x=>{if(x&&typeof x.text==='string')x.text=adm(x.text)})});(t.daily_flow||[]).forEach(x=>{if(x&&typeof x.gist==='string')x.gist=adm(x.gist)});['picks','more'].forEach(k=>(t[k]||[]).forEach(x=>{if(x&&typeof x.title==='string')x.title=adm(x.title)}))});return d};
/* ── 문체 정리 끝 ── */
const pad=n=>String(n).padStart(2,'0'),key=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate()),
dt=k=>{const[y,m,d]=k.slice(0,10).split('-').map(Number);return new Date(y,m-1,d)},add=(k,n)=>{const d=dt(k);d.setDate(d.getDate()+n);return key(d)},
W='일월화수목금토',fd=k=>{const d=dt(k);return `${d.getMonth()+1}.${d.getDate()}.(${W[d.getDay()]})`},today=()=>{const d=new Date(Date.now()+9*36e5);return d.getUTCFullYear()+'-'+pad(d.getUTCMonth()+1)+'-'+pad(d.getUTCDate())},
stamp=v=>{const s=String(v||'');if(!s)return '-';const d=s.slice(0,10),t=s.slice(11,16);return /^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(d)?fd(d)+(t?' '+t:''):s},org=p=>p.acc.filter(a=>A[a]).map(a=>A[a].n).join(' · ')||p.acc[0],src=p=>'assets/'+encodeURIComponent(p.id)+'.jpg',ig=p=>'https://www.instagram.com/p/'+encodeURIComponent(p.id)+'/',
num=n=>n>=1000?'약 '+(Math.round(n/100)*100).toLocaleString('ko-KR')+'건':n+'건',kpi=p=>[p.likes!=null?'좋아요 '+num(p.likes):'',p.comments?'댓글 '+num(p.comments):''].filter(Boolean).join(' · '),
slug=p=>'p-'+[...p.id].map(c=>/[a-z0-9]/.test(c)?c:c=='-'?'--':c=='_'?'-u':'-'+c.toLowerCase()+'0').join('');
const toast=(t,ms)=>{const e=$('#toast');e.textContent=t;e.hidden=false;clearTimeout(toast.t);toast.t=setTimeout(()=>e.hidden=true,ms||2600)};
const copy=async(t,m,ms)=>{
 try{await navigator.clipboard.writeText(t);toast(m,ms);return}catch{}
 try{const e=document.createElement('textarea');e.value=t;e.setAttribute('readonly','');e.style.cssText='position:fixed;top:0;left:0;width:1px;height:1px;opacity:0';document.body.appendChild(e);e.select();e.setSelectionRange(0,t.length);const ok=document.execCommand('copy');e.remove();if(ok){toast(m,ms);return}}catch{}
 $('#man textarea').value=t;$('#man').showModal();$('#man textarea').select()
};
/* 2026-12-19: 단계·상태 딱지 설명 말풍선 — 딱지(버튼)를 누르면 한 줄 설명을 작은 말풍선(#lv-tip)으로 띄웁니다.
   단계 정의는 출처와 관계없이 같게 두고 확인 주기 꼬리는 그 화면의 실제 점검 간격에 맞춥니다(업무 참고=3·2·1시간, 공개 탭=정기 갱신 때마다).
   업무 참고처럼 잠긴 탭의 단계 딱지는 잠금을 푼 화면에서만 버튼(말풍선)으로 바꿉니다. */
const TIP_STAGE={'평시':'평소 상태','관심':'지켜볼 동향 있음','주의':'집단행동이 준비되는 중','긴급':'실제 행동·사고 발생'};
const TIP_STAGE_IV={'평시':'정기 갱신 때마다 확인','관심':'3시간마다 확인','주의':'2시간마다 확인','긴급':'1시간마다 확인'};
const TIP_STAT={'신규':'직전 보고에 없던 새 사안','추가 동향':'직전 보고 이후 새 게시물·보도·수치 변화가 있음','변동 없음':'직전 보고 이후 새 소식이나 변동 없음','종결':'마무리된 사안으로 곧 목록에서 내려감'};
const stageTip=(lv,iv,reason)=>{if(!TIP_STAGE[lv])return '';return `${lv}(${TIP_STAGE[lv]})${iv?` · ${iv}`:''}${reason?` — ${reason}`:''}`};
const tipBtn=(cls,label,tip)=>tip?`<button type="button" class="lv ${cls} lvtip" aria-expanded="false" aria-controls="lv-tip" data-tip="${E(tip)}" title="${E(tip)}">${E(label)}</button>`:`<span class="lv ${cls}">${E(label)}</span>`;
const stgBadgeHtml=(lv,iv,reason)=>stageTip(lv,iv,reason)?tipBtn(sev(lv),lv,stageTip(lv,iv,reason)):`<span class="lv ${sev(lv)}">${E(lv)}</span>`;
const stgDefHtml=lv=>TIP_STAGE[lv]?`<span class="stgdef">${E(TIP_STAGE[lv])}</span>`:'';
let tipOn=null;
const tipBox=()=>$('#lv-tip');
const tipPlace=(b,t)=>{const r=b.getBoundingClientRect(),w=t.offsetWidth,h=t.offsetHeight,m=8,cx=r.left+r.width/2;let left=Math.max(m,Math.min(innerWidth-m-w,Math.round(cx-w/2)));let top=Math.round(r.top-h-8),below=false;if(top<m){top=Math.round(r.bottom+8);below=true}if(top+h>innerHeight-m)top=Math.max(m,innerHeight-m-h);t.style.left=left+'px';t.style.top=top+'px';t.style.setProperty('--ax',Math.max(9,Math.min(w-9,Math.round(cx-left)))+'px');t.classList.toggle('below',below)};
const tipClose=(refocus)=>{const t=tipBox();if(!t||!tipOn)return;t.hidden=true;t.textContent='';if(tipOn.isConnected){tipOn.setAttribute('aria-expanded','false');tipOn.removeAttribute('aria-describedby');if(refocus)tipOn.focus()}tipOn=null};
const tipOpen=b=>{const t=tipBox();if(!t||!b.dataset.tip)return;if(tipOn===b){tipClose();return}if(tipOn){tipOn.setAttribute('aria-expanded','false');tipOn.removeAttribute('aria-describedby')}tipOn=b;t.textContent=b.dataset.tip;t.hidden=false;b.setAttribute('aria-expanded','true');b.setAttribute('aria-describedby','lv-tip');tipPlace(b,t)};
const tipKeep=()=>{if(!tipOn)return;if(!tipOn.isConnected){tipClose();return}const t=tipBox();if(t&&!t.hidden)tipPlace(tipOn,t)};
document.addEventListener('click',e=>{const rb=e.target&&e.target.closest?e.target.closest('#sp-rc.trule'):null;if(rb&&rb.closest('#v-special')){const sec=[...document.querySelectorAll('#v-special .tp')].find(s=>{const t=T_.find(x=>spAnchor(x)===s.id);return t&&spRuleItems(t).length>0});if(sec)spGoTop(sec);return}const hit=e.target&&e.target.closest?e.target.closest('.lvtip'):null;if(hit){e.preventDefault();e.stopPropagation();tipOpen(hit);return}if(tipOn&&!(e.target&&e.target.closest&&e.target.closest('#lv-tip')))tipClose()},true);
addEventListener('keydown',e=>{if(e.key==='Escape'&&tipOn){e.stopPropagation();tipClose(true)}},true);
addEventListener('scroll',tipKeep,true);
addEventListener('resize',tipKeep);
const terms=()=>$('#q').value.trim().toLowerCase().split(/\s+/).filter(Boolean);
/* 검색은 소식뿐 아니라 특별보고(사안 요약·심층 분석)까지 찾습니다(2026-12-18). */
const spHay=t=>[t.title,t.short,t.gist,t.spread,t.impact,t.area,t.kind,(t.brief||[]).join(' '),
 (t.deep?.sec||[]).flatMap(s=>[...(s.p||[]),...(s.li||[]),...(s.tl||[]).map(r=>r.join(' ')),...(s.link||[]).map(l=>l[0])])].join(' ').toLowerCase();
const spCard=t=>`<a class="spc" href="#${spAnchor(t)}"${NEW.special.has(spKey(t))?` data-nid="${E(NBK.special(spKey(t)))}"`:''}><span class="k">${NEW.special.has(spKey(t))?NEWB:''}<span class="lv ${sev(t.level)}" title="${E(stageTip(t.level,'정기 갱신 때마다 확인',t.stage_reason))}">${E(t.level)}${t.kind?' · '+E(t.kind):''}</span>${stgDefHtml(t.level)}${E(t.area||'')}</span><b>${E(t.title)}</b><span class="s">${jd(t.gist||'')}</span></a>`;
const hay=p=>[p.title,p.sum,p.img,p.cat,org(p),p.acc.join(' '),...(p.facts||[]).flat()].join(' ').toLowerCase();
const JDK={'이상 없음':'jd-ok','확인 필요':'jd-warn','기한 초과 의심':'jd-bad'},JDRE=/\[(이상 없음|확인 필요|기한 초과 의심)\]/g;
const jdParts=s=>{const k=[],x=String(s??'').replace(JDRE,(m,v)=>{k.push(v);return '\u0004'+(k.length-1)+'\u0004'});return[k,x]};
const jdFill=(h,k)=>h.replace(/\u0004(\d+)\u0004/g,(m,i)=>`<span class="jd ${JDK[k[+i]]}">${E(k[+i])}</span>`);
const jd=s=>{const[k,x]=jdParts(s);return jdFill(E(x),k)};
const hl=(s,T)=>{const[k,x]=jdParts(s);if(!T.length)return jdFill(E(x),k);const r=new RegExp('('+T.map(t=>t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')','gi');return jdFill(x.split(r).map((q,i)=>i%2?'<mark>'+E(q)+'</mark>':E(q)).join(''),k)};
const JDSPLIT=s=>{const x=String(s??''),i=x.search(/\[(이상 없음|확인 필요|기한 초과 의심)\]/);return i<0?[x,'']:[x.slice(0,i).trim(),x.slice(i).trim()]};
const RJ_UC={'즉시':'u0','이번 주 확인':'u1','지켜보기':'u2'};
/* 규정 확인 4항목(근거·소관·권장 대응·시급도): 카드 상세(모달)와 특별 보고 심층 분석 판정 아래에 순서대로 표시. 위 칸(근거·소관)과 아래 칸(권장 대응·시급도)을 점선 구분선으로 나누고, 점선 한가운데 '검토 의견' 라벨을 얹습니다(2026-12-19 개편). */
const rjHtml=d=>{if(!d||typeof d!=='object'||!d.basis)return '';
 const urs=d.urgency_reason?` — ${E(d.urgency_reason)}`:'';
 const rjrow=([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`;
 const rjtop=[['근거',E(d.basis)],['소관',E(d.owner)]].map(rjrow).join('');
 const rjbot=[['권장 대응',E(d.response)],['시급도',`<span class="urg ${RJ_UC[d.urgency]||''}">${E(d.urgency)}</span>${urs}`]].map(rjrow).join('');
 return `<div class="rjw" role="group" aria-label="규정 확인 근거·소관·검토 의견"><dl class="rj rj-t">${rjtop}</dl><div class="rj-div"><span class="rj-h">검토 의견</span></div><p class="rj-s">확인 결과에 따라 달라질 수 있음</p><dl class="rj rj-o">${rjbot}</dl></div>`};
const RULE_NEED_RE=/\[(확인 필요|기한 초과 의심)\]/;
/* 게시물에 붙은 규정 확인 라벨('확인 필요' 또는 '기한 초과 의심'): '회칙 준수' 사실표 판정을 먼저 보고, 없으면 요약 끝 판정을 봅니다. */
const postRuleLabel=p=>{const f=(p.facts||[]).find(f=>Array.isArray(f)&&String(f[0])=='회칙 준수');const m=RULE_NEED_RE.exec(f?String(f[1]||''):'');if(m)return m[1];const m2=RULE_NEED_RE.exec(String(p.sum||''));return m2?m2[1]:''};
const ruleNeed=p=>!!postRuleLabel(p);
const ev=()=>P.flatMap(p=>(p.ev||[]).map((e,i)=>({...e,p,_i:e.id!=null?String(e.id):String(i)})));
/* ── 메뉴별 신규 개수 배지·카드 신규 표시 (2026-12-18 · 2026-12-19 키 기준 재설계) ──
   localStorage 'dku.seen.v1'에 마지막으로 본 항목 기준을 저장합니다.
   - '신규'는 새 게시물·새 일정·새 보도·새 사안·새 관련 글·단계 상승일 때만. 점검 시각, 조회수·반응 숫자, 문구 수정은 신규가 아닙니다.
   - 첫 방문자와 키 체계를 바꾼 첫 배포(v3 이전 기준)는 지금 올라와 있는 모든 항목을 본 것으로 다시 잡아 배지가 한꺼번에 뜨지 않게 합니다.
   - 항목 키: 자치 소식=게시물 id, 일정=게시물 id+일정 순번(같은 키의 날짜 변경은 '일정 변경'), 특별 보고=사안 key·last 날짜·단계 상승, 언론 보도=정규화한 기사·영상 URL, 업무 참고=사안 key(새 관련 글 시각 또는 단계 상승만).
   - 카드가 화면에 절반 이상 1초 넘게 보이거나(IntersectionObserver threshold 0.5 + 1000ms), 카드를 눌러 상세·원문·심층 분석을 열면 '봤음'으로 기록해 탭 배지가 바로 줄어듭니다.
   - 기준 없는 신규 항목은 발견 시점 또는 게시 시점부터 7일이 지나면 자동으로 뺍니다. 값은 이 기기의 localStorage에만 저장됩니다. */
const SEENK='dku.seen.v1',NEWB='<span class="newb">신규</span>',CHGB='<span class="newb chgb">일정 변경</span>',EXPIRE_MS=7*24*3600*1000,SEEN_MS=1000;
let SEEN_OK=true,SEEN=null;
const NEW={feed:new Set(),schedule:new Set(),schedChg:new Set(),special:new Set(),press:new Set(),etNew:new Set()};
const has=(o,k)=>!!o&&Object.prototype.hasOwnProperty.call(o,k);
/* 일정 키: 제목이 아니라 게시물 id + 일정 순번(일정 자체에 id가 있으면 그 id). 같은 키의 날짜(s/e) 변경은 '일정 변경'으로 구분합니다. */
const evKey=e=>[e.p.id,e._i].join('#');
const evSig=e=>String(e.s||'')+'~'+String(e.e||'');
const spKey=t=>String(t.key||t.short||t.title);
/* 특별 보고 버전: 마지막 관련 게시물·보도 날짜(last)만. change_detail·조회수·문구 수정은 신규가 아닙니다. 단계(평시→관심→주의→긴급) 상승도 신규로 봅니다. */
const SPLV={'평시':0,'관심':1,'주의':2,'긴급':3};
const spLvRank=t=>Object.prototype.hasOwnProperty.call(SPLV,String((t&&t.level)||''))?SPLV[String(t.level)]:0;
const spVer=t=>String(t.last||'');
const spVNew=t=>{const k=spKey(t);if(!SEEN||!has(SEEN.sp,k)||t.closed)return false;if(has(SEEN.spv,k)&&String(SEEN.spv[k]||'')!==spVer(t))return true;const prev=has(SEEN.spl,k)?SEEN.spl[k]:spLvRank(t);return spLvRank(t)>prev};
/* 언론 보도 키: 제목이 아니라 기사·영상 URL(정규화·정렬한 조합). */
const prNormUrl=u=>{const s=String(u||'').trim();try{const x=new URL(s),h=x.hostname.toLowerCase().replace(/^www\./,''),p=x.pathname.replace(/\/+$/,''),q=[];x.searchParams.forEach((v,k)=>{if(!/^(utm_|fbclid$|gclid$|igshid$)/i.test(k))q.push([k,v])});q.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);return h+p+(q.length?'?'+q.map(([k,v])=>encodeURIComponent(k)+'='+encodeURIComponent(v)).join('&'):'')}catch{return s.replace(/[?#].*$/,'').replace(/\/+$/,'')}};
const prKey=x=>{const us=(x.links||[]).map(l=>l&&l.url).filter(Boolean).map(prNormUrl).filter(Boolean).sort();return us.length?us.join(' '):'nourl|'+String(x.date||'')};
const etTopics=()=>((M.everytime&&Array.isArray(M.everytime.topics))?M.everytime.topics:[]).filter(Boolean);
/* 업무 참고: 자료 안에 넣은 사안별 고정 key로 비교합니다(제목 아님). */
const etKey=t=>String((t&&(t.key||t.title||t.judgment))||'');
const ETLV={'평시':0,'관심':1,'주의':2,'긴급':3};
const etLvRank=v=>Object.prototype.hasOwnProperty.call(ETLV,String(v||''))?ETLV[String(v||'')]:0;
const etTopicLv=t=>etLvRank(t&&t.level?t.level:(M.everytime&&M.everytime.mode));
const etSeenOf=t=>{const k=etKey(t);return (SEEN&&SEEN.et&&SEEN.et.t&&typeof SEEN.et.t==='object'&&has(SEEN.et.t,k))?SEEN.et.t[k]:null};
function etMarkSeen(t,now){if(!SEEN)return;if(!SEEN.et||typeof SEEN.et!=='object')SEEN.et={s:'',t:{}};if(!SEEN.et.t||typeof SEEN.et.t!=='object'||Array.isArray(SEEN.et.t))SEEN.et.t={};SEEN.et.t[etKey(t)]={p:etLatestMs(t),l:etTopicLv(t),t:now}}
/* 같은 사안: 새 관련 글(관련 글 최신 시각이 본 시점보다 뒤)이거나 단계(level)가 올라간 경우만 신규. 점검 시각·숫자·문구 변경은 신규 아님. */
const etTopicNew=t=>{const st=etSeenOf(t);if(!st||typeof st!=='object')return true;const lv=etTopicLv(t);if(etLatestMs(t)>(st.p!=null?+st.p:0))return true;const sl=(st.l!=null&&st.l!=='')?+st.l:-1;if(lv>sl)return true;return false};
const NBK={feed:id=>'f:'+id,schedule:k=>'e:'+k,special:k=>'s:'+k,press:k=>'p:'+k,everytime:k=>'t:'+k};
const isNewEt=t=>NEW.etNew.has(etKey(t));
const parseKst=v=>{const s=String(v||'');if(!s)return NaN;if(/^\d{4}-\d{2}-\d{2}$/.test(s))return new Date(s+'T00:00:00+09:00').getTime();const m=/^(\d{4}-\d{2}-\d{2})[ T](\d{2}):(\d{2})/.exec(s);return m?new Date(m[1]+'T'+m[2]+':'+m[3]+':00+09:00').getTime():NaN};
const oldContent=v=>{const t=parseKst(v);return !isNaN(t)&&Date.now()-t>EXPIRE_MS};
const nwOld=nid=>{const t=SEEN&&SEEN.nw&&has(SEEN.nw,nid)?SEEN.nw[nid]:0;return !!t&&Date.now()-t>EXPIRE_MS};
function baselineSeen(){
 const now=Date.now(),o={v:4,feed:{},ev:{},sp:{},spv:{},spl:{},pr:{},et:{s:String(M.updated_et||''),t:{}},nw:{}};
 P.forEach(p=>o.feed[p.id]=now);
 ev().forEach(e=>{o.ev[evKey(e)]={t:now,d:evSig(e)}});
 T_.forEach(t=>{const k=spKey(t);o.sp[k]=now;o.spv[k]=spVer(t);o.spl[k]=spLvRank(t)});
 prItems().forEach(x=>o.pr[prKey(x)]=now);
 if(M.everytime){const o2={};etTopics().forEach(t=>{o2[etKey(t)]={p:etLatestMs(t),l:etTopicLv(t)}});o.et.t=o2}
 return o;
}
function validSeen(s){return !!(s&&typeof s==='object'&&s.v===4&&s.feed&&s.ev&&s.sp&&s.spv&&s.spl&&s.pr&&s.et&&typeof s.et==='object'&&s.et.t&&typeof s.et.t==='object'&&s.nw)}
function lsSeenSet(v){try{localStorage.setItem(SEENK,JSON.stringify(v));return true}catch{return false}}
/* 키 체계를 바꾼 첫 배포 마이그레이션: 기존 기준(v2 이전)을 이어 쓰지 않고 지금 올라와 있는 모든 항목을 '본 것'으로 다시 잡습니다. */
function migrateSeen(){return baselineSeen()}
/* 업무 참고는 잠금을 풀어 자료가 있을 때만 기준을 맞춥니다. 점검 시각(updated_et)이 바뀌어도 본 기록(et.t)은 지우지 않습니다. */
function etNormalize(){
 if(!SEEN||!M.everytime)return false;
 const cur=String(M.updated_et||M.everytime.updated||'');
 if(!SEEN.et||typeof SEEN.et!=='object'){SEEN.et={s:cur,t:{}};return true}
 let changed=false;
 if(String(SEEN.et.s||'')!==cur){SEEN.et.s=cur;changed=true}
 if(!SEEN.et.t||typeof SEEN.et.t!=='object'||Array.isArray(SEEN.et.t)){SEEN.et.t={};changed=true}
 const tv=Object.values(SEEN.et.t);
 if(tv.some(v=>typeof v!=='object'||v===null)){
  const o={};etTopics().forEach(t=>{o[etKey(t)]={p:etLatestMs(t),l:etTopicLv(t)}});SEEN.et.t=o;return true
 }
 if(!Object.keys(SEEN.et.t).length){
  const T=etTopics();if(T.some(t=>etKey(t))){const o={};T.forEach(t=>{o[etKey(t)]={p:etLatestMs(t),l:etTopicLv(t)}});SEEN.et.t=o;return true}
 }
 return changed;
}
/* 특별 보고: 처음 잠금을 풀 때 현재 사안을 '본 것'으로 기준을 잡고, 이후 새 사안·새 last·단계 상승만 신규로 봅니다. */
function spNormalize(){
 if(!SEEN||!T_.length)return false;if(!SEEN.sp||typeof SEEN.sp!=='object')SEEN.sp={};if(!SEEN.spv||typeof SEEN.spv!=='object')SEEN.spv={};if(!SEEN.spl||typeof SEEN.spl!=='object')SEEN.spl={};
 if(Object.keys(SEEN.sp).length)return false;const now=Date.now();T_.forEach(t=>{const k=spKey(t);SEEN.sp[k]=now;SEEN.spv[k]=spVer(t);SEEN.spl[k]=spLvRank(t)});return true;
}
function collect(stamp){
 const R={feed:new Set(),schedule:new Set(),schedChg:new Set(),special:new Set(),press:new Set(),everytime:new Set()};
 if(!SEEN_OK||!SEEN)return R;
 const now=Date.now();if(stamp&&!SEEN.nw)SEEN.nw={};const nw=SEEN.nw||{};
 const add=(tab,table,id,content)=>{
  const nid=NBK[tab](id);
  if(content!=null&&oldContent(content)){if(stamp){if(!has(table,id))table[id]=now;delete nw[nid]}return}
  if(nwOld(nid)){if(stamp){if(!has(table,id))table[id]=now;delete nw[nid]}return}
  if(stamp&&!has(nw,nid))nw[nid]=now;
  R[tab].add(id);
 };
 P.forEach(p=>{if(!has(SEEN.feed,p.id))add('feed',SEEN.feed,p.id,p.at)});
 ev().forEach(e=>{
  const k=evKey(e),nid=NBK.schedule(k),sig=evSig(e);
  if(!has(SEEN.ev,k)){
   if(e.p.at!=null&&oldContent(e.p.at)){if(stamp){SEEN.ev[k]={t:now,d:sig};delete nw[nid]}return}
   if(nwOld(nid)){if(stamp){SEEN.ev[k]={t:now,d:sig};delete nw[nid]}return}
   if(stamp&&!has(nw,nid))nw[nid]=now;
   R.schedule.add(k);return;
  }
  const s0=SEEN.ev[k];
  if(!s0||typeof s0!=='object'){if(stamp)SEEN.ev[k]={t:now,d:sig};return}
  if(String(s0.d||'')!==sig){
   if(nwOld(nid)){if(stamp){SEEN.ev[k]={t:now,d:sig};delete nw[nid]}return}
   if(stamp&&!has(nw,nid))nw[nid]=now;
   R.schedChg.add(k);
  }
 });
 T_.forEach(t=>{const k=spKey(t),isNewTopic=!has(SEEN.sp,k),upd=spVNew(t);if(!isNewTopic&&!upd)return;const nid=NBK.special(k),ct=t.status_asof||M.status_asof||t.last||t.first;
  if(nwOld(nid)||oldContent(ct)){if(stamp){if(isNewTopic)SEEN.sp[k]=now;if(!t.closed){SEEN.spv[k]=spVer(t);SEEN.spl[k]=spLvRank(t)}delete nw[nid]}return}
  if(stamp&&!has(nw,nid))nw[nid]=now;R.special.add(k)});
 prItems().forEach(x=>{const k=prKey(x);if(!has(SEEN.pr,k))add('press',SEEN.pr,k,x.date)});
 if(M.everytime&&SEEN.et&&SEEN.et.t&&typeof SEEN.et.t==='object')etTopics().forEach(t=>{
  if(!etTopicNew(t))return;
  const k=etKey(t),nid=NBK.everytime(k),ct=String(M.updated_et||(M.everytime&&M.everytime.updated)||'');
  if(nwOld(nid)||oldContent(ct)){if(stamp){etMarkSeen(t,now);delete nw[nid]}return}
  if(stamp&&!has(nw,nid))nw[nid]=now;
  R.everytime.add(k);
 });
 return R;
}
function initSeen(){
 let raw=null;try{raw=localStorage.getItem(SEENK)}catch{SEEN_OK=false;return}
 let s=null;try{s=raw==null?null:JSON.parse(raw)}catch{}
 if(!validSeen(s)){SEEN=(s&&typeof s==='object')?migrateSeen(s):baselineSeen();SEEN_OK=lsSeenSet(SEEN);return}  /* 첫 방문·키 체계 변경 첫 배포: 지금 올라와 있는 항목을 모두 본 것으로 기준 저장 */
 SEEN=s;
 if(M.everytime)etNormalize();
 const R=collect(true);
 NEW.feed=R.feed;NEW.schedule=R.schedule;NEW.schedChg=R.schedChg;NEW.special=R.special;NEW.press=R.press;NEW.etNew=R.everytime;
 lsSeenSet(SEEN);
}
function etUnlocked(){   /* 잠금 해제 직후: 기준을 맞추고 새 주제를 이번 화면의 '신규'로 표시 */
 if(!SEEN_OK||!SEEN)return;
 etNormalize();const R=collect(true);NEW.etNew=R.everytime;lsSeenSet(SEEN);
}
function badgeCounts(){
 const c={feed:0,schedule:0,special:0,press:0,everytime:0};
 if(!SEEN_OK||!SEEN)return c;
 try{const R=collect(false);c.feed=R.feed.size;c.schedule=R.schedule.size;c.special=R.special.size;c.press=R.press.size;c.everytime=R.everytime.size}catch{}
 return c;
}
function arBtn(tab){const n=badgeCounts()[tab]||0;return `<button type="button" class="b arbtn" data-allread="${tab}"${n?'':' hidden'}>모두 읽음</button>`}
function paintBadges(){
 const C=badgeCounts();
 document.querySelectorAll('nav button[data-tab]').forEach(b=>{
  const n=C[b.dataset.tab]||0;let s=b.querySelector('.nb');
  if(!b.dataset.base)b.dataset.base=b.textContent.trim();
  if(!s){s=document.createElement('span');s.className='nb';s.setAttribute('aria-hidden','true');b.appendChild(s)}
  s.textContent=n>9?'9+':String(n);s.classList.toggle('on',n>0);s.setAttribute('aria-hidden',n>0?'false':'true');
  if(n>0)b.setAttribute('aria-label',`${b.dataset.base}, 새 항목 ${n}건`);else b.removeAttribute('aria-label');
 });
 document.querySelectorAll('[data-allread]').forEach(b=>{b.hidden=!(C[b.dataset.allread]>0)});
}
function markSeenNid(nid){
 if(!SEEN_OK||!SEEN||!nid)return;
 const i=nid.indexOf(':');if(i<0)return;const kind=nid.slice(0,i),id=nid.slice(i+1),now=Date.now();
 if(kind=='f'){if(has(SEEN.feed,id))return;SEEN.feed[id]=now}
 else if(kind=='e'){const e=ev().find(x=>evKey(x)===id);if(!e)return;const s0=has(SEEN.ev,id)?SEEN.ev[id]:null,sig=evSig(e);if(s0&&typeof s0==='object'&&String(s0.d||'')===sig)return;SEEN.ev[id]={t:now,d:sig}}
 else if(kind=='s'){const t=T_.find(t=>spKey(t)===id);if(!t)return;const un=!has(SEEN.sp,id)||spVNew(t);if(!un)return;SEEN.sp[id]=now;if(!t.closed){SEEN.spv[id]=spVer(t);SEEN.spl[id]=spLvRank(t)}}
 else if(kind=='p'){if(has(SEEN.pr,id))return;SEEN.pr[id]=now}
 else if(kind=='t'){if(!M.everytime||!SEEN.et)return;const t=etTopics().find(x=>etKey(x)===id);if(!t||!etTopicNew(t))return;etMarkSeen(t,now)}
 else return;
 delete SEEN.nw[nid];lsSeenSet(SEEN);paintBadges();
 if(kind=='e'){NEW.schedule.delete(id);NEW.schedChg.delete(id);schedule()}
}
/* 날짜 칸을 눌러 그날 일정을 열면 그날의 새 일정·일정 변경을 봤음으로 기록하고 달력 배지도 지웁니다(2026-12-20). */
function markDaySeen(d){
 if(!SEEN_OK||!SEEN)return;
 let ch=false;const now=Date.now();
 on(d).forEach(e=>{const k=evKey(e);if(!NEW.schedule.has(k)&&!NEW.schedChg.has(k))return;SEEN.ev[k]={t:now,d:evSig(e)};delete SEEN.nw[NBK.schedule(k)];NEW.schedule.delete(k);NEW.schedChg.delete(k);ch=true});
 if(ch){lsSeenSet(SEEN);paintBadges()}
}
function markAllSeen(tab){
 if(!SEEN_OK||!SEEN)return;
 const R=collect(false),now=Date.now();let n=0;
 if(tab=='feed')R.feed.forEach(id=>{if(!has(SEEN.feed,id)){SEEN.feed[id]=now;n++}delete SEEN.nw[NBK.feed(id)]});
 else if(tab=='schedule'){
  R.schedule.forEach(k=>{const e=ev().find(x=>evKey(x)===k);if(!has(SEEN.ev,k)){SEEN.ev[k]={t:now,d:e?evSig(e):''};n++}delete SEEN.nw[NBK.schedule(k)]});
  R.schedChg.forEach(k=>{const e=ev().find(x=>evKey(x)===k);if(e){const s0=SEEN.ev[k];SEEN.ev[k]={t:(s0&&typeof s0==='object'&&s0.t)||now,d:evSig(e)};n++}delete SEEN.nw[NBK.schedule(k)]});
  NEW.schedule.clear();NEW.schedChg.clear();
 }
 else if(tab=='special')R.special.forEach(k=>{const t=T_.find(t=>spKey(t)===k);if(!has(SEEN.sp,k)){SEEN.sp[k]=now;n++}if(t&&!t.closed){SEEN.spv[k]=spVer(t);SEEN.spl[k]=spLvRank(t)}delete SEEN.nw[NBK.special(k)]});
 else if(tab=='press')R.press.forEach(k=>{if(!has(SEEN.pr,k)){SEEN.pr[k]=now;n++}delete SEEN.nw[NBK.press(k)]});
 else if(tab=='everytime'&&M.everytime&&SEEN.et){if(!SEEN.et.t||typeof SEEN.et.t!=='object')SEEN.et.t={};R.everytime.forEach(k=>{const t=etTopics().find(x=>etKey(x)===k);if(!t||!etTopicNew(t))return;etMarkSeen(t,now);n++;delete SEEN.nw[NBK.everytime(k)]})}
 else return;
 if(!n)return;
 lsSeenSet(SEEN);paintBadges();
 if(tab=='schedule')schedule();
 if(typeof toast==='function')toast('모두 읽음 처리했습니다.');
}
/* 카드가 화면에 절반 이상 1초 넘게 보이면 봤음으로 기록합니다. 빠르게 지나가면 타이머를 취소합니다. */
let NI_OBS=null;const NI_T=new Map(),NI_W=new WeakSet();
function observeNew(){
 if(!('IntersectionObserver' in window))return;
 if(!NI_OBS)NI_OBS=new IntersectionObserver(es=>{es.forEach(en=>{
  const el=en.target,nid=el.dataset.nid;if(!nid)return;
  if(en.isIntersecting&&en.intersectionRatio>=0.5){
   if(NI_T.has(el))return;
   NI_T.set(el,setTimeout(()=>{NI_T.delete(el);if(el.isConnected&&el.offsetParent!==null)markSeenNid(nid)},SEEN_MS));
  }else{const t=NI_T.get(el);if(t){clearTimeout(t);NI_T.delete(el)}}
 })},{threshold:[0,.25,.5,.75,1]});
 document.querySelectorAll('[data-nid]').forEach(el=>{if(!NI_W.has(el)){NI_W.add(el);NI_OBS.observe(el)}});
}
document.addEventListener('click',e=>{
 const t=e.target;if(!t||!t.closest)return;
 const hit=t.closest('a,button,summary');if(!hit)return;
 const c=hit.closest('[data-nid]');
 if(c&&(hit===c||c.contains(hit)))markSeenNid(c.dataset.nid);
},true);
document.addEventListener('toggle',e=>{
 if(e.target&&e.target.tagName=='DETAILS'&&e.target.open){const c=e.target.closest('[data-nid]');if(c)markSeenNid(c.dataset.nid)}
},true);
const next=p=>(p.ev||[]).filter(e=>e.e>=today()).map(e=>({...e,k:e.s>=today()?e.s:e.e,run:e.s<today()})).sort((a,b)=>a.k<b.k?-1:1)[0];
const card=(p,T=[])=>{const n=next(p),[sm,jg]=JDSPLIT(p.sum);return `<button class="p" data-id="${E(p.id)}"${NEW.feed.has(p.id)?` data-nid="${E(NBK.feed(p.id))}"`:''}><span class="i"><img loading="lazy" alt="" src="${src(p)}" onerror="this.closest('.i').classList.add('noimg')"></span><span class="x"><span class="k">${NEW.feed.has(p.id)?NEWB:''}<span class="tag" style="--t:${tc(p.cat)}">${E(p.cat)}</span>${E(org(p))}</span><b>${hl(p.title,T)}</b><span class="s">${hl(sm,T)}</span>${jg?`<span class="jr">${hl(jg,T)}</span>`:''}${p.check?`<span class="ck">내용 불일치: ${E(p.check)}</span>`:''}${p.news?.length?`<span class="im">관련 보도 ${p.news.length}건</span>`:''}${n?`<span class="due"><i>${dd(n.k)}</i>${E(n.t)}${n.run?' 종료':''}</span>`:''}${T.length&&T.some(t=>p.img.toLowerCase().includes(t)&&!(p.title+p.sum+org(p)).toLowerCase().includes(t))?`<span class="im">이미지 속 글자: ${hl(p.img,T)}</span>`:''}</span></button>`};
document.addEventListener('load',e=>{const i=e.target;if(i.matches?.('.i img')&&Math.abs(i.naturalHeight/i.naturalWidth-1.25)>.02){i.parentNode.classList.add('fit');i.parentNode.style.backgroundImage=`url("${i.src}")`}},true);
/* 소식 기본 보기: 최신 날짜 기준 최근 7일만 먼저 보여 주고, 간식·야식 행사는 한 카드로 묶습니다. 검색·분류·기구·기간 필터가 걸리면 전체에서 찾습니다. */
const SNKW=/간식|야식|조식|밤샘|점심|밥차|라면·음료/,isSnack=p=>p.cat=='행사'&&SNKW.test(p.title),CH_D='m6 9 6 6 6-6',CH_U='m18 15-6-6-6 6';
let recentOnly=true,snkOpen=false,ruleOnly=false;
function feed(){
 ST_LIVEK=stLiveKey();stArm();
 const fv=$('#v-feed');if(fv)fv.classList.remove('soononly');
 if(soon()||(cheoC()&&!P.length)){shown=[];const s=$('#st');if(s){s.style.display='none';s.innerHTML=''}const rnb=$('#rnb');if(rnb){rnb.hidden=true;rnb.innerHTML='';rnb.setAttribute('aria-pressed','false');rnb.removeAttribute('title')}if(fv&&!soon())fv.classList.add('soononly');$('#list').innerHTML=`<p class="soon">${soonMsg()}</p>`;return}
 const T=terms(),o=$('#org').value,n=+$('#per').value,min=n?add(today(),1-n):'';
 /* 필터(기간·기구·분류·검색)를 먼저 적용한 목록(B)에서 규정 확인이 붙은 게시물 수를 세어 버튼 숫자로 씁니다(2026-12-18 밤). */
 const B=P.filter(p=>(cat=='전체'||p.cat==cat)&&(!o||p.acc.includes(o)||(o[0]=='@'&&p.acc.some(a=>A[a]?.lv==o.slice(1))))&&p.at.slice(0,10)>=min&&T.every(t=>hay(p).includes(t)));
 const rc=B.filter(ruleNeed).length;
 const rnb=$('#rnb');if(rnb){if(!STAFF||!rc){rnb.hidden=true;rnb.innerHTML='';rnb.setAttribute('aria-pressed','false');rnb.removeAttribute('title');if(ruleOnly){ruleOnly=false}}else{rnb.hidden=false;rnb.title='규정 확인이 필요한 게시물 모아 보기';rnb.setAttribute('aria-pressed',ruleOnly);rnb.innerHTML=(ruleOnly?'<span class="rnk" aria-hidden="true">✓</span>':'')+`규정 확인 필요 <span class="rnc"><b>${rc}</b>건</span>`+(ruleOnly?'<span class="rnx" aria-hidden="true">✕</span>':'')}}
 const F=ruleOnly?B.filter(ruleNeed):B;
 const SS=hit?[]:ST_.filter(s=>!stExpired(s)&&!ruleOnly&&cat=='전체'&&(!o||stAccList(s).includes(o)||(o[0]=='@'&&stAccList(s).some(a=>A[a]?.lv==o.slice(1))))&&(!min||String(s.at||'').slice(0,10)>=min)&&T.every(t=>stHay(s).includes(t)));
 const s=$('#st');s.style.display='';shown=hit?hit.map(h=>h.p):F;
 if(hit){const L=hit.map(h=>h.p);s.innerHTML=`<img alt="찾는 이미지" src="${hitUrl}"><span>${hit[0]?.s>.9?'가장 비슷한 게시물입니다.':'똑같은 이미지는 없습니다. 비슷한 순서로 보여 드립니다.'}</span><button class="b" id="hx">지우기</button>`;$('#list').innerHTML='<div class="c" style="margin-top:14px">'+L.map(p=>card(p)).join('')+'</div>';observeNew();return}
 const on=T.length||cat!='전체'||o||n||ruleOnly;
 /* 규정 확인 필터는 자치 소식 게시물에 붙은 판정만 모아 날짜순으로 전부 펼쳐 보여 줍니다(특별 보고 사안은 섞지 않음, 2026-12-18 밤). */
 const PM=T.length?prItems().filter(x=>T.every(t=>prHay(x).includes(t))):[];
 const SPM=T.length?T_.filter(t=>T.every(x=>spHay(t).includes(x))):[];
 const cut=add(today(),-6);
 const recent=F.filter(p=>p.at.slice(0,10)>=cut),old=F.filter(p=>p.at.slice(0,10)<cut);
 const L=on||!recentOnly?F:recent;
 shown=L;
 const sn=on?[]:L.filter(isSnack),snacks=sn.length>1?sn:[],rest=on?L:L.filter(p=>!snacks.includes(p));
 /* 규정 확인 필터만 단독으로 켰을 때는 '규정 확인 ○건 [초기화]' 상태줄을 두지 않습니다(버튼의 ✓·✕로 켜고 끔). 다른 필터·검색어가 함께 걸리면 일반 건수만 보여 줍니다(2026-12-18 밤 9차). */
 if(ruleOnly&&!(T.length||cat!='전체'||o||n)){s.innerHTML=''}
 else s.innerHTML=`<span>${on?'찾은 글':recentOnly?'최근 7일':'전체'} ${L.length}건${!on&&recentOnly&&old.length?` · 이전 소식 ${old.length}건`:''}${SPM.length?` · 특별 보고 ${SPM.length}건`:''}${PM.length?` · 언론 보도 ${PM.length}건`:''}${SS.length?` · 스토리 ${SS.length}건`:''}</span>`+(on?'<button class="b" id="rs">초기화</button>':'');
 if(!F.length&&!PM.length&&!SPM.length&&!SS.length){$('#list').innerHTML='<p style="padding:40px 0">조건에 맞는 게시물이 없습니다. 검색어를 줄이거나 기간을 넓혀 보세요.</p>';return}
 let html='';
 if(SPM.length)html+=`<section class="sps"><h2>특별 보고<span>${SPM.length}건</span></h2><div class="spl">${SPM.map(spCard).join('')}</div></section>`;
 if(SS.length)html+=`<section class="stsec"><h2>스토리 <span class="stcnt">${SS.length>1?`${SS.length}건 · 옆으로 넘겨 보기`:`${SS.length}건`}</span></h2><div class="stlist${SS.length<=1?' n1':''}">${SS.map((s,i)=>stCard(s,T,i,SS.length)).join('')}</div></section>`;
 if(snacks.length)html+=`<section class="snk"><button type="button" class="snkt" id="snk" aria-expanded="${snkOpen}" aria-controls="snkl"><span class="snkh">간식·야식 행사 묶음<span class="n">${snacks.length}건</span></span><span class="m">기말고사 기간 기구별 간식·야식 배부 소식 ${snkOpen?'· 접기':'· 펼쳐 보기'}</span>${ar(snkOpen?CH_U:CH_D)}</button><div class="snkl" id="snkl"${snkOpen?'':' hidden'}>${snacks.map(p=>`<button type="button" class="e" data-id="${E(p.id)}"${NEW.feed.has(p.id)?` data-nid="${E(NBK.feed(p.id))}"`:''}>${NEW.feed.has(p.id)?NEWB:''}<b>${E(p.title)}</b><span>${fd(p.at)} · ${E(org(p))}</span></button>`).join('')}</div></section>`;
 const G={};rest.forEach(p=>(G[p.at.slice(0,10)]??=[]).push(p));
 html+=Object.entries(G).map(([k,v])=>`<section><h2>${fd(k)}<span class="${k==today()?'n':''}">${k==today()?'오늘 ':''}${v.length}건</span></h2><div class="c ${v.length<=1?'c1':v.length==2?'c2':v.length>=5?'c5':'c34'}">${v.map(p=>`<div class="pw">${card(p,T)}${spJ(p)}</div>`).join('')}</div></section>`).join('');
 if(!on&&old.length)html+=`<div class="more"><button type="button" class="b" id="more">${recentOnly?`이전 소식 더 보기 (${old.length}건)`:'최근 7일만 보기'}</button><p class="m">${recentOnly?'최근 7일 밖의 소식까지 모두 봅니다.':'오늘 기준 최근 7일 소식만 봅니다.'}</p></div>`;
 if(PM.length)html+=`<section><h2>언론 보도<span>${PM.length}건</span></h2>${PM.map(prCard).join('')}</section>`;
 $('#list').innerHTML=html;observeNew();
}
const stHay=s=>stExpired(s)?'':[s.title,s.sum,s.kind,stOrg(s),...stAccList(s)].join(' ').toLowerCase();
/* 스토리 카드(2026-12-20 개편·2026-12-21 만료 숨김): '스토리' 딱지+기구명 / 제목 2줄 / 요약 3줄 / 남은 시간 · '원문은 게시 후 24시간 뒤 사라짐' 안내. 만료(expired:true 또는 24시간 경과) 스토리는 자치 소식에 그리지 않으므로(stExpired로 거름) 이 카드는 살아 있는 스토리에만 쓰이고, url이 없으면 <article tabindex="0">로 보여 줍니다. */
const stCard=(s,T=[],i=0,n=0)=>{const exp=stExpired(s),lk=!exp&&s.url&&/^https?:\/\//.test(String(s.url)),rawSum=String(s.sum||''),ttl=s.title||oneL(rawSum,70),stx=s.title?rawSum:(ttl&&rawSum.length>ttl.length?rawSum.replace(ttl,'').replace(/^[\s.…—–-]+/,'').trim():''),left=stLeftTxt(s),aria=`스토리 ${n||1}건 중 ${i+1}번째${ttl?' · '+rpt(ttl):''}${left?' · '+left:''}`,inner=`<span class="stk"><span class="tag sttag">스토리</span><span class="sto">${E(stOrg(s))}</span>${s.kind&&s.kind!=='스토리'?`<span class="m">${E(s.kind)}</span>`:''}</span><b>${hl(ttl,T)}</b><span class="sts">${hl(stx,T)}</span><span class="stf">${left?`<strong class="str${exp?' exp':''}">${E(left)}</strong>`:''}<span class="stn">${left?'· ':''}원문은 게시 후 24시간 뒤 사라짐</span></span>`;return lk?`<a class="stc" href="${prSafe(s.url)}" target="_blank" rel="noopener" aria-label="${E(aria)}">${inner}</a>`:`<article class="stc" tabindex="0" aria-label="${E(aria)}">${inner}</article>`};
const spJ=p=>{const L=spOf(p);return L.length?`<a class="spj" href="#${spAnchor(L[0])}">특별 보고 보기</a>`:''};
const evTitle=e=>e.end?e.t+' 종료':e.t;
const row=(e,a='')=>{const k=evKey(e),isN=NEW.schedule.has(k),isC=!isN&&NEW.schedChg.has(k),tag=isN?NEWB:isC?CHGB:'';return `<button class="e" data-id="${E(e.p.id)}"${isN||isC?` data-nid="${E(NBK.schedule(k))}"`:''}>${tag}<b>${E(evTitle(e))}</b><span>${E([a,e.e>e.s&&!a&&!e.end?fd(e.e)+'까지':'',e.time,org(e.p)].filter(Boolean).join(' · '))}</span></button>`};
const on=k=>ev().filter(e=>e.s==k||(e.e==k&&e.s<k)).map(e=>(e.e==k&&e.s<k)?{...e,end:true}:e).sort((a,b)=>((a.end?1:0)-(b.end?1:0))||((a.time||'99')<(b.time||'99')?-1:(a.time||'99')>(b.time||'99')?1:0));
function week(){const t=today();day=day||t;$('#ds').innerHTML=[0,1,2,3,4,5,6].map(n=>{const k=add(t,n),d=dt(k);return `<button data-d="${k}" class="${on(k).length?'y':''}" aria-pressed="${k==day}" aria-label="${fd(k)} 일정 ${on(k).length}건">${n?W[d.getDay()]:'오늘'}<i>${d.getDate()}</i></button>`}).join('');
 const L=on(day),cap=3,S=deOpen?L:L.slice(0,cap);
 $('#de').innerHTML=(S.map(e=>row(e)).join('')||'<p class="no">이날 시작·마감하는 일정 없음</p>')+(L.length>cap?`<div class="evm-t"><button type="button" class="b" id="de-more" aria-expanded="${deOpen}">${deOpen?'일정 접기':`일정 ${L.length-cap}건 더 보기`}</button></div>`:'');observeNew()}
function schedule(){
 if(soon()||(cheoC()&&!ev().length)){$('#v-schedule').innerHTML=tabHead('schedule','일정')+`<p class="soon">${soonMsg()}</p>`;return}
 const t=today();sel=sel||t;mon=mon||sel.slice(0,7);const[y,m]=mon.split('-').map(Number),f=new Date(y,m-1,1),n=new Date(y,m,0).getDate(),isT=sel==t,go=(isT?ev().filter(e=>e.s<t&&e.e>=t):ev().filter(e=>e.s<=sel&&e.e>=sel&&(e.s<sel||e.e>sel))).sort((a,b)=>a.e<b.e?-1:1);
 /* 2026-12-20 달력 배지: 날짜 칸 오른쪽 위 'N'(새 일정·#1d4ed8)/'변'(일정 변경·#d97706), 한 날에 둘 다 있으면 'N' 우선. 넓은 화면은 일정 이름 앞에 '신규'/'변경' 딱지. */
 const evTag=e=>{const id=evKey(e);return NEW.schedule.has(id)?'N':NEW.schedChg.has(id)?'C':''};
 const cells=[...'일월화수목금토'].map(d=>`<span>${d}</span>`).join('')+'<div></div>'.repeat(f.getDay())+Array.from({length:n},(_,i)=>{const k=`${mon}-${pad(i+1)}`,d=dt(k),L=on(k);let nN=0,nC=0;L.forEach(e=>{const id=evKey(e);if(NEW.schedule.has(id))nN++;else if(NEW.schedChg.has(id))nC++});const bdg=nN?'<span class="cbdg n" aria-hidden="true">N</span>':nC?'<span class="cbdg c" aria-hidden="true">변</span>':'';const al=`${d.getMonth()+1}월 ${d.getDate()}일 일정 ${L.length}건${nN?`, 새 일정 ${nN}건`:''}${nC?`, 변경 ${nC}건`:''}`;return `<button data-s="${k}" class="${L.length?'y':''} ${(f.getDay()+i)%7?'':'su'} ${k==t?'td':''}" aria-pressed="${k==sel}" aria-label="${al}"><i>${i+1}</i>${bdg}${L.slice(0,2).map(e=>{const tg=evTag(e);return `<u style="--t:${tc(e.p.cat)}">${tg=='N'?'<span class="newb ctag">신규</span>':tg=='C'?'<span class="newb chgb ctag">변경</span>':''}${E(evTitle(e))}</u>`}).join('')}${L.length>2?`<em>+${L.length-2}건</em>`:''}</button>`}).join('');
 /* 이전/다음 달 화살표 옆 파란 점: 지금 보는 달보다 이전 달·다음 달에 새 일정(NEW.schedule)이 있을 때 */
 const nMon=[...new Set(ev().filter(e=>NEW.schedule.has(evKey(e))).map(e=>String(e.s||'').slice(0,7)).filter(Boolean))],hasP=nMon.some(x=>x<mon),hasN=nMon.some(x=>x>mon);
 /* 달 제목 아래 요약 한 줄: 다른 달까지 모두 합산한 새 일정·변경 건수. 누르면 가장 가까운 새 일정(없으면 변경 일정) 날짜로 이동 */
 const totN=NEW.schedule.size,totC=NEW.schedChg.size,near=set=>{const ds=ev().filter(e=>set.has(evKey(e))&&e.s).map(e=>e.s);if(!ds.length)return '';const fu=ds.filter(x=>x>=t).sort()[0],pa=ds.filter(x=>x<t).sort().pop();if(fu&&pa)return(dt(fu)-dt(t))<=(dt(t)-dt(pa))?fu:pa;return fu||pa},jump=totN?near(NEW.schedule):(totC?near(NEW.schedChg):'');
 const sum=totN+totC?`<button type="button" class="csum"${jump?` data-jump="${jump}"`:''}><span class="cn">새 일정 ${totN}건</span><span class="csl">·</span><span class="cc">변경 ${totC}건</span>${jump?'<span class="cg" aria-hidden="true">›</span>':''}</button>`:'';
 const L=on(sel);$('#v-schedule').innerHTML=`${tabHead('schedule','일정',arBtn('schedule'))}<div class="sc"><div><div class="ch"><button class="b" data-m="-1" aria-label="이전 달${hasP?', 새 일정 있음':''}">${ar(L_)}${hasP?'<span class="mdot" aria-hidden="true"></span>':''}</button><h3 class="h">${y}년 ${m}월</h3><button class="b" data-m="1" aria-label="다음 달${hasN?', 새 일정 있음':''}">${ar(R_)}${hasN?'<span class="mdot" aria-hidden="true"></span>':''}</button><button class="b" data-m="0">오늘</button></div>${sum}<div class="cal">${cells}</div></div><div><div class="day"><h3>${fd(sel)} ${sel>=t?`<span class="m">${dd(sel)}</span>`:''}</h3>${L.map(e=>row(e)).join('')||'<p class="m">이날 시작·마감하는 일정 없음</p>'}</div>${go.length?`<div class="day"><h3 class="a1">${isT?'지금 진행 중':'이날 진행 중'}</h3>${go.map(e=>row(e,fd(e.e)+'까지')).join('')}</div>`:''}</div></div>`;
 observeNew();
}
/* 보고용 문구 정돈: 이모지·과한 기호·날것의 표기를 걷어내고 한 줄 보고 문장으로 다듬습니다. */
const RPEMO=/[\u{1F000}-\u{1FAFF}\u{2300}-\u{23FF}\u{25A0}-\u{25FF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u203B]/gu;
const rpt=s=>String(s??'').replace(RPEMO,' ').replace(/[ \t\u00A0]+/g,' ').replace(/\s+([,.;:·)\]}])/g,'$1').replace(/\(\s+/g,'(').replace(/\s+\)/g,')').replace(/^\(\s*/,'(').trim();
const rdate=v=>{const s=String(v||'');if(!/^\d{4}-\d{2}-\d{2}/.test(s))return '-';const d=dt(s.slice(0,10));return `${pad(d.getMonth()+1)}.${pad(d.getDate())}.(${W[d.getDay()]})${s.length>=16?' '+s.slice(11,16):''}`};
const decl=s=>rpt(adm(s));
const oneL=(s,cap=160)=>{const x=rpt(s);if(!x)return '';const ss=x.match(/[^.!?]+[.!?]/g)||[x];let t='';for(const q of ss){if(t&&(t.length+q.length)>cap)break;t+=q}return (t||ss[0]).trim()};
/* 특별보고 항목명: 사안 성격에 따라 t.labels 또는 t.rows로 바꿀 수 있습니다. */
const SPL={gist:'주요 내용',spread:'주요 동향',impact:'대학 영향 및 검토사항'};
const spRows=t=>(t.rows&&t.rows.length?t.rows:['gist','spread','impact'].map(k=>[(t.labels||{})[k]||SPL[k],t[k]])).filter(r=>r&&r[1]);
const spUpd=t=>[t.last||t.first||'',...(t.PL||[]).map(x=>x.date||'')].sort().pop();
const spBase=()=>add(String(M.updated).slice(0,10),-1);
const spNew=t=>{const b=spBase();return (t.first||'')>=b?'신규':spUpd(t)>=b?'추가 동향':'변동 없음'};
/* 전일 대비 분류는 직전 정상 보고 스냅샷과 비교해 data.js에 적어 둔 status_change를 먼저 씁니다. */
const spStat=t=>t.closed?'종결':(t.status_change||spNew(t));
/* 화면·복사 문구의 공식 변동 딱지는 '공식 변동 없음'·'공식 추가 동향'으로 적어 여론 추이와 구분합니다(2026-12-20). */
const SPSTAT_LABEL={'변동 없음':'공식 변동 없음','추가 동향':'공식 추가 동향'};
const spStatLabel=t=>SPSTAT_LABEL[spStat(t)]||spStat(t);
const spBadge=t=>{const s=spStat(t),c=s=='신규'?'sx':s=='추가 동향'?'sa':'sz';return tipBtn(c,spStatLabel(t),TIP_STAT[s])};
const spOf=p=>T_.filter(t=>(t.posts||[]).includes(p.id));
const spAnchor=t=>'sp-'+encodeURIComponent(t.key||t.short||t.title);
const buildTopics=()=>((M.special&&Array.isArray(M.special.topics))?M.special.topics:[]).filter(t=>(!t.from||today()>=t.from)&&(!t.until||today()<=t.until)).map(t=>({...t,L:(t.posts||[]).map(id=>P.find(p=>p.id==id)).filter(Boolean),PL:prHit(t.press)})).filter(t=>t.L.length||t.PL.length).sort((a,b)=>LV.indexOf(a.level)-LV.indexOf(b.level));
const rdateKo=v=>{const s=String(v||'');if(!/^\d{4}-\d{2}-\d{2}/.test(s))return '-';const d=dt(s.slice(0,10));return `${pad(d.getMonth()+1)}.${pad(d.getDate())}.(${W[d.getDay()]})`};
const srcTimes=()=>[['인스타그램',M.updated_ig||M.updated],['언론·유튜브',M.updated_press],['특별보고',M.updated_special],['에브리타임',M.updated_et]].filter(x=>x[1]);
const stampS=v=>{const x=String(v||'');return /^\d{4}-\d{2}-\d{2}/.test(x)?x.slice(5,7)+'.'+x.slice(8,10)+'.'+(x.slice(11,16)?' '+x.slice(11,16):''):x};
/* 마지막 확인 시각: 계정별 확인 기록(collection_status.checked_at)과 인스타 확인 시각(updated_ig) 중 늦은 값. 자료를 고친 시각(updated)은 확인 시각이 아니므로 쓰지 않습니다. */
/* ── 2026-12-20 인스타그램 스토리·하이라이트 시험 운영(WRITING-GUIDE.md 29장) ──
   공개 stories[]는 요약 글·게시 시각·계정만(스토리 원문 문구 없음). 원문은 게시 후 24시간 뒤 사라져
   만료된 스토리(expired:true 또는 24시간 경과)는 자치 소식 화면에 그리지 않습니다(데이터는 7일 보관). */
const ST_EXP_MS=24*3600*1000;
const stMs=v=>{const m=/^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})/.exec(String(v||''));return m?new Date(`${m[1]}-${m[2]}-${m[3]}T${m[4]}:${m[5]}:00+09:00`).getTime():NaN};
const stExpired=s=>!!s&&(s.expired===true||(isFinite(stMs(s.at))&&Date.now()-stMs(s.at)>ST_EXP_MS));
/* 스토리 기구 표시: acc가 배열(여러 핸들)이거나 '총학 외 6곳'·쉼표 구분 문자열이면 '○개 기구'로 셉니다. */
const stAccList=s=>{const v=s&&s.acc;if(Array.isArray(v))return v.map(x=>String(x).trim()).filter(Boolean);const t=String(v||'').trim();if(!t)return [];const m=/^(.*?)\s*외\s*(\d+)\s*(?:곳|개)(?:$|\s)/.exec(t);if(m)return [m[1],...Array.from({length:+m[2]},(_,k)=>'+'+(k+1))];return t.split(/[\s,·\/]+/).map(x=>x.trim()).filter(Boolean)};
const stOrg=s=>{const L=stAccList(s);if(L.length>1)return `${L.length}개 기구`;if(!L.length)return '';return A[L[0]]?A[L[0]].n:L[0]};
const stLeftMs=s=>{const t=stMs(s&&s.at);return isFinite(t)?t+ST_EXP_MS-Date.now():NaN};
/* 남은 시간: 게시 후 24시간 기준. 1시간 미만은 '곧 사라짐'. 만료 스토리는 자치 소식에 그리지 않으므로 만료 문구를 쓰지 않습니다. */
const stLeftTxt=s=>{if(stExpired(s))return '';const ms=stLeftMs(s);if(!isFinite(ms))return '';if(ms<3600*1000)return '곧 사라짐';return `${Math.min(24,Math.floor(ms/3600000))}시간 남음`};
const stWhen=s=>{const x=String((s&&s.at)||'');return /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(x)?x.slice(5,7)+'.'+x.slice(8,10)+'. '+x.slice(11,16):String(x||'')};
const stRefTxt=s=>`${srcLabel('스토리')} · 게시 ${stWhen(s)} 확인 · 원문 보기`;
const sprStoryRef=s=>`<a class="spsref" href="${prSafe(s.url)}" target="_blank" rel="noopener">${E(stRefTxt(s))}</a>`;
const sprStoryLive=s=>{const e=stExpired(s);return !e&&!!s.url&&/^https?:\/\//.test(String(s.url))};
/* 근거 줄 '원문 ○건 ›'은 살아 있는 스토리만 셉니다. 모두 만료되면 아무것도 표시하지 않습니다(통합 경과의 스토리 항목은 출처 '인스타그램 스토리'만 남김). */
const sprStoryRefs=v=>{const L=Array.isArray(v&&v.story_refs)?v.story_refs:[];if(!L.length)return '';
 const live=L.filter(sprStoryLive);
 if(!live.length)return '';
 return `<button type="button" class="sprmore" aria-expanded="false" data-n="${live.length}">· 원문 ${live.length}건 ›</button><span class="sprefs" hidden>${live.map(sprStoryRef).join('')}</span>`};
/* 자치 소식 스토리는 만료(expired:true 또는 게시 후 24시간 경과)되면 그리지 않습니다.
   화면을 켜 둔 채 만료를 맞아도 사라지도록 가장 먼저 만료되는 스토리의 시각에 다시 그리고(setTimeout, 32비트 상한 2147483647ms로 자름),
   탭이 다시 보일 때(visibilitychange)에도 만료된 스토리가 있으면 다시 그립니다. */
let ST_TMR=null,ST_LIVEK='';
const stLiveList=()=>ST_.filter(s=>!stExpired(s));
const stLiveKey=()=>stLiveList().map(s=>String(s.id||s.at||'')).join('|');
const stNextExp=()=>{let m=Infinity;for(const s of stLiveList()){const t=stMs(s&&s.at);if(isFinite(t)){const e=t+ST_EXP_MS;if(e>Date.now()&&e<m)m=e}}return m};
const stArm=()=>{if(ST_TMR){clearTimeout(ST_TMR);ST_TMR=null}const e=stNextExp();if(!isFinite(e))return;const d=Math.max(500,Math.min(e-Date.now()+300,2147483647));ST_TMR=setTimeout(stCheck,d)};
const stRefresh=()=>{const k=stLiveKey();if(k!==ST_LIVEK){ST_LIVEK=k;try{feed()}catch(e){}}stArm()};
function stCheck(){ST_TMR=null;stRefresh()}
const stVis=()=>{if(!document.hidden)stRefresh()};
const kst=v=>{const s=String(v||'');if(/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(s))return new Date(s+':00+09:00');if(/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}/.test(s))return new Date(s.slice(0,19)+'+09:00');return null};
/* 인스타그램 확인 시각 후보: 계정별 확인 기록(collection_status.checked_at)·인스타 확인 시각(updated_ig)·출처 상태(source_status.instagram.last_check)·자료 갱신 시각(updated) 가운데 빠른 점검에서 갱신된 가장 늦은 값을 씁니다(2026-12-21). */
const igStampList=()=>{const c=M.collection_status||{},ig=(M.source_status||{}).instagram||{};return [c.checked_at,M.updated_ig,ig.last_check,M.updated].map(v=>String(v||'')).filter(v=>/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(v))};
const lastCheck=()=>{const L=igStampList().map(kst).filter(x=>x&&!isNaN(x));if(L.length)return new Date(Math.max(...L.map(d=>d.getTime())));return null};
/* 기준 시각: 인스타그램을 마지막으로 확인한 시각(collection_status.checked_at·updated_ig·source_status.instagram.last_check 중 가장 늦은 값). 빠른 점검에서 인스타그램 확인 시각이 갱신되면 머리말과 자치 소식·일정·특별 보고의 확인 시각도 함께 바뀝니다. 자료 수정 시각(meta.updated)은 상단에 표시하지 않습니다(2026-12-18 운영 개편). */
const chkAt=()=>{const L=igStampList();return L.length?L.reduce((a,b)=>a>b?a:b):String(M.updated||'')};
/* 2026-12-20(#11621): 시각 말투 — 오늘이면 '오늘', 어제면 '어제', 그 전이면 '12.19.(토)'. 시각은 12시간제 '오전/오후 H:MM'. */
const krHm=hm=>{const m=/^(\d{2}):(\d{2})$/.exec(String(hm||''));if(!m)return String(hm||'');const h=+m[1];return `${h<12?'오전':'오후'} ${h%12||12}:${m[2]}`};
const dayLab=k=>{const z=kstNow(),cur=`${z.y}-${pad(z.m)}-${pad(z.d)}`;return k===cur?'오늘':k===add(cur,-1)?'어제':fd(k)};
const refLab=v=>{const s=String(v||'');if(!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(s))return '';return `${dayLab(s.slice(0,10))} <strong>${krHm(s.slice(11,16))}</strong>`};
const TREF_WORD={schedule:'확인',press:'확인',special:'정리',everytime:'확인'};
const TDESC={schedule:'학생자치기구 공식 계정에 올라온 행사·모집·마감 일정',press:'단국대 학생자치기구·재학생 관련 언론·학내 매체·유튜브 보도',special:'학생자치 주요 사안을 인스타그램·언론·에브리타임·규정과 함께 정리한 보고',everytime:'에브리타임 자유게시판·HOT 글로 본 학생 반응과 확산 흐름'};
/* 대한민국 법정공휴일·대체공휴일 2026~2027 (인사척신처 공휴일 규정·우주항공청 월력요항 기준). */
const HOL=new Set(('2026-01-01 2026-02-16 2026-02-17 2026-02-18 2026-03-01 2026-03-02 2026-05-01 2026-05-05 2026-05-24 2026-05-25 2026-06-03 2026-06-06 2026-07-17 2026-08-15 2026-08-17 2026-09-24 2026-09-25 2026-09-26 2026-10-03 2026-10-05 2026-10-09 2026-12-25 '+'2027-01-01 2027-02-06 2027-02-07 2027-02-08 2027-02-09 2027-03-01 2027-05-01 2027-05-03 2027-05-05 2027-05-13 2027-06-06 2027-07-17 2027-07-19 2027-08-15 2027-08-16 2027-09-14 2027-09-15 2027-09-16 2027-10-03 2027-10-04 2027-10-09 2027-10-11 2027-12-25 2027-12-27').split(/\s+/));
const kstNow=()=>{const d=new Date(Date.now()+9*36e5);return{y:d.getUTCFullYear(),m:d.getUTCMonth()+1,d:d.getUTCDate(),h:d.getUTCHours(),mi:d.getUTCMinutes()}};
/* 평일(비공휴일) 07:10·16:40·22:40, 주말·공휴일 09:10·22:40 — 실제 예약 실행 시각과 같습니다(2026-12-18).
   방학 기간에는 meta.vacation({from,to,weekday,weekend})이 있으면 그 시간표를 따릅니다(2026-12-19 업데이트 단계 체계). */
const vacOf=k=>{const v=M.vacation;return (v&&v.from&&v.to&&k>=v.from&&k<=v.to)?v:null};
const updSlots=k=>{const w=dt(k).getDay(),rest=(w==0||w==6||HOL.has(k)),v=vacOf(k);if(v){const a=rest?(v.weekend||v.holiday||['09:10','22:40']):(v.weekday||['09:10','16:40','22:40']);return a.slice()}return rest?['09:10','22:40']:['07:10','16:40','22:40']};
/* 기준 시각 이후 도래하는 바로 다음 정기 예정 시각과 그 시각의 타임스탬프(ms). */
const refAt=v=>{const m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/.exec(String(v||''));return m?{k:`${m[1]}-${m[2]}-${m[3]}`,m:+m[4]*60+ +m[5]}:null};
const nextRegAfter=v=>{const r=refAt(v);if(!r)return null;for(let i=0;i<10;i++){const k=add(r.k,i);for(const t of updSlots(k)){const[a,c]=t.split(':').map(Number);if(i>0||a*60+c>r.m)return{k,t,ms:new Date(`${k}T${t}:00+09:00`).getTime(),kind:'regular'}}}return null};
const LATE_MS=30*60*1000;
/* 빠른 확인(에브리타임·인스타그램 동시): 매일 01·03·07·09·11·13·15·17·19·21·23시(2시간 간격). 정기 갱신 시각(평일 07:10·16:40·22:40, 주말·공휴일 09:10·22:40, 23:30 포함)과 ±30분 안에 겹치는 회차는 check.sh와 같은 규칙으로 건너뜁니다. 사용량 절약(usage_saver)이면 빠른 확인 없이 정기 갱신만 봅니다(2026-12-21). */
const QUICK_H=[1,3,7,9,11,13,15,17,19,21,23];
const QUICK_SKIP_WD=[7*60+10,16*60+40,22*60+40,23*60+30],QUICK_SKIP_WE=[9*60+10,22*60+40,23*60+30];
const quickOK=(k,h)=>{const w=dt(k).getDay(),regs=(w===0||w===6||HOL.has(k))?QUICK_SKIP_WE:QUICK_SKIP_WD;const m=h*60;return !regs.some(x=>Math.abs(m-x)<=30)};
const nextEtAfter=(v,saver)=>{const r=refAt(v);if(!r)return null;let best=null;const put=c=>{if(!best||c.ms<best.ms)best=c};for(let i=0;i<8;i++){const k=add(r.k,i);for(const t of updSlots(k)){const[a,c]=t.split(':').map(Number);if(i>0||a*60+c>r.m)put({k,t,ms:new Date(`${k}T${t}:00+09:00`).getTime(),kind:'regular'})}if(!saver)for(const h of QUICK_H){if(!quickOK(k,h))continue;if(i>0||h*60>r.m)put({k,t:pad(h)+':00',ms:new Date(`${k}T${pad(h)}:00+09:00`).getTime(),kind:'quick'})}}return best};
const quickPaused=()=>!!(((M.source_status||{}).everytime||{}).usage_saver);
/* 다음 확인 시각: 정기 갱신과 빠른 확인 가운데 더 이른 예정 시각(인스타그램·업무 참고 공통). 지연 판정도 이 시각 + 30분(LATE_MS)을 씁니다. */
const nextPubAfter=v=>nextEtAfter(v,quickPaused());
const nextSlot=()=>nextPubAfter(chkAt());
/* 업데이트 단계 체계(2026-12-19): 출처별 단계는 meta.source_status, 에브리타임 단계는 everytime.mode로 관리합니다. */
const STG_R={'평시':0,'관심':1,'주의':2,'긴급':3};
const stgLv=v=>Object.prototype.hasOwnProperty.call(STG_R,String(v))?String(v):'평시';
const IV_LV={'긴급':'1시간 간격','주의':'2시간 간격','관심':'3시간 간격'};
const ivWord=lv=>IV_LV[lv]||'정기 갱신 때마다';
const stgInfo=()=>{const s=M.source_status||{},e=M.everytime||{},ig=s.instagram||{},pr=s.press||{},et=s.everytime||{};return{instagram:{level:stgLv(ig.level),reason:String(ig.stage_reason||ig.reason||'')},press:{level:stgLv(pr.level),reason:String(pr.stage_reason||pr.reason||'')},everytime:{level:stgLv(et.level||(e&&e.mode)||'평시'),reason:String(et.stage_reason||et.reason||(e&&typeof e.stage_reason==='string'?e.stage_reason:'')||(e&&typeof e.reason==='string'?e.reason:'')||''),new_posts:(et.new_posts!=null?et.new_posts:(e&&e.new_posts)),usage_saver:!!et.usage_saver,collected_at:String((e&&e.collected_at)||et.collected_at||''),last_check:String(et.last_check||M.updated_et||''),last_check_note:String(et.last_check_note||''),checked_count:(et.checked_count!=null?et.checked_count:(e&&e.checked_count!=null?e.checked_count:null)),new_related_posts:(et.new_related_posts!=null?et.new_related_posts:(e&&e.new_related_posts!=null?e.new_related_posts:null))}}};
/* 특별 보고 공개 단계는 공개 출처(인스타그램·언론 보도)만 본다 — 비밀번호로 잠긴 업무 참고(에브리타임)의 단계·다음 시각·이유는 공개 탭에 드러내지 않는다(2026-12-19 11:03). */
const spStage=()=>{const S=stgInfo(),src=[{key:'instagram',...S.instagram,next:nextPubAfter(chkAt())},{key:'press',...S.press,next:nextRegAfter(M.updated_press||M.updated)}];let top=src[0];src.forEach(x=>{const a=STG_R[x.level],b=STG_R[top.level];if(a>b||(a===b&&x.next&&(!top.next||x.next.ms<top.next.ms)))top=x});return{...top,iv:'정기 갱신 때마다 확인'}};
const tabState=()=>{const S=stgInfo(),igRef=chkAt(),prRef=M.updated_press||M.updated,spRef=[String(M.updated_special||''),igRef].sort().pop(),etRef=M.updated_et||M.updated;
 const igNext=nextPubAfter(igRef),prNext=nextRegAfter(prRef),etNext=nextEtAfter(etRef,S.everytime.usage_saver);
 const etIv=S.everytime.usage_saver?'정기 갱신 때마다':ivWord(S.everytime.level);
 const sp=spStage();
 return{feed:{level:S.instagram.level,ref:igRef,next:igNext,iv:'정기 갱신 때마다 확인',reason:S.instagram.reason},schedule:{level:S.instagram.level,ref:igRef,next:igNext,iv:'정기 갱신 때마다 확인',reason:S.instagram.reason},press:{level:S.press.level,ref:prRef,next:prNext,iv:'정기 갱신 때마다 확인',reason:S.press.reason},everytime:{level:S.everytime.level,ref:S.everytime.collected_at||etRef,next:etNext,iv:etIv,reason:S.everytime.reason,new_posts:S.everytime.new_posts,usage_saver:S.everytime.usage_saver,last_check:S.everytime.last_check,last_check_note:S.everytime.last_check_note,checked_count:S.everytime.checked_count,new_related_posts:S.everytime.new_related_posts},special:{level:sp.level,ref:spRef,next:sp.next,iv:sp.iv,reason:sp.reason,src:sp.key,usage_saver:false}};
};
const nextLab=n=>{const z=kstNow(),cur=`${z.y}-${pad(z.m)}-${pad(z.d)}`;return n.k===cur?`<strong>${krHm(n.t)}</strong>`:`${n.k===add(cur,1)?'내일':fd(n.k)} <strong>${krHm(n.t)}</strong>`};
const spRuleTxt=()=>{const rc=spRuleNeedN();return rc>0?`<button type="button" class="trule" id="sp-rc" aria-label="규정 확인 필요 ${rc}건, 첫 해당 사안으로 이동">규정 확인 필요 ${rc}건</button>`:''};
/* 2026-12-25(#14506): 자료가 없는 '준비 중' 탭(천안 업무 참고·특별 보고 0건)에서는 시각 줄과 업데이트 지연 표시를 그리지 않습니다. */
const etEmptyNow=()=>{const e=M.everytime||{};return !(e.topics&&e.topics.length)&&!(e.brief&&e.brief.length)};
const tabSoon=k=>cheoC()&&((k==='everytime'&&etEmptyNow())||(k==='special'&&!T_.length));
const trefHtml=k=>{if(soon()||tabSoon(k))return '';const t=tabState()[k];if(k==='feed'||!t||!t.ref)return '';const rf=refLab(t.ref);if(!rf)return '';const late=t.next;const nx=t.next?(Date.now()>late.ms+LATE_MS?'<span class="late">업데이트 지연</span>':`다음 ${nextLab(t.next)}`):'';const rl=k==='special'&&spRuleNeedN()>0?' · '+spRuleTxt():'';return `${rf} ${TREF_WORD[k]||''}${nx?' · '+nx:''}${rl}`};
/* 2026-12-20 #11788: 네 탭 머리말은 ① 제목(+오른쪽 버튼) → ② 설명 한 줄(.tdesc) → ③ 시각 한 줄(.tref) 세 줄입니다. 단계 딱지는 사안 카드(특별 보고·업무 참고)에만 둡니다. */
const tabHead=(k,title,right='')=>`<div class="tabh"><div class="thid"><h2 class="h">${E(title)}</h2>${right}</div><p class="tdesc" data-tdesc="${k}">${E(TDESC[k]||'')}</p><p class="tref" data-tref="${k}">${trefHtml(k)}</p></div>`;
const spKkBtn=`<button type="button" class="sp-kk" id="sp-kk" aria-label="카카오톡 보고 복사" title="카카오톡 보고 복사"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-8.5 8.5H7l-4 3v-4.2A8.5 8.5 0 0 1 3.5 11.5 8.5 8.5 0 0 1 12 3a8.5 8.5 0 0 1 9 8.5Z"/></svg></button>`;
/* ② 설명·③ 시각 줄(.tref)을 1분마다 다시 그립니다(2026-12-20 #11788). */
const paintTrefs=()=>{document.querySelectorAll('[data-tref]').forEach(el=>{const h=trefHtml(el.getAttribute('data-tref'));if(el._h!==h){el.innerHTML=h;el._h=h}});if(tipOn&&!tipOn.isConnected)tipClose()};
/* 상단 부제: 700px 이상 `학생팀 · 인스타그램 오늘 오후 4:40 확인 · 다음 오후 10:40`, 휴대폰 `인스타그램 오늘 오후 4:40 확인 · 다음 오후 10:40`. 어제면 '어제', 그 전이면 `12.19.(토)`. 다음 예정 시각이 다른 날이면 날짜를 붙이고, 예정 시각을 30분 넘겨도 확인 시각이 갱신되지 않았으면 빨간 '업데이트 지연'(2026-12-20 #11621 말투 정리). */
const paintUpd=()=>{const u=$('#upd');if(!u)return;if(soon()){u.textContent='단국대학교 학생팀';return}if(!M||!M.updated)return;const rf=refLab(chkAt())||'-',ns=nextSlot(),now=Date.now(),mob=innerWidth<700;let nx='';
 if(ns){if(now>ns.ms+LATE_MS)nx='<span class="late">업데이트 지연</span>';else nx=`다음 ${nextLab(ns)}`}
 u.innerHTML=mob?`인스타그램 ${rf} 확인${nx?' · '+nx:''}`:`학생팀 · 인스타그램 ${rf} 확인${nx?' · '+nx:''}`};
/* 마지막 확인에서 14시간이 지나면 페이지 맨 위에 "○월 ○일 이후 갱신되지 않음"을 빨간색으로 표시하고,
   같은 상태에서는 첫 화면의 '오늘 새로 올라온 글 없음'(신규 게시물 0건) 표시를 감춥니다(2026-12-18). */
const STALE_MS=14*3600*1000;
const isStale=()=>{const t=lastCheck();return !!(t&&Date.now()-t.getTime()>STALE_MS)};
let leadTick=null,LEAD=null;
const stale=()=>{const el=$('#stale');if(!el)return;if(soon()){el.hidden=true;el.textContent='';if(leadTick)leadTick();return}const t=lastCheck();
 if(!t||Date.now()-t.getTime()<=STALE_MS){el.hidden=true;el.textContent=''}else{const kd=new Date(t.getTime()+9*36e5),s=`${kd.getUTCMonth()+1}월 ${kd.getUTCDate()}일 이후 갱신되지 않음`;if(el.textContent!=s)el.textContent=s;el.hidden=false}
 if(leadTick)leadTick()};
stale();setInterval(stale,600000);document.addEventListener('visibilitychange',()=>{if(!document.hidden){stale();stVis()}});
setInterval(()=>{paintUpd();paintTrefs()},60000);addEventListener('resize',()=>paintUpd());
const spBrief=t=>(t.brief&&t.brief.length?t.brief:[oneL(t.gist||t.note,90),oneL(t.impact,90)]).map(x=>rpt(enrEnsure(x))).filter(Boolean).slice(0,4);
const home=()=>location.href.split('#')[0];
/* 카카오톡 보고(2026-12-20 보고자료 형식): [번호. 사안명] (추이 · 공식 변동) / 결론·상황·여론(잠금 해제 시만)·규정 / 다음 고비 / 학교가 할 일.
   사안별 report는 화면 사안(T_)과 잠금 해제 페이로드(STAFF.special.topics) 양쪽에서 찾습니다 — 잠금 해제 직후·세션 복원(새로고침) 뒤
   어느 쪽에 있어도 report를 읽고, report가 비면 brief·gist로 채워 사안 제목 줄만 나오는 문구를 막습니다. */
const spKakao=()=>{const d=String(M.report_date||M.updated).slice(0,10);
 const out=['[학생자치기구 주요 동향 보고]',`${fd(d)} 작성`],unlocked=!LOCKED&&!!STAFF;
 const ST=(STAFF&&STAFF.special&&Array.isArray(STAFF.special.topics))?STAFF.special.topics:[];
 const TT=T_.length?T_:buildTopics();
 TT.forEach((t,i)=>{const st0=ST.find(x=>x&&spKey(x)===spKey(t))||{},R=(t.report&&typeof t.report==='object'&&Object.keys(t.report).length)?t.report:(st0.report||{}),tt={...t,overview:(t.overview!=null?t.overview:st0.overview),prev_overview:(t.prev_overview!=null?t.prev_overview:st0.prev_overview),report:R},j=sprJudge(t),sg=v=>((v&&v.src)||[]).map(x=>`[${rpt(srcLabel(x))}]`).join(' ');
  const tr=sprTrend(tt),st=R.change_note?('공식 변동: '+rpt(R.change_note)):spStatLabel(t);
  out.push('',`[${i+1}. ${rpt(t.short||t.title)}] (${[tr,st].filter(Boolean).join(' · ')})`);
  const ovp=sprOvParts(tt),ovs=ovp?[ovp.head,ovp.lead,ovp.body].filter(Boolean).join(' '):'',ovss=ovs?sprOvSents(ovs):[];
  if(ovp&&ovp.head&&ovp.lead)out.push('개요: '+ovp.head+' — '+ovp.lead);
  else if(ovss.length)out.push('개요: '+(ovss.length===1?ovss[0]:ovss[0]+' '+ovss[ovss.length-1]));
  const CC=sprConcl(tt);
  if(CC.next||CC.school||R.situation||R.rule){
   const D=sprDeadlines(tt).slice(0,3);
   if(CC.next)out.push('- 앞으로: '+rpt(enrEnsure(CC.next.replace(/<\/?strong>/g,'')))+(D.length?' ('+D.map(x=>`${sprDay(x.date)}${x.time?' '+x.time:''} ${rpt(x.event||'')}`.trim()).join(' · ')+')':''));
   const A=(R.todos||[]).slice(0,3);
   if(CC.school||A.length){out.push('- 학교는:'+(CC.school?' '+rpt(enrEnsure(CC.school)):''));A.forEach((x,k)=>out.push(`  ${k+1}) ${rpt(x)}`))}
   if(R.situation&&R.situation.text)out.push('- 상황: '+rpt(enrEnsure(R.situation.text))+(sg(R.situation)?' '+sg(R.situation):''));
   if(unlocked&&R.opinion&&R.opinion.text)out.push('- 여론: '+rpt(enrEnsure(R.opinion.text))+(sg(R.opinion)?' '+sg(R.opinion):''));
   if(R.rule&&R.rule.text)out.push('- 규정: '+(j?`[${j}] `:'')+rpt(enrEnsure(R.rule.text))+(sg(R.rule)?' '+sg(R.rule):''));
  }else{
   const B=spBrief(tt).slice(0,3);if(B.length)B.forEach(x=>out.push('- '+rpt(x)));
   else [t.gist,t.impact].map(x=>rpt(oneL(x||'',90))).filter(Boolean).forEach(x=>out.push('- '+x));
  }
 });
 out.push(...ruleFooter());
 out.push('','※ 세부 내용',home()+'#special');return out.join('\n')+'\n'};
/* 규정 확인 항목(확인 필요·기한 초과 의심): 특별보고 심층 판정과 자치 소식 '회칙 준수' 판정을 사안 단위로 묶습니다.
   특별보고 사안의 posts에 연결된 게시물은 같은 사안이므로 1건으로 셉니다(2026-12-18).
   2026-12-18 저녁: 보고 줄은 `- [판정] 사안명: 문제 요지 → 확인할 곳` 형식, [기한 초과 의심]을 [확인 필요]보다 앞에 정렬. */
const RULE_JUDGE_RE=/^\s*\[(확인 필요|기한 초과 의심)\]/;
const RULE_RANK={'기한 초과 의심':0,'확인 필요':1};
const ruleJudge=s=>{const m=RULE_JUDGE_RE.exec(String(s??''));return m?m[1]:''};
const ruleWhere=s=>{const m=/확인\s*:\s*([^\n]+)$/.exec(String(s??'').trim());return m?rpt(m[1]).replace(/[.\s]+$/,''):''};
/* 문제 요지: data.js의 rule_point(짧은 한 줄)를 쓰고, 없으면 판정 이유 첫 문장에서 앞말을 덜어냄.
   70자를 넘으면 문장 끝(마침표)을 우선 쓰고, 없으면 쉼표·절 경계나 어절 경계에서 잘라 문장 중간에서 끊기지 않게 함(2026-12-19). */
const ruleClamp=(x,cap=70)=>{const t=rpt(x).replace(/[.\s]+$/,'');if(t.length<=cap)return t;
 let acc='';for(const q of t.split(/(?<=[.!?])\s+/)){if(acc&&(acc.length+q.length+1)>cap)break;if(q.length>cap)break;acc+=(acc?' ':'')+q}
 if(acc)return acc.replace(/[.\s]+$/,'');
 const c=t.slice(0,cap);const i=Math.max(c.lastIndexOf(', '),c.lastIndexOf('· '),c.lastIndexOf('; '),c.lastIndexOf(') '));
 if(i>=20)return c.slice(0,i).replace(/[.\s]+$/,'');
 const sp=c.lastIndexOf(' ');return (sp>=20?c.slice(0,sp):c).replace(/[.\s]+$/,'')};
const rulePoint=(s,ov)=>{const o=String(ov??'').trim();if(o)return ruleClamp(o);
 let t=String(s??'').trim().replace(RULE_JUDGE_RE,'').replace(/^규정\s*적용\s*:\s*/,'').replace(/확인\s*:[\s\S]*$/,'').trim();
 t=(t.split(/(?<=[.])\s+/)[0]||t);return ruleClamp(t)};
const ruleItem=(x,ov)=>({label:ruleJudge(x),point:rulePoint(x,ov),where:ruleWhere(x)});
const ruleSort=L=>{L.forEach(g=>g.items.sort((a,b)=>(RULE_RANK[a.label]??9)-(RULE_RANK[b.label]??9)));L.sort((a,b)=>Math.min(...a.items.map(i=>RULE_RANK[i.label]??9))-Math.min(...b.items.map(i=>RULE_RANK[i.label]??9)));return L};
const spRuleTexts=t=>((t.deep&&t.deep.sec)||[]).flatMap(s=>[...(s.p||[]),...(s.li||[]),...((s.tl||[]).map(r=>Array.isArray(r)?String(r[1]||''):''))]).filter(x=>ruleJudge(x));
/* 특별 보고 규정 확인 항목(2026-12-20 #10581): 보고자료 형식은 규정 쟁점 표(ruleTable)에서 판정이 '확인 필요'·'기한 초과 의심'인 행만 씁니다.
   문제 요지는 rule_point(확인 필요 칸 순서), 확인할 곳은 규정 상세(rule_detail)의 권장 대응(response). 옛 형식은 deep.sec 판정 항목입니다. */
const spRuleItems=t=>{const R=(t&&t.report)||{},D=(R.detail&&typeof R.detail==='object')?R.detail:{},RT=Array.isArray(D.ruleTable)?D.ruleTable:[],RD=Array.isArray(t.rule_detail)?t.rule_detail:[],ov=t.rule_point;
 if(RT.length){const needs=RT.map((r,i)=>({r,i})).filter(x=>x.r&&/^(확인 필요|기한 초과 의심)$/.test(String(x.r.judge||'').trim()));
  return needs.map((x,k)=>{const d=(RD[x.i]&&typeof RD[x.i]==='object')?RD[x.i]:{},pt=Array.isArray(ov)?ov[k]:(typeof ov==='string'?ov:'');return{label:String(x.r.judge).trim(),point:ruleClamp(String(pt||d.reason||'').replace(/[.\s]+$/,'')),where:String(d.response||'').replace(/[.\s]+$/,'')}})}
 const xs=spRuleTexts(t);return xs.map((x,i)=>ruleItem(x,Array.isArray(ov)?ov[i]:ov))};
const postRuleText=p=>{const f=(p.facts||[]).find(f=>Array.isArray(f)&&String(f[0])=='회칙 준수');return f&&ruleJudge(f[1])?String(f[1]):''};
/* 현재 특별 보고 탭에 게시 중인 사안만 규정 확인 집계에 포함(종결·마감 지난 사안 제외, 2026-12-19). */
const spActive=()=>T_.filter(t=>!t.closed&&(!t.until||t.until>=today()));
const ruleIssues=()=>{const out=[],cov=new Set();
 spActive().forEach(t=>{const xs=spRuleItems(t);if(!xs.length)return;out.push({key:t.key||t.short||t.title,name:rpt(t.rule_short||t.short||t.title),items:xs});(t.posts||[]).forEach(id=>cov.add(id))});
 P.forEach(p=>{if(cov.has(p.id)||!ruleNeed(p))return;const x=postRuleText(p)||String(p.sum||'');out.push({key:'',name:rpt(p.rule_short||p.title),items:[ruleItem(x,p.rule_point)]})});
 return ruleSort(out)};
/* 자치 소식 게시물에 붙은 규정 확인([확인 필요]·[기한 초과 의심]) 건수 — 자치 소식 필터 버튼과 첫 화면 요약의 같은 숫자. */
const ruleCount=()=>P.filter(ruleNeed).length;
/* 규정 확인 건수의 출처별 내역: 자치 소식 게시물 수·특별 보고 사안 수·중복(특별 보고 사안에 연결된 게시물) 수. 총계 = 자치 소식 + 특별 보고 − 중복. */
const ruleSourceCounts=()=>{const SPA=spActive(),SP=SPA.filter(t=>spRuleItems(t).length),FD=P.filter(ruleNeed),OV=FD.filter(p=>SP.some(t=>(t.posts||[]).includes(p.id)));return{feed:FD.length,sp:SP.length,ov:OV.length}};
/* 보고 문안(카카오톡·상세 보고) 끝에 붙는 '규정 확인 ○건' 블록. key를 주면 그 사안만. 건수 옆에 출처별 건수와 중복 건수를 적는다. */
const ruleFooter=key=>{const L=ruleIssues().filter(g=>key===undefined||g.key===key);if(!L.length)return [];const c=key===undefined?ruleSourceCounts():null;const out=['',`※ 규정 확인 필요 ${L.length}건`+(c?` (${srcLabel('자치 소식')} ${c.feed}·특별 보고 ${c.sp}, 중복 ${c.ov})`:'')];L.forEach(g=>g.items.forEach(it=>out.push(`- [${it.label}] ${g.name}: ${it.point?it.point+' ':''}→ ${it.where}`)));return out};
/* 상세 보고 한 사안분: 같은 주소는 문서 전체에서 한 번만 넣습니다. */
const spBody=(t,used)=>{
 const out=[],put=u=>{if(!u||used.has(u))return false;used.add(u);return true};
 const m=[rpt(t.area),t.closed?'종결':'',t.until?fd(t.until)+'까지 게시':''].filter(Boolean).join(' · ');
 if(m)out.push('     - 구분: '+m);
 spRows(t).forEach(([k,v])=>out.push(`     - ${rpt(k)}: `+decl(enrEnsure(v))));
 if(!spRows(t).length&&t.note)out.push('     - 개요: '+decl(t.note));
 const DS=dpSec(t);
 if(DS.length){out.push('     - 심층 분석 및 검토사항');DS.forEach((s,si)=>{
  out.push(`       ${si+1}) ${rpt(s.t)}`);
  (s.p||[]).forEach(x=>out.push('          '+decl(x)));
  (s.li||[]).forEach(x=>out.push('          · '+decl(x)));
  (s.tl||[]).forEach(r=>out.push(`          · ${rpt(r[0])} ${decl(r[1])}`));
  (s.link||[]).filter(l=>l&&l[1]).forEach(l=>{if(put(l[1]))out.push('          · '+rpt(l[0])+' '+l[1])});
 });if(t.deep&&t.deep.note)out.push('       ※ '+decl(t.deep.note))}
 const L=[...t.L].sort((a,b)=>(b.likes||0)-(a.likes||0));
 if(L.length){out.push('     - 자치기구 게시물:');L.forEach(p=>{out.push(`       · ${org(p)}(${fd(p.at.slice(0,10))}) ${rpt(p.title)} (좋아요 ${num(p.likes??0)} · 댓글 ${num(p.comments??0)})`);const u=ig(p);if(put(u))out.push('         '+u)})}
 const PL=t.PL||[];
 if(PL.length){out.push('     - 관련 언론·유튜브 보도:');PL.forEach(x=>{
  out.push('       · '+[rpt(x.title),[String(x.outlet||'').trim(),x.date?fd(x.date):''].filter(Boolean).join(' ')].filter(Boolean).join(' — '));
  (x.links||[]).filter(l=>l&&l.url).forEach(l=>{if(put(l.url))out.push('         · '+(String(l.label||'').trim()||'원문')+' '+l.url)});
 })}
 if(t.legal){const g=t.legal;out.push('     - 법적 참고:');if(g.basis)out.push('       · 관련 법령: '+rpt(g.basis));if(g.issues)out.push('       · 법적 쟁점: '+rpt(g.issues));if(g.response)out.push('       · 대응 방향: '+rpt(g.response));if(g.note)out.push('       · 유의: '+rpt(g.note))}
 return out;
};
/* 상세 보고 전체 복사: 사안마다 번호를 붙이고, 같은 주소는 한 번만 넣습니다. */
const spText=()=>{
 const out=[`[단국대 ${campusKo()} 학생자치 특별보고]`,`ㅇ 보고서 작성: ${rdateKo(M.report_date||M.updated)}`,...srcTimes().map(([k,v])=>`ㅇ ${k} 자료 기준: ${rdate(v)}`)],used=new Set();
 T_.forEach((t,i)=>{out.push('',`${i+1}. [${rpt(t.level)||'평시'}] ${rpt(t.title)}`);out.push(`     - 전일 대비: ${spStatLabel(t)}${t.change_detail?' · '+rpt(t.change_detail):''}`);out.push(...spBody(t,used))});
 out.push(...ruleFooter());
 return out.join('\n')+'\n';
};
/* 이 사안 상세 복사: 고른 사안 한 건만 담습니다. */
const spTextOne=t=>{
 const used=new Set();
 return [`[단국대 ${campusKo()} 학생자치 특별보고]`,`ㅇ 보고서 작성: ${rdateKo(M.report_date||M.updated)}`,...srcTimes().map(([k,v])=>`ㅇ ${k} 자료 기준: ${rdate(v)}`),'',`[${rpt(t.level)||'평시'}] ${rpt(t.title)}`,`     - 전일 대비: ${spStatLabel(t)}${t.change_detail?' · '+rpt(t.change_detail):''}`,...spBody(t,used),...ruleFooter(t.key||t.short||t.title)].join('\n')+'\n';
};
/* 법적 분쟁 참고자료: meta.special.topics 항목에 legal이 있을 때만 사안 하단에 참고자료를 붙입니다. */
const legalBox=l=>{if(!l||!(l.basis||l.issues||l.response))return '';return `<div class="spl"><div class="sh"><b>법적 분쟁 참고자료</b><span>실무 참고 · 공식 법률 자문 아님</span></div><dl>${l.basis?`<div><dt>관련 법령</dt><dd>${E(l.basis)}</dd></div>`:''}${l.issues?`<div><dt>법적 쟁점</dt><dd>${E(l.issues)}</dd></div>`:''}${l.response?`<div><dt>대응·해결 방향</dt><dd>${E(l.response)}</dd></div>`:''}</dl>${l.note?`<p class="fn">${E(l.note)}</p>`:''}</div>`};
/* 요지 중심 3단 표: 요지 · 확산·현황 · 학교 관련성(또는 확인 포인트)을 단정한 행으로 묶습니다. */
const g3=rows=>{const R=(rows||[]).filter(r=>r&&r[1]);return R.length?`<dl class="g3">`+R.map(([k,v])=>`<div><dt>${E(k)}</dt><dd>${jd(v)}</dd></div>`).join('')+`</dl>`:''};
/* 심층 분석 및 검토사항: 사안별로 실제 확인된 항목만 1~9번으로 묶어 접이식으로 보여줍니다. */
const dpSec=t=>(t.deep&&t.deep.sec||[]).filter(s=>s&&s.t&&((s.p&&s.p.length)||(s.li&&s.li.length)||(s.tl&&s.tl.length)||(s.link&&s.link.length)));
/* 특별 보고 맨 위 3줄 결론: 판단 / 조치 / 다음 확인일 (data.js verdict, 2026-12-18) */
const vdBlock=t=>{const v=t.verdict;if(!v||!(v.judgment||v.action||v.next_check))return '';
 return `<dl class="vd" aria-label="판단·조치·다음 확인일">`+[['판단',v.judgment],['조치',v.action],['다음 확인일',v.next_check]].filter(r=>r[1]).map(([k,x])=>`<div><dt>${E(k)}</dt><dd>${jd(x)}</dd></div>`).join('')+`</dl>`};
const dpInner=t=>{const S=dpSec(t);if(!S.length)return '';
 const RD=Array.isArray(t.rule_detail)?t.rule_detail:[];let ri=0;
 const rj=x=>{const s=String(x??'').trim();if(!/^\[(이상 없음|확인 필요|기한 초과 의심)\]/.test(s))return '';const d=RD[ri++];return rjHtml(d)};
 return S.map(s=>`<div class="dps"><h4>${E(s.t)}</h4>`+
  (s.p||[]).map(x=>`<p>${jd(x)}</p>${rj(x)}`).join('')+
  (s.li&&s.li.length?`<ul>${s.li.map(x=>`<li>${jd(x)}${rj(x)}</li>`).join('')}</ul>`:'')+
  (s.tl&&s.tl.length?`<table><tbody>${s.tl.map(r=>`<tr><td>${E(r[0])}</td><td>${jd(r[1])}${rj(r[1])}</td></tr>`).join('')}</tbody></table>`:'')+
  (s.link&&s.link.length?`<ul class="lk">${s.link.map(l=>`<li><a href="${prSafe(l[1])}" target="_blank" rel="noopener">${E(l[0])}</a></li>`).join('')}</ul>`:'')+
  `</div>`).join('')+(t.deep&&t.deep.note?`<p class="dpn">${E(t.deep.note)}</p>`:'')};
const dpBlock=t=>{const b=dpInner(t);return b?`<details class="dp"><summary data-lbl="심층 분석 및 검토사항 펼쳐 보기" data-lbl-open="심층 분석 및 검토사항 접기">심층 분석 및 검토사항 펼쳐 보기</summary><div class="dpb">${b}</div></details>`:''};
/* 사안 카드 안에 붙는 관련 언론·유튜브 보도 목록 (매체·날짜 / 제목 / 요약 / 원문 링크) */
const prBlock=L=>{
 if(!L||!L.length)return '';
 return `<div class="sppr"><p class="sppr-h">관련 언론·유튜브 보도<span>${L.length}건</span></p><ul class="splist">`+L.map(x=>{const lk=(x.links||[]).filter(l=>l&&l.url);return `<li><b>${E(x.title)}</b><span class="m">${E([x.outlet,fd(x.date)].filter(Boolean).join(' · '))}</span>${x.summary?`<p>${E(x.summary)}</p>`:''}${lk.length?`<div class="prl">${lk.map(l=>`<a class="b" href="${prSafe(l.url)}" target="_blank" rel="noopener">${E(l.label||'원문')}</a>`).join('')}</div>`:''}</li>`}).join('')+`</ul></div>`;
};
/* 2026-12-19 15:49: 사안 번호(1, 2, …)는 카카오톡 보고·첫 화면 목록·특별 보고 탭이 모두 T_ 순서를 씁니다. */
const spNo=t=>T_.indexOf(t)+1;
const spNamed=t=>`${spNo(t)}. ${t.short||t.title}`;
/* ── 2026-12-20 특별 보고 1단계 '보고자료' 형식 ──
   사안 첫 화면: 사안 머리(단계·추이·전일 대비 딱지 + 번호·제목 + 배경 한 줄) → 한 줄 결론 상자(남색) →
   핵심 3줄(상황·여론·규정, 줄 끝 출처 딱지) → 다음 고비(D-day 카드) → 학교가 할 일(번호 목록) → 4개 독립 펼침 상세(경과·규정·경우별 대응·참고 자료). */
const SPR_TR={up:'확산',flat:'유지',down:'진정'},SPR_TR_AR={up:'↑',flat:'→',down:'↓'};
/* 추이 딱지: 무엇의 추이인지 밝힘(↑ 여론 확산·→ 언론 유지·↓ 여론 진정). report.trend_subject 없으면 '여론'(2026-12-20). */
const sprTrend=t=>{const R=(t&&t.report)||{},w=SPR_TR[R.trend];if(!w)return '';return `${SPR_TR_AR[R.trend]} ${rpt(R.trend_subject||'여론')} ${w}`};
/* 다음 고비에는 실제 일정만 둡니다 — '정기 갱신' 같은 안내 일정은 넣지 않습니다(2026-12-20). */
const sprDeadlines=t=>((t&&t.report&&t.report.deadlines)||[]).filter(x=>x&&!/정기\s*갱신/.test(String(x.event||'')));
const SPR_SRC={'자치 소식':'feed','언론':'press','업무 참고':'et','규정':'rule','스토리':'story'};
/* 2026-12-20 #11865 특별 보고·카카오톡 보고 출처 표시 실명화: 저장 자료 값(src: '자치 소식'·'업무 참고'·'스토리')은 그대로 두고 화면·문안 출력 때만 실제 출처 이름으로 바꿉니다. 메뉴·다른 탭 이름(자치 소식·업무 참고)은 그대로입니다. */
const SRC_LABEL={'자치 소식':'인스타그램','업무 참고':'에브리타임','스토리':'인스타그램 스토리'};
const srcLabel=s=>{const t=String(s??'');return SRC_LABEL[t]||t};
const sprRich=x=>E(x).replace(/&#60;(\/?)strong&#62;/g,'<$1strong>');
/* 2026-12-25 #14857 특별 보고 개요 — 신문 기사형(제목 head·첫 문장 lead·본문 body): t.overview(또는 report.overview)를 읽습니다.
   예전 문자열 overview는 body로 읽고, 이전 개요 prev_overview는 문자열 또는 {text, updated_at} 객체를 지원합니다.
   문장 나누기는 check_writing.py sents와 같은 규칙으로 날짜(12.10.)를 문장 경계로 보지 않습니다. */
const sprOvParts=t=>{if(!t)return null;let v=t.overview;if(v==null&&t.report&&typeof t.report==='object')v=t.report.overview;if(!v)return null;
 if(typeof v==='string'){const b=enrEnsure(String(v).trim());return b?{head:'',lead:'',body:b,updated_at:''}:null}
 const head=enrEnsure(String(v.head||'').trim()),lead=enrEnsure(String(v.lead||'').trim()),body=enrEnsure(String(v.body||'').trim());
 return (head||lead||body)?{head,lead,body,updated_at:String(v.updated_at||v.at||'').trim()}:null};
const sprOv=t=>{const p=sprOvParts(t);return p?[p.head,p.lead,p.body].filter(Boolean).join(' '):''};
const sprPrevOv=t=>{if(!t)return null;let v=t.prev_overview;if(v==null&&t.report&&typeof t.report==='object')v=t.report.prev_overview;if(!v)return null;let text='',at='';if(typeof v==='object'){text=String(v.text||'').trim();at=String(v.updated_at||v.at||'').trim()}else{text=String(v).trim()}if(!text)return null;const m=/^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})/.exec(at);return{text,updated_at:at,when:m?`${m[2]}.${m[3]}. ${m[4]}:${m[5]}`:at}};
const sprOvSents=s=>{const t=String(s||'').trim();if(!t)return [];const out=[];let st=0;for(let i=0;i<t.length;i++){const c=t[i],pv=i>0?t[i-1]:'',nx=i+1<t.length?t[i+1]:'';const bd=(c==='.'&&/[다음함임됨)\]]/.test(pv))||((c==='?'||c==='!')&&i>0);if(bd&&(nx===''||/\s/.test(nx))){out.push(t.slice(st,i+1).trim());st=i+1}}const tl=t.slice(st).trim();if(tl)out.push(tl);return out.filter(Boolean)};
const sprTag=x=>`<span class="spsrc">${E(x)}</span>`;
const sprDay=k=>{const d=dt(String(k).slice(0,10));return `${pad(d.getMonth()+1)}.${pad(d.getDate())}.(${W[d.getDay()]})`};
const sprDday=k=>{const a=today().split('-').map(Number),b=String(k).slice(0,10).split('-').map(Number),n=Math.round((Date.UTC(b[0],b[1]-1,b[2])-Date.UTC(a[0],a[1]-1,a[2]))/864e5);return n>0?'D-'+n:n===0?'D-DAY':'D+'+(-n)};
const sprJudge=t=>{const m=/^\[(이상 없음|확인 필요|기한 초과 의심)\]/.exec(String((t.verdict||{}).judgment||''));return m?m[1]:''};
/* 2026-12-20 C-4 '판단 / 근거' 표: report.conclusion은 {next, school} 객체이고, 옛 한 문장 문자열은 '→' 앞뒤로 자동 분리한다. */
const sprConcl=t=>{const R=(t&&t.report)||{},c=R.conclusion;if(c&&typeof c==='object')return{next:String(c.next||'').trim(),school:String(c.school||'').trim()};
 const s=String(c||'').trim();if(!s)return{next:'',school:''};const i=s.indexOf('→');if(i<0)return{next:s,school:''};
 return{next:s.slice(0,i).trim(),school:s.slice(i+1).trim().replace(/^학교는\s*/,'')}};
/* 날짜 딱지: 옅은 회색 바탕에 D-day 빨강 굵게 + 날짜·시각 + 일정 이름(따로 있던 다음 고비 상자 .spdue 는 없앰). */
const sprChips=t=>{const D=sprDeadlines(t).slice(0,3);if(!D.length)return '';
 return `<ol class="spdl">`+D.map(x=>`<li><span class="spdd">${sprDday(x.date)}</span><b class="spdt">${sprDay(x.date)}${x.time?' '+E(x.time):''}</b><span class="spev">${E(x.event||'')}</span></li>`).join('')+`</ol>`};
/* C-4 한 표: [판단] 앞으로·학교는 → [근거] 상황·여론·규정. 다섯 줄 모두 같은 이름 칸(48px)에 맞춘다. */
/* 핵심 3줄: 상황·여론·규정. 규정 줄에는 판정 딱지(노란 확인 필요 등)를, 각 줄 끝에는 출처 딱지를 붙입니다. */
/* 2026-12-20: 출처 글자와 '· 원문 ○건 ›'를 한 덩어리(.sprmeta·inline-block·nowrap)로 묶어 같은 줄에 붙이고, 줄이 넘칠 때는 출처째 함께 다음 줄로 내립니다. */
const sprMeta=(src,srf)=>(src||srf)?` <span class="sprmeta">${[src,srf].filter(Boolean).join(' ')}</span>`:'';
/* 2026-12-21 특별 보고 상세 4개 독립 펼침(#12664): 펼침 내용 유무 판정 도우미. */
const spDetOf=t=>(t&&t.report&&t.report.detail&&typeof t.report.detail==='object')?t.report.detail:{};
const spTimelineOf=t=>(spDetOf(t).timeline||[]).filter(x=>x&&(x.src||[]).some(sprSrcVis));
const spHasTl=t=>spTimelineOf(t).length>0||!!sprPrevOv(t);
const spHasRl=t=>{const D=spDetOf(t);return (D.ruleTable||[]).length>0||!!spRuleBoxes(t)};
const sprLines=t=>{const R=t.report||{},j=sprJudge(t),C=sprConcl(t),A=(R.todos||[]).slice(0,3);
 const row=(k,v)=>{if(!v||!v.text)return '';const jb=k==='규정'&&j?`<span class="jd ${JDK[j]||'jd-warn'}">${E(j)}</span> `:'';const src=sprTags(v),srf=sprStoryRefs(v);
  const jp=k==='상황'&&spHasTl(t)?` <button type="button" class="spjump" data-spjump="tl" aria-label="경과 펼침 열기">경과 ›</button>`:k==='규정'&&spHasRl(t)?` <button type="button" class="spjump" data-spjump="rl" aria-label="규정 펼침 열기">규정 ›</button>`:'';
  return `<div class="spr"><dt>${E(k)}</dt><dd>${jb}${E(enrEnsure(v.text))}${sprMeta(src,srf)}${jp}</dd></div>`};
 const nxt=C.next?`<div class="spr"><dt>앞으로</dt><dd><span class="spv">${sprRich(enrEnsure(C.next))}</span>${sprChips(t)}</dd></div>`:'';
 const sch=(C.school||A.length)?`<div class="spr"><dt>학교는</dt><dd>${C.school?`<span class="spv">${sprRich(enrEnsure(C.school))}</span>`:''}${A.length?`<ol class="sptl">`+A.map(x=>`<li>${E(enrEnsure(x))}</li>`).join('')+`</ol><p class="spfn">학교가 할 일은 검토 의견이며, 확인 결과에 따라 달라질 수 있음</p>`:''}</dd></div>`:'';
 const judge=(nxt||sch)?`<p class="spgrp">판단</p><dl class="sp3">${nxt}${sch}</dl>`:'';
 const ground=row('상황',R.situation)+row('여론',R.opinion)+row('규정',R.rule);
 return `<div class="spc4">${judge}${ground?`<p class="spgrp spgrp-b">근거</p><dl class="sp3">${ground}</dl>`:''}</div>`};
/* ── 2026-12-20 특별 보고 2단계 '자세히 보기' 개편 ──
   펼치면 ① 통합 경과(날짜순 한 줄 타임라인·줄 끝 출처 딱지·최근 핵심 사건 빨간 점)
   ② 규정 쟁점 표(쟁점·근거(조문)·현재 상태·판정) + 접힌 '규정 상세'(근거·소관·검토 의견)
   ③ 경우별 대응 카드 ④ 접힌 '참고 자료(원문·출처)' ⑤ 출처 딱지 범례 순서입니다.
   업무 참고 줄은 잠금 해제 상태(!LOCKED && STAFF)에서만 그립니다(자료는 staff_enc 안에만 있음). */
const SPR_LEG=['인스타그램','언론','에브리타임','규정','인스타그램 스토리'];
const sprUnlocked=()=>!LOCKED&&!!STAFF;
const sprSrcVis=s=>s!=='업무 참고'||sprUnlocked();
const sprTags=v=>{const L=(v.src||[]).filter(sprSrcVis);return L.length?sprTag(L.map(srcLabel).join('·')):''};
const sprTLD=x=>{const s=String(x.date||'');const d=/^\d{4}-\d{2}-\d{2}/.test(s)?s.slice(5,7)+'.'+s.slice(8,10)+'.':E(s);return d+(x.time?' '+E(x.time):'')};
const spRuleLead=x=>/^\s*\[(이상 없음|확인 필요|기한 초과 의심)\]/.test(String(x??'').trim());
/* 규정 상세(2026-12-20 #10581): 위 '규정 쟁점' 표(ruleTable)와 1:1 — 같은 수·순서·제목·판정.
   칸 맨 위 '쟁점 이름 + 판정 딱지'(spru-t) → 판단 이유 한두 줄(spru-r) → 조문 요지 조문별 한 줄 목록(spru-a: 12.5px --fs-meta) → 소관 한 줄.
   검토 의견(점선 '검토 의견' + 권장 대응·시급도, rjw)은 '확인 필요'·'기한 초과 의심' 칸에만 두고 '이상 없음' 칸은 생략합니다.
   옛 형식(보고자료 없음) 사안은 심층 분석 판정 항목(rjHtml)을 그대로 씁니다. */
const spRuleBoxes=t=>{const D=(t&&t.report&&t.report.detail)||{},RT=Array.isArray(D.ruleTable)?D.ruleTable:[],RD=Array.isArray(t.rule_detail)?t.rule_detail:[];
 if(!RT.length){let ri=0;const out=[];dpSec(t).forEach(s=>{const xs=[...(s.p||[]),...(s.li||[]),...(s.tl||[]).map(r=>Array.isArray(r)?String(r[1]||''):'')];xs.forEach(x=>{if(!spRuleLead(x))return;const d=RD[ri++];out.push(`<div class="spru"><p class="spru-t">${jd(x)}</p>${rjHtml(d)}</div>`)})});return out.join('')}
 return RT.map((r,i)=>{const d=RD[i];if(!d||typeof d!=='object')return '';const iss=d.issue||r.issue,j=d.judge||r.judge,need=j!=='이상 없음',arts=Array.isArray(d.articles)?d.articles:[];
  const rev=need?`<div class="rj-div"><span class="rj-h">검토 의견</span></div><p class="rj-s">확인 결과에 따라 달라질 수 있음</p><dl class="rj rj-o">${d.response?`<div><dt>권장 대응</dt><dd>${E(d.response)}</dd></div>`:''}${d.urgency?`<div><dt>시급도</dt><dd><span class="urg ${RJ_UC[d.urgency]||''}">${E(d.urgency)}</span>${d.urgency_reason?` — ${E(d.urgency_reason)}`:''}</dd></div>`:''}</dl>`:'';
  return `<div class="spru"><p class="spru-t"><b class="spru-i">${E(iss)}</b><span class="jd ${JDK[j]||'jd-warn'}">${E(j)}</span></p>`+
   (d.reason?`<p class="spru-r">${E(d.reason)}</p>`:'')+
   `<div class="rjw"><dl class="rj rj-t"><div><dt>조문 요지</dt><dd><ul class="spru-a">${arts.map(x=>`<li>${E(enrRuleNote(x))}</li>`).join('')}</ul></dd></div><div><dt>소관</dt><dd>${E(d.owner||'')}</dd></div></dl>${rev}</div></div>`}).join('')};
/* 참고 자료(원문·출처): 위 칸(1단계·통합 경과·규정 쟁점 표·경우별 대응)에 없는 정보만. 심층 분석에서 규정 판단 항목(→ 규정 상세)과
   옛 '주요 경과'(→ 통합 경과)를 뺀 나머지이고, 판정 라벨 항목만 든 절은 걸러져 참고 자료에 그리지 않는다. */
/* 2026-12-20 참고 자료(원문·출처) 양식 통일(#10471): 소제목은 위 칸 소제목(.spv2-h: 고딕 14px·굵게·왼쪽 막대·번호 없음),
   본문·목록은 15px·행간 1.55, 글머리 목록은 '학교가 할 일'(.sptl)과 같은 남색 동그라미 번호,
   근거·출처는 출처 딱지(.spsrc) + 매체 (날짜)(회색) + 제목을 한 줄 14px 촘촘한 목록(.sprl)으로 그린다. */
const sprRefKind=u=>/rule\.dankook\.ac\.kr/.test(String(u))?'규정':/instagram\.com/.test(String(u))?'자치 소식':'언론';
const sprRefTitle=s=>{const x=String(s||'').replace(/^\s*\d+\s*[.)]\s*/,'').trim();return x==='관련 근거 및 자료 출처'?'근거·출처':x};
const sprRefRow=l=>{const s=String(l[0]||'').trim(),u=String(l[1]||''),k=sprRefKind(u);
 let lead='',title=s;
 const dm=s.match(/^(.+?)\s*(\(\d{1,2}\.\d{1,2}\.\))($|\s+)(.*)$/);
 if(dm){lead=dm[1]+' '+dm[2];title=dm[4]||'';}
 else if(k==='규정'){const rm=s.match(/^(.+?)\s*(\(제[^)]*\))$/);if(rm){lead=rm[1];title=rm[2];}}
 else{const om=s.match(/^(R\.I\.P\s*Korea|[^\s]+)\s+(.+)$/);if(om){lead=om[1];title=om[2];}}
 return `<li><a href="${prSafe(u)}" target="_blank" rel="noopener">${sprTag(srcLabel(k))}<span class="spref-x">${lead?`<span class="spref-m">${E(lead)}</span> `:''}${title?`<span class="spref-t">${E(title)}</span>`:''}</span></a></li>`;
};
const sprRefList=L=>`<ul class="sprl">${L.map(sprRefRow).join('')}</ul>`;
const dpInnerRaw=t=>{const note=String((t.deep&&t.deep.note)||'').trim(),S=dpSec(t).map(s=>({t:s.t,p:(s.p||[]).filter(x=>!spRuleLead(x)),li:(s.li||[]).filter(x=>!spRuleLead(x)),tl:(s.tl||[]).filter(r=>!(Array.isArray(r)&&spRuleLead(r[1]))),link:s.link})).filter(s=>s.t!=='주요 경과'&&((s.p&&s.p.length)||(s.li&&s.li.length)||(s.tl&&s.tl.length)||(s.link&&s.link.length)));
 if(!S.length)return '';
 let noteDone=false;
 return S.map(s=>{const tt=sprRefTitle(s.t),pn=(tt==='기구별 선언 요지'&&note&&!noteDone)?(noteDone=true,`<p class="dpn">${E(note)}</p>`):'';
  return `<div class="dps"><h4 class="spv2-h">${E(tt)}</h4>`+
  (s.p||[]).map(x=>`<p>${jd(x)}</p>`).join('')+
  (s.li&&s.li.length?`<ol class="sptl">${s.li.map(x=>`<li>${jd(x)}</li>`).join('')}</ol>`:'')+
  (s.tl&&s.tl.length?`<table><tbody>${s.tl.map(r=>`<tr><td>${E(r[0])}</td><td>${jd(r[1])}</td></tr>`).join('')}</tbody></table>`:'')+
  (s.link&&s.link.length?sprRefList(s.link):'')+pn+`</div>`}).join('')+(note&&!noteDone?`<p class="dpn">${E(note)}</p>`:'')};
/* 2026-12-21 특별 보고 상세 4개 독립 펼침(#12664): 바깥 통합 details.dp.spd('자세히 보기' 통합 펼침)를 없애고
   ① 경과(.spx-tl) ② 규정(.spx-rl) ③ 경우별 대응(.spx-br) ④ 참고 자료(원문·출처)(.spx-ref) 네 형제 펼침을 나란히 둔다.
   처음에는 모두 닫힘, 내용이 없는 펼침은 그리지 않는다. 규정 상세(spRuleBoxes)는 표 바로 아래 펼친 채로 둔다(이중 펼침 없음).
   summary 문구는 data-lbl(닫힘)/data-lbl-open(열림)으로 syncDetails가 바꾼다. */
const spDetail=t=>{const R=t.report||{},D=(R.detail&&typeof R.detail==='object')?R.detail:{},L=[...(t.L||[])].sort((a,b)=>(b.likes||0)-(a.likes||0));
 const df=(p,k)=>p.prev&&p.prev[k]!=null&&p[k]!=null&&p[k]!=p.prev[k]?` (${p[k]>p.prev[k]?'+':''}${p[k]-p.prev[k]})`:'';
 const TL=spTimelineOf(t);
 const tl=TL.length?`<ol class="sptl2">`+TL.map(x=>`<li class="sptl-i${x.hot?' hot':''}"><span class="sptl-d">${sprTLD(x)}</span><span class="sptl-x">${jd(enrEnsure(x.text))}${sprMeta(sprTags(x),sprStoryRefs(x))}</span></li>`).join('')+`</ol>`:'';
 const RT=(D.ruleTable||[]);
 const rt=RT.length?`<div class="sprtw"><table class="sprt2"><thead><tr><th>쟁점</th><th>근거(조문)</th><th>현재 상태</th><th>판정</th></tr></thead><tbody>`+RT.map(r=>`<tr><th scope="row" data-c="쟁점">${E(r.issue)}</th><td data-c="근거(조문)" class="sp-b">${E(r.basis)}</td><td data-c="현재 상태">${E(r.status)}</td><td data-c="판정"><span class="jd ${JDK[r.judge]||'jd-warn'}">${E(r.judge)}</span></td></tr>`).join('')+`</tbody></table></div>`+(enrRuleRef(t)?`<p class="spfn">${E(enrRuleRef(t))}</p>`:''):'';
 const rb=spRuleBoxes(t);
 const rlIn=(rt||rb)?(rt+(rb?`<div class="spruw">${rb}</div>`:'')):'';
 const BR=(D.branches||[]);
 const br=BR.length?`<div class="spbr">`+BR.map((b,i)=>`<article class="spbc"><p class="spbc-c"><span class="spbc-n" aria-hidden="true">${i+1}</span>${E(b.cond)}</p><p class="spbc-t"><span class="spbc-a" aria-hidden="true">→</span>${E(enrEnsure(b.then))}${sprTags(b)?' '+sprTags(b):''}</p>${b.act?`<p class="spbc-x"><b>대응</b>${E(enrEnsure(b.act))}</p>`:''}</article>`).join('')+`</div><p class="spfn">경우별 대응은 검토 의견이며, 확인 결과에 따라 달라질 수 있음</p>`:'';
 const din=dpInnerRaw(t);
 const sg=L.length?`<div class="sg ${L.length==1?'one':''}">`+L.map(p=>`<article><h3>${E(p.title)}</h3><p class="sgm">${E(org(p))} · ${fd(p.at)} · 좋아요 ${num(p.likes??0)}${df(p,'likes')} · 댓글 ${num(p.comments??0)}${df(p,'comments')}</p><p>${jd(p.sum)}</p><div class="go2"><button class="b" data-id="${E(p.id)}">자세히</button><a class="b" href="${ig(p)}" target="_blank" rel="noopener">인스타그램 원문</a></div></article>`).join('')+'</div>':'';
 const sgl=/시국선언|선언문/.test((t.short||'')+(t.title||''))?'개별 선언문':'개별 게시물';
 const raw=(din?`<div class="spdi">${din}</div>`:'')+(sg?`<div class="spdlg"><h4 class="spv2-h">${sgl} ${L.length}건</h4>${sg}</div>`:'')+prBlock(t.PL)+(t.legal?legalBox(t.legal):'');
 const pv=sprPrevOv(t),pvl=pv?`이전 개요${pv.when?`(${pv.when})`:''}`:'';
 const pvd=pv?`<details class="dp spovd"><summary data-lbl="${E(pvl)}" data-lbl-open="${E(pvl)} 접기">${E(pvl)}</summary><div class="dpb"><p class="spovp-t">${E(pv.text)}</p></div></details>`:'';
 const legend=`<p class="spleg">출처는 문장 끝 회색 글자</p>`;
 const need=spRuleItems(t).length;
 const tlSum=`경과${TL.length?' '+TL.length+'건':''}`,rlSum=need?`규정 · 확인 필요 ${need}건`:'규정',brSum=`경우별 대응 ${BR.length}가지`;
 const tlD=(pvd||tl)?`<details class="dp spx-i spx-tl"><summary data-lbl="${E(tlSum)}" data-lbl-open="경과 접기">${E(tlSum)}</summary><div class="dpb">${pvd}${tl}${tl?legend:''}</div></details>`:'';
 const rlD=rlIn?`<details class="dp spx-i spx-rl"><summary data-lbl="${E(rlSum)}" data-lbl-open="규정 접기">${E(rlSum)}</summary><div class="dpb">${rlIn}</div></details>`:'';
 const brD=br?`<details class="dp spx-i spx-br"><summary data-lbl="${E(brSum)}" data-lbl-open="경우별 대응 접기">${E(brSum)}</summary><div class="dpb">${br}</div></details>`:'';
 const refD=raw?`<details class="dp spx-i spx-ref"><summary data-lbl="참고 자료(원문·출처)" data-lbl-open="참고 자료(원문·출처) 접기">참고 자료(원문·출처)</summary><div class="dpb">${raw}</div></details>`:'';
 if(!tlD&&!rlD&&!brD&&!refD)return '';
 return `<div class="spx">${tlD}${rlD}${brD}${refD}</div>`};
/* 특별 보고 중 [확인 필요]·[기한 초과 의심] 판정 항목이 있는 사안 수(첫 화면 상단 표시) */
const spRuleNeedN=()=>T_.filter(t=>spRuleItems(t).length>0).length;
/* 2026-12-19 15:49 특별 보고 따라오는 제목줄(S2): 헤더/메뉴 높이를 --sticky-top으로 두고, 사안 제목(h2)이 헤더 아래로 지나가면 각 사안 안에서 sticky 제목줄을 보여 줍니다. */
let stRaf=0,stGoT=0,spStickyRO=null;
const spHeadH=()=>{const hd=document.querySelector('header');return hd?Math.round(hd.getBoundingClientRect().height):0};
const spSticky=()=>{stRaf=0;const H=pcTopSync();const v=$('#v-special');if(!v||v.hidden)return;document.documentElement.style.setProperty('--sticky-top',H+'px');
 v.querySelectorAll('.tp').forEach(sec=>{const h=sec.querySelector('h2'),bar=sec.querySelector('.tps');if(!h||!bar)return;const r=h.getBoundingClientRect();bar.classList.toggle('on',r.bottom<=H+1&&sec.getBoundingClientRect().bottom>H)});
};
const spGoTop=sec=>{if(!sec)return;const go=()=>{const y=Math.max(0,sec.getBoundingClientRect().top+(window.scrollY||0)-spHeadH()-8);try{window.scrollTo({top:y,behavior:swReduce()?'auto':'smooth'})}catch{window.scrollTo(0,y)}};
 go();clearTimeout(stGoT);stGoT=setTimeout(()=>{const d=sec.getBoundingClientRect().top-spHeadH()-8;if(d<-2)window.scrollTo(0,Math.max(0,(window.scrollY||0)+d));spSticky()},520);
};
addEventListener('scroll',()=>{if(!stRaf)stRaf=requestAnimationFrame(spSticky)},{passive:true});
addEventListener('resize',()=>{if(!stRaf)stRaf=requestAnimationFrame(spSticky)});
/* 2026-12-21 특별 보고 상세 펼침으로 이동: 해당 펼침을 열고 따라오는 제목줄(머리말 높이 + 사안 제목줄 높이)만큼 위를 띄워 부드럽게 스크롤합니다. */
let spJumpT=0;
const spReveal=(sec,sel)=>{if(!sec)return;const d=sec.querySelector(sel);if(!d)return;if(!d.open)d.open=true;
 const offNow=()=>spHeadH()+(()=>{const bar=sec.querySelector('.tps-b');return bar?Math.round(bar.getBoundingClientRect().height):0})()+8;
 const go=()=>{const y=Math.max(0,d.getBoundingClientRect().top+(window.scrollY||0)-offNow());try{window.scrollTo({top:y,behavior:swReduce()?'auto':'smooth'})}catch{window.scrollTo(0,y)}};
 go();clearTimeout(spJumpT);spJumpT=setTimeout(()=>{const dy=d.getBoundingClientRect().top-offNow();if(dy<-2)window.scrollTo(0,Math.max(0,(window.scrollY||0)+dy));spSticky()},520);
};
/* 인쇄 화면(@media print)에서는 네 펼침(과 이전 개요)을 모두 펼쳐서 찍히게 합니다 — 인쇄 매체 전환·beforeprint 모두 처리. */
let spPrintPrev=null;
const spPrintAll=on=>{const ds=document.querySelectorAll('#v-special .spx details');if(on){if(spPrintPrev===null){spPrintPrev=[...ds].map(x=>x.open);ds.forEach(x=>{x.open=true})}}else if(spPrintPrev!==null){ds.forEach((x,i)=>{if(i<spPrintPrev.length)x.open=!!spPrintPrev[i]});spPrintPrev=null;spSticky()}};
try{const pm=matchMedia('print');if(pm.addEventListener)pm.addEventListener('change',()=>spPrintAll(pm.matches));else if(pm.addListener)pm.addListener(()=>spPrintAll(pm.matches))}catch(e){}
addEventListener('beforeprint',()=>spPrintAll(true));
addEventListener('afterprint',()=>spPrintAll(false));
/* ── 2026-12-21 PC 1200px 이상 3단(목차|본문|요약): sticky 높이(--pc-top = 머리말 높이+12px)·목차 현재 사안 표시(IntersectionObserver) ── */
const pcTopSync=()=>{const H=spHeadH();document.documentElement.style.setProperty('--pc-top',(H+12)+'px');return H};
const pcMq=matchMedia('(min-width:1200px)');
let pcObs=null,pcObsV=null,pcVis=new Set(),pcTRaf=0;
const pcTocItems=v=>v?[...v.querySelectorAll('.pc-toc [data-pc-go]')]:[];
const pcEl=(v,id)=>{if(!v||!id)return null;const el=document.getElementById(id);return el&&v.contains(el)?el:null};
const pcSetActive=(items,id)=>{items.forEach(b=>{const on=b.dataset.pcGo===id;b.classList.toggle('on',on);if(on)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})};
const pcGeoPick=(v,items)=>{const H=spHeadH()+18;let cur=items[0]?items[0].dataset.pcGo:'';for(const b of items){const el=pcEl(v,b.dataset.pcGo);if(!el)continue;const r=el.getBoundingClientRect();if(r.top<=H)cur=b.dataset.pcGo;else break}return cur};
const pcVisPick=(v,items)=>{const H=spHeadH()+18;let best='',bt=-1e9,first='';for(const b of items){if(!pcVis.has(b.dataset.pcGo))continue;if(!first)first=b.dataset.pcGo;const el=pcEl(v,b.dataset.pcGo);if(!el)continue;const t=el.getBoundingClientRect().top;if(t<=H&&t>bt){bt=t;best=b.dataset.pcGo}}return best||first};
const pcTick=()=>{pcTRaf=0;const v=pcObsV||$('#v-special.pc3,#v-press.pc3,#v-everytime.pc3');if(!v||v.hidden||!pcMq.matches)return;const items=pcTocItems(v);if(!items.length)return;const de=document.documentElement;let id;if(de.scrollHeight-(window.scrollY+innerHeight)<2)id=items[items.length-1].dataset.pcGo;else if(pcObsV===v&&pcVis.size)id=pcVisPick(v,items)||pcGeoPick(v,items);else id=pcGeoPick(v,items);pcSetActive(items,id)};
const pcObserve=v=>{if(pcObs){pcObs.disconnect();pcObs=null}pcObsV=v||null;pcVis=new Set();if(!v||!pcMq.matches)return;const items=pcTocItems(v);if(!items.length)return;if('IntersectionObserver' in window){const H=spHeadH();pcObs=new IntersectionObserver(es=>{if(pcObsV!==v)return;es.forEach(e=>{if(e.isIntersecting)pcVis.add(e.target.id);else pcVis.delete(e.target.id)});pcTick()},{rootMargin:`-${H}px 0px -55% 0px`,threshold:0});items.forEach(b=>{const el=pcEl(v,b.dataset.pcGo);if(el)pcObs.observe(el)})}pcTick()};
addEventListener('scroll',()=>{if(!pcTRaf)pcTRaf=requestAnimationFrame(pcTick)},{passive:true});
if(pcMq.addEventListener)pcMq.addEventListener('change',()=>{pcTopSync();const v=pcObsV||$('#v-special.pc3,#v-press.pc3,#v-everytime.pc3');if(pcMq.matches){if(v&&!v.hidden)pcObserve(v)}else if(pcObs){pcObs.disconnect();pcObs=null;pcVis=new Set()}});
/* 특별 보고 요약 칸: ① 다음 고비(앞으로 줄의 D-날짜 일정, 지난 일정 제외, 날짜순 최대 5개) ② 규정 확인 필요(근거의 규정 줄에 '확인 필요' 딱지가 붙은 사안만). 자료가 없으면 그 상자를 그리지 않는다. */
const spSumHtml=()=>{const tk=today(),dues=[],rules=[];
 T_.forEach((t,i)=>{sprDeadlines(t).forEach(x=>{const d=String((x&&x.date)||'').slice(0,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(d)||d<tk)return;dues.push({date:d,time:String((x&&x.time)||'').trim(),event:String((x&&x.event)||'').trim()})});
  if(sprJudge(t)!=='확인 필요')return;const R=t.report||{},tx=String((R.rule&&R.rule.text)||'').trim();if(!tx)return;rules.push({no:i+1,name:t.short||t.title,text:tx,key:spAnchor(t)})});
 dues.sort((a,b)=>(a.date+' '+(a.time||'99:99')).localeCompare(b.date+' '+(b.time||'99:99')));
 const D=dues.slice(0,5);let out='';
 if(D.length)out+=`<section class="pc-sec"><p class="pc-h">다음 고비</p><ul class="pc-dl">`+D.map(x=>{const dd=sprDday(x.date);return `<li class="pc-dl-i"><span class="pc-dd${dd==='D-DAY'?' pc-dday':''}">${E(dd)}</span><span class="pc-dl-x"><b class="pc-dl-d">${E(sprDay(x.date)+(x.time?' '+x.time:''))}</b><span class="pc-dl-e">${E(x.event)}</span></span></li>`}).join('')+`</ul></section>`;
 if(rules.length)out+=`<section class="pc-sec"><p class="pc-h">규정 확인 필요</p><ul class="pc-rl">`+rules.map(r=>`<li class="pc-rl-i"><button type="button" class="pc-rl-b" data-sp-rule="${E(r.key)}" aria-label="사안 ${r.no}. ${E(r.name)} 규정 펼침 열기"><b class="pc-rl-n">사안 ${r.no}. ${E(r.name)}</b><p class="pc-rl-t">${E(r.text)}</p></button></li>`).join('')+`</ul></section>`;
 return `<div class="pc-sum" aria-label="특별 보고 요약">${out}${enrRefHtml()}</div>`;
};
function special(){
 if(soon()||(cheoC()&&!T_.length&&!LOCKED)){const v=$('#v-special'),s=$('#sp');if(s){s.hidden=true;s.innerHTML=''}v.innerHTML=tabHead('special','특별 보고')+`<p class="soon">${soonMsg()}</p>`;v.classList.remove('pc3');return}
 const v=$('#v-special'),s=$('#sp');s.hidden=!T_.length;if(!T_.length){v.innerHTML='';v.classList.remove('pc3');if(!v.hidden)pcObserve(v);return}
 s.innerHTML=`<span>특별 보고 ${T_.length}건</span><span class="spl3">${T_.slice(0,3).map((t,i)=>`<b><span class="spn">${i+1}.</span>${E(t.short||t.title)}<i class="${spStat(t)=='변동 없음'?'':'on'}">${spStatLabel(t)}</i></b>`).join('')}</span>${ar(R_)}`;
 const rc=spRuleNeedN();
 const cards=T_.map((t,i)=>{const sn=NEW.special.has(spKey(t)),snid=sn?` data-nid="${E(NBK.special(spKey(t)))}"`:'',R=t.report||{},tr=sprTrend(t);
  const ovp=sprOvParts(t);
  const band=`<div class="tpband"><span class="tplab">사안 ${i+1}</span><h2 class="tpht">${E(t.title)}</h2>${(!ovp&&R.background)?`<p class="spbg">배경: ${E(R.background)}</p>`:''}</div>`;
  const ovb=ovp?`<div class="spov"><span class="spov-k">개요</span>${ovp.head?`<p class="spov-h">${E(ovp.head)}</p>`:''}${ovp.lead?`<p class="spov-l">${E(ovp.lead)}</p>`:''}${ovp.body?`<p class="spov-p">${E(ovp.body)}</p>`:''}</div>`:'';
  const badges=`<div class="sphd"${snid}><p class="k"><span class="spno">사안 ${i+1}</span>${sn?NEWB:''}${stgBadgeHtml(t.level,'정기 갱신 때마다 확인',t.stage_reason)}${stgDefHtml(t.level)}${t.joint?'<span class="spjoint">양 캠퍼스 공동</span>':''}${t.kind?`<span class="spkind">${E(t.kind)}</span>`:''}${tr?`<span class="sptrend ${E(R.trend||'')}">${E(tr)}</span>`:''}${spBadge(t)}</p>${R.change?`<p class="spchg" title="${E(t.change_detail||'')}">전일 대비: ${E(R.change)}</p>`:''}</div>`;
  return `<section class="tp" id="${spAnchor(t)}"${snid}><div class="tps"><button type="button" class="tps-b" aria-label="사안 ${i+1} 맨 위로"><span class="tps-n">사안 ${i+1}</span><span class="tps-t">${E(t.title)}</span></button></div>${band}<div class="tpbody">${badges}${ovb}${sprLines(t)}${spDetail(t)}</div></section>`}).join('');
 const toc=`<nav class="pc-toc" aria-label="특별 보고 사안 목차"><p class="pc-h">목차</p><ol class="pc-toc-list">`+T_.map((t,i)=>`<li><button type="button" class="pc-toc-a" data-pc-go="${E(spAnchor(t))}"><span class="pc-toc-top"><span class="pc-toc-n">사안 ${i+1}</span><span class="lv ${sev(t.level)}">${E(t.level||'평시')}</span></span><span class="pc-toc-t">${E(t.title)}</span></button></li>`).join('')+`</ol></nav>`;
 v.innerHTML=tabHead('special','특별 보고',`<span class="sp-act">${arBtn('special')}${spKkBtn}</span>`)+`<p class="pc-mlabel">사안 ${T_.length}건</p>`+`<div class="pc3w">`+toc+`<div class="pc-main">`+cards+$('#crit').innerHTML+`</div>`+spSumHtml()+`</div>`;
 v.classList.add('pc3');
 v.querySelector('#sp-kk').onclick=()=>{gcEvent(GC_EVENTS.kakao);copy(spKakao(),'카카오톡 보고를 복사했습니다 — 카톡 대화창에 붙여 넣으세요',2000)};
 v.querySelectorAll('.tp .tps-b').forEach(b=>{b.onclick=()=>{const sec=b.closest('.tp');if(sec)spGoTop(sec)}});
 v.querySelectorAll('.pc-toc [data-pc-go]').forEach(b=>{b.onclick=()=>{const sec=pcEl(v,b.dataset.pcGo);if(!sec)return;pcSetActive(pcTocItems(v),b.dataset.pcGo);spGoTop(sec)}});
 v.querySelectorAll('.tp .spjump').forEach(b=>{b.onclick=()=>{const sec=b.closest('.tp');if(!sec)return;spReveal(sec,b.dataset.spjump==='tl'?'.spx-tl':'.spx-rl')}});
 v.querySelectorAll('.pc-sum [data-sp-rule]').forEach(b=>{b.onclick=()=>{const sec=pcEl(v,b.dataset.spRule);if(!sec)return;spReveal(sec,'.spx-rl')}});
 v.querySelectorAll('.tp .sprmore').forEach(b=>{b.onclick=()=>{const n=b.nextElementSibling;if(!n)return;const hid=n.hidden;n.hidden=!hid;b.setAttribute('aria-expanded',String(hid));b.textContent=hid?'· 원문 접기 ‹':`· 원문 ${b.dataset.n}건 ›`}});
 if(window.ResizeObserver&&!spStickyRO){const hd=document.querySelector('header');if(hd){spStickyRO=new ResizeObserver(()=>{if(!stRaf)stRaf=requestAnimationFrame(spSticky)});spStickyRO.observe(hd)}}
 pcTopSync();spSticky();
 if(!v.hidden)pcObserve(v);
 observeNew();
}
/* 업무용 잠금: data.js의 staff_enc({kdf:"argon2id",s,iv,ct}, base64)를 비밀번호로만 풉니다(Argon2id 64MiB·3회·병렬1 → AES-GCM 256bit). 키 유도는 app.js에 번들한 hash-wasm argon2id를 씁니다(외부 CDN 없음). 특별 보고·업무 참고·게시물 회칙 확인 표시·카카오톡 보고 재료를 하나의 페이로드로 잠급니다(2026-12-20). */
const ETK='dku.et.unlocked.v1',ETK_P='dku.et.unlocked.v1.',ETP='dku.et.pw.v1',ET_KDF='argon2id',ET_MEM=65536,ET_TIME=3,ET_PAR=1,ET_HLEN=32;
let ET_SRC='단국대학교 죽전캠퍼스 에브리타임 자유게시판·HOT 게시글';
let ENC=null,STAFF=null,LOCKED=true,STAFF_PENDING='',ET_RAWKEY=null,FP_SUP=null;
let ENC_URL='',ENC_LOAD=null,ENC_ERR=false;
const ENC_BY={},ENC_LOAD_BY={},ENC_ERR_BY={},ET_WARM_BY={};
const PBASE=new Map(),RULE_K=['rule_short','rule_point','rule_detail','rule_dup_of'];
const etB=s=>{const b=atob(String(s)),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a};
const etFp=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0).toString(36)+'-'+s.length};
/* 2026-12-25(#14506): 세션 저장을 캠퍼스별 키(dku.et.unlocked.v1.jukjeon / .cheonan)로 분리합니다. 옛 키(dku.et.unlocked.v1)는 죽전 키로 옮깁니다. */
const etSKey=c=>ETK_P+(c||CAMPUS);
try{const _old=sessionStorage.getItem(ETK);if(_old){if(!sessionStorage.getItem(etSKey('jukjeon')))sessionStorage.setItem(etSKey('jukjeon'),_old);sessionStorage.removeItem(ETK)}}catch(e){}
const etSaved=(c)=>{const cc=c||CAMPUS,E=ENC_BY[cc]||ENC;if(!E)return null;try{const r=JSON.parse(sessionStorage.getItem(etSKey(cc))||'null');return r&&r.fp==etFp(E.ct)&&r.d?r.d:null}catch{return null}};
const etSave=(d,c)=>{const cc=c||CAMPUS,E=ENC_BY[cc]||ENC;if(!E)return;try{sessionStorage.setItem(etSKey(cc),JSON.stringify({fp:etFp(E.ct),d}))}catch{}};
const etClear=()=>{try{for(const c of ['jukjeon','cheonan'])sessionStorage.removeItem(etSKey(c));sessionStorage.removeItem(ETK)}catch{}};
/* '이 기기에서 기억하기'는 웹 주소(github.io)에서만 켭니다. 피클 미니앱은 localStorage가 서버 공유 저장값으로 동기화되어 비밀번호가 그대로 노출될 수 있으므로, 미니앱에서는 체크박스를 숨기고 읽기·쓰기를 모두 막습니다. */
const ET_CAN_KEEP=location.host.endsWith('github.io');
const etPwGet=()=>{if(!ET_CAN_KEEP)return '';try{return localStorage.getItem(ETP)||''}catch{return ''}};
const etPwSet=v=>{if(!ET_CAN_KEEP)return;try{v?localStorage.setItem(ETP,v):localStorage.removeItem(ETP)}catch{}};
const etCan=()=>!!(globalThis.crypto&&crypto.subtle&&crypto.subtle.importKey&&crypto.subtle.decrypt&&globalThis.hashwasm&&typeof hashwasm.argon2id==='function');
const etKdfOK=()=>!!ENC&&ENC.kdf===ET_KDF;
/* 2026-12-25 2차 최적화: 암호문은 data.js 안이 아니라 캠퍼스별 별도 파일(staff-{campus}.enc.json)에 둡니다. 잠금 해제를 시도할 때만 불러옵니다(공개 첫 화면 방문자는 요청 0건).
   웹(GitHub Pages)은 fetch(staff-{campus}.enc.json?v=<data.js 쿼리 버전>), 미니앱은 json 파일을 싣지 못하므로(허용 확장자 아님) 같은 이름의 staff-{campus}.enc.js(window.STAFF_ENC)를 script로 불러옵니다.
   2026-12-25(#14506): 두 캠퍼스 암호문은 같은 비밀번호·같은 Argon2id salt·파라미터, 파일별 별도 iv라 키를 한 번만 파생해 둘 다 풉니다. */
const encVer=()=>{const v=dataVer();return v?'?v='+v:''};
const encLoadJs=u=>new Promise((res,rej)=>{try{const s=document.createElement('script');s.src=String(u).replace(/\.json(\?.*)?$/,'.js');s.onload=()=>res(window.STAFF_ENC||null);s.onerror=()=>rej(new Error('script'));document.head.appendChild(s)}catch(e){rej(e)}});
const encUrlOf=c=>{const B=DATA_BY[c];let u=(B&&typeof B.staff_enc_url==='string'&&B.staff_enc_url)?B.staff_enc_url:(c==='cheonan'?'staff-cheonan.enc.json':'staff-jukjeon.enc.json');return u+(u.indexOf('?')<0?encVer():'')};
function encLoad(c){
 const cc=c||CAMPUS;
 if(ENC_BY[cc]){if(cc===CAMPUS)ENC=ENC_BY[cc];return Promise.resolve(ENC_BY[cc])}
 if(ENC_LOAD_BY[cc])return ENC_LOAD_BY[cc];
 const url=(cc===CAMPUS&&ENC_URL)?ENC_URL:encUrlOf(cc);
 ENC_ERR_BY[cc]=false;
 const P=(async()=>{try{const r=await fetch(url);if(!r.ok)throw new Error('HTTP '+r.status);const j=await r.json();if(j&&j.ct){ENC_BY[cc]=j;if(cc===CAMPUS)ENC=j;return j}}catch(e){}try{const j=await encLoadJs(url);if(j&&j.ct){ENC_BY[cc]=j;if(cc===CAMPUS)ENC=j;return j}}catch(e){}ENC_ERR_BY[cc]=true;if(cc===CAMPUS)ENC_ERR=true;ENC_LOAD_BY[cc]=null;return null})();
 ENC_LOAD_BY[cc]=P;if(cc===CAMPUS)ENC_LOAD=P;
 return P;
}
const staffNorm=p=>{if(!p||typeof p!=='object')return p;if(p.everytime)admEt(p.everytime);if(p.special)admSp(p);return p};
const otherCamp=c=>c==='cheonan'?'jukjeon':'cheonan';
/* Argon2id 키(raw 32바이트) 파생은 비밀번호당 한 번만 — 두 캠퍼스 암호문은 같은 salt라 같은 키로 풀고 파일별 iv로만 다르게 복호화합니다. */
async function etDerive(pw){
 if(typeof hashwasm==='undefined'||typeof hashwasm.argon2id!=='function'){const e=new Error('암호화 도구를 불러오지 못했습니다');e.code='ET_LIB';throw e}
 const key=await hashwasm.argon2id({password:new TextEncoder().encode(pw),salt:etB(ENC.s),parallelism:ET_PAR,iterations:ET_TIME,memorySize:ET_MEM,hashLength:ET_HLEN,outputType:'binary'});
 return key instanceof Uint8Array?key:new Uint8Array(key);
}
/* 2026-12-25 3차 최적화: 암호화 전 gzip 압축한 암호문(z:"gzip")은 AES-GCM 복호화 뒤 DecompressionStream('gzip')으로 풉니다.
   z가 없는 이전 암호문은 그대로 JSON으로 읽습니다. */
const etPlainOf=async(enc,u8)=>{let b=u8;if(enc&&enc.z==='gzip'){if(typeof DecompressionStream==='undefined')throw new Error('압축 해제를 지원하지 않습니다');const ds=new DecompressionStream('gzip');const ab=await new Response(new Blob([b]).stream().pipeThrough(ds)).arrayBuffer();b=new Uint8Array(ab)}return JSON.parse(new TextDecoder().decode(b))};
async function etDecKey(enc,key){
 const k=await crypto.subtle.importKey('raw',key,{name:'AES-GCM'},false,['decrypt']);
 const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:etB(enc.iv),tagLength:128},k,etB(enc.ct));
 return staffNorm(await etPlainOf(enc,new Uint8Array(pt)));
}
async function etOpen(pw){
 ET_RAWKEY=null;
 if(!ENC)throw new Error('암호문 없음');
 if(!etKdfOK()){const e=new Error('지원하지 않는 암호화 형식');e.code='ET_KDF';throw e}
 const key=await etDerive(pw);
 const data=await etDecKey(ENC,key);
 ET_RAWKEY=key;
 return data;
}
/* 한 번 잠금을 풀면 다른 캠퍼스 자료도 화면이 그려진 뒤 백그라운드에서 받아 같은 키로 풀어 캐시(UNLOCKED_BY)하고 세션에 저장합니다.
   공개 방문자(LOCKED)는 이 함수를 부르지 않으므로 다른 캠퍼스 업무용 자료를 요청하지 않습니다(요청 0건). */
function etWarmCampus(c){
 if(!ET_RAWKEY||!ENC)return Promise.resolve(null);
 if(UNLOCKED_BY[c])return Promise.resolve(UNLOCKED_BY[c]);
 if(ET_WARM_BY[c])return ET_WARM_BY[c];
 ET_WARM_BY[c]=(async()=>{try{const enc=await encLoad(c);if(!enc||!ET_RAWKEY||!ENC||enc.s!==ENC.s)return null;const d=await etDecKey(enc,ET_RAWKEY);UNLOCKED_BY[c]=d;etSave(d,c);return d}catch(e){return null}finally{delete ET_WARM_BY[c]}})();
 return ET_WARM_BY[c];
}
const etWarmOther=()=>etWarmCampus(otherCamp(CAMPUS));
async function etOtherReady(c){
 if(UNLOCKED_BY[c])return UNLOCKED_BY[c];
 if(ET_WARM_BY[c]){try{await ET_WARM_BY[c]}catch(e){}if(UNLOCKED_BY[c])return UNLOCKED_BY[c]}
 const sd=etSaved(c);if(sd){UNLOCKED_BY[c]=sd;return sd}
 if(ET_RAWKEY)return await etWarmCampus(c);
 return null;
}
/* 잠금을 풀면 페이로드의 특별 보고·업무 참고·게시물 회칙 확인 표시를 화면 자료에 합칩니다. 잠그면 이 함수들이 넣은 것을 모두 지웁니다. */
function applyStaff(S){
 if(!S||typeof S!=='object')return;
 STAFF=S;
 const pm=S.meta||{};
 if(pm.updated_special)M.updated_special=pm.updated_special;
 if(pm.updated_et)M.updated_et=pm.updated_et;
 if(pm.source_status&&pm.source_status.everytime){M.source_status=M.source_status||{};M.source_status.everytime=pm.source_status.everytime;const _lc=(stCampus().last_check||{});if(_lc.everytime)M.source_status.everytime.last_check=_lc.everytime}
 if(S.special)M.special=S.special;
 if(S.everytime)M.everytime=S.everytime;
 const PR=S.posts||{};
 P.forEach(p=>{
  const base=PBASE.get(p.id);if(base){p.sum=base.sum;p.facts=base.facts.map(f=>Array.isArray(f)?f.slice():f)}
  const r=PR[p.id];if(!r)return;
  RULE_K.forEach(k=>{if(r[k]!==undefined)p[k]=r[k]});
  if(Array.isArray(r.rule_facts)){p.facts=p.facts||[];r.rule_facts.forEach(x=>p.facts.push(['회칙 준수',x]))}
  if(r.rule_sum)p.sum=adm((p.sum?p.sum+' ':'')+r.rule_sum);
 });
 admSp(M);
 T_=buildTopics();
 LOCKED=false;
}
function clearStaff(){
 STAFF=null;delete M.special;delete M.everytime;delete M.updated_special;delete M.updated_et;
 if(M.source_status)delete M.source_status.everytime;
 P.forEach(p=>{RULE_K.forEach(k=>delete p[k]);const base=PBASE.get(p.id);if(base){p.sum=base.sum;p.facts=base.facts.map(f=>Array.isArray(f)?f.slice():f)}});
 T_=[];LOCKED=true;
}
function paintLockBtn(){
 const b=$('#lock');if(!b)return;
 b.innerHTML=LOCKED?'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>':'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.6-1.8"/></svg>';
 b.setAttribute('aria-label',LOCKED?'업무용 잠금 해제':'잠그기');
 b.setAttribute('title',LOCKED?'업무용':'잠그기');
 b.classList.toggle('on',!LOCKED);
 document.body.classList.toggle('unlocked',!LOCKED);
}
function paintTabs(){
 const spb=navb('special'),etTab=navb('everytime');
 if(spb)spb.hidden=LOCKED;
 if(etTab)etTab.hidden=LOCKED;
 if(LOCKED){const p=$('#v-special');if(p){p.innerHTML='';p.classList.remove('pc3')}const e=$('#v-everytime');if(e){e.innerHTML='';e.classList.remove('pc3')}const sp=$('#sp');if(sp){sp.hidden=true;sp.innerHTML=''}if(pcObs){pcObs.disconnect();pcObs=null;pcObsV=null;pcVis=new Set()}}
 const q=$('#q');if(q){const ph=LOCKED?'게시물 검색':'게시물·특별 보고 검색';if(q.placeholder!==ph){q.placeholder=ph;q.setAttribute('aria-label',ph)}}
}
function staffSeenSync(){if(SEEN_OK&&SEEN){etNormalize();spNormalize();const R=collect(false);NEW.special=R.special;NEW.etNew=R.everytime}}
function staffAfterUnlock(){
 paintLockBtn();paintTabs();staffSeenSync();paintUpd();head();cats();feed();schedule();special();everytime();accounts();paintBadges();paintTrefs();syncDetails();stale();observeNew();renderAboutStaff();
}
function lockNow(){
 etClear();etPwSet('');etAutoDone=true;clearStaff();ET_RAWKEY=null;fpHideOffer();try{delete UNLOCKED_BY[CAMPUS];delete UNLOCKED_BY[otherCamp(CAMPUS)]}catch(e){}
 const rnb=$('#rnb');if(rnb){rnb.hidden=true;rnb.innerHTML='';rnb.setAttribute('aria-pressed','false');rnb.removeAttribute('title')}
 ruleOnly=false;hit=null;
 paintLockBtn();paintTabs();
 if(['special','everytime'].includes(tabNow()))go('feed');
 if(SEEN_OK&&SEEN){const R=collect(false);NEW.special=R.special;NEW.etNew=R.everytime}
 cats();feed();schedule();head();paintBadges();paintTrefs();renderAboutStaff();
 toast('잠갔습니다.');
}
function lockDialog(target,notice){
 STAFF_PENDING=target||'';
 const d=$('#lockdlg');if(!d)return;
 if(soon()){d.innerHTML=`<section class="etl etl-dlg"><p class="k"><span class="lv sz">준비 중</span> 천안캠퍼스</p><h2 id="lockh">업무용 확인</h2><p class="t">천안캠퍼스 자료 준비 중입니다. 특별 보고·업무 참고 자료는 준비가 끝난 뒤 열 수 있습니다.</p><p class="m et-note">지금은 자치 소식·일정·언론 보도 화면에도 '천안캠퍼스 자료 준비 중'만 표시됩니다.</p><div class="ac"><button type="button" class="b" id="lock-x">닫기</button></div></section>`;if(!d.open)d.showModal();const x=$('#lock-x');if(x)x.onclick=()=>d.close();return}
 const ttl=target==='special'?'특별 보고':target==='everytime'?'업무 참고':'업무용 확인';
 d.innerHTML=`<section class="etl etl-dlg"><p class="k"><span class="lv sz">잠김</span> 비밀번호 필요</p><h2 id="lockh">${ttl}</h2><p class="t">${target?'이 화면은 업무용입니다. ':'업무용 화면은 '}비밀번호를 입력해야 열람할 수 있습니다.</p>${notice?`<p class="m et-err" id="lock-note" role="status">${E(notice)}</p>`:''}`+(etCan()?`<form class="q" id="lock-f" autocomplete="on"><input type="text" class="lu" id="lock-user" name="username" autocomplete="username" value="dku-briefing" readonly tabindex="-1" aria-hidden="true"><input type="password" id="lock-pw" name="password" placeholder="업무용 비밀번호" aria-label="업무용 비밀번호" aria-describedby="lock-err" autocomplete="current-password"><button type="submit" class="b go">확인</button></form>`+(ET_CAN_KEEP?`<label class="et-rm"><input type="checkbox" id="lock-keep"><span>이 기기에서 기억하기</span></label>`:'')+`<p class="m et-err" id="lock-err" role="alert" hidden>비밀번호가 맞지 않습니다.</p>`:`<p class="m et-err" role="alert">이 화면에서는 잠금을 풀 수 없습니다. https로 열리는 주소나 피클 앱에서 열어 주세요.</p>`)+`<p class="m et-note">자치 소식·일정·언론 보도는 그대로 볼 수 있고, 특별 보고·업무 참고는 비밀번호를 입력해야 열람할 수 있습니다. 한 번 풀면 이 창을 닫을 때까지 다시 묻지 않고, 새로고침해도 유지됩니다.${ET_CAN_KEEP?" '이 기기에서 기억하기'를 체크하고 확인하면 비밀번호를 이 브라우저에 저장해, 다음에 열 때도 묻지 않습니다. '잠그기'를 누르면 저장한 비밀번호도 함께 지웁니다.":" 이 화면에서는 비밀번호를 저장하지 않으므로, 다시 열면 새로 입력하셔야 합니다."}</p><div class="ac"><button type="button" class="b" id="lock-x">닫기</button></div></section>`;
 if(!d.open)d.showModal();
 const f=$('#lock-f'),x=$('#lock-x');if(x)x.onclick=()=>d.close();
 if(!f)return;
 f.onsubmit=async evt=>{
  evt.preventDefault();
  const i=$('#lock-pw'),b=f.querySelector('button'),er=$('#lock-err');
  if(!i.value.trim()){er.textContent='비밀번호를 입력해 주세요.';er.hidden=false;i.focus();return}
  b.disabled=true;const lbl=b.textContent;b.textContent='확인 중…';
  try{const data=await etOpen(i.value);etSave(data);if($('#lock-keep')?.checked)etPwSet(i.value);etAutoDone=true;applyStaff(data);const pt=STAFF_PENDING;STAFF_PENDING='';d.close();staffAfterUnlock();etWarmOther();if(pt&&(pt==='everytime'||(pt==='special'&&T_.length)))go(pt);else if(pt==='special')go('feed');if(pt&&selSp)requestAnimationFrame(()=>{const el=document.getElementById(selSp);if(el)scrollUnderHeader(el)});toast('잠금을 풀었습니다.');gcEvent(GC_EVENTS.unlock);fpOffer()}
  catch{const ms=ENC_ERR?'업무용 자료를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.':'비밀번호가 맞지 않습니다.';er.textContent=ms;er.hidden=false;i.value='';i.setAttribute('aria-invalid','true');b.disabled=false;b.textContent=lbl;i.focus();toast(ms)}
 };
}
const lockDlgEl=$('#lockdlg');if(lockDlgEl)lockDlgEl.addEventListener('close',()=>{if(LOCKED){const h=location.hash;STAFF_PENDING='';if(h==='#special'||h==='#everytime'||h==='#et'||h.startsWith('#sp-')){try{history.replaceState(null,'','#feed')}catch{};go('feed')}}});
/* 이 기기에서 기억하기(선택): 저장된 비밀번호로 자동 복호화. 항상 ENC.s로 Argon2id 키를 유도합니다(같은 비밀번호면 encrypt_et.py가 salt를 유지해 지문으로 감싼 키도 그대로 유효). */
let etAutoBusy=false,etAutoDone=false;
async function etAuto(){
 if(!ENC||etAutoBusy||etAutoDone)return;
 if(!etCan()||!etKdfOK()){etAutoDone=true;if(STAFF_PENDING)lockDialog(STAFF_PENDING);return}
 const pw=etPwGet();if(!pw){etAutoDone=true;if(STAFF_PENDING)lockDialog(STAFF_PENDING);return}
 etAutoBusy=true;let ok=false;
 try{const d=await etOpen(pw);applyStaff(d);etSave(d);ok=true}
 catch{etPwSet('');clearStaff()}
 etAutoBusy=false;etAutoDone=true;
 if(ok){const pt=STAFF_PENDING;STAFF_PENDING='';const dlg=$('#lockdlg');if(dlg&&dlg.open)dlg.close();paintLockBtn();paintTabs();staffAfterUnlock();etWarmOther();if(pt&&(pt==='everytime'||(pt==='special'&&T_.length)))go(pt);else if(pt==='special')go('feed');if(pt&&selSp)requestAnimationFrame(()=>{const el=document.getElementById(selSp);if(el)scrollUnderHeader(el)});fpOffer()}
 else if(STAFF_PENDING)lockDialog(STAFF_PENDING);
}
/* 같은 창(세션) 안에서 새로고침해도 잠금 해제 상태를 유지합니다: 잠금을 풀 때 복호화한 페이로드를 sessionStorage(dku.et.unlocked.v1)에
   저장해 두고(etSave), 새로고침하면 비밀번호를 다시 묻지 않고 그 페이로드로 바로 연결합니다. data.js 암호문이 바뀌면(지문 불일치) 버립니다. */
function etRestoreSession(repaint){
 if(!ENC||!etCan()||!etKdfOK()||etAutoBusy||etAutoDone||!LOCKED)return false;
 const d=etSaved();if(!d)return false;
 try{applyStaff(d)}catch{etClear();clearStaff();return false}
 etAutoDone=true;
 if(repaint)staffAfterUnlock();else staffSeenSync();
 return true;
}
/* 지문으로 열기(WebAuthn 패스키 + PRF): 비밀번호로 파생한 Argon2id 복호화 키(raw 32바이트)를
   PRF 출력 32바이트에서 HKDF-SHA-256으로 파생한 AES-GCM 256비트 래핑 키로 감싸 이 기기 localStorage에만
   저장합니다(credential id · PRF salt · iv · 감싼 키). 비밀번호 자체는 저장하지 않습니다.
   PRF를 지원하지 않는 브라우저·기기·미니앱 iframe/sandbox 환경에서는 안내·배너·버튼을 아예 만들지 않습니다. */
const FP_STORE='dku.et.prf.v1',FP_DECLINE='dku.et.prf.decline.v1',FP_NOSUP='dku.et.prf.nosup.v1',FP_LABEL='지문으로 열기';
/* 지문으로 열기는 휴대폰·태블릿에서만 지원합니다 — 모바일 UA(userAgentData.mobile===true, 없으면 UA에 Android|iPhone|iPad)이면서 기본 포인터가 굵은 손가락(pointer: coarse)일 때만 참. PC·노트북(터치 노트북 포함)은 거짓입니다. */
const fpIsMobile=()=>{let m=false,c=false;try{m=navigator.userAgentData?navigator.userAgentData.mobile===true:/Android|iPhone|iPad/i.test(navigator.userAgent||'')}catch{}try{c=!!(window.matchMedia&&window.matchMedia('(pointer: coarse)').matches)}catch{}return m&&c};
const fpB64u=b=>{const u=b instanceof Uint8Array?b:new Uint8Array(b);let s='';for(let i=0;i<u.length;i++)s+=String.fromCharCode(u[i]);return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')};
const fpUnb64u=s=>{const t=atob(String(s).replace(/-/g,'+').replace(/_/g,'/'));const u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);return u};
const fpRand=n=>crypto.getRandomValues(new Uint8Array(n));
const fpRec=()=>{try{const r=JSON.parse(localStorage.getItem(FP_STORE)||'null');return r&&r.v===1&&r.id&&r.salt&&r.iv&&r.w?r:null}catch{return null}};
const fpSave=r=>{try{localStorage.setItem(FP_STORE,JSON.stringify(r));return true}catch{return false}};
const fpClear=()=>{try{localStorage.removeItem(FP_STORE)}catch{}};
const fpDeclined=()=>{try{return localStorage.getItem(FP_DECLINE)==='1'}catch{return false}};
const fpDecline=()=>{try{localStorage.setItem(FP_DECLINE,'1')}catch{}};
const fpNoSup=()=>{try{return sessionStorage.getItem(FP_NOSUP)==='1'}catch{return false}};
const fpSetNoSup=()=>{try{sessionStorage.setItem(FP_NOSUP,'1')}catch{}};
const fpNamed=n=>Object.assign(new Error(n),{name:n});
let FP_BUSY=false;
async function fpSupport(){
 if(FP_SUP!==null)return FP_SUP;
 let ok=false;
 try{
  if(fpIsMobile()&&window.PublicKeyCredential&&navigator.credentials&&navigator.credentials.create&&navigator.credentials.get&&window.isSecureContext&&window.top===window.self&&!fpNoSup()){
   ok=true;
   if(PublicKeyCredential.getClientCapabilities){
    try{
     const c=await PublicKeyCredential.getClientCapabilities();
     if(c&&typeof c==='object'){
      if(c.userVerifyingPlatformAuthenticator===false||c.passkeyPlatformAuthenticator===false)ok=false;
      if(typeof c['extension:prf']==='boolean'){if(!c['extension:prf'])ok=false}
      else if(Object.keys(c).some(k=>k.startsWith('extension:')||k.startsWith('extensions:')))ok=false;
     }
    }catch{ok=false}
   }
   if(ok&&PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable){
    try{if(!(await PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable()))ok=false}catch{ok=false}
   }
  }
 }catch{ok=false}
 if(!fpIsMobile())fpClear();
 FP_SUP=ok;
 return ok;
}
async function fpWrapKey(prfOut,salt){
 const hk=await crypto.subtle.importKey('raw',prfOut,'HKDF',false,['deriveKey']);
 return crypto.subtle.deriveKey({name:'HKDF',hash:'SHA-256',salt,info:new TextEncoder().encode('dku-briefing-webauthn-prf-wrap-v1')},hk,{name:'AES-GCM',length:256},false,['encrypt','decrypt']);
}
async function fpPrfGet(id,salt){
 const res=await navigator.credentials.get({publicKey:{challenge:fpRand(32),rpId:location.hostname,allowCredentials:[{type:'public-key',id}],userVerification:'required',timeout:60000,extensions:{prf:{eval:{first:salt}}}}});
 const prf=res&&res.getClientExtensionResults?res.getClientExtensionResults().prf:null;
 const first=prf&&prf.results&&prf.results.first;
 if(!first)throw fpNamed('NotSupportedError');
 return first instanceof Uint8Array?first:new Uint8Array(first);
}
function fpHideOffer(){const b=$('#fpb');if(b)b.remove()}
async function fpOffer(){
 if(!fpIsMobile())return;
 if(LOCKED||!ENC||!ET_RAWKEY||fpRec()||fpDeclined()||fpNoSup())return;
 if(!(await fpSupport()))return;
 if(LOCKED||!ENC||!ET_RAWKEY||fpRec()||fpDeclined()||$('#fpb'))return;
 const d=document.createElement('div');d.id='fpb';d.setAttribute('role','dialog');d.setAttribute('aria-labelledby','fpb-t');
 d.innerHTML=`<p id="fpb-t">이 휴대폰에서 다음부터 지문으로 열까요?</p><div class="fpb-a"><button type="button" class="b go" id="fpb-on">켜기</button><button type="button" class="b" id="fpb-no">나중에</button></div>`;
 document.body.appendChild(d);
}
async function fpEnable(){
 if(FP_BUSY)return;
 if(!ET_RAWKEY||!ENC){toast('비밀번호로 다시 연 뒤 지문으로 열기를 켜 주세요.');return}
 if(!fpIsMobile()||!(await fpSupport())){fpHideOffer();return}
 FP_BUSY=true;
 try{
  const cred=await navigator.credentials.create({publicKey:{
   challenge:fpRand(32),
   rp:{name:'단국 학생자치 브리핑',id:location.hostname},
   user:{id:fpRand(16),name:'dku-briefing',displayName:'D:briefing 업무용'},
   pubKeyCredParams:[{type:'public-key',alg:-7},{type:'public-key',alg:-257}],
   authenticatorSelection:{authenticatorAttachment:'platform',userVerification:'required',residentKey:'preferred'},
   timeout:60000,attestation:'none',extensions:{prf:{}}
  }});
  if(!cred)throw fpNamed('NotAllowedError');
  const ext=(cred.getClientExtensionResults&&cred.getClientExtensionResults().prf)||{};
  if(ext.enabled===false)throw fpNamed('NotSupportedError');
  const salt=fpRand(32);
  const prfOut=ext.results&&ext.results.first?(ext.results.first instanceof Uint8Array?ext.results.first:new Uint8Array(ext.results.first)):await fpPrfGet(cred.rawId,salt);
  const wk=await fpWrapKey(prfOut,salt);
  const iv=fpRand(12);
  const ct=await crypto.subtle.encrypt({name:'AES-GCM',iv,tagLength:128},wk,ET_RAWKEY);
  const rec={v:1,id:fpB64u(cred.rawId),salt:fpB64u(salt),iv:fpB64u(iv),w:fpB64u(ct),fp:etFp(ENC.ct),at:new Date().toISOString()};
  if(!fpSave(rec))throw fpNamed('QuotaExceededError');
  try{localStorage.removeItem(FP_DECLINE)}catch{}
  etPwSet('');
  fpHideOffer();renderAboutStaff();
  toast('다음부터 이 휴대폰에서는 지문으로 열 수 있습니다.');
 }catch(err){
  if(err&&err.name==='NotSupportedError'){fpSetNoSup();fpHideOffer();renderAboutStaff();toast('이 기기에서는 지문으로 열기를 지원하지 않습니다.')}
  else if(err&&(err.name==='NotAllowedError'||err.name==='AbortError')){}
  else{toast('지문으로 열기를 켜지 못했습니다.')}
 }finally{FP_BUSY=false}
}
function fpDisable(){fpClear();fpDecline();fpHideOffer();renderAboutStaff();toast('지문으로 열기를 껐습니다.')}
async function fpTryUnlock(target){
 if(FP_BUSY)return;
 const rec=fpRec();
 if(!rec){lockDialog(target||'');return}
 FP_BUSY=true;let stage='auth';
 try{
  if(!(await fpSupport())){if(!fpIsMobile())fpClear();lockDialog(target||'');return}
  const salt=fpUnb64u(rec.salt);
  const prfOut=await fpPrfGet(fpUnb64u(rec.id),salt);
  stage='unwrap';
  const wk=await fpWrapKey(prfOut,salt);
  let raw;
  try{raw=new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:fpUnb64u(rec.iv),tagLength:128},wk,fpUnb64u(rec.w)))}
  catch{throw fpNamed('UnwrapError')}
  stage='open';
  const k=await crypto.subtle.importKey('raw',raw,{name:'AES-GCM'},false,['decrypt']);
  const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:etB(ENC.iv),tagLength:128},k,etB(ENC.ct));
  const data=staffNorm(await etPlainOf(ENC,new Uint8Array(pt)));
  ET_RAWKEY=raw;etSave(data);etAutoDone=true;applyStaff(data);
  const ptg=target||STAFF_PENDING;STAFF_PENDING='';
  const dlg=$('#lockdlg');if(dlg&&dlg.open)dlg.close();
  paintLockBtn();paintTabs();staffAfterUnlock();etWarmOther();
  if(ptg&&(ptg==='everytime'||(ptg==='special'&&T_.length)))go(ptg);else if(ptg==='special')go('feed');
  if(ptg&&selSp)requestAnimationFrame(()=>{const el=document.getElementById(selSp);if(el)scrollUnderHeader(el)});
  toast('지문으로 열었습니다.');gcEvent(GC_EVENTS.unlock);
 }catch(err){
  const n=err&&err.name;
  if(stage==='open'){fpClear();lockDialog(target||'','새 비밀번호로 다시 열어 주세요')}
  else if(stage==='unwrap'){fpClear();lockDialog(target||'','지문 정보를 확인하지 못했습니다. 비밀번호로 열어 주세요.')}
  else if(n==='NotSupportedError'){fpSetNoSup();lockDialog(target||'')}
  else{lockDialog(target||'')}
 }finally{FP_BUSY=false}
}
function etLockView(){
 const v=$('#v-everytime');
 v.classList.remove('pc3');
 if(ENC&&!etKdfOK()){v.innerHTML=`<section class="etl"><p class="k"><span class="lv sz">잠김</span> 비밀번호 필요</p>${tabHead('everytime','업무 참고')}<p class="m et-err" role="alert">업무 참고 자료의 암호화 형식이 지원되지 않아 이 화면에서는 열 수 없습니다. 새로고침해 주세요.</p></section>`;return}
 v.innerHTML=`<section class="etl"><p class="k"><span class="lv sz">잠김</span> 비밀번호 필요</p>${tabHead('everytime','업무 참고')}<p class="t">업무 참고 자료는 비밀번호를 입력해야 열람할 수 있습니다.</p>`+(etCan()?`<form class="q" id="et-lock" autocomplete="on"><input type="text" class="lu" id="et-user" name="username" autocomplete="username" value="dku-briefing" readonly tabindex="-1" aria-hidden="true"><input type="password" id="et-pw" name="password" placeholder="업무 참고 비밀번호" aria-label="업무 참고 비밀번호" aria-describedby="et-err" autocomplete="current-password"><button type="submit" class="b go">확인</button></form>`+(ET_CAN_KEEP?`<label class="et-rm"><input type="checkbox" id="et-keep"><span>이 기기에서 기억하기</span></label>`:'')+`<p class="m et-err" id="et-err" role="alert" hidden>비밀번호가 맞지 않습니다.</p>`:`<p class="m et-err" role="alert">이 화면에서는 잠금을 풀 수 없습니다. https로 열리는 주소나 피클 앱에서 열어 주세요.</p>`)+`<p class="m et-note">${ET_CAN_KEEP?`자치 소식·일정·언론 보도는 그대로 볼 수 있고, 특별 보고·업무 참고는 비밀번호를 입력해야 열람할 수 있습니다. 한 번 풀면 이 창을 닫을 때까지 다시 묻지 않고, 새로고침해도 유지됩니다. '이 기기에서 기억하기'를 체크하고 확인하면 비밀번호를 이 브라우저에 저장해, 다음에 열 때도 묻지 않습니다. '잠그기'를 누르면 저장한 비밀번호도 함께 지웁니다.`:`자치 소식·일정·언론 보도는 그대로 볼 수 있고, 특별 보고·업무 참고는 비밀번호를 입력해야 열람할 수 있습니다. 한 번 풀면 이 창을 닫을 때까지 다시 묻지 않고, 새로고침해도 유지됩니다. 이 화면에서는 비밀번호를 저장하지 않으므로, 다시 열면 새로 입력하셔야 합니다.`}</p></section>`;
 const f=$('#et-lock');if(!f)return;
 f.onsubmit=async evt=>{
  evt.preventDefault();
  const i=$('#et-pw'),b=f.querySelector('button'),er=$('#et-err');
  if(!i.value.trim()){er.textContent='비밀번호를 입력해 주세요.';er.hidden=false;i.focus();return}
  b.disabled=true;const lbl=b.textContent;b.textContent='확인 중…';
  try{const d=await etOpen(i.value);etSave(d);if($('#et-keep')?.checked)etPwSet(i.value);etAutoDone=true;applyStaff(d);staffAfterUnlock();etWarmOther();go('everytime');toast('잠금을 풀었습니다.');gcEvent(GC_EVENTS.unlock);observeNew();fpOffer()}
  catch{er.textContent='비밀번호가 맞지 않습니다.';er.hidden=false;i.value='';i.setAttribute('aria-invalid','true');b.disabled=false;b.textContent=lbl;i.focus();toast('비밀번호가 맞지 않습니다.')}
 };
}
const etChips=t=>{const m=(t&&t.metrics)||{},p=[];if(m.related!==undefined&&m.related!==null&&m.related!=='')p.push(`<span class="et-chip">관련 글 ${E(String(m.related))}</span>`);if(m.top_likes!==undefined&&m.top_likes!==null&&m.top_likes!==''&&+m.top_likes>0){const d=String(m.delta==null?'':m.delta).trim();let up='';if(d&&d!=='0'&&d!=='변동 없음'&&/^\+/.test(d))up=` <span class="et-up">▲${E(d.replace(/^\+/,''))}</span>`;else if(d&&d!=='0'&&d!=='변동 없음'&&/^-/.test(d))up=` <span class="et-dn">▼${E(d.replace(/^-/,''))}</span>`;p.push(`<span class="et-chip"${m.delta_label&&d&&d!=='0'?` title="${E(m.delta_label)} ${E(d)}"`:''}>최고 공감 ${E(String(m.top_likes))}${up}</span>`)}if(m.hot)p.push(`<span class="et-chip">HOT ${E(String(m.hot))}</span>`);const rx=(['긴급','주의'].includes(String((t&&t.level)||'평시')))?String((t&&t.reaction)||''):'';if(rx){const seg=rx.split('·').map(x=>x.trim()).filter(Boolean),per=seg.find(x=>!/(공감|댓글)\s*\d+\s*→/.test(x))||'';seg.forEach(x=>{const mm=/(공감|댓글)\s*(\d+)\s*→\s*(\d+)/.exec(x);if(mm)p.push(`<span class="et-chip et-rx"${per?` title="${E(per)}"`:''}>${mm[1]} <b>${mm[2]} → ${mm[3]}</b></span>`)})}return p.length?`<span class="et-chips">${p.join('')}</span>`:''};
const ET_DIRS={'확산':'up','재점화':'up','유지':'flat','진정':'down','잠잠':'flat'};
const etDirCls=d=>ET_DIRS[String(d||'').replace(/^[↑→↓—]\s*/,'')]||'flat';
const ET_SPARK_C={up:'#b45309',down:'#1f6b60',flat:'#8a909b'};
const etSpark=t=>{const a=t&&t.spark7;if(!Array.isArray(a)||a.length!==7)return '';const s=a.map(x=>Math.max(0,+x||0)),mx=Math.max(1,...s),W=96,dc=etDirCls(t&&t.direction),col=ET_SPARK_C[dc]||ET_SPARK_C.flat;
 const px=i=>4+i*((W-8)/6),py=v=>19-(v/mx)*15,pts=s.map((v,i)=>px(i).toFixed(1)+','+py(v).toFixed(1)).join(' ');
 return `<svg class="et-spark ${dc}" viewBox="0 0 96 22" width="96" height="22" role="img" aria-label="최근 7일 새 글 수 ${s.join(', ')}"><polyline points="${pts}" fill="none" stroke="${col}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${px(6).toFixed(1)}" cy="${py(s[6]).toFixed(1)}" r="2.4" fill="${col}"/></svg>`};
const etMini=(L,so)=>{if(!L.length)return '';const isHi=t=>etHiLv(String(t.level||'평시'));const hi=L.filter(isHi),lo=L.filter(t=>!isHi(t));const row=t=>{const i=so.indexOf(t),d=String(t.direction||''),lv=String(t.level||'평시');return `<li class="et-mini-li">${stgBadgeHtml(lv,TIP_STAGE_IV[lv],t.stage_reason)}<button type="button" class="et-mini-row" data-et-go="et-card-${i}"><span class="et-mini-name">${E(t.short||t.title||t.judgment||'')}</span>${etSpark(t)}<span class="et-dir ${etDirCls(d)}">${E(d)}</span></button></li>`};const list=(a,al)=>`<ul class="et-mini-list"${al?` aria-label="${al}"`:''}>`+a.map(row).join('')+`</ul>`;let h=hi.length?list(hi,'사안별 최근 7일 추이'):'';if(lo.length)h+=`<details class="et-mini-more"><summary data-lbl="관심·평시 ${lo.length}건 더 보기" data-lbl-open="관심·평시 ${lo.length}건 접기">관심·평시 ${lo.length}건 더 보기</summary>`+list(lo,'관심·평시 사안별 최근 7일 추이')+`</details>`;return h};
let etCur={so:[],hm:''};
const etTicks=n=>{if(n<=3)return Array.from({length:n+1},(_,i)=>i);if(n%3===0)return [0,n/3,n*2/3,n];if(n%2===0)return [0,n/2,n];return [0,Math.round(n/3),Math.round(n*2/3),n]};
const etPts=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})/.exec(String(s||''));return m?new Date(Date.UTC(+m[1],+m[2]-1,+m[3],+m[4],+m[5])):null};
const etDay=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})/.exec(String(s||''));return m?new Date(Date.UTC(+m[1],+m[2]-1,+m[3])):null};
const etTriggerMs=(s,start)=>{const txt=String(s||'');let d=new Date(start.getTime());const md=/(\d{1,2})\s*\.\s*(\d{1,2})/.exec(txt),hm=/(?:^|\s)(\d{1,2}):(\d{2})/.exec(txt);if(md)d=new Date(Date.UTC(start.getUTCFullYear(),+md[1]-1,+md[2]));if(hm)d=new Date(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate(),+hm[1],+hm[2]));return d.getTime()};
const ET_TRIG_TOP=24,ET_TRIG_GAP=24,ET_TRIG_MAX=2;
const etTrigShort=s=>{const m=/^\s*(\d{1,2}\s*\.\s*\d{1,2}\.?(?:\s+\d{1,2}:\d{2})?|\d{1,2}:\d{2})/.exec(String(s||''));return m?m[1].replace(/\s+/g,' ').trim():''};
const etTrigKey=label=>{let w=String(label||'').replace(/[()\[\],]/g,' ').trim().split(/\s+/).filter(Boolean);const lead=/^(총학생회|총학|학생회|본교|당국|학교당국)$/,tail=/^(달성|시작|발생|개최|결정|발표|보도|집계|확인|도달|개시|돌입|전환|등장|추진|선언|미게시|글)$/;while(w.length>2&&lead.test(w[0]))w.shift();while(w.length>2&&tail.test(w[w.length-1]))w.pop();return w.length>2?(w[0]+' '+w[w.length-1]):w.join(' ')};
const etNormTrig=t=>{let a=[];if(t&&Array.isArray(t.triggers))a=t.triggers.filter(x=>x&&(typeof x==='string'||x.at||x.label)).map(x=>typeof x==='string'?{full:String(x).trim()}:{at:String(x.at||'').trim(),label:String(x.label||'').trim(),short:String(x.short||'').trim()});if(!a.length&&t&&t.trigger)a=[{full:String(t.trigger).trim()}];return a.map(o=>{const full=o.full||((o.at?o.at+' ':'')+o.label).trim(),at=o.at||etTrigShort(full),label=o.label||full.replace(at,'').trim();return {at,label,full,short:o.short||etTrigKey(label)}}).filter(o=>o.full)};
const etTrigs=(t,start)=>{const a=etNormTrig(t);a.forEach(o=>o.ms=etTriggerMs(o.at||o.full,start));a.sort((x,y)=>x.ms-y.ms);return a.slice(0,ET_TRIG_MAX)};
const etTrigParts=(trigs,W,x0,x1,y1,mode)=>{if(!trigs||!trigs.length)return {line:'',pill:'',note:''};const mid=x0+(x1-x0)*0.62;let line='',pill='',note='';trigs.forEach((g,r)=>{if(!isFinite(g.tx))return;const tx=g.tx,right=tx>mid,row=r===1?1:0,top=2+row*ET_TRIG_GAP,topB=ET_TRIG_TOP+row*ET_TRIG_GAP;const txt=mode>=2?(g.at||g.short||g.full):mode===1?((g.at?g.at+' ':'')+(g.short||g.label||g.full)).trim():('계기 '+(g.full||g.label||g.at));const pos=right?`right:${(W-tx).toFixed(1)}px`:`left:${tx.toFixed(1)}px`;line+=`<line x1="${tx.toFixed(1)}" y1="${topB}" x2="${tx.toFixed(1)}" y2="${y1}" stroke="#b42a20" stroke-width="1.2" stroke-dasharray="3 3"/>`;pill+=`<span class="et-trig" data-row="${row}" data-mode="${mode}" style="top:${top}px;${pos}">${E(txt)}</span>`;if(mode>=1)note+=`<li class="et-trig-note">계기: ${E(g.full)}</li>`});return {line,pill,note:note?`<ul class="et-trig-notes" aria-label="계기 설명">${note}</ul>`:''}};
/* 누적선 자료: 2026-12-25 3차 최적화부터 cum.buckets([{t,n}] — 하루 안 사안은 시간별 'YYYY-MM-DDTHH', 여러 날 사안은 날짜별 'YYYY-MM-DD'). 예전 cum.times도 읽습니다. */
const etCumList=c=>{if(!c)return [];if(Array.isArray(c.buckets)&&c.buckets.length){const o=[];for(const b of c.buckets){const ts=String((b&&b.t)||'');const dt=ts.length>=13?etPts(ts+':00'):etDay(ts);const n=Math.max(0,+((b&&b.n)||0));if(dt&&n)o.push({ms:dt.getTime(),n})}return o.sort((a,b)=>a.ms-b.ms)}const times=(c.times||[]).map(etPts).filter(Boolean).sort((a,b)=>a-b);return times.map(x=>({ms:x.getTime(),n:1}))};
/* 2026-12-25 #15144 그래프 글자 폭 측정·천 단위 쉼표·날짜 솎기 공통 */
let etMeasT=null;const etWcache={};
const etTextW=s=>{s=String(s);if(s in etWcache)return etWcache[s];
 if(!etMeasT){const d=document.createElement('div');d.id='et-meas';d.setAttribute('aria-hidden','true');d.style.cssText='position:absolute;left:-9999px;top:0;width:0;height:0;visibility:hidden;pointer-events:none';d.innerHTML='<svg style="display:block;width:300px;height:40px;overflow:visible" aria-hidden="true"><text style="font-size:var(--fs-meta);letter-spacing:-.013em;font-variant-numeric:tabular-nums"></text></svg>';document.body.appendChild(d);etMeasT=d.querySelector('text')}
 etMeasT.textContent=s;let w=0;try{w=etMeasT.getComputedTextLength()}catch(e){}
 if(!(w>0))return s.length*7;etWcache[s]=w;return w};
const etNumS=v=>Number(v||0).toLocaleString('ko-KR');
/* 날짜 칸 라벨 — 칸 간격이 '글자 폭+8px' 이상이면 모든 날 '12.18', 좁으면 ceil(필요/하루)일마다 솎고 첫·마지막은 항상 표시.
   첫 표시 '12.12', 같은 달 다음 표시 '14일', 달이 바뀌면 '1.3'. 마지막 바로 앞 표시가 마지막과 겹치면 뺀다. */
const etDateLabels=(d0,n,slot)=>{const dAt=i=>new Date(Date.UTC(d0.getUTCFullYear(),d0.getUTCMonth(),d0.getUTCDate()+i)),md=d=>(d.getUTCMonth()+1)+'.'+d.getUTCDate();
 const need=Math.max(...Array.from({length:n},(_,i)=>{const d=dAt(i);return Math.max(etTextW(md(d)),etTextW(d.getUTCDate()+'일'))}))+8;
 const idx=[];let all=false;
 if(slot>=need){all=true;for(let i=0;i<n;i++)idx.push(i)}
 else{const step=Math.max(1,Math.ceil(need/slot));for(let i=0;i<n-1;i+=step)idx.push(i);if(idx.length>1&&(n-1-idx[idx.length-1])*slot<need)idx.pop();idx.push(n-1)}
 const out=[];let prevM=-1;
 idx.forEach((i,k)=>{const d=dAt(i),m=d.getUTCMonth(),txt=all?md(d):(k===0||m!==prevM?md(d):(d.getUTCDate()+'일'));prevM=m;out.push({i,txt})});
 return out};
const etCumSvg=(t,W,hm,mode=0,low=false)=>{const c=t&&t.cum;if(!c)return '';const pts=etCumList(c),total=pts.reduce((a,p)=>a+p.n,0);if(!total)return '';
 const fD=new Date(pts[0].ms),lD=new Date(pts[pts.length-1].ms);
 const d0=etDay(c.from)||new Date(Date.UTC(fD.getUTCFullYear(),fD.getUTCMonth(),fD.getUTCDate())),d1=etDay(c.to)||new Date(Date.UTC(lD.getUTCFullYear(),lD.getUTCMonth(),lD.getUTCDate()));
 const trigs=etTrigs(t,d0),sh=trigs.length>=2?ET_TRIG_GAP:0,H=130+sh,tk=etTicks(total),tkL=tk.map(etNumS),x0=Math.max(30,Math.max(...tkL.map(etTextW))+8),x1=Math.max(140,W-18),y0=40+sh,y1=104+sh,kind=c.kind==='days'?'days':'hours';
 const start=d0.getTime(),end=kind==='days'?new Date(Date.UTC(d1.getUTCFullYear(),d1.getUTCMonth(),d1.getUTCDate()+1)).getTime():start+864e5,span=end-start;
 const X=ms=>x0+Math.max(0,Math.min(1,(ms-start)/span))*(x1-x0),Y=v=>y1-(v/total)*(y1-y0);
 const grid=tk.map((v,i)=>`<line x1=\"${x0}\" y1=\"${Y(v).toFixed(1)}\" x2=\"${x1}\" y2=\"${Y(v).toFixed(1)}\" stroke=\"${v===0?'var(--chart-axis)':'var(--chart-grid)'}\" stroke-width=\"1\"/><text x=\"${x0-6}\" y=\"${Y(v).toFixed(1)}\" dy=\".35em\" text-anchor=\"end\">${tkL[i]}</text>`).join('');
 let xl=`<line x1=\"${x0}\" y1=\"${y1}\" x2=\"${x1}\" y2=\"${y1}\" stroke=\"var(--chart-axis)\" stroke-width=\"1\"/>`;
 if(kind==='days'){const n=Math.max(1,Math.round(span/864e5)),slot=(x1-x0)/n,lb=etDateLabels(d0,n,slot);for(let i=1;i<n;i++){const bx=x0+(i/n)*(x1-x0);xl+=`<line x1=\"${bx.toFixed(1)}\" y1=\"${y1}\" x2=\"${bx.toFixed(1)}\" y2=\"${y1+3}\" stroke=\"var(--chart-axis)\" stroke-width=\"1\"/>`}lb.forEach(o=>{const xx=x0+((o.i+0.5)/n)*(x1-x0);xl+=`<text x=\"${xx.toFixed(1)}\" y=\"${121+sh}\" text-anchor=\"middle\">${o.txt}</text>`})}
 else{for(const h of [0,6,12,18,24]){const xx=x0+(h/24)*(x1-x0);xl+=`<line x1=\"${xx.toFixed(1)}\" y1=\"${y1}\" x2=\"${xx.toFixed(1)}\" y2=\"${y1+3}\" stroke=\"var(--chart-axis)\" stroke-width=\"1\"/><text x=\"${xx.toFixed(1)}\" y=\"${121+sh}\" text-anchor=\"middle\">${h===24?'24시':h}</text>`}}
 let d=`M ${x0} ${y1}`,k=0;for(const p of pts){const xx=X(p.ms).toFixed(1);d+=` L ${xx} ${Y(k).toFixed(1)} L ${xx} ${Y(k+p.n).toFixed(1)}`;k+=p.n}
 d+=` L ${x1} ${Y(total).toFixed(1)}`;
 trigs.forEach(g=>g.tx=X(g.ms));const tr=etTrigParts(trigs,W,x0,x1,y1,mode);
 const endLbl=(hm?hm+' · ':'')+etNumS(total)+'건';
 return `<svg class=\"et-cum-svg\" viewBox=\"0 0 ${W} ${H}\" width=\"${W}\" height=\"${H}\" style=\"height:${H}px\" role=\"img\" aria-label=\"${E(c.title||'')} 누적 ${total}건\">${grid}${xl}<path d=\"${d} L ${x1} ${y1} Z\" fill=\"var(--chart-fill)\"/><path d=\"${d}\" fill=\"none\" stroke=\"var(--blue)\" stroke-width=\"1.7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>${tr.line}<circle cx=\"${x1}\" cy=\"${Y(total).toFixed(1)}\" r=\"2.8\" fill=\"var(--blue)\"/><text class=\"et-cum-end${low?' et-end-low':''}\" x=\"${x1-4}\" y=\"${(low?Math.min(Y(total)+15,116+sh):Y(total)-6).toFixed(1)}\" text-anchor=\"end\">${E(endLbl)}</text></svg>${tr.pill}${tr.note}`};
const etCumBlock=(t,ci,hm)=>{const c=t&&t.cum;if(!c||!etCumList(c).length)return '';return `<div class="et-cw"><div class="et-chart-head"><span class="et-ct">${E(c.title||'')}</span>${c.interp?`<span class="et-interp">${E(c.interp)}</span>`:''}</div><div class="et-cum" data-ci="${ci}" data-kind="cum" data-w="358">${etCumSvg(t,358,hm)}</div></div>`};
const etRelN=t=>{const m=(t&&t.metrics)||{},r=m.related;if(typeof r==='number'&&isFinite(r))return r;const n=parseInt(String(r==null?'':r).replace(/[^\d-]/g,''),10);return isFinite(n)?n:((t&&t.picks)||[]).length+((t&&t.more)||[]).length};
const etGraphKind=t=>{const lv=String((t&&t.level)||'평시');if(!etHiLv(lv))return '';const n=etRelN(t);if(n>=1&&n<=2)return (t&&t.likesline)?'like':'';if(n>=3)return (t&&t.cum)?'cum':'';return ''};
const etLikeSvg=(t,W,hm,mode=0,low=false)=>{const c=t&&t.likesline;if(!c)return '';const ck=(c.checks||[]).map(x=>{const d=etPts(x&&x.t);return {ms:d?d.getTime():NaN,v:Math.max(0,+((x&&x.likes)||0)),d}}).filter(x=>isFinite(x.ms)&&x.d).sort((a,b)=>a.ms-b.ms);if(ck.length<2)return '';
 const trigs=etTrigs(t,ck[0].d),sh=trigs.length>=2?ET_TRIG_GAP:0,H=130+sh,hi=Math.max(1,...ck.map(x=>x.v)),tk=etTicks(hi),tkL=tk.map(etNumS),x0=Math.max(30,Math.max(...tkL.map(etTextW))+8),x1=Math.max(140,W-18),y0=40+sh,y1=104+sh,span=Math.max(1,ck[ck.length-1].ms-ck[0].ms),Y=v=>y1-(v/hi)*(y1-y0),X=ms=>x0+Math.max(0,Math.min(1,(ms-ck[0].ms)/span))*(x1-x0);
 const grid=tk.map((v,i)=>`<line x1=\"${x0}\" y1=\"${Y(v).toFixed(1)}\" x2=\"${x1}\" y2=\"${Y(v).toFixed(1)}\" stroke=\"${v===0?'var(--chart-axis)':'var(--chart-grid)'}\" stroke-width=\"1\"/><text x=\"${x0-6}\" y=\"${Y(v).toFixed(1)}\" dy=\".35em\" text-anchor=\"end\">${tkL[i]}</text>`).join('');
 const sameDay=ck[0].d.getUTCFullYear()===ck[ck.length-1].d.getUTCFullYear()&&ck[0].d.getUTCMonth()===ck[ck.length-1].d.getUTCMonth()&&ck[0].d.getUTCDate()===ck[ck.length-1].d.getUTCDate();
 const fmt=d=>sameDay?(String(d.getUTCHours()).padStart(2,'0')+':'+String(d.getUTCMinutes()).padStart(2,'0')):((d.getUTCMonth()+1)+'.'+d.getUTCDate());
 let xl=`<line x1=\"${x0}\" y1=\"${y1}\" x2=\"${x1}\" y2=\"${y1}\" stroke=\"var(--chart-axis)\" stroke-width=\"1\"/>`;
 const ci=[...new Set([0,Math.floor((ck.length-1)/2),ck.length-1])],lw=i=>etTextW(sameDay?fmt(ck[i].d):((ck[i].d.getUTCMonth()+1)+'.'+ck[i].d.getUTCDate())),keep=[];
 ci.forEach(i=>{if(!keep.length){keep.push(i);return}const pv=keep[keep.length-1],need=(lw(i)+lw(pv))/2+8;if(i===ci[ci.length-1]){while(keep.length>1&&X(ck[i].ms)-X(ck[keep[keep.length-1]].ms)<need)keep.pop();keep.push(i)}else if(X(ck[i].ms)-X(ck[pv].ms)>=need)keep.push(i)});
 let pm=-1;keep.forEach((i,k)=>{const d=ck[i].d,m=d.getUTCMonth(),txt=sameDay?fmt(d):(k===0||m!==pm?((m+1)+'.'+d.getUTCDate()):(d.getUTCDate()+'일'));pm=m;const xx=X(ck[i].ms).toFixed(1);xl+=`<line x1=\"${xx}\" y1=\"${y1}\" x2=\"${xx}\" y2=\"${y1+3}\" stroke=\"var(--chart-axis)\" stroke-width=\"1\"/><text x=\"${xx}\" y=\"${121+sh}\" text-anchor=\"middle\">${E(txt)}</text>`});
 const pts=ck.map(x=>X(x.ms).toFixed(1)+' '+Y(x.v).toFixed(1)),d='M '+pts.join(' L '),area='M '+X(ck[0].ms).toFixed(1)+' '+y1+' L '+pts.join(' L ')+' L '+X(ck[ck.length-1].ms).toFixed(1)+' '+y1+' Z';
 trigs.forEach(g=>g.tx=X(g.ms));const tr=etTrigParts(trigs,W,x0,x1,y1,mode);
 const last=ck[ck.length-1],lfmt=d=>sameDay?fmt(d):((d.getUTCMonth()+1)+'.'+d.getUTCDate()+' '+String(d.getUTCHours()).padStart(2,'0')+':'+String(d.getUTCMinutes()).padStart(2,'0')),endLbl=lfmt(last.d)+' · 공감 '+etNumS(last.v);
 return `<svg class=\"et-cum-svg et-like-svg\" viewBox=\"0 0 ${W} ${H}\" width=\"${W}\" height=\"${H}\" style=\"height:${H}px\" role=\"img\" aria-label=\"${E(c.title||'')} 공감 점검 추이 ${ck.length}회\">${grid}${xl}<path d=\"${area}\" fill=\"var(--chart-fill)\"/><path d=\"${d}\" fill=\"none\" stroke=\"var(--blue)\" stroke-width=\"1.7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>${tr.line}${ck.map((x,i)=>`<circle cx=\"${X(x.ms).toFixed(1)}\" cy=\"${Y(x.v).toFixed(1)}\" r=\"${i===ck.length-1?2.8:2.1}\" fill=\"var(--blue)\"/>`).join('')}<text class=\"et-cum-end${low?' et-end-low':''}\" x=\"${x1-4}\" y=\"${(low?Math.min(Y(last.v)+15,116+sh):Y(last.v)-6).toFixed(1)}\" text-anchor=\"end\">${E(endLbl)}</text></svg>${tr.pill}${tr.note}`};
const etLikeBlock=(t,ci,hm)=>{const c=t&&t.likesline;if(!c||!Array.isArray(c.checks)||c.checks.length<2)return '';return `<div class="et-cw"><div class="et-chart-head"><span class="et-ct">${E(c.title||'')}</span>${c.interp?`<span class="et-interp">${E(c.interp)}</span>`:''}</div><div class="et-cum et-like" data-ci="${ci}" data-kind="like" data-w="358">${etLikeSvg(t,358,hm)}</div></div>`};
const etGraphBlock=(t,ci,hm)=>{const k=etGraphKind(t);return k==='cum'?etCumBlock(t,ci,hm):k==='like'?etLikeBlock(t,ci,hm):''};
let etCumRO=null;
const etGraphMetrics=el=>{const ps=[...el.querySelectorAll('.et-trig')],e=el.querySelector('.et-cum-end'),c=el.getBoundingClientRect(),b=e?e.getBoundingClientRect():null;let overflow=false,hit=false;ps.forEach(p=>{const a=p.getBoundingClientRect();if(!a.width)return;if(a.left<c.left-0.5||a.right>c.right+0.5)overflow=true;if(b&&b.width&&a.left<b.right-0.5&&a.right>b.left+0.5&&a.top<b.bottom-0.5&&a.bottom>b.top+0.5)hit=true});return {overflow,hit}};
const etDrawGraph=(el,t,w,hm)=>{const k=el.dataset.kind==='like'?'like':'cum',S=(m,low)=>k==='like'?etLikeSvg(t,w,hm,m,low):etCumSvg(t,w,hm,m,low),nar=innerWidth<500;let m=nar?1:0,low=false;el.innerHTML=S(m,low);let g=etGraphMetrics(el);if(g.overflow&&m===0){m=1;el.innerHTML=S(m,low);g=etGraphMetrics(el)}if(g.overflow&&m===1){m=2;el.innerHTML=S(m,low);g=etGraphMetrics(el)}if(g.hit&&!low){low=true;el.innerHTML=S(m,low);g=etGraphMetrics(el)}el.dataset.trig=String(m);el.dataset.endlow=low?'1':'0';el.dataset.narrow=nar?'1':'0'};
const etFitCums=(v,retried)=>{if(!v||v.hidden)return;const so=etCur.so,els=v.querySelectorAll('.et-cum[data-ci]');let need=false;els.forEach(el=>{const t=so[+el.dataset.ci],k=el.dataset.kind||'cum';if(!t||(k==='cum'&&!t.cum)||(k==='like'&&!t.likesline))return;const w=Math.round(el.clientWidth);if(w<160){need=true;return}if(el.dataset.w===String(w)&&el.dataset.trig!==undefined&&el.dataset.narrow===(innerWidth<500?'1':'0'))return;el.dataset.w=String(w);etDrawGraph(el,t,w,etCur.hm)});if(need&&!retried&&!etFitCums._q){etFitCums._q=requestAnimationFrame(()=>{etFitCums._q=0;const vv=$('#v-everytime');if(vv&&!vv.hidden)etFitCums(vv,true)})}};
const etObserveCums=v=>{if(etCumRO){etCumRO.disconnect();etCumRO=null}if(typeof ResizeObserver!=='function')return;const els=v.querySelectorAll('.et-cum[data-ci]');if(!els.length)return;etCumRO=new ResizeObserver(()=>{const vv=$('#v-everytime');if(vv&&!vv.hidden)etFitCums(vv,true)});els.forEach(el=>etCumRO.observe(el))};
addEventListener('resize',()=>{const v=$('#v-everytime');if(v&&!v.hidden)etFitCums(v)});
/* 2026-12-25 #15144 그래프 검사용 훅 — 검사에서 합성(14~20일) 그래프를 그려 볼 때만 씀 */
window.__etChartTest={etCumSvg,etLikeSvg,etTextW};
const etPost=(p,withTime)=>`<li><span class="et-l">${withTime&&p.t?`<span class="et-tm">${E(p.t)}</span>`:''}<span class="et-ttl">${E(p.title)}</span></span><span class="et-num">공감 ${+p.likes||0} · 댓글 ${+p.comments||0}</span></li>`;
const etRich=s=>E(s).replace(/&#60;(\/?)strong&#62;/g,'<$1strong>');
const etSitPlain=t=>{const a=[];if(Array.isArray(t.facts_list))t.facts_list.slice(0,6).forEach(f=>{if(f&&f.text)a.push((f.date?f.date+' ':'')+(f.tag?'['+f.tag+'] ':'')+String(f.text).replace(/\*\*/g,''))});if(Array.isArray(t.situation))t.situation.filter(x=>x&&x.label&&x.text&&x.label!=='확인된 사실').forEach(x=>a.push(x.label+': '+x.text));return a.join(' / ')};
const etHiLv=lv=>lv==='긴급'||lv==='주의';
const etPostMs=(p,t)=>{const ts=String((p&&p.t)||'').trim(),f=String((t&&t.from)||''),to=String((t&&t.to)||''),base=(to||f||'2026-12-19').slice(0,10),y=+base.slice(0,4);let m;
 if(m=/^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})/.exec(ts))return new Date(Date.UTC(+m[1],+m[2]-1,+m[3],+m[4],+m[5])).getTime();
 if(m=/^(\d{1,2})\.(\d{1,2})\s+(\d{2}):(\d{2})$/.exec(ts))return new Date(Date.UTC(y,+m[1]-1,+m[2],+m[3],+m[4])).getTime();
 if(m=/^(\d{1,2})\.(\d{1,2})$/.exec(ts))return new Date(Date.UTC(y,+m[1]-1,+m[2])).getTime();
 if(m=/^(\d{2}):(\d{2})$/.exec(ts)){const d=String((f&&f===to)?f:(to||f)).slice(0,10).split('-');return new Date(Date.UTC(+d[0],+d[1]-1,+d[2],+m[1],+m[2])).getTime()}
 const d=base.split('-');return new Date(Date.UTC(+d[0],+d[1]-1,+d[2],23,59)).getTime()};
const etScore=t=>{let m=0;((t&&t.picks)||[]).concat((t&&t.more)||[]).forEach(p=>{if(!p)return;const s=(+p.likes||0)+(+p.comments||0);if(s>m)m=s});return m};
const etLatestMs=t=>{const ps=((t&&t.picks)||[]).concat((t&&t.more)||[]);let m=ps.length?Math.max(...ps.map(p=>etPostMs(p,t))):0;if(!m){const d=String((t&&t.to)||(t&&t.from)||'2026-12-19').slice(0,10).split('-');m=new Date(Date.UTC(+d[0],+d[1]-1,+d[2],23,59)).getTime()}return m};
const etSort=(a,b)=>{const ga=etHiLv(String((a&&a.level)||'평시'))?0:1,gb=etHiLv(String((b&&b.level)||'평시'))?0:1;return (ga-gb)||(etScore(b)-etScore(a))||(etLatestMs(b)-etLatestMs(a))||((+b.priority||0)-(+a.priority||0))||String(b.to||'').localeCompare(String(a.to||''))};
const etText=()=>{
 const e=M.everytime||{},d=String(e.updated||'').slice(0,10),out=[`[${campusKo()} 학생자치 브리핑 · 에브리타임 동향]${d?` (${fd(d)} 기준)`:''}`,`출처: ${ET_SRC}`];
 const S=((e.summary_by_period&&e.summary_by_period.all)||e.summary||[]).map(x=>String(x||'').replace(/<\/?strong>/g,'')).filter(Boolean);
 if(S.length)out.push('','[핵심 요약]',...S.map(x=>'- '+rpt(x)));
 const T0=(e.topics||[]).filter(Boolean).sort(etSort);
 if(T0.length){out.push('','[주요 동향]');T0.forEach(t=>{
  out.push('',`- [${t.level}] ${rpt(t.title||t.judgment||'')}`+(t.tag?` (${t.tag})`:''));
  const st=etSitPlain(t);if(st)out.push('  · '+rpt(st));
  const mt=etMetric(t);if(mt)out.push('  · 지표: '+rpt(mt));
  (t.picks||[]).forEach(x=>out.push(`  · 주요 게시글: ${rpt(x.title)} — 공감 ${+x.likes||0} · 댓글 ${+x.comments||0}`));
  (t.confirm||[]).forEach(x=>out.push('  · 업무상 확인사항: '+rpt(x)));
 });}
 const b=(e.brief||[]).filter(Boolean);
 if(b.length)out.push('','[기타 동향]',...b.map(x=>'- '+rpt(x)));
 out.push('','※ 원문·작성자·게시글 주소는 담지 않고 흐름만 정리했습니다.');
 return out.join('\n')+'\n';
};
const etExecText=()=>{
 const e=M.everytime||{},T=(e.topics||[]).filter(Boolean),B=(e.brief||[]).filter(Boolean),wm=e.mode||'평시';
 const out=[`[단국대 ${campusKo()} 에브리타임 동향 보고]`,`ㅇ 기준: ${rdate(e.collected_at||e.updated)} (모니터링 단계: ${rpt(wm)||'평시'})`];
 if(e.status==='error')out.push(`※ 수집 지연·오류: ${rpt(e.error_msg)||'원인 미상'} — 아래 내용은 이전 정상 수집본임.`);
 out.push('','1. 핵심 요약');
 const EX=((e.summary_by_period&&e.summary_by_period.all)||(Array.isArray(e.summary)?e.summary:String(e.summary||'').split(/\n+/))).map(x=>rpt(String(x||'').replace(/<\/?strong>/g,''))).filter(Boolean);
 if(EX.length)EX.forEach(x=>out.push('- '+x));else out.push('- 특이 동향 없음');
 out.push('','2. 주요 사안별 동향');
 const NM=['①','②','③','④','⑤','⑥','⑦','⑧','⑨','⑩'],S=[...T].sort(etSort);
 if(S.length)S.forEach((t,i)=>{
  out.push('',`${NM[i]||(i+1)+'.'} [${rpt(t.level)||'평시'}] ${rpt(t.title||t.judgment||'')}`+(t.tag?` (${rpt(t.tag)})`:''));
  {const st=etSitPlain(t);if(st)out.push('     - '+rpt(st))}
  const mt=etMetric(t);if(mt)out.push('     - 지표: '+rpt(mt));
  (t.picks||[]).forEach(x=>out.push(`     - 주요 게시글: ${rpt(x.title)} — 공감 ${+x.likes||0} · 댓글 ${+x.comments||0}`));
  (t.confirm||[]).forEach(x=>out.push('     - 업무상 확인사항: '+rpt(x)));
 });
 else out.push('- 해당 기간 주요 사안 없음');
 if(B.length){out.push('','3. 기타 동향');B.slice(0,2).forEach(x=>out.push('- '+rpt(x)))}
 return out.join('\n')+'\n';
};
function bindEt(v){
 v.querySelectorAll('.et-fl button').forEach(b=>b.onclick=()=>{etP=b.dataset.ep;everytime()});
 v.querySelectorAll('.et-mini-row').forEach(b=>b.onclick=()=>{const el=v.querySelector('#'+b.dataset.etGo);if(!el)return;const hd=document.querySelector('header');el.style.scrollMarginTop=Math.round((hd?hd.getBoundingClientRect().height:0)+12)+'px';try{el.scrollIntoView({block:'start',behavior:swReduce()?'auto':'smooth'})}catch{el.scrollIntoView()};el.classList.remove('et-hl');void el.offsetWidth;el.classList.add('et-hl');clearTimeout(bindEt._hl);bindEt._hl=setTimeout(()=>el.classList.remove('et-hl'),1500)});
 v.querySelectorAll('.pc-toc [data-pc-go]').forEach(b=>b.onclick=()=>{const el=pcEl(v,b.dataset.pcGo);if(!el)return;const hd=document.querySelector('header');el.style.scrollMarginTop=Math.round((hd?hd.getBoundingClientRect().height:0)+14)+'px';try{el.scrollIntoView({block:'start',behavior:swReduce()?'auto':'smooth'})}catch{el.scrollIntoView()};el.classList.remove('et-hl');void el.offsetWidth;el.classList.add('et-hl');clearTimeout(bindEt._hl);bindEt._hl=setTimeout(()=>el.classList.remove('et-hl'),1500);pcSetActive(pcTocItems(v),b.dataset.pcGo)});
 v.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',()=>etFitCums(v)));
 if(typeof syncDetails==='function')syncDetails();
 observeNew();
}
function everytime(){
 const v=$('#v-everytime');
 const etE=M.everytime||{},etEmpty=!(etE.topics&&etE.topics.length)&&!(etE.brief&&etE.brief.length);
 if(soon()||(cheoC()&&etEmpty)){v.innerHTML=tabHead('everytime','에브리타임 동향')+`<p class="soon">${soonMsg()}</p>`;v.classList.remove('pc3');return}
 if(!STAFF){v.innerHTML='';return}
 const e=M.everytime||{},T=(e.topics||[]).filter(Boolean),B=(e.brief||[]).filter(Boolean);
 const err=e.status==='error';
 const warn=err?`<div class="etwarn" role="alert">⚠️ 수집 실패: ${E(e.error_msg||'원인 미상')} — 아래 내용은 이전 정상 수집본입니다.</div>`:'';
 const bt=String(e.report_date||e.updated||'').slice(0,10),base=/^\d{4}-\d{2}-\d{2}$/.test(bt)?bt:today(),wk0=add(base,-6);
 const md=s=>s.slice(5,7)+'.'+s.slice(8,10)+'.';
 const rng={all:'전체',today:`오늘(${md(base)})`,week:`최근 7일(${md(wk0)}~${md(base)})`};
 const inP=(t,k)=>{const f=String(t.from||''),to=String(t.to||'');if(!f||!to)return k==='all';if(k==='today')return f<=base&&base<=to;if(k==='week')return to>=wk0&&f<=base;return true};
 const so=[...T].sort(etSort);
 /* 건수 칩은 실제 화면에 그리는 사안 카드 수 — 하단 기타 동향 카드(1장)를 포함해 목록 카드 수와 맞춘다(2026-12-19). */
 const etcN=B.length?1:0;
 const cnt={all:so.length+etcN,today:so.filter(t=>inP(t,'today')).length+etcN,week:so.filter(t=>inP(t,'week')).length+etcN};
 const sl=((e.summary_by_period||{})[etP]||(etP==='all'?(Array.isArray(e.summary)?e.summary:[]):[])).map(x=>String(x||'').trim()).filter(Boolean).slice(0,3);
 const xs=sl.length?`<section class="etx"><div class="etx-h"><h2>핵심 요약</h2><span class="etx-s">${E(rng[etP]||'전체')}</span></div><ul>${sl.map(l=>`<li>${etRich(l)}</li>`).join('')}</ul></section>`:'';
 const hm=String(e.updated||'').slice(11,16);
 const fline=`<div class="et-line"><div class="et-fl" role="group" aria-label="기간 선택"><button type="button" data-ep="all" aria-pressed="${etP=='all'}">전체 <b>${cnt.all}</b></button><button type="button" data-ep="today" aria-pressed="${etP=='today'}" title="${md(base)} 기준">오늘 <b>${cnt.today}</b></button><button type="button" data-ep="week" aria-pressed="${etP=='week'}" title="${md(wk0)}~${md(base)}">최근 7일<span class="et-range">(${md(wk0)}~${md(base)})</span> <b>${cnt.week}</b></button></div><div class="et-right"><div class="et-btns">${arBtn('everytime')}</div></div></div>`;
 const hd=tabHead('everytime','에브리타임 동향');
 const crit=`<p class="m et-crit">모니터링 단계 기준 — 긴급: 실제 행동·사고 발생(1시간 간격) · 주의: 집단행동이 준비되는 중(2시간) · 관심: 지켜볼 동향 있음(3시간) · 평시: 평소 상태(정기 갱신 때마다). 커뮤니티(에브리타임) 보조 기준은 사실 기준에서 한 단계만 올릴 수 있고 최대 주의까지입니다. 24시간 새 동향이 없으면 한 단계 하향, 72시간이면 평시로 복귀합니다(예정 날짜가 남아 있으면 하향 보류).<br>정렬 기준: 주의 이상 사안을 먼저 두고, 각 묶음 안에서 가장 반응 큰 글의 공감+댓글 합계 순(동점이면 최신 글 순)으로 정렬합니다.</p>`;
 const note=`<p class="m et-caution">※ 익명 커뮤니티의 특성상 일부 게시글이 전체 학생의 의견을 대표하지 않으며, 사실관계는 별도 확인이 필요합니다.</p>`;
 const foot=`<p class="m et-foot">자료 출처: ${E(ET_SRC)} · 원문 본문·작성자·게시글 주소·캡처 이미지는 싣지 않습니다.</p>`;
 if(!T.length&&!B.length){
  v.classList.remove('pc3');
  v.innerHTML=warn+hd+fline+(err?`<p class="et-none">수집에 실패해 최신 동향을 표시하지 못했습니다. ${E(e.error_msg||'원인 미상')} — 원인이 확인되면 다음 점검에서 다시 반영합니다.</p>`:`<p class="et-none">현재까지 업무상 별도 확인이 필요한 주요 동향은 없습니다.</p>`)+crit+note+foot;
  bindEt(v);if(!v.hidden)pcObserve(v);return;
 }
 const card=t=>{
  const lv=String(t.level||'평시');
  const ci=so.indexOf(t),cid=`et-card-${ci}`;
  const ch=etChips(t),bs=etGraphBlock(t,ci,hm);
  const pk=(t.picks||[]).filter(p=>p&&((+p.likes||0)+(+p.comments||0)>0)).slice(0,3),
        cf=(t.confirm||[]).filter(Boolean).slice(0,2),mr=(t.more||[]).filter(p=>p&&((+p.likes||0)+(+p.comments||0)>0)),
        en=isNewEt(t),enid=en?` data-nid="${E(NBK.everytime(etKey(t)))}"`:'';
  const top=`<div class="et-top"${enid}>${en?NEWB:''}${stgBadgeHtml(lv,TIP_STAGE_IV[lv],t.stage_reason)}${stgDefHtml(lv)}${t.tag?`<span class="et-tag">${E(t.tag)}</span>`:''}${ch}</div>`;
  const ttl=`<h3 class="et-judge et-title">${E(t.title||t.judgment||'')}</h3>`;
  const b3L=Array.isArray(t.brief3)?t.brief3.filter(x=>x&&x.label&&x.text).slice(0,3):[];
  const b3=b3L.length?`<dl class="et-b3" aria-label="3줄 요약">${b3L.map(x=>`<div><dt>${E(x.label)}</dt><dd>${E(x.text)}</dd></div>`).join('')}</dl>`:'';
  const cfB=cf.length?`<div class="et-cf"><p class="et-lab">업무상 확인사항</p><ul>${cf.map(x=>`<li>${E(x)}</li>`).join('')}</ul></div>`:'';
  const ftL=Array.isArray(t.facts_list)?t.facts_list.filter(f=>f&&f.text):[];
  const ftHtml=f=>{const tx=E(f.text||'').replace(/\*\*(.+?)\*\*/g,'<strong class="et-fact-ok">$1</strong>');const po=f.post_id?P.find(q=>q.id===String(f.post_id)):null;const body=po?`<a class="et-sit-link" href="#${slug(po)}">${tx}</a>`:tx;return `<li class="et-fact"><span class="et-fdate">${E(f.date||'')}</span>${f.tag?`<span class="et-ftag">${E(f.tag)}</span>`:''}<span class="et-ftext">${body}</span></li>`};
  const ftList=a=>`<ol class="et-facts">${a.map(ftHtml).join('')}</ol>`;
  const ftRest=ftL.length>5?ftL.slice(5):[],ftFold=ftRest.length?`<details class="et-det et-fmore"><summary data-lbl="이전 사실 ${ftRest.length}건 더 보기" data-lbl-open="이전 사실 ${ftRest.length}건 접기">이전 사실 ${ftRest.length}건 더 보기</summary>${ftList(ftRest)}</details>`:'';
  const ftB=ftL.length?`<div class="et-factsw"><p class="et-lab">확인된 사실</p>${ftList(ftL.slice(0,5))}${ftFold}</div>`:'';
  const sitL=Array.isArray(t.situation)?t.situation.filter(x=>x&&x.label&&x.text&&x.label!=='확인된 사실'):null;
  const sit=sitL&&sitL.length?`<dl class="et-sit" aria-label="미확인 사항·커뮤니티 주장">${sitL.map(x=>{const k=x.label==='확인된 사실'?'fact':x.label==='미확인 사항'?'unknown':x.label==='커뮤니티 주장'?'claim':'';const po=x.post_id?P.find(q=>q.id===String(x.post_id)):null;const tx=po?`<a class="et-sit-link" href="#${slug(po)}">${E(x.text)}</a>`:E(x.text);return `<div><dt${k?` data-k="${k}"`:''}>${E(x.label)}</dt><dd>${tx}</dd></div>`}).join('')}</dl>`:(typeof t.situation==='string'&&t.situation)?`<p class="et-sit">${E(t.situation)}</p>`:'';
  const graph=bs?`<div class="et-graph">${bs}</div>`:'';
  const dfL=Array.isArray(t.daily_flow)?t.daily_flow.filter(x=>x&&x.date):[];
  const dfKey=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})/.exec(String(s));if(m)return m[1]+'-'+m[2]+'-'+m[3];const n=/^(\d{1,2})\.(\d{1,2})/.exec(String(s));return n?('2026-'+String(+n[1]).padStart(2,'0')+'-'+String(+n[2]).padStart(2,'0')):String(s)};
  const dfShow=s=>{const k=dfKey(s);return /^\d{4}-\d{2}-\d{2}$/.test(k)?k.slice(5,7)+'.'+k.slice(8,10)+'.':String(s)};
  const dfSorted=dfL.slice().sort((a,b)=>dfKey(b.date).localeCompare(dfKey(a.date)));
  const dfRow=x=>`<li><span class="et-fd">${E(dfShow(x.date))}</span><span class="et-fn">${x.n==='-'||x.n===''||x.n==null?'-':E(String(x.n))+'건'}</span><span class="et-fg">${E(x.gist||'')}</span></li>`;
  const dfList=a=>`<ol class="et-flows">${a.map(dfRow).join('')}</ol>`;
  const dfRest=dfSorted.length>3?dfSorted.slice(3):[],dfFold=dfRest.length?`<details class="et-det et-flowmore"><summary data-lbl="이전 날짜 ${dfRest.length}일 더 보기" data-lbl-open="이전 날짜 ${dfRest.length}일 접기">이전 날짜 ${dfRest.length}일 더 보기</summary>${dfList(dfRest)}</details>`:'';
  const flow=(graph||dfL.length)?`<div class="et-flow">${dfL.length?'<p class="et-lab">날짜별 글 흐름</p>':''}${graph}${dfL.length?dfList(dfSorted.slice(0,3))+dfFold:''}</div>`:'';
  const d7=(pk.length||mr.length)?`<p class="et-lab">주요 게시글 및 세부 확산 현황</p>`+(pk.length?`<div class="et-pk"><p class="et-lab">주요 게시글</p><ul>${pk.map(p=>etPost(p,false)).join('')}</ul></div>`:'')+(mr.length?`<div class="et-mr">${pk.length?'':'<p class="et-lab">관련 글</p>'}<ul>${mr.map(p=>etPost(p,true)).join('')}</ul></div>`:''):'';
  const n7=Math.max(pk.length+mr.length,+etRelN(t)||0),scT='자유게시판 1~4면·HOT 수집 범위 기준';
  const s7=`<summary data-lbl="${scT} · 관련 글 ${n7}건 보기" data-lbl-open="${scT} · 관련 글 ${n7}건 접기">${scT} · 관련 글 ${n7}건 보기</summary>`;
  const f7=d7?`<details class="et-det et-d7">${s7}<div class="et-sec">${d7}</div></details>`:'';
  return `<section class="tp evs ettp" id="${cid}"${enid}>${top}${ttl}${b3}${cfB}${ftB}${sit}${flow}${f7}</section>`;
 };
 const L=so.filter(t=>inP(t,etP));
 const shint=`<span class="et-sorthint">· 반응 큰 순</span>`;
 const gh=etP==='all'?`<b>전체 주요 동향</b><span>${cnt.all}건</span>${shint}`:etP==='today'?`<b>오늘 주요 동향</b><span>${md(base)} 기준 · ${cnt.today}건</span>${shint}`:`<b>최근 7일 주요 동향</b><span>${md(wk0)}~${md(base)} · ${cnt.week}건</span>${shint}`;
 const body=L.length?`<div class="eth">${gh}</div>`+L.map(card).join(''):`<p class="et-none">이 기간에는 업무상 별도 확인이 필요한 주요 동향이 없습니다.</p>`;
 etCur={so,hm};
 const etc=B.length?`<section class="tp evs ettp et-etc" id="et-etc"><div class="et-top">${stgBadgeHtml('평시',TIP_STAGE_IV['평시'])}${stgDefHtml('평시')}<span class="et-tag">기타 동향</span></div><h3 class="et-judge et-title">그 밖의 게시판 흐름 ${B.length}건</h3><ul class="et-etc-list">${B.map(x=>`<li>${E(x)}</li>`).join('')}</ul></section>`:'';
 const mini=etMini(L,so);
 const tocL=L.length?`<nav class="pc-toc" aria-label="업무 참고 사안 목차"><p class="pc-h">목차</p><ol class="pc-toc-list">`+L.map((t,k)=>{const i=so.indexOf(t),lv=String(t.level||'평시');return `<li><button type="button" class="pc-toc-a" data-pc-go="et-card-${i}"><span class="pc-toc-top"><span class="pc-toc-n">사안 ${k+1}</span><span class="lv ${sev(lv)}">${E(lv)}</span></span><span class="pc-toc-t">${E(t.title||t.judgment||'')}</span></button></li>`}).join('')+`</ol></nav>`:'';
 const psum=(xs?`<section class="pc-sec">${xs}</section>`:'')+(mini?`<section class="pc-sec"><p class="pc-h">사안별 흐름</p><div class="et-minis">${mini}</div></section>`:'')+enrRefHtml();
 v.classList.add('pc3');
 v.innerHTML=warn+hd+`<p class="pc-mlabel">주요 동향 ${cnt[etP]}건 · 반응 큰 순</p>`+fline+`<div class="pc3w">`+tocL+`<div class="pc-main">`+body+etc+crit+note+foot+`</div>`+(psum?`<div class="pc-sum" aria-label="업무 참고 요약">${psum}</div>`:'')+`</div>`;
 bindEt(v);etFitCums(v);etObserveCums(v);pcTopSync();if(!v.hidden)pcObserve(v);
}
/* 자료 출처: 인스타그램 계정 + meta.press의 언론·학내 매체·유튜브 채널을 자동 집계합니다. */
const HOMEPR=new Set(['단국대학교 뉴스','The Dankook Herald','DKBS']);
const prSources=()=>{
 const map={},ORD=['언론사','학내 매체','유튜브'];
 const add=(name,yt,x,url)=>{
  const o=map[name]||(map[name]={name,yt:false,items:[],url:''});
  o.yt=o.yt||yt;
  if(!o.items.includes(x))o.items.push(x);
  if(url&&!o.url)o.url=url;
 };
 prItems().forEach(x=>{
  String(x.outlet||'').split('·').forEach(raw=>{
   let name=raw.replace(/\s*외\s*$/,'').trim();if(!name)return;
   name=name.replace(/\s*\(유튜브\)\s*/,'').replace(/^단국대학교\s*공식\s*뉴스$/,'단국대학교 뉴스').trim();
   if(!name)return;
   const yt=/\(유튜브\)/.test(raw)||(x.links||[]).some(l=>l&&l.url&&/^유튜브/.test(String(l.label||''))&&String(l.label).includes(name));
   const own=(x.links||[]).find(l=>l&&l.url&&String(l.label||'').includes(name));
   add(name,yt,x,own?own.url:'');
  });
  /* outlet에 적히지 않고 링크에만 나오는 매체(예: 아시아엔)도 출처로 잡습니다. */
  (x.links||[]).filter(l=>l&&l.url&&l.label).forEach(l=>{
   const lab=String(l.label);
   const hit=Object.keys(map).find(n=>lab.includes(n));
   if(hit){add(hit,false,x,l.url);return}
   const nm=lab.replace(/^유튜브\s*·\s*/,'').replace(/\s*\([^()]*\)\s*$/,'').trim();
   if(!nm)return;
   add(nm,/^유튜브/.test(lab),x,l.url);
  });
 });
 return Object.values(map).map(o=>{
  const items=o.items.slice().sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0);
  const link=o.url||(items.map(x=>(x.links||[]).find(l=>l&&l.url)).filter(Boolean)[0]||{}).url||'';
  const ds=items.flatMap(x=>(x.links||[]).filter(l=>String(l.label||'').includes(o.name)).map(l=>{const q=/\((\d{1,2})\.(\d{1,2})\./.exec(l.label);return q?x.date.slice(0,5)+pad(+q[1])+'-'+pad(+q[2]):x.date})).sort();
  return {name:o.name,kind:o.yt?'유튜브':(HOMEPR.has(o.name)?'학내 매체':'언론사'),n:items.length,date:ds.pop()||items[0].date,url:link};
 }).sort((a,b)=>(ORD.indexOf(a.kind)-ORD.indexOf(b.kind))||(b.n-a.n)||a.name.localeCompare(b.name));
};
/* about-public:start */
const srcLine=()=>srcTimes().filter(([k])=>k==='인스타그램'||k==='언론·유튜브').map(([k,v])=>`${k} ${stampS(v)}`).join(' · ');
const csBlock=()=>{const c=M.collection_status||{},total=c.total??M.accounts.length;
 const sum=c.has_log?`전체 ${total}개 | 확인 완료 ${c.verified||0}개 | 부분 확인 ${c.partial||0}개 | 확인 불가 ${c.failed||0}개`:`전체 ${total}개 | 확인 기록 없음`;
 const scope=c.scope=='core'?`이번 확인 범위: 주요 ${c.core_total||13}개 계정 확인(전체 ${total}개 전체 확인 아님)`:(c.scope?`이번 확인 범위: 전체 ${total}개 계정 확인`:'');
 const acc=c.accounts||{},bad=Object.keys(acc).filter(h=>acc[h]&&acc[h].status&&acc[h].status!=='verified');
 const det=bad.length?`<span class="mt">확인 불가·부분 확인: ${bad.slice(0,8).map(h=>'@'+E(h)).join(', ')}${bad.length>8?` 외 ${bad.length-8}개`:''}</span>`:'';
 const smp=!c.has_log&&c.sample?`<span class="mt">이번 확인 표본: ${c.sample.map(x=>'@'+E(x.h)+' '+E(x.reason||x.result||'')).join(' · ')}</span>`:'';
 return `<div class="cs"><b>계정별 수집 상태</b><span class="sum">${E(sum)}</span>${scope?`<span class="mt">${E(scope)}</span>`:''}${c.note?`<span class="mt">${E(c.note)}</span>`:''}${det}${smp}<span class="mt">자료별 최종 확인: ${E(srcLine())}</span></div>`};
function accounts(){
 const un=M.accounts.reduce((s,a)=>s+(a.unread||0),0),SR=prSources();
 const row=a=>{const L=P.filter(p=>p.acc.includes(a.h)),d0=L[0]?L[0].at.slice(5,10).replace('-','.')+'':'';const st=[L[0]?'최근 '+d0+' · '+L.length+'건':'12월 이후 글 없음',a.unread?'미열람 '+a.unread+'건':'',a.err?E(a.err):''].filter(Boolean).join(' ');return `<li><b><button type="button" data-org="${E(a.h)}" title="${E(a.n)} 글 ${L.length}건 보기">${E(a.n)}</button></b><a href="https://www.instagram.com/${encodeURIComponent(a.h)}/" target="_blank" rel="noopener">@${E(a.h)}</a><span>${st}</span></li>`};
 $('#ab-lead').innerHTML=`${campusLabel()} 학생자치기구의 공식 인스타그램 계정 ${M.accounts.length}곳과 언론사·학내 매체·유튜브 채널 ${SR.length}곳이 누구나 볼 수 있게 공개한 게시물·보도를 모읍니다. 주요 13개 공식 계정의 인스타그램 스토리와 하이라이트도 공지성 내용에 한해 요약해서 보여 줍니다. 원문 문구와 사진은 옮기지 않고 요약·게시 시각·계정만 싣습니다. 스토리는 게시 후 24시간 동안만 자치 소식에 보이고, 이후에는 사라집니다. 비공개 계정과 학생 개인 계정은 포함하지 않습니다.${un?` 아직 내용을 읽지 않은 글이 ${un}건 있습니다.`:''} 기구명을 누르면 그 기구의 글만 모아 봅니다. 계정을 확인한 범위(전체/주요 계정)와 시각은 아래 수집 상태에 표시합니다.`;
 $('#ab-list').innerHTML=csBlock()+['중앙','단과대학','학과','기타'].map(l=>{const G=M.accounts.filter(a=>a.lv==l);return G.length?`<p class="abg">${l} ${G.length}</p><ul class="abl">${G.map(row).join('')}</ul>`:''}).join('')+(SR.length?`<p class="abg">언론 보도 · 유튜브 ${SR.length}</p><p class="m">‘언론 보도’ 탭에 실린 기사·영상을 매체별로 묶었습니다. 보도가 늘면 여기에도 자동으로 함께 늘어납니다.</p><ul class="abl">${SR.map(o=>`<li><b>${E(o.name)}</b>${o.url?`<a href="${prSafe(o.url)}" target="_blank" rel="noopener">원문</a>`:''}<span>${E(o.kind)} · ${o.n}건 · 최근 ${fd(o.date)}</span></li>`).join('')}</ul>`:'');
 renderAboutStaff();
}
/* about-public:end */
/* 잠금 해제 안내: 잠금을 풀면 staff_enc 안 STAFF.about의 제목·본문·표를 #about 맨 아래에 그립니다.
   문구 데이터는 암호화 페이로드에만 있고 여기에는 렌더러만 둡니다. 잠그면 즉시 지웁니다. */
const abTimeOf=k=>({ig:chkAt(),press:M.updated_press,special:[String(M.updated_special||''),chkAt()].sort().pop(),et:M.updated_et}[k]||'');
const abStagesHtml=()=>{const S=stgInfo(),sp=spStage(),rows=[['자치 소식',S.instagram.level,S.instagram.reason],['일정',S.instagram.level,S.instagram.reason],['언론 보도',S.press.level,S.press.reason],['특별 보고',sp.level,sp.reason],['업무 참고',S.everytime.level,S.everytime.reason]];return `<dl class="ab-dl ab-stages">`+rows.map(([k,lv,rs])=>`<div><dt>${E(k)}</dt><dd><span class="lv ${sev(lv)}">${E(lv)}</span> <span class="ab-stgdef">${E(TIP_STAGE[lv]||'')}</span>${rs?`<span class="ab-stgre"> — ${E(rs)}</span>`:''}</dd></div>`).join('')+`</dl>`};
const abBlockHtml=b=>{if(!b||typeof b!=='object')return '';const t=String(b.type||'');
 if(t==='stages')return abStagesHtml();
 if(t==='h')return `<h4 class="abt-t">${E(b.text||'')}</h4>`;
 if(t==='p')return `<p>${E(b.text||'')}</p>`;
 if(t==='ul')return `<ul class="ab-ul">${(b.items||[]).map(x=>`<li>${E(x)}</li>`).join('')}</ul>`;
 if(t==='dl')return `<dl class="ab-dl">${(b.rows||[]).map(r=>`<div><dt>${E(r[0])}</dt><dd>${E(r[1])}</dd></div>`).join('')}</dl>`;
 if(t==='table')return `<div class="abtw"><table class="abt"><thead><tr>${(b.head||[]).map(x=>`<th>${E(x)}</th>`).join('')}</tr></thead><tbody>${(b.rows||[]).map(r=>`<tr>${(r||[]).map((c,i)=>i===0?`<th>${E(c)}</th>`:`<td>${E(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 if(t==='times')return `<dl class="ab-dl ab-times">${(b.items||[]).filter(x=>Array.isArray(x)&&x[1]&&abTimeOf(x[1])).map(x=>`<div><dt>${E(x[0])}</dt><dd>${E(stampS(abTimeOf(x[1])))}</dd></div>`).join('')}</dl>`;
 return '';
};
function renderAboutStaff(){
 const old=$('#ab-staff');
 if(LOCKED||!STAFF||!STAFF.about){if(old)old.remove();return}
 const d=$('#about');if(!d)return;
 const wrap=d.firstElementChild;if(!wrap)return;
 let box=old;
 if(!box){box=document.createElement('div');box.id='ab-staff';box.className='abs ab-staff';const ac=wrap.querySelector('.ac');if(ac)wrap.insertBefore(box,ac);else wrap.appendChild(box)}
 const A=STAFF.about;
 box.innerHTML=`<h3 id="ab-staff-h">${E(A.title||'')}</h3>`+(A.lead?`<p class="m">${E(A.lead)}</p>`:'')+(A.items||[]).map(it=>`<details class="ab-st"${it.open?' open':''}><summary>${E(it.title||'')}</summary>${(it.blocks||[]).map(abBlockHtml).join('')}</details>`).join('');
 const fpOn=!!fpRec(),fpShow=fpIsMobile()&&(fpOn||(FP_SUP===true&&!fpNoSup()));
 if(fpShow)box.innerHTML+=`<div class="ab-fp" id="ab-fp"><h4 class="abt-t">${FP_LABEL}</h4><p class="ab-fp-st">이 휴대폰: <strong>${fpOn?'켜짐':'꺼짐'}</strong></p>${fpOn?`<p class="m">자물쇠를 누르면 지문을 확인한 뒤 바로 엽니다. 패스키와 감싼 키는 이 기기에만 저장됩니다.</p><button type="button" class="b" id="fp-off">지문으로 열기 끄기</button>`:''}</div>`;
}

/* 언론 보도: meta.press 공개 목록 (학생·학생자치기구 관련 주요 언론·학내 매체 보도). */
const PRC={'학생자치':'#1d458f','학생·캠퍼스':'#1f6b60'},prc=c=>PRC[c]||'var(--mute)',PCATS=['전체','학생자치','학생·캠퍼스'];
const prItems=()=>((M.press&&Array.isArray(M.press.items))?M.press.items:[]).slice().sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0);
/* 특별보고 사안(meta.special.topics)의 press 키를 meta.press 항목과 연결합니다. 문자열은 제목 일부·전체, {date,title}은 날짜까지 맞춥니다. */
const prHit=keys=>{
 const L=((M.press&&Array.isArray(M.press.items))?M.press.items:[]);
 if(!keys||!keys.length)return [];
 const ks=(Array.isArray(keys)?keys:[keys]).map(k=>typeof k=='string'?{t:k.trim(),d:''}:{t:String((k&&k.title)||'').trim(),d:String((k&&k.date)||'').trim()}).filter(k=>k.t);
 if(!ks.length)return [];
 return L.filter(x=>{const T=String(x.title||'');return ks.some(k=>(!k.d||x.date==k.d)&&(T.includes(k.t)||k.t.includes(T)))}).slice().sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0);
};
const prSafe=u=>/^https?:\/\//.test(u)?E(u):'#';
const prHay=x=>[x.title,x.summary,x.outlet,x.cat,x.date,...(x.points||[])].join(' ').toLowerCase();
const prCard=(x,idx)=>{const pn=NEW.press.has(prKey(x)),pni=pn?` data-nid="${E(NBK.press(prKey(x)))}"`:'';return `<article class="prc"${idx!=null?` id="prc-${idx}"`:''}${pni}><div${pni}><p class="k">${pn?NEWB:''}<span class="tag" style="--t:${prc(x.cat)}">${E(x.cat)}</span><span>${E(fd(x.date))}</span><span>${E(x.outlet)}</span></p><h2>${E(x.title)}</h2></div>${x.summary?`<p class="t">${E(x.summary)}</p>`:''}${(x.points||[]).length?`<ul class="ev-pt">${x.points.map(p=>`<li>${E(p)}</li>`).join('')}</ul>`:''}${x.legal?legalBox(x.legal):''}${(x.links||[]).length?`<div class="prl">${x.links.map(l=>`<a class="b" href="${prSafe(l.url)}" target="_blank" rel="noopener">${E(l.label||'원문')}</a>`).join('')}</div>`:''}</article>`};
const prText=()=>{
 const out=[`[단국대 ${campusKo()} 학생·자치기구 언론 보도]`,`ㅇ 기준: ${rdate(M.updated_press||M.updated)}`];
 prItems().forEach((x,i)=>{
  out.push('',`${i+1}. [${rpt(x.cat)}] ${rpt(x.title)}`);
  out.push(`     - 일시·매체: ${fd(x.date)} · ${String(x.outlet||'').trim()}`);
  if(x.summary)out.push('     - 요약: '+rpt(x.summary));
  const pt=(x.points||[]).filter(Boolean);
  if(pt.length){out.push('     - 핵심 요지:');pt.forEach(p=>out.push('       · '+rpt(p)))}
  if(x.legal){const g=x.legal;out.push('     - 법적 참고:');if(g.basis)out.push('       · 관련 법령: '+rpt(g.basis));if(g.issues)out.push('       · 법적 쟁점: '+rpt(g.issues));if(g.response)out.push('       · 대응 방향: '+rpt(g.response));if(g.note)out.push('       · 유의: '+rpt(g.note))}
  const lk=(x.links||[]).filter(l=>l&&l.url).map(l=>`${rpt(l.label||'원문')} ${l.url}`).join(' / ');
  if(lk)out.push('     - 원문: '+lk);
 });
 return out.join('\n')+'\n';
};
/* 언론 보도 요약 칸: ① 분류별 건수(실제 목록에서 센 숫자·지금 적용된 필터 기준 표시) ② 최근 매체(최근 순·중복 없이 최대 10개) */
const prSumHtml=L=>{
 if(!L||!L.length)return '';
 const all=prItems(),cnt={},order=[];
 all.forEach(x=>{const c=String(x.cat||'');if(!order.includes(c))order.push(c)});
 L.forEach(x=>{const c=String(x.cat||'');cnt[c]=(cnt[c]||0)+1});
 const base=PCATS.slice(1),cats=[...base.filter(c=>all.some(x=>x.cat===c)),...order.filter(c=>!base.includes(c))];
 const media=[],seen=new Set();
 L.forEach(x=>{String(x.outlet||'').split('·').forEach(raw=>{const nm=raw.trim().replace(/\s*외\s*$/,'').trim();if(!nm||seen.has(nm))return;seen.add(nm);media.push(nm)})});
 const MM=media.slice(0,10),note=prCat==='전체'?'전체 보도 기준':`필터 ${prCat} 기준`;
 let out=`<section class="pc-sec"><p class="pc-h">분류별 건수 <span class="pc-hn">${E(note)}</span></p><ul class="pc-kv">`+cats.map(c=>`<li><span class="pc-kv-k">${E(c)}</span><b class="pc-kv-v">${cnt[c]||0}건</b></li>`).join('')+`</ul></section>`;
 if(MM.length)out+=`<section class="pc-sec"><p class="pc-h">최근 매체</p><ul class="pc-ml">`+MM.map(nm=>`<li>${E(nm)}</li>`).join('')+`</ul></section>`;
 return `<div class="pc-sum" aria-label="언론 보도 요약">${out}${enrRefHtml()}</div>`;
};
function press(){
 if(soon()||(cheoC()&&!prItems().length)){$('#v-press').innerHTML=tabHead('press','언론 보도')+`<p class="soon">${soonMsg()}</p>`;return}
 const v=$('#v-press'),all=prItems(),L=prCat=='전체'?all:all.filter(x=>x.cat==prCat),ps=M.press||{};
 const fl=`<div class="f prf" id="pr-f" role="group" aria-label="분류 선택">${PCATS.map(c=>`<button type="button" data-pc="${E(c)}" aria-pressed="${c==prCat}">${E(c)}</button>`).join('')}</div>`;
 const listHtml=all.length?(L.length?L.map((x,i)=>prCard(x,i)).join(''):'<p class="t m" style="padding:26px 0">이 분류에 해당하는 언론 보도가 없습니다.</p>'):'<p class="t m" style="padding:26px 0">현재 수록된 언론 보도가 없습니다.</p>';
 const tocL=L.length?`<nav class="pc-toc" aria-label="언론 보도 목차"><p class="pc-h">목차</p><ol class="pc-toc-list">`+L.map((x,i)=>`<li><button type="button" class="pc-toc-a" data-pc-go="prc-${i}"><span class="pc-toc-top"><span class="pc-toc-n">보도 ${i+1}</span></span><span class="pc-toc-t pc-toc-2l">${E(x.title)}</span></button></li>`).join('')+`</ol></nav>`:'';
 v.classList.toggle('pc3',all.length>0);
 v.innerHTML=tabHead('press','언론 보도',arBtn('press'))+(all.length?`<p class="pc-mlabel">보도 ${L.length}건 · 최신순</p>`:'')+fl+(all.length?`<div class="pc3w">`+tocL+`<div class="pc-main">`+listHtml+`</div>`+prSumHtml(L)+`</div>`:listHtml);
 v.querySelectorAll('#pr-f button').forEach(b=>b.onclick=()=>{prCat=b.dataset.pc;press()});
 v.querySelectorAll('.pc-toc [data-pc-go]').forEach(b=>b.onclick=()=>{const el=pcEl(v,b.dataset.pcGo);if(!el)return;const hd=document.querySelector('header');el.style.scrollMarginTop=Math.round((hd?hd.getBoundingClientRect().height:0)+14)+'px';try{el.scrollIntoView({block:'start',behavior:swReduce()?'auto':'smooth'})}catch{el.scrollIntoView()};pcSetActive(pcTocItems(v),b.dataset.pcGo)});
 observeNew();pcTopSync();if(!v.hidden)pcObserve(v);
}
const link=p=>p?ig(p):location.href.split('#')[0];
function open(p,fromHist){
 if(NEW && NEW.feed && NEW.feed.has(p.id))markSeenNid(NBK.feed(p.id));   /* 자세히(모달)로 연 게시물은 봤음으로 */
 const d=$('#dlg'),S=shown.includes(p)?shown:P,i=S.indexOf(p);d.innerHTML=`<div class="dd"><img alt="${E(p.img)}" src="${src(p)}" onerror="this.closest('.dd').classList.add('noimg')"><div><div class="dx"><button class="b" id="dp" aria-label="이전 게시물" ${i?'':'hidden'}>${ar(L_)}</button><button class="b" id="dn" aria-label="다음 게시물" ${i<S.length-1?'':'hidden'}>${ar(R_)}</button><button class="b" id="dx" aria-label="닫기">${ar(X_)}</button></div><span class="k"><span class="tag" style="--t:${tc(p.cat)}">${E(p.cat)}</span>${E(org(p))} · ${fd(p.at)}${p.at.slice(11)=='00:00'?'':' '+p.at.slice(11)}</span><h2>${E(p.title)}</h2><p>${jd(p.sum)}</p>${rjHtml(p.rule_detail)}${p.check?`<p class="ckb"><b>내용 불일치</b>${E(p.check)}</p>`:''}<dl>${(p.facts||[]).map(f=>`<div><dt>${E(f[0])}</dt><dd>${jd(f[1])}</dd></div>`).join('')}${kpi(p)?`<div><dt>반응</dt><dd>${kpi(p)}</dd></div>`:''}</dl>${news(p)}<div class="ac"><a class="b go" href="${ig(p)}" target="_blank" rel="noopener">인스타그램 원문</a>${spOf(p).length?`<a class="b" id="dsp" href="#${spAnchor(spOf(p)[0])}">특별 보고 보기</a>`:''}</div></div></div>`;
 $('#dx').onclick=()=>closeDlg();$('#dp').onclick=()=>open(S[i-1],true);$('#dn').onclick=()=>open(S[i+1],true);d.onkeydown=e=>{if(e.key=='ArrowLeft'&&i)open(S[i-1],true);if(e.key=='ArrowRight'&&i<S.length-1)open(S[i+1],true)};
 const dsp=$('#dsp');if(dsp)dsp.onclick=e=>{e.preventDefault();const u=dsp.getAttribute('href');dlgPushed=false;d.close();location.hash=u};
 selPost=p;try{if(location.hash!='#'+slug(p)){postHash=true;if(histMode==='push'&&!fromHist){history.pushState({post:slug(p)},'','#'+slug(p));dlgPushed=true}else history.replaceState(null,'','#'+slug(p))}}catch(e){}
 if(!d.open)d.showModal();d.scrollTop=0;$('#dx').focus({preventScroll:true});
}
const closeDlg=()=>{const d=$('#dlg');if(!d.open)return;if(dlgPushed){dlgPushed=false;postHash=false;d.close();try{history.back()}catch{}}else d.close()};
$('#dlg').onclick=e=>{if(e.target==$('#dlg'))closeDlg()};
$('#dlg').addEventListener('close',()=>{selPost=null;postHash=false;const back=dlgPushed;dlgPushed=false;if(back){try{history.back()}catch{};return}if(!selSp){try{if(location.hash.startsWith('#p-'))history.replaceState(null,'','#'+tabNow())}catch(e){}}else{try{history.replaceState(null,'','#'+selSp)}catch(e){}}});$('#mc').onclick=()=>$('#man').close();$('#ax').onclick=()=>$('#about').close();$('#about').onclick=e=>{if(e.target==$('#about'))$('#about').close()};
const up=()=>{const t=today();return ev().filter(e=>e.s>=t&&e.s<=add(t,3)).sort((a,b)=>a.s<b.s?-1:a.s>b.s?1:0)};
function head(){
 const t=today(),n=P.filter(p=>p.at.slice(0,10)==t).length,td=on(t).length;
 const nxs=td?[]:[...new Set(ev().filter(e=>e.s>t).map(e=>e.s))].sort(),nx=nxs[0]||'',N=nx?on(nx):[];
 LEAD={t,n,td,nx,N};
 paintUpd();
 {const z=kstNow(),kz=`${z.y}-${pad(z.m)}-${pad(z.d)}`;$('#dt').textContent=`${z.m}월 ${z.d}일 ${W[dt(kz).getDay()]}요일`}paintTrefs();
 if(soon()){const l=$('#lead');if(l)l.innerHTML=''}
 paintLead();
}
/* 첫 화면 요약 한 줄(2026-12-18): 날짜 아래에 규정 확인·새 글·오늘 일정 순으로 바로가기 버튼을 두고, 0건인 항목은 감춥니다.
   오늘 일정이 0건이면 다음 일정이 있는 날을 "12.20.(일) 일정 ○건"으로 보여 주고, 14시간 넘게 갱신이 멈춘 상태에서는 '새 글'을 감춥니다. */
/* 2026-12-18 밤 9차: 휴대폰(700px 미만)은 `특별 보고 3 › · 규정 4 › · 새 글 2 › · 일정 7 ›`처럼 짧게 한 줄에, 700px 이상은 전체 문구를 한 줄에 보여 줍니다. 숫자만 굵게 표시합니다. */
const leadItems=()=>{if(!LEAD)return [];const{t,n,td,nx,N}=LEAD,out=[];
 /* 2026-12-19: 바로 아래 .sp 박스에 특별 보고가 이미 있어 첫 화면 요약 줄에서는 뺀다. */
 const rc=ruleCount();if(rc)out.push({k:'rule',n:rc,lf:'규정 확인 필요',ls:'규정 확인 필요'});
 if(!isStale()&&n)out.push({k:'new',n,lf:'새 글',ls:'새 글'});
 if(td)out.push({k:'sched',n:td,lf:'오늘 일정',ls:'오늘 일정',d:t});
 else if(N&&N.length)out.push({k:'sched',n:N.length,lf:`${fd(nx)} 일정`,ls:`${fd(nx)} 일정`,d:nx});
 return out};
const leadItemFull=x=>`${x.lf} ${x.n}건`;
const leadText=()=>leadItems().map(leadItemFull).join(' · ');
const leadHtml=()=>{const I=leadItems();return I.map((x,i)=>`<span class="lw"><button type="button" class="lk" data-lk="${x.k}"${x.d?` data-d="${x.d}"`:''}><span class="lf">${E(x.lf)} <b>${x.n}</b>건</span><span class="ls">${E(x.ls)} <b>${x.n}</b>건</span><span class="la" aria-hidden="true">›</span></button>${i<I.length-1?'<span class="lsep" aria-hidden="true">·</span>':''}</span>`).join('')};
const paintLead=()=>{const l=$('#lead');if(!l||!LEAD)return;const h=leadHtml();if(l.dataset.h===h)return;l.dataset.h=h;l.innerHTML=h};
leadTick=()=>paintLead();
/* 2026-12-25 #15112 공유 링크 정리 — 공개 화면은 그 화면 주소, 잠긴 화면(특별 보고·업무 참고·#sp-사안·#et)은 첫 화면 주소로 공유하고 소개 문구를 함께 붙인다(비밀번호·잠금 값은 넣지 않는다). */
const SHARE_TITLE='단국 학생자치 브리핑',SHARE_DESC='단국대 죽전·천안 학생자치기구의 공식 인스타그램 소식과 행사 일정, 관련 언론 보도를 매일 한 화면에 정리해 보여 드립니다.',SHARE_BASE='https://vfminbae-code.github.io/dku-student-briefing/';
const shareHome=()=>SHARE_BASE+(cheoC()?'?c=cheonan':'');
const shareIntro=()=>`[${SHARE_TITLE}]\n${SHARE_DESC}`;
const shareUrl=()=>{const d=$('#dlg');if(d&&d.open&&selPost)return home()+'#'+slug(selPost);const t=tabNow(),h=location.hash.slice(1);if(t=='special'||t=='everytime'||h=='et'||h.startsWith('sp-'))return shareHome();return home()+'#'+t};
const sharePayload=()=>{const url=shareUrl();return{title:SHARE_TITLE,text:shareIntro(),url}};
$('#cl').onclick=async()=>{gcEvent(GC_EVENTS.link);const{title,text,url}=sharePayload();const coarse=(()=>{try{return !!(window.matchMedia&&matchMedia('(pointer: coarse)').matches)}catch{return false}})();if(coarse&&typeof navigator.share==='function'){try{await navigator.share({title,text,url});return}catch(e){if(e&&e.name==='AbortError')return}}copy(text+'\n'+url,'소개 문구와 링크를 복사했습니다.')};
const CR=['시국선언','회계·의결','학사','모집','공간·생활','행사'],cr=p=>{const i=CR.indexOf(p.cat);return i<0?3:i};
const dayText=()=>{const t=String(M.report_date||M.updated).slice(0,10),k=P[0]?P[0].at.slice(0,10):t,U=up().filter(e=>e.s<=add(t,1)).sort((a,b)=>a.s+(a.time||'99')<b.s+(b.time||'99')?-1:1),np=P.filter(p=>p.at.slice(0,10)==t).sort((a,b)=>cr(a)-cr(b));
 const line=t=>{const s=spStat(t),d=t.change_detail&&s!='변동 없음'?t.change_detail:(spBrief(t)[0]||'');return `- ${rpt(t.short||t.title)} (${spStatLabel(t)})${d?': '+decl(d):''}`};
 return [`[${campusKo()} 학생자치 브리핑] ${rdateKo(t)}`,`ㅇ 자료 기준: ${srcTimes().map(([k,v])=>`${k} ${stamp(v)}`).join(' · ')}`,...(T_.length?['','1. 주요 변동사항',...T_.map(line)]:[]),'',`${T_.length?2:1}. 신규 게시물${np.length?' ('+fd(k)+')':''}`,...(np.length?np.map(p=>`- ${org(p)}: ${p.title}`):[`- 없음 (최근 게시 ${fd(k)})`]),'',`${T_.length?3:2}. 오늘·내일 일정`,...(U.length?U.map(e=>`- ${fd(e.s)}${e.time?' '+e.time:''} ${e.t}`):['- 해당 없음']),'','※ 세부 내용',home()].join('\n')+'\n'};
if($('#cs'))$('#cs').onclick=()=>copy(dayText(),'요약을 복사했습니다. 카카오톡이나 메일에 붙여 넣으세요.');
/* 이미지 검색: 작은 색상 격자를 비교 */
const N=14,cv=document.createElement('canvas');cv.width=cv.height=N;const cx=cv.getContext('2d',{willReadFrequently:true});
const sig=(b,x,y,w,h)=>{cx.imageSmoothingQuality='high';cx.drawImage(b,x,y,w,h,0,0,N,N);const d=cx.getImageData(0,0,N,N).data,v=[];for(let i=0;i<d.length;i+=4)v.push(d[i],d[i+1],d[i+2]);const m=[0,1,2].map(c=>v.reduce((s,q,i)=>i%3==c?s+q:s,0)/(N*N));let z=0;const r=v.map((q,i)=>{const t=q-m[i%3];z+=t*t;return t});z=Math.sqrt(z)||1;return{r:r.map(t=>t/z),m}};
const sim=(a,b)=>a.r.reduce((s,t,i)=>s+t*b.r[i],0)-Math.hypot(...a.m.map((t,i)=>t-b.m[i]))/600;
let S;const sigs=()=>S??=Promise.all(P.map(async p=>{try{const b=await createImageBitmap(await(await fetch(src(p))).blob());return{p,r:b.height/b.width,g:sig(b,0,0,b.width,b.height)}}catch{return null}})).then(x=>x.filter(Boolean));
async function find(f){
 if(!f||!f.type.startsWith('image/'))return toast('이미지 파일을 골라 주세요.');
 $('#st').textContent='비슷한 이미지를 찾고 있습니다.';
 try{let b=await createImageBitmap(f);const R=await sigs(),k=Math.min(1,600/Math.max(b.width,b.height));b=await createImageBitmap(b,{resizeWidth:Math.max(1,Math.round(b.width*k)),resizeHeight:Math.max(1,Math.round(b.height*k)),resizeQuality:'high'});
 const C={},rs=[...new Set(R.map(x=>x.r.toFixed(2)))];
 for(const r of rs){const L=C[r]=[sig(b,0,0,b.width,b.height)];for(const q of [1,.85,.7]){const w=b.width*q,h=w*r;if(h>b.height*1.01)continue;const sy=Math.max(1,(b.height-h)/24),xs=q==1?[0]:[0,(b.width-w)/2,b.width-w];for(let y=0;y<=b.height-h+.1;y+=sy)for(const x of xs)L.push(sig(b,x,y,w,h))}}
 hit=R.map(x=>({p:x.p,s:Math.max(...C[x.r.toFixed(2)].map(c=>sim(c,x.g)))})).sort((a,b)=>b.s-a.s).slice(0,6);window.__hit=hit.map(h=>[h.p.id,h.s]);
 if(hitUrl)URL.revokeObjectURL(hitUrl);hitUrl=URL.createObjectURL(f);$('#q').value='';feed()}catch(e){hit=null;feed();toast('이 이미지는 읽지 못했습니다. JPG나 PNG로 다시 시도해 주세요.')}
}
$('#im').onchange=e=>{find(e.target.files[0]);e.target.value=''};$('#iml').onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();$('#im').click()}};
addEventListener('paste',e=>{const f=[...e.clipboardData.files].find(f=>f.type.startsWith('image/'));if(f){location.hash='feed';find(f)}});
addEventListener('dragover',e=>e.preventDefault());addEventListener('drop',e=>{e.preventDefault();const f=e.dataTransfer.files[0];if(f){location.hash='feed';find(f)}});
$('.q').onsubmit=e=>{e.preventDefault();$('#q').blur()};
const FK='dku.filter.v1';
const saveFilt=()=>{try{ssSet(FK,JSON.stringify({q:$('#q').value,c:cat,o:$('#org').value,p:$('#per').value,r:ruleOnly}))}catch(e){}};
$('#q').oninput=()=>{hit=null;saveFilt();feed()};$('#org').onchange=$('#per').onchange=()=>{hit=null;saveFilt();feed()};
const cats=()=>$('#cats').innerHTML=['전체',...['행사','공간·생활','모집','회계·의결','학사'].filter(c=>P.some(p=>p.cat==c))].map(c=>`<button aria-pressed="${c==cat}" data-c="${E(c)}">${E(c)}</button>`).join('');
const reset=()=>{hit=null;cat='전체';$('#q').value=$('#org').value='';$('#per').value='0';recentOnly=true;snkOpen=false;ruleOnly=false;saveFilt();cats();feed()};
const menu=o=>{$('#menu').hidden=!o;$('#sh').setAttribute('aria-expanded',o)};addEventListener('keydown',e=>e.key=='Escape'&&menu(false));
/* 첫 화면 요약 바로가기(2026-12-18): 누르면 해당 탭으로 가고, 필터를 켠 뒤에는 목록·선택한 날짜가 보이도록 스크롤합니다. */
const scrollUnderHeader=el=>{if(!el)return;const hd=document.querySelector('header');el.style.scrollMarginTop=Math.round((hd?hd.getBoundingClientRect().height:0)+12)+'px';el.scrollIntoView({block:'start'})};
const scrollToList=()=>requestAnimationFrame(()=>scrollUnderHeader(document.querySelector('#v-feed .col')));
/* 규정 확인 필터를 켜거나 첫 화면 요약에서 들어오면 목록 맨 위로 부드럽게 이동하고 목록 위쪽을 잠깐 강조합니다(2026-12-18 밤 9차). */
let hlT=0;
const flashList=()=>{const l=$('#list');if(!l)return;l.classList.remove('hl');void l.offsetWidth;l.classList.add('hl');clearTimeout(hlT);hlT=setTimeout(()=>l.classList.remove('hl'),1300)};
const smoothToListTop=()=>requestAnimationFrame(()=>{const l=document.querySelector('#v-feed .col');if(!l)return;const hd=document.querySelector('header');l.style.scrollMarginTop=Math.round((hd?hd.getBoundingClientRect().height:0)+10)+'px';try{l.scrollIntoView({block:'start',behavior:swReduce()?'auto':'smooth'})}catch{l.scrollIntoView()}});
const leadGo=(k,d)=>{
 if(k=='special'){go('special');return}
 if(k=='rule'){
  hit=null;cat='전체';$('#q').value='';$('#org').value='';$('#per').value='0';recentOnly=true;snkOpen=false;ruleOnly=true;
  saveFilt();cats();go('feed');feed();smoothToListTop();flashList();return
 }
 if(k=='new'){
  hit=null;cat='전체';$('#q').value='';$('#org').value='';recentOnly=true;snkOpen=false;ruleOnly=false;$('#per').value='1';
  saveFilt();cats();go('feed');feed();scrollToList();return
 }
 if(k=='sched'){
  const t=d||today();sel=t;mon=t.slice(0,7);deOpen=false;go('schedule');schedule();
  requestAnimationFrame(()=>{const H=Math.round((document.querySelector('header')?.getBoundingClientRect().height||0)+12);
   const cell=document.querySelector('#v-schedule [data-s="'+t+'"]'),day=document.querySelector('#v-schedule .day');
   const absTop=el=>el.getBoundingClientRect().top+scrollY;
   /* 날짜 선택과 그날 일정 목록이 함께 보이면 날짜 칸을, 아니면 일정 목록 머리를 기준으로 스크롤합니다. */
   const yCell=cell?absTop(cell)-H:0,dayTop=day?absTop(day)-yCell:0;
   scrollUnderHeader((cell&&day&&dayTop>0&&dayTop<innerHeight-180)?cell:(day||cell))});
 }
};
document.addEventListener('click',e=>{const b=e.target.closest('button');menu(b?.id=='sh'&&$('#menu').hidden);if(!b)return;
 const _sb=b.closest('#csw');if(_sb){if(b.dataset.c&&b.dataset.c!==CAMPUS)switchCampus(b.dataset.c);return}
 if(b.dataset.lk){leadGo(b.dataset.lk,b.dataset.d);return}
 if(b.id=='lock'){if(soon()){if(LOCKED)lockDialog('');else lockNow();return}if(LOCKED){const op=()=>{if(fpIsMobile()&&fpRec())fpTryUnlock('');else{if(!fpIsMobile())fpClear();lockDialog('')}};if(ENC||!ENC_URL)op();else encLoad().then(op)}else lockNow();return}
 if(b.id=='fp-off'){fpDisable();return}
 if(b.id=='fpb-on'){fpEnable();return}
 if(b.id=='fpb-no'){fpDecline();fpHideOffer();return}
 if(b.dataset.tab){go(b.dataset.tab);return}
 if('about' in b.dataset||'src' in b.dataset){openAbout('src' in b.dataset);return}
 if(b.dataset.allread){markAllSeen(b.dataset.allread);return}
 if(b.id=='snk'){snkOpen=!snkOpen;feed();return}
 if(b.id=='rnb'){ruleOnly=!ruleOnly;hit=null;saveFilt();feed();if(ruleOnly){smoothToListTop();flashList()}return}
 if(b.id=='de-more'){deOpen=!deOpen;week();return}
 if(b.id=='more'){recentOnly=!recentOnly;feed();return}
 if(b.dataset.d){day=b.dataset.d;week();return}
 if(b.dataset.s){sel=b.dataset.s;markDaySeen(sel);schedule();$(`[data-s="${sel}"]`)?.focus({preventScroll:true});return}
 if(b.dataset.jump){const j=b.dataset.jump;sel=j;mon=j.slice(0,7);schedule();$(`[data-s="${j}"]`)?.focus({preventScroll:true});return}
 if(b.dataset.m){if(b.dataset.m=='0'){sel=today();mon=sel.slice(0,7)}else{const[y,m]=mon.split('-').map(Number);mon=key(new Date(y,m-1+ +b.dataset.m,1)).slice(0,7)}schedule();return}
 if(b.dataset.id){const p=P.find(p=>p.id==b.dataset.id);p&&open(p)}
 else if(b.dataset.c){cat=b.dataset.c;hit=null;saveFilt();cats();feed()}
 else if(b.dataset.org){const d=$('#about');if(d.open)d.close();reset();$('#org').value=b.dataset.org;feed();go('feed');try{history.replaceState(null,'','#feed')}catch{}}
 else if(b.id=='rs'||b.id=='hx')reset()});
const V=['feed','schedule','press','special','everytime'];
/* 탭 전환 애니메이션과 스와이프 터치 피드백. 화면·디자인은 그대로 두고 transform·opacity만 잠깐 씁니다. */
const SW_MS=240,SW_EASE='cubic-bezier(0.22, 1, 0.36, 1)';
let swAnim=null,swAnimEl=null,swTimer=0,swSeq=0,swInit=false;
const swReduce=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
const swCur=()=>document.querySelector('main > section:not([hidden])');
const swResetEl=el=>{if(!el)return;el.style.transform='';el.style.opacity='';el.style.willChange='';el.style.transition=''};
const swStop=()=>{swSeq++;if(swAnim){try{swAnim.cancel()}catch{}}swAnim=null;if(swTimer){clearTimeout(swTimer);swTimer=0}swResetEl(swAnimEl);swAnimEl=null};
function swPlay(el,frames,dur){
 swStop();const id=++swSeq;
 el.style.willChange='transform, opacity';
 let a;try{a=el.animate(frames,{duration:dur,easing:SW_EASE,fill:'none'})}catch{swResetEl(el);return}
 swAnim=a;swAnimEl=el;
 const done=()=>{if(id!==swSeq)return;if(swTimer){clearTimeout(swTimer);swTimer=0}swAnim=null;swAnimEl=null;swResetEl(el)};
 a.finished.then(done).catch(()=>{});
 swTimer=setTimeout(()=>{if(id!==swSeq)return;try{a.cancel()}catch{}done()},dur+120);
}
function swEnter(el,dir){
 if(!el||swReduce())return;
 const shift=Math.round(Math.min(56,Math.max(36,innerWidth*.12)));
 swPlay(el,[{transform:`translate3d(${dir*shift}px,0,0)`,opacity:0},{transform:'translate3d(0,0,0)',opacity:1}],SW_MS);
}
function swSnap(el){
 if(!el)return;
 const from=getComputedStyle(el).transform;
 if(swReduce()||from==='none'){swResetEl(el);return}
 swResetEl(el);
 swPlay(el,[{transform:from},{transform:'translate3d(0,0,0)'}],220);
}
/* 접기·펼치기 문구: 열림/닫힘에 따라 '접기'/'펼쳐 보기'로 바뀝니다. */
const syncDetails=()=>{document.querySelectorAll('details').forEach(d=>{const sm=d.querySelector(':scope>summary');if(!sm)return;if(sm.hasAttribute('data-fixed'))return;if(!sm.dataset.base&&!sm.dataset.lbl){sm.dataset.base=sm.textContent.trim()}
 if(sm.dataset.lbl){const a=sm.dataset.lbl,o=sm.dataset.lblOpen||a.replace('펼쳐 보기','접기').replace('펼치기','접기');sm.textContent=(d.open&&!(spPrintPrev!==null&&d.closest('#v-special .spx')))?o:a}
 else if(sm.dataset.base){sm.textContent=sm.dataset.base+(d.open?' · 접기':' · 펼쳐 보기')}})};
document.addEventListener('toggle',e=>{if(e.target&&e.target.tagName=='DETAILS')syncDetails()},true);
/* 탭·스크롤 위치 기억: 새로고침해도 보던 화면(탭·위치) 그대로 */
const LASTTAB='dku.lastTab',POSKEY='dku.pos';
const ssGet=k=>{try{return sessionStorage.getItem(k)}catch(e){return null}};
const ssSet=(k,v)=>{try{sessionStorage.setItem(k,v)}catch(e){}};
const tabNow=()=>{const el=swCur();return el&&el.id.startsWith('v-')?el.id.slice(2):'feed'};
let pendingY=null,posT=0,postHash=false,histMode='push',dlgPushed=false;
const setPos=(t,y)=>ssSet(POSKEY,JSON.stringify({t,y:Math.round(y)}));
const savePos=()=>setPos(tabNow(),window.scrollY||0);
const restorePos=()=>{if(pendingY==null)return;const y=pendingY;pendingY=null;let n=0;
 const put=()=>{window.scrollTo(0,y);if(Math.abs((window.scrollY||0)-y)>2&&++n<12)setTimeout(put,120);else savePos()};
 put()};
addEventListener('scroll',()=>{if(posT)return;posT=setTimeout(()=>{posT=0;savePos()},180)},{passive:true});
/* 휴대폰(≤760px): 아래로 스크롤하면 상단 로고·기준 시각·이용 안내/공유 줄을 접고 메뉴 탭 줄만 남깁니다. 위로 스크롤하거나 최상단 근처(y≤16)로 오면 펼치고, 토글 직후 180ms 동안은 다시 토글하지 않아 떨림·무한 토글을 막습니다(2026-12-18). */
const hdMq=matchMedia('(max-width:760px)');
let hdLastY=window.scrollY||0,hdRaf=0,hdCool=0;
const hdCompact=on=>{const hd=document.querySelector('header');if(!hd||hd.classList.contains('compact')===on)return;hd.classList.toggle('compact',on);hdCool=Date.now();if(on)menu(false);if(!stRaf)stRaf=requestAnimationFrame(spSticky)};
const hdStep=()=>{hdRaf=0;const y=window.scrollY||0;if(!hdMq.matches){hdCompact(false);hdLastY=y;return}if(y<=16){hdCompact(false);hdLastY=y;return}const dy=y-hdLastY;hdLastY=y;if(Date.now()-hdCool<180)return;const hd=document.querySelector('header');if(!hd)return;const c=hd.classList.contains('compact');if(!c&&y>56&&dy>8)hdCompact(true);else if(c&&dy<-8)hdCompact(false)};
addEventListener('scroll',()=>{if(hdRaf)return;hdRaf=requestAnimationFrame(hdStep)},{passive:true});
if(hdMq.addEventListener)hdMq.addEventListener('change',()=>{if(!hdMq.matches)hdCompact(false);hdLastY=window.scrollY||0});
addEventListener('pagehide',savePos);addEventListener('beforeunload',savePos);
try{if('scrollRestoration' in history)history.scrollRestoration='manual'}catch(e){}
function keepTab(v){
 ssSet(LASTTAB,v);
 const d=$('#dlg');
 if(!postHash&&!(d&&d.open)){try{if(location.hash!='#'+v){if(histMode==='push')history.pushState({v},'','#'+v);else history.replaceState(null,'','#'+v)}}catch(e){}}
 setPos(v,0);
}
function go(h){
 const oldEl=swCur(),old=oldEl&&oldEl.id.startsWith('v-')?oldEl.id.slice(2):null;
 const v=V.includes(h)&&(h!='special'||T_.length||soon()||!LOCKED)?h:'feed';
 if(v!='special')selSp='';
 V.forEach(x=>$('#v-'+x).hidden=x!=v);
 document.querySelectorAll('nav button').forEach(a=>a.dataset.tab==v?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 if(v=='everytime'&&ENC&&!M.everytime&&!etAutoDone)everytime();
 scrollTo(0,0);
 if(v=='special'&&!stRaf)stRaf=requestAnimationFrame(spSticky);
 pcObserve(v=='special'||v=='press'||v=='everytime'?$('#v-'+v):null);
 keepTab(v);
 observeNew();
 const first=!swInit;swInit=true;
 if(old&&old!==v){if(oldEl)swResetEl(oldEl);if(!first){const L=vTabs(),a=L.indexOf(old),b=L.indexOf(v);if(a>=0&&b>=0)swEnter($('#v-'+v),b>a?1:-1)}}
 if(gcFirst||old!==v||gcForceNext){gcFirst=false;gcForceNext=false;gcPage(v)}
 if(pendingY!=null)restorePos();
}
/* 모바일 좌우 스와이프: 왼쪽으로 밀면 다음 탭, 오른쪽으로 밀면 이전 탭. */
const navb=t=>document.querySelector('nav button[data-tab="'+t+'"]');
const vTabs=()=>V.filter(t=>{const b=navb(t);return b&&!b.hidden});
const swOver=()=>!!document.querySelector('dialog[open]')||!$('#menu').hidden||!!document.getElementById('splash');
const swScroll=n=>{for(let e=n;e&&e.nodeType==1;e=e.parentElement){const s=getComputedStyle(e);if(/^(auto|scroll|overlay)$/.test(s.overflowX)&&e.scrollWidth>e.clientWidth+2)return true}return false};
const SW={on:false,x:0,y:0,t:0,horiz:false,el:null};
const swEnd=()=>{SW.on=false;SW.horiz=false;SW.el=null};
const swOffset=(dx,el)=>{
 const cur=el&&el.id.startsWith('v-')?el.id.slice(2):'',L=vTabs(),i=L.indexOf(cur),j=i+(dx<0?1:-1);
 const edge=i<0||j<0||j>=L.length,max=edge?12:44,f=.38*(edge?.2:1);
 return Math.max(-max,Math.min(max,dx*f));
};
document.addEventListener('touchstart',e=>{
 const prev=SW.horiz?SW.el:null;swEnd();if(prev)swSnap(prev);
 if(e.touches.length!==1||swOver()||swScroll(e.target))return;
 const t=e.touches[0];SW.x=t.clientX;SW.y=t.clientY;SW.t=Date.now();SW.on=true;
},{passive:true});
document.addEventListener('touchmove',e=>{
 if(!SW.on)return;
 if(e.touches.length!==1){const el=SW.horiz?SW.el:null;swEnd();if(el)swSnap(el);return}
 const t=e.touches[0],dx=t.clientX-SW.x,dy=t.clientY-SW.y;
 if(!SW.horiz){
  if(Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)*1.2){
   const el=swCur();if(!el){swEnd();return}
   swStop();SW.el=el;SW.horiz=true;el.style.willChange='transform';
  }else if(Math.abs(dy)>10&&Math.abs(dy)>Math.abs(dx)*1.2){swEnd();return}
  else return;
 }
 SW.el.style.transform=`translate3d(${swOffset(dx,SW.el).toFixed(1)}px,0,0)`;
},{passive:true});
document.addEventListener('touchcancel',()=>{const el=SW.horiz?SW.el:null;swEnd();if(el)swSnap(el)},{passive:true});
document.addEventListener('touchend',e=>{
 if(!SW.on)return;
 const el=SW.horiz?SW.el:null,t=e.changedTouches&&e.changedTouches[0];
 if(!t){swEnd();if(el)swSnap(el);return}
 const dx=t.clientX-SW.x,dy=t.clientY-SW.y;
 const ok=el&&Date.now()-SW.t<=600&&Math.abs(dx)>=60&&Math.abs(dx)>Math.abs(dy)*1.5&&!(e.touches&&e.touches.length>1)&&!swOver();
 if(ok){
  const cur=el.id.startsWith('v-')?el.id.slice(2):'',L=vTabs(),i=L.indexOf(cur),j=i+(dx<0?1:-1);
  if(i>=0&&j>=0&&j<L.length){
   swEnd();swResetEl(el);go(L[j]);
   const b=navb(L[j]);if(b)b.scrollIntoView({behavior:'smooth',inline:'center',block:'nearest'});
   return;
  }
 }
 swEnd();if(el)swSnap(el);
},{passive:true});
let firstRoute=true;
/* 이용 안내 안의 자료 출처 섹션으로 연결합니다(예전 #accounts 주소 포함). */
const openAbout=src=>{const d=$('#about');if(!d.open){gcEvent(GC_EVENTS.about);d.showModal()}d.scrollTop=0;if(src)requestAnimationFrame(()=>{const el=$('#ab-src');if(el)d.scrollTop+=el.getBoundingClientRect().top-d.getBoundingClientRect().top-14})};
function route(){
 gcHash();
 const prevMode=histMode;histMode='none';
 try{
 const raw=location.hash.slice(1),h=raw=='et'?'everytime':raw;  /* #et는 내부 참고 탭의 짧은 주소 */
 const dlgEl=$('#dlg');if(dlgEl&&dlgEl.open&&!h.startsWith('p-')){dlgPushed=false;dlgEl.close()}
 if(h=='accounts'){postHash=false;go('feed');openAbout(true);return}
 const spHash=h.startsWith('sp-')?h:'';
 if(LOCKED&&(h=='special'||h=='everytime'||spHash)){
  postHash=false;STAFF_PENDING=h=='everytime'?'everytime':'special';if(spHash)selSp=spHash;
  if(soon()){go('feed');lockDialog(STAFF_PENDING);return}
  if(!ENC&&ENC_URL){encLoad().then(()=>{if(LOCKED)route()});return}
  if(etRestoreSession(true)){STAFF_PENDING=''}else{
   go('feed');
   if(ENC&&fpRec()&&!fpIsMobile())fpClear();
   if(ENC&&fpRec()&&etCan()&&!etAutoDone&&!FP_BUSY)fpTryUnlock(STAFF_PENDING);else if(ENC&&etPwGet()&&etCan()&&!etAutoDone){if(!etAutoBusy)etAuto()}else lockDialog(STAFF_PENDING);
   return;
  }
 }
 let t=h;
 if(!h){const s=ssGet(LASTTAB);if(s&&V.includes(s))t=s}
 if(firstRoute){
  firstRoute=false;
  const target=V.includes(t)&&(t!='special'||T_.length||!LOCKED)?t:'feed';
  let p=null;try{p=JSON.parse(ssGet(POSKEY)||'null')}catch(e){}
  /* 같은 탭으로 돌아오는 경우(새로고침 포함)에만 저장해 둔 스크롤 위치를 되돌립니다. */
  if(p&&typeof p.y=='number'&&p.t===target&&p.y>0)pendingY=Math.round(p.y);
 }
 postHash=h.startsWith('p-');
 const sp=h.startsWith('sp-')?h:'';
 if(sp){postHash=true;selSp=sp}
 go(sp?'special':t);
 postHash=false;
 if(h.startsWith('p-')){const p=P.find(p=>slug(p)==h);p&&open(p,true)}
 if(sp)requestAnimationFrame(()=>{const el=document.getElementById(sp);if(el)scrollUnderHeader(el)});
 }finally{histMode=prevMode}
}
let _rtHref='',_rtAt=0;
const _onHist=()=>{const k=location.href,n=Date.now();if(k===_rtHref&&n-_rtAt<150)return;_rtHref=k;_rtAt=n;route()};
const _histScroll=()=>{const h=location.hash.slice(1);if(V.includes(h)||h=='et'||h.startsWith('sp-'))scrollTo(0,0)};
addEventListener('hashchange',()=>{_onHist();_histScroll()});
addEventListener('popstate',()=>{_onHist();_histScroll()});
/* 제목을 누르면 소식 탭 첫 화면으로 */
const toTop=()=>{try{scrollTo({top:0,behavior:'smooth'})}catch{scrollTo(0,0)}};
const goHome=()=>{const c=swCur();if(!c||c.id!='v-feed')go('feed');try{if(location.hash&&location.hash!='#feed')history.replaceState(null,'','#feed')}catch{}ssSet(LASTTAB,'feed');setPos('feed',0);toTop()};
const homeEl=$('#homebtn');
if(homeEl){homeEl.addEventListener('click',goHome)}
const dataFail=()=>{document.querySelectorAll('main > section').forEach(s=>{s.hidden=s.id!=='v-feed'});const l=$('#lead');if(l)l.innerHTML='<span class="ldf">자료를 불러오지 못했습니다. 새로고침해 주세요</span>';for(const id of ['#list','#de']){const e=$(id);if(e)e.innerHTML=''}const st=$('#st');if(st){st.style.display='none';st.innerHTML=''}for(const id of ['#dt']){const e=$(id);if(e)e.innerHTML=''}const u=$('#upd');if(u)u.textContent='단국대학교 학생팀';document.querySelectorAll('nav button[data-tab]').forEach(b=>{b.disabled=true});const el=$('#stale');if(el){el.hidden=false;el.textContent='자료를 불러오지 못했습니다. 새로고침해 주세요'}};
/* ── 2026-12-25 천안캠퍼스 1단계: 캠퍼스 전환 버튼(스크롤 숨김·토스트)·캠퍼스별 자료 동적 로드 ── */
let CSW_BUSY=false,cswHid=false,cswAcc=0,cswLastY=0,cswLastH=0,cswStopT=0,cswToastT=0,cswProgT=null;
const cswEl=()=>$('#csw');
const cswBtns=()=>{const b=cswEl();return b?[...b.querySelectorAll('button[data-c]')]:[]};
const cswBlocked=()=>{try{return !!(document.querySelector('dialog[open]')||($('#menu')&&!$('#menu').hidden)||($('#lv-tip')&&!$('#lv-tip').hidden)||(document.activeElement&&document.activeElement.id==='q'))}catch(e){return false}};
const cswPaint=()=>{const b=cswEl();if(!b)return;const off=cswBlocked()||cswHid;b.classList.toggle('csw-off',off);b.setAttribute('aria-hidden',off?'true':'false');cswBtns().forEach(x=>{x.tabIndex=off?-1:0});};
const cswToast=t=>{const e=$('#csw-toast');if(!e)return;e.textContent=t;e.hidden=false;clearTimeout(cswToastT);cswToastT=setTimeout(()=>{e.hidden=true},1500);};
/* 2026-12-25(#14506): 다른 캠퍼스 자료를 받는 중 0.3초 이상 걸릴 때만 머리말 바로 아래에 얇은 진행선을 보여 줍니다. */
const cswProg=on=>{const e=$('#csw-prog');if(!e)return;if(on){if(cswProgT!==null)return;cswProgT=setTimeout(()=>{cswProgT=null;const el=$('#csw-prog');if(el)el.hidden=false},300)}else{if(cswProgT!==null){clearTimeout(cswProgT);cswProgT=null}e.hidden=true}};
addEventListener('scroll',()=>{const y=window.scrollY||0,hd=document.querySelector('header'),hh=hd?Math.round(hd.getBoundingClientRect().height):0;
 const dy=y-cswLastY,dh=cswLastH?hh-cswLastH:0,adj=dy-dh;cswLastY=y;cswLastH=hh;   /* 머리말 접힘·펼침으로 문서가 밀린 양(dh)은 사용자 스크롤에서 뺀다 */
 if(y<=0){cswHid=false;cswAcc=0;clearTimeout(cswStopT);cswPaint();return}
 if(adj>0){cswAcc+=adj;if(cswAcc>=80){cswHid=true;cswPaint()}}
 else if(adj<0){cswAcc=0;if(cswHid){cswHid=false;cswPaint()}}
 clearTimeout(cswStopT);cswStopT=setTimeout(()=>{cswStopT=0;if(cswHid){cswHid=false;cswPaint()}},600);
},{passive:true});
try{new MutationObserver(()=>cswPaint()).observe(document.body,{subtree:true,attributes:true,attributeFilter:['open','hidden']})}catch(e){}
document.addEventListener('focusin',()=>cswPaint());
document.addEventListener('focusout',()=>setTimeout(cswPaint,0));
/* 사진 로드 실패(캡처 단계) — 깨진 그림 대신 회색 자리 표시 */
document.addEventListener('error',e=>{const i=e.target;if(!i||i.tagName!=='IMG')return;const box=i.closest('.i')||i.closest('.dd');if(box)box.classList.add('noimg')},true);

const DATA_BY={},UNLOCKED_BY={};
/* 2026-12-25 3차 최적화: 확인 시각·자료 버전(data_v)은 status.json 한 파일에 둡니다(캠퍼스별, 시각만).
   첫 화면은 status.json을 짧은 캐시(cache:'no-cache')로 먼저 받아 data_v로 자료 주소(?v=data_v)를 정하고,
   실패하면(미니앱·오프라인) status.js(window.BRIEFING_STATUS)로 넘어갑니다. 둘 다 없으면 시각 없이 자료만 그립니다. */
let STATUS=null,DATA_V='';
const stCampus=()=>{const s=STATUS&&STATUS.campus;return (s&&s[CAMPUS])||{}};
const loadStatusJs=()=>new Promise((res,rej)=>{try{const sc=document.createElement('script');sc.src='status.js';sc.onload=()=>res(window.BRIEFING_STATUS||null);sc.onerror=()=>rej(new Error('script'));document.head.appendChild(sc)}catch(e){rej(e)}});
const loadStatus=async()=>{if(STATUS)return STATUS;try{const j=window.__dkuStatusP?await window.__dkuStatusP:await (await fetch('status.json',{cache:'no-cache'})).json();if(j&&typeof j==='object'){STATUS=j;DATA_V=String(j.data_v||'');return STATUS}}catch(e){}
 try{const j=await loadStatusJs();if(j&&typeof j==='object'){STATUS=j;DATA_V=String(j.data_v||'');return STATUS}}catch(e){}
 STATUS={};return STATUS};
const applyStatus=()=>{const c=stCampus();if(!c||!c.updated)return;['updated','updated_ig','updated_press','updated_et','updated_special','status_asof'].forEach(k=>{if(c[k])M[k]=c[k]});
 if(c.checked_at){M.collection_status=M.collection_status||{};M.collection_status.checked_at=c.checked_at}
 const lc=c.last_check||{};
 if(lc.instagram||lc.press){M.source_status=M.source_status||{};if(lc.instagram){(M.source_status.instagram=M.source_status.instagram||{}).last_check=lc.instagram}if(lc.press){(M.source_status.press=M.source_status.press||{}).last_check=lc.press}}
 if(lc.everytime&&M.source_status&&M.source_status.everytime)M.source_status.everytime.last_check=lc.everytime};
const dataVer=()=>DATA_V||APP_VER;
/* 2026-12-25(#14720·#14807): 링크·창 이름과 첫 화면 제목은 '단국 학생자치 브리핑' 하나로 고정하고, 머리말(h1) 제목만 캠퍼스명을 붙인다. */
const SITE_TITLE='단국 학생자치 브리핑',SITE_DESC='단국대학교 죽전·천안캠퍼스 학생자치기구 소식·일정 브리핑';
function applyCampusChrome(){
 document.documentElement.setAttribute('data-campus',CAMPUS);
 const nm=campusKo()+' 학생자치 브리핑';
 document.title=SITE_TITLE;
 const og=document.querySelector('meta[property="og:title"]');if(og)og.setAttribute('content',SITE_TITLE);
 const od=document.querySelector('meta[property="og:description"]');if(od)od.setAttribute('content',SITE_DESC);
 const tc=document.querySelector('meta[name="theme-color"]');if(tc)tc.setAttribute('content',CAMPUS==='cheonan'?'#a68d5e':'#14284F');
 if(/github\.io$/.test(location.host)){const mf=document.querySelector('link[rel="manifest"]');if(mf)mf.setAttribute('href',CAMPUS==='cheonan'?'manifest-cheonan.json':'manifest.json');
  const ico=CAMPUS==='cheonan'?'assets/icon-32-cheonan.png':'assets/icon-32.png';
  const apt=CAMPUS==='cheonan'?'assets/icon-192-cheonan.png':'assets/icon-192.png';
  document.querySelectorAll('link[rel="icon"]').forEach(l=>l.setAttribute('href',ico));
  document.querySelectorAll('link[rel="apple-touch-icon"]').forEach(l=>l.setAttribute('href',apt));}
 document.querySelectorAll('h1 .ko').forEach(el=>{el.textContent=nm});
 document.querySelectorAll('#about .in').forEach(el=>{if(el.dataset.campusTxt==null)el.dataset.campusTxt=el.innerHTML;el.innerHTML=el.dataset.campusTxt.replace(/죽전/g,campusKo())});
 try{ET_SRC='단국대학교 '+campusLabel()+' 에브리타임 자유게시판·HOT 게시글'}catch(e){}
 const sw=$('#csw');if(sw){sw.querySelectorAll('button[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===CAMPUS?'true':'false'));}
}
const loadCampusData=c=>new Promise((res,rej)=>{
 const B=DATA_BY[c];if(B)return res(B);
 const s=document.createElement('script');
 s.src='data-'+c+'.js'+(dataVer()?'?v='+dataVer():'');
 s.onload=()=>{const b=window.BRIEFING_DATA;if(b&&typeof b==='object'){DATA_BY[c]=b;res(b)}else rej(new Error('data'))};
 s.onerror=()=>rej(new Error('load'));
 document.head.appendChild(s);
});
const validData=B=>!!(B&&typeof B==='object'&&Array.isArray(B.posts)&&B.meta&&typeof B.meta==='object'&&Array.isArray(B.meta.accounts));
async function switchCampus(nextCampus){
 const next=nextCampus||otherCamp(CAMPUS);
 if(CSW_BUSY||next===CAMPUS)return;CSW_BUSY=true;
 const btns=cswBtns();btns.forEach(x=>{x.disabled=true;x.setAttribute('aria-busy','true')});
 cswProg(true);
 const wasUnlocked=!LOCKED;
 try{
  if(!LOCKED)UNLOCKED_BY[CAMPUS]=STAFF||{};
  /* 잠금을 풀어 둔 상태라면 다른 캠퍼스 자료도 준비한다(백그라운드 로드가 끝나기 전이면 이때 바로 받아 같은 키로 푼다). */
  if(wasUnlocked)await etOtherReady(next);
  let B;try{B=await loadCampusData(next)}catch(e){toast('자료를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.');return}
  if(!validData(B)){toast('자료를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.');return}
  CAMPUS=next;DATA_BY[next]=B;window.BRIEFING_DATA=B;
  try{const ld=$('#lockdlg');if(ld&&ld.open)ld.close()}catch(e){}
  try{history.replaceState(null,'',location.pathname+(CAMPUS==='cheonan'?'?c=cheonan':'')+location.hash)}catch(e){}
  applyCampusChrome();await bootApp(B);
  cswHid=false;cswAcc=0;cswPaint();
  cswToast(campusLabel()+'로 바뀌었습니다');
  if(wasUnlocked&&LOCKED&&!['special','everytime'].includes(tabNow())){if(fpIsMobile()&&fpRec())fpTryUnlock('');else lockDialog('')}
 }finally{cswProg(false);btns.forEach(x=>{x.disabled=false;x.removeAttribute('aria-busy')});CSW_BUSY=false}
}
function bootApp(B){
 P=[];M={accounts:[]};A={};ST_=[];T_=[];PBASE.clear();STAFF=null;ENC=null;ENC_URL='';ENC_LOAD=null;ENC_ERR=false;LOCKED=true;etAutoDone=false;etAutoBusy=false;
 /* 2026-12-25(#14506): 잠금 해제 때 M(meta)과 게시물에 합쳐 넣는 잠금 자료가 캐시(DATA_BY)를 오염시키지 않도록 작업용 복사본으로 그립니다. */
 try{B=JSON.parse(JSON.stringify(B))}catch(e){}
 cat='전체';hit=null;day='';sel='';mon=null;shown=[];selSp='';selPost=null;ruleOnly=false;deOpen=false;snkOpen=false;recentOnly=true;etP='all';prCat='전체';LEAD=null;S=undefined;
 try{
  const p=B.posts.slice(),m=B.meta;
  P=p.sort((a,b)=>a.at<b.at?1:-1);M=m;applyStatus();ST_=Array.isArray(B.stories)?B.stories.slice().sort((a,b)=>String(a.at||'')<String(b.at||'')?1:-1):[];ENC=B.staff_enc&&B.staff_enc.ct?B.staff_enc:null;LOCKED=true;ENC_URL=(soon()||ENC||typeof B.staff_enc_url!=='string'||!B.staff_enc_url)?'':(B.staff_enc_url+(B.staff_enc_url.indexOf('?')<0?encVer():''));M.accounts.forEach(a=>A[a.h]=a);admAll(p,m);P.forEach(x=>PBASE.set(x.id,{sum:x.sum,facts:(x.facts||[]).map(f=>Array.isArray(f)?f.slice():f)}));
  const legacy=!ENC&&((M.special&&M.special.topics)||B.everytime);
  if(legacy){const lm={};if(B.meta.updated_special)lm.updated_special=B.meta.updated_special;if(B.meta.updated_et)lm.updated_et=B.meta.updated_et;if(B.meta.source_status&&B.meta.source_status.everytime)lm.source_status={everytime:B.meta.source_status.everytime};applyStaff({v:1,meta:lm,special:B.meta.special,everytime:B.everytime||null,posts:{}});}
  initSeen();
  const pc={};P.forEach(p=>(p.acc||[]).forEach(a=>pc[a]=(pc[a]||0)+1));
  $('#org').innerHTML='<option value="">모든 기구</option>'+['중앙','단과대학','학과','기타'].map(l=>`<optgroup label="${l}"><option value="@${l}">${l} 전체</option>${M.accounts.filter(a=>a.lv==l).map(a=>{const n=pc[a.h]||0;return `<option value="${E(a.h)}"${n?'':' class="z0"'}>${E(a.n)}${n?'':' (0)'}</option>`}).join('')}</optgroup>`).join('');
  try{const f=JSON.parse(ssGet(FK)||'null');if(f){$('#q').value=f.q||'';cat=f.c||'전체';$('#org').value=f.o||'';$('#per').value=f.p||'0';ruleOnly=!!f.r}}catch(e){}
  const initUI=()=>{
   etRestoreSession(false);
   if(UNLOCKED_BY[CAMPUS]&&LOCKED){try{applyStaff(UNLOCKED_BY[CAMPUS]);etAutoDone=true}catch(e){}}
   enrAboutApply();paintLockBtn();paintTabs();head();week();cats();feed();schedule();special();everytime();accounts();press();syncDetails();stale();paintBadges();route();
   if(ENC&&etPwGet()&&etCan()&&!etAutoDone)etAuto();fpSupport().then(()=>{if(!LOCKED)renderAboutStaff()})};
  let encSaved=false;try{encSaved=!!(sessionStorage.getItem(etSKey(CAMPUS))||etPwGet())}catch(e){encSaved=!!etPwGet()}
  /* 세션 복원(같은 창 새로고침)이나 '이 기기에서 기억하기'가 있을 때만 암호문을 미리 불러온다 — 공개 첫 화면은 불러오지 않는다. */
  if(ENC||!ENC_URL||!encSaved){initUI();return Promise.resolve()}
  return encLoad().then(initUI);
 }catch(e){dataFail();return Promise.resolve()}
}
applyCampusChrome();
requestAnimationFrame(()=>requestAnimationFrame(()=>document.documentElement.classList.add('csw-ready')));
/* 선택한 캠퍼스 자료만 내려받는다: 죽전은 data-cheonan.js를, 천안은 data-jukjeon.js를 불러오지 않는다. */
loadStatus().then(()=>loadCampusData(CAMPUS)).then(B=>{if(validData(B)){window.BRIEFING_DATA=B;bootApp(B)}else dataFail()}).catch(()=>dataFail());
}
