"use strict";

(function(){
var v=document.getElementById('instvideo');
document.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){
 document.querySelectorAll('.tab').forEach(function(o){o.classList.remove('on');o.setAttribute('aria-pressed','false')});
 t.classList.add('on');t.setAttribute('aria-pressed','true');
 v.pause();v.poster=t.dataset.poster;v.src=t.dataset.src;v.load();
})});
var msg=document.getElementById('dlmsg');
var dlp=(window.claude&&window.claude.use)?window.claude.use('downloads').catch(function(){return null}):Promise.resolve(null);
dlp.then(function(d){ if(!d) return;
 document.querySelectorAll('a[data-file]').forEach(function(a){a.addEventListener('click',function(e){
  e.preventDefault(); if(a.getAttribute('aria-busy')==='true') return; a.setAttribute('aria-busy','true'); msg.textContent='Preparing '+a.dataset.name+' ...';
  fetch(a.dataset.file).then(function(r){if(!r.ok) throw new Error('fetch');return r.blob()}).then(function(b){return d.save({filename:a.dataset.name,data:b})})
  .then(function(){msg.textContent='Saved '+a.dataset.name+'.'})
  .catch(function(err){msg.textContent=(err&&err.code==='declined')?'Download cancelled.':'This view could not save the file. Ask us for it at sales.bpna@brugg.com.'})
  .then(function(){a.removeAttribute('aria-busy')});
 })});
});
})();


(function(){var q=new URLSearchParams(location.search).get('v');if(!q)return;var t=document.querySelector('.tab[data-v="'+q.replace(/[^a-z0-9-]/g,'')+'"]');if(t)t.click();})();
(function(){var a=document.querySelector('[data-rng="toggle"]');if(!a)return;var d=[].slice.call(document.querySelectorAll('details.rng'));function upd(){var o=d.every(function(x){return x.open});a.textContent=o?'Hide all sizes':'Show all sizes';}a.addEventListener('click',function(e){e.preventDefault();var o=!d.every(function(x){return x.open});d.forEach(function(x){x.open=o});upd();});d.forEach(function(x){x.addEventListener('toggle',upd)});})();