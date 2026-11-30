"use strict";
(function(){
// ---- knowledge checks: answers stay in this window, nothing is stored or sent ----
var lessons=['l1','l2','l3','l4','l5','l6','l7','l8'];
function progress(){
  var n=0;
  lessons.forEach(function(l){
    var z=document.querySelector('.quiz[data-quiz="'+l+'"]'); if(!z) return;
    var all=z.querySelectorAll('.q').length, done=z.querySelectorAll('.q.done').length;
    var a=document.querySelector('#toc a[data-l="'+l+'"]');
    if(all&&done===all){n++; if(a) a.classList.add('done');}
  });
  var t=document.getElementById('progtxt'), b=document.getElementById('progbar');
  if(t) t.textContent=n+' of '+lessons.length+' lessons checked';
  if(b) b.style.width=Math.round(100*n/lessons.length)+'%';
}
document.querySelectorAll('.quiz').forEach(function(z){
  var qs=z.querySelectorAll('.q'), sc=z.querySelector('.score');
  qs.forEach(function(q){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){
    if(q.classList.contains('done')) return; q.classList.add('done');
    var c=q.dataset.c; q.dataset.r=(b.dataset.i===c)?'1':'0';
    q.querySelectorAll('button').forEach(function(o){ if(o.dataset.i===c) o.classList.add('ok'); else if(o===b) o.classList.add('no'); o.setAttribute('aria-disabled','true'); });
    var done=z.querySelectorAll('.q.done').length, right=z.querySelectorAll('.q[data-r="1"]').length;
    if(sc) sc.textContent=right+' of '+qs.length+' correct'+(done<qs.length?' so far':'');
    progress();
    if(z.dataset.quiz==='exam'&&done===qs.length) exam(right,qs.length);
  })})});
});
// ---- final test result and printable completion page ----
function exam(right,all){
  var r=document.getElementById('result'), pass=right>=8;
  r.classList.add('show'); r.classList.toggle('fail',!pass);
  document.getElementById('r-title').textContent=pass?'Passed: '+right+' of '+all+' correct':'Not yet: '+right+' of '+all+' correct';
  document.getElementById('r-text').textContent=pass?'You have completed the online course. Next step: hands-on INDUCON training for your crew.':'You need 8 correct answers. Go back over the lessons and reload the page to try again.';
  document.getElementById('r-print').hidden=!pass;
  document.getElementById('c-score').textContent=right+' of '+all;
  document.getElementById('c-date').textContent=new Date().toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'});
}
var rb=document.getElementById('r-btn');
if(rb) rb.addEventListener('click',function(){
  var n=(document.getElementById('r-name').value||'').trim();
  document.getElementById('c-name').textContent=n||'Participant';
  window.print();
});
// ---- coil finder: tables of the INDUCON operating instructions (metric values govern) ----
var NPS={20:'¾',25:'1',32:'1¼',40:'1½',50:'2',65:'2½',80:'3',100:'4',125:'5',150:'6',200:'8',250:'10',300:'12',350:'14',400:'16',450:'18',500:'20',600:'24',700:'28',800:'32'};
var UNO={20:[26.9,90,110,125],25:[33.7,90,110,125],32:[42.4,110,125,140],40:[48.3,110,125,140],50:[60.3,125,140,160],65:[76.1,140,160,180],80:[88.9,160,180,200],100:[114.3,200,225,250],125:[139.7,225,250,280],150:[168.3,250,280,315],200:[219.1,315,355,400],250:[273.0,400,450,500],300:[323.9,450,500,560],350:[355.6,500,560,630],400:[406.4,560,630,710],450:[457.2,630,710,800],500:[508.0,710,800,900],600:[610.0,800,900,1000],700:[711.0,900,1000,1100],800:[813.0,1000,1100,1200]};
var DUO={25:[33.7,160],32:[42.4,180],40:[48.3,180],50:[60.3,225],65:[76.1,250],80:[88.9,280],100:[114.3,355],150:[168.3,500]};
var COIL=[[90,110,'4004559'],[125,140,'4004561'],[160,180,'4004563'],[200,200,'4004564'],[225,225,'4004565'],[250,250,'4004566'],[280,280,'4004567'],[315,315,'4004568'],[355,355,'4004569'],[400,400,'4004570'],[450,450,'4004571'],[500,500,'4004572'],[560,560,'4004573'],[630,630,'4004554'],[670,670,'4004560'],[710,710,'4003593'],[800,800,'4004575'],[900,900,'4004576'],[1000,1000,'4004577'],[1200,1200,'4004578']];
function inch(mm,d){return (mm/25.4).toFixed(d===undefined?2:d)+' in';}
function fmt(mm){return mm.toLocaleString('en-US')+' mm';}
var sys=document.getElementById('f-sys'), dn=document.getElementById('f-dn'), it=document.getElementById('f-it'), out=document.getElementById('f-out');
if(!sys) return;
function opt(sel,list){var v=sel.value; sel.innerHTML=''; list.forEach(function(x){var o=document.createElement('option'); o.value=x[0]; o.textContent=x[1]; sel.appendChild(o);}); if(list.some(function(x){return String(x[0])===v;})) sel.value=v;}
function fill(){
  var d=sys.value==='duo'?DUO:UNO;
  opt(dn,Object.keys(d).map(Number).sort(function(a,b){return a-b}).map(function(k){return [k,(sys.value==='duo'?'2 × ':'')+'NPS '+NPS[k]+' (DN '+k+')'];}));
  opt(it,sys.value==='duo'?[[2,'Series 2']]:[[1,'Series 1'],[2,'Series 2'],[3,'Series 3']]);
  calc();
}
function li(k,v){return '<li><span>'+k+'</span><b>'+v+'</b></li>';}
function calc(){
  var duo=sys.value==='duo', row=(duo?DUO:UNO)[dn.value]; if(!row) return;
  var D=duo?row[1]:row[Number(it.value)];
  var c=COIL.filter(function(x){return D>=x[0]&&D<=x[1];})[0];
  var band=D<=560?'Welding band 20: 0.79 in (20 mm)':'Welding band 30: 1.18 in (30 mm)';
  var x=D<=315?'at least 0.79 in (20 mm)':'at least 1.18 in (30 mm)';
  var h='<ul class="facts">'+li('Steel service pipe OD',inch(row[0])+' ('+row[0].toFixed(1)+' mm)'+(duo?', two pipes':''))
    +li('Casing (jacket) OD',inch(D)+' ('+fmt(D)+')')
    +li('Coil tool',c?(c[0]===c[1]?fmt(c[0]):fmt(c[0])+' to '+fmt(c[1]))+' · art. no. '+c[2]:'Ask BRUGG Pipes')
    +li('Coil winding',D<=180?'Twice around the pipe, with spacer':'Once around the pipe')
    +li('Welding band',band)
    +li('Band distance from casing edge',x)
    +li('PTFE and crepe tape',D>=710?'Not required':'2 layers PTFE, 6 to 8 layers crepe tape')
    +li('Generator setting',duo?'8 (PREMANT DUO)':'IT '+it.value)+'</ul>';
  out.innerHTML=h;
}
sys.addEventListener('change',fill); dn.addEventListener('change',calc); it.addEventListener('change',calc);
fill(); progress();
})();
