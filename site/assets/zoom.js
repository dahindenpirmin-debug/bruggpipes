/* Image zoom for BRUGG Pipes pages: click any content picture to open it full screen.
   Zoom with the + / - buttons, mouse wheel, double click or pinch; drag to pan; arrows or swipe for the next picture; Esc closes.
   No external requests; the larger file comes from data-full when present. */
(function(){
"use strict";
// every content picture qualifies, except logos, icons, pictures inside links or buttons, and the viewer itself
function ok(i){if(!i||i.tagName!=='IMG'||i.closest('.zm,a,button,video,footer,.brand,[data-nozoom]'))return false;
  var src=i.getAttribute('src')||'';if(!src||/logo|favicon|\.svg(\?|$)/i.test(src))return false;
  var w=i.naturalWidth||i.width;return !(i.complete&&w&&w<80);}
function all(){return [].slice.call(document.querySelectorAll('img')).filter(ok);}
var imgs=[];
var css=document.createElement('style');
css.textContent='img.zoomable{cursor:zoom-in}'+
'.zm{position:fixed;inset:0;z-index:9999;background:rgba(14,18,32,.94);display:none;touch-action:none;user-select:none;-webkit-user-select:none}'+
'.zm.on{display:block}.zm-stage{position:absolute;inset:56px 0 64px;overflow:hidden;display:flex;align-items:center;justify-content:center}'+
'.zm-stage img{max-width:none;max-height:none;transform-origin:0 0;position:absolute;left:0;top:0;cursor:grab;image-rendering:auto;box-shadow:0 10px 40px rgba(0,0,0,.5);background:#fff}'+
'.zm-stage img.drag{cursor:grabbing}'+
'.zm-bar{position:absolute;left:0;right:0;top:0;height:56px;display:flex;align-items:center;gap:8px;padding:0 14px;color:#fff;font:600 14px Inter,system-ui,sans-serif}'+
'.zm-bar .sp{flex:1}.zm button{font:600 18px Inter,system-ui,sans-serif;color:#fff;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);min-width:42px;height:40px;padding:0 12px;cursor:pointer}'+
'.zm button:hover,.zm button:focus-visible{background:rgba(255,255,255,.25);outline:none}'+
'.zm-cap{position:absolute;left:0;right:0;bottom:0;min-height:64px;padding:12px 20px;color:#e6e9f2;font:400 15px/1.4 Inter,system-ui,sans-serif;text-align:center}'+
'.zm-nav{position:absolute;top:50%;transform:translateY(-50%);height:64px!important;font-size:28px!important}.zm-prev{left:12px}.zm-next{right:12px}'+
'.zm-pct{min-width:52px;text-align:center;opacity:.85}'+
'@media (max-width:600px){.zm-nav{display:none}.zm-bar{gap:5px;padding:0 8px}.zm button{min-width:38px;padding:0 9px}}';
document.head.appendChild(css);
var zm=document.createElement('div');zm.className='zm';zm.setAttribute('role','dialog');zm.setAttribute('aria-modal','true');zm.setAttribute('aria-label','Picture viewer');
zm.innerHTML='<div class="zm-bar"><span class="zm-count"></span><span class="sp"></span><button type="button" class="zm-out" aria-label="Zoom out">−</button><span class="zm-pct">100%</span><button type="button" class="zm-in" aria-label="Zoom in">+</button><button type="button" class="zm-fit" aria-label="Fit to screen">Fit</button><button type="button" class="zm-x" aria-label="Close">×</button></div>'+
'<div class="zm-stage"><img alt=""></div><button type="button" class="zm-nav zm-prev" aria-label="Previous picture">‹</button><button type="button" class="zm-nav zm-next" aria-label="Next picture">›</button><div class="zm-cap"></div>';
document.body.appendChild(zm);
var stage=zm.querySelector('.zm-stage'),big=stage.querySelector('img'),cap=zm.querySelector('.zm-cap'),cnt=zm.querySelector('.zm-count'),pct=zm.querySelector('.zm-pct');
var idx=0,fit=1,s=1,x=0,y=0,last=null;
function caption(i){var f=i.closest('figure');var c=f&&f.querySelector('figcaption');var t=c?[].map.call(c.childNodes,function(n){return n.textContent;}).join(' '):(i.alt||'');return t.replace(/\s+/g,' ').trim();}
function apply(){big.style.transform='translate('+x+'px,'+y+'px) scale('+s+')';pct.textContent=Math.round(s/fit*100)+'%';}
function clamp(){var W=stage.clientWidth,H=stage.clientHeight,w=big.naturalWidth*s,h=big.naturalHeight*s;
  x=w<=W?(W-w)/2:Math.min(0,Math.max(W-w,x));y=h<=H?(H-h)/2:Math.min(0,Math.max(H-h,y));}
function reset(){var W=stage.clientWidth,H=stage.clientHeight,nw=big.naturalWidth||1,nh=big.naturalHeight||1;
  fit=Math.min(W/nw,H/nh);if(fit>3)fit=3;s=fit;clamp();apply();}
function zoomAt(f,cx,cy){var ns=Math.min(fit*8,Math.max(fit,s*f));var r=stage.getBoundingClientRect();cx=(cx==null?r.width/2:cx-r.left);cy=(cy==null?r.height/2:cy-r.top);
  x=cx-(cx-x)*ns/s;y=cy-(cy-y)*ns/s;s=ns;clamp();apply();}
function show(i){idx=(i+imgs.length)%imgs.length;var im=imgs[idx];big.onload=reset;big.onerror=function(){if(big.src!==im.currentSrc){big.src=im.currentSrc||im.src;}};
  big.src=im.getAttribute('data-full')||im.currentSrc||im.src;big.alt=im.alt||'';cap.textContent=caption(im);cnt.textContent=(idx+1)+' / '+imgs.length;
  var multi=imgs.length>1;zm.querySelector('.zm-prev').hidden=!multi;zm.querySelector('.zm-next').hidden=!multi;if(big.complete&&big.naturalWidth)reset();}
function open(i){last=document.activeElement;zm.classList.add('on');document.documentElement.style.overflow='hidden';show(i);zm.querySelector('.zm-x').focus();}
function close(){zm.classList.remove('on');document.documentElement.style.overflow='';big.removeAttribute('src');if(last&&last.focus)last.focus();}
function mark(root){[].forEach.call((root||document).querySelectorAll?(root||document).querySelectorAll('img'):[],function(im){if(im.classList.contains('zoomable')||!ok(im))return;
  im.classList.add('zoomable');im.setAttribute('tabindex','0');if(!im.getAttribute('role'))im.setAttribute('role','button');im.setAttribute('aria-label','Enlarge picture'+(caption(im)?': '+caption(im):''));});}
function openFor(im){imgs=all();var i=imgs.indexOf(im);if(i<0){imgs=[im];i=0;}open(i);}
document.addEventListener('click',function(e){var im=e.target;if(im&&im.tagName==='IMG'&&im.classList.contains('zoomable')&&ok(im)){e.preventDefault();openFor(im);}});
document.addEventListener('keydown',function(e){var im=e.target;if((e.key==='Enter'||e.key===' ')&&im&&im.tagName==='IMG'&&im.classList.contains('zoomable')){e.preventDefault();openFor(im);}});
mark(document);
document.addEventListener('load',function(e){if(e.target&&e.target.tagName==='IMG')mark(e.target.parentNode);},true);
if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){if(n.nodeType===1){if(n.tagName==='IMG')mark(n.parentNode);else mark(n);}});});}).observe(document.body,{childList:true,subtree:true});
zm.querySelector('.zm-x').addEventListener('click',close);zm.querySelector('.zm-in').addEventListener('click',function(){zoomAt(1.5);});
zm.querySelector('.zm-out').addEventListener('click',function(){zoomAt(1/1.5);});zm.querySelector('.zm-fit').addEventListener('click',reset);
zm.querySelector('.zm-prev').addEventListener('click',function(){show(idx-1);});zm.querySelector('.zm-next').addEventListener('click',function(){show(idx+1);});
stage.addEventListener('click',function(e){if(e.target===stage)close();});
stage.addEventListener('wheel',function(e){e.preventDefault();zoomAt(e.deltaY<0?1.2:1/1.2,e.clientX,e.clientY);},{passive:false});
big.addEventListener('dblclick',function(e){if(s>fit*1.05)reset();else zoomAt(2.5,e.clientX,e.clientY);});
document.addEventListener('keydown',function(e){if(!zm.classList.contains('on'))return;
  if(e.key==='Escape')close();else if(e.key==='ArrowRight')show(idx+1);else if(e.key==='ArrowLeft')show(idx-1);else if(e.key==='+'||e.key==='=')zoomAt(1.5);else if(e.key==='-')zoomAt(1/1.5);else if(e.key==='0')reset();});
window.addEventListener('resize',function(){if(zm.classList.contains('on'))reset();});
// drag, pinch and swipe with pointer events
var pts={},start=null,pinch=null,moved=false;
stage.addEventListener('pointerdown',function(e){if(e.target!==big&&Object.keys(pts).length===0&&e.pointerType==='mouse')return;stage.setPointerCapture(e.pointerId);pts[e.pointerId]={x:e.clientX,y:e.clientY};moved=false;
  var k=Object.keys(pts);if(k.length===1){start={px:e.clientX,py:e.clientY,x:x,y:y};big.classList.add('drag');}
  else if(k.length===2){var a=pts[k[0]],b=pts[k[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),s:s};start=null;}});
stage.addEventListener('pointermove',function(e){if(!pts[e.pointerId])return;pts[e.pointerId]={x:e.clientX,y:e.clientY};var k=Object.keys(pts);
  if(pinch&&k.length===2){var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a.x-b.x,a.y-b.y);zoomAt((pinch.s*d/pinch.d)/s,(a.x+b.x)/2,(a.y+b.y)/2);moved=true;}
  else if(start){var dx=e.clientX-start.px,dy=e.clientY-start.py;if(Math.abs(dx)+Math.abs(dy)>4)moved=true;if(s>fit*1.01){x=start.x+dx;y=start.y+dy;clamp();apply();}}});
function up(e){if(!pts[e.pointerId])return;var p=start;delete pts[e.pointerId];big.classList.remove('drag');
  if(p&&s<=fit*1.01&&imgs.length>1){var dx=e.clientX-p.px;if(Math.abs(dx)>60){show(idx+(dx<0?1:-1));}}
  if(Object.keys(pts).length<2)pinch=null;if(!Object.keys(pts).length)start=null;}
stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);
})();
