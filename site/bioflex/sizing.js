"use strict";

var CALPEX=[["0.75\"/3.07\"", "UNO", "SDR 9", 17.28, 701], ["1.00\"/3.07\"", "UNO", "SDR 9", 22.22, 701], ["1.25\"/3.07\"", "UNO", "SDR 9", 27.16, 701], ["1.50\"/3.66\"", "UNO", "SDR 9", 32.1, 427], ["2.00\"/4.45\"", "UNO", "SDR 9", 41.98, 300], ["2x0.75\"/3.66\"", "DUO", "SDR 9", 17.28, 427], ["2x1.00\"/4.45\"", "DUO", "SDR 9", 22.22, 300], ["2x1.25\"/5.03\"", "DUO", "SDR 9", 27.16, 213], ["2x1.50\"/6.42\"", "DUO", "SDR 9", 32.1, 91], ["2x2.00\"/7.20\"", "DUO", "SDR 9", 41.98, 37], ["25/76", "UNO", "SDR 11", 20.6, 701], ["32/76", "UNO", "SDR 11", 26.4, 701], ["40/91", "UNO", "SDR 11", 32.8, 427], ["50/111", "UNO", "SDR 11", 41.1, 300], ["63/126", "UNO", "SDR 11", 51.7, 213], ["75/142", "UNO", "SDR 11", 61.8, 107], ["90/162", "UNO", "SDR 11", 74.1, 91], ["110/162", "UNO", "SDR 11", 90.5, 91], ["125/182", "UNO", "SDR 11", 102.8, 37], ["140/202", "UNO", "SDR 11", 115.3, 35], ["25+25/91", "DUO", "SDR 11", 20.6, 427], ["32+32/111", "DUO", "SDR 11", 26.4, 300], ["40+40/126", "DUO", "SDR 11", 32.8, 213], ["50+50/162", "DUO", "SDR 11", 41.1, 91], ["63+63/182", "DUO", "SDR 11", 51.7, 37]];
/* BIOFLEX digester heating: sizing logic of the BRUGG design sheet "BIOFLEX Auslegung 2011" (metric inside, US units at the edges). */
var K_L=65,          // W/(m K): linear heat transfer value of BIOFLEX CNW 60/66 in the substrate (BRUGG design sheet)
    D_FLOW=0.063,    // m: flow diameter used by the design sheet
    RHO=1010,        // kg/m3 as in the design sheet
    CP={water:4184,glycol:3542},   // J/(kg K); glycol = water/glycol 65/35 (design sheet)
    WALL_GAP=0.4,    // m: loop diameter = tank diameter - 0.4 m
    END_ALLOW=2,     // m per circuit for the two ends
    COIL_MAX=150,    // m: single coil should stay below 150 m; about 100 m is ideal
    SPACING=1.0,     // m between brackets (3.3 ft; never more than 4 ft)
    ROW_PITCH=0.254, // m: 10 in between rows
    FIRST_ROW=0.914, // m: lowest row 3 ft above the floor
    RRK={meso:[0.08,0.18],thermo:[0.15,0.25]}; // m of pipe per m3 of digester volume
function up(x,step){return Math.ceil((x-1e-9)/step)*step}
function circuit(Ld,p){ // heat of one circuit of length L (m)
  var m=p.v*Math.PI*D_FLOW*D_FLOW/4*RHO, cp=CP[p.fluid];
  var tout=p.T+(p.tin-p.T)*Math.exp(-K_L*Ld/(cp*m));
  return {m:m,tout:tout,q:m*cp*(p.tin-tout)/1000};
}
function sizeBioflex(p){ // p: D,H (m), T,tin (C), q (kW), v (m/s), fluid, margin (0.1), loops (0=auto)
  var loop=Math.PI*(p.D-WALL_GAP), qd=p.q*(1+p.margin), opts=[], n;
  var rowsMax=Math.max(1,Math.floor((p.H-FIRST_ROW-0.3)/ROW_PITCH)+1);
  for(n=1;n<=4;n++){
    var L=n*loop+END_ALLOW, c=circuit(L,p), k=Math.ceil(qd/c.q-1e-9);
    var Lft=up(L*3.28084,10);
    opts.push({loops:n,L:L,Lft:Lft,circuits:k,qc:c.q,tout:c.tout,m:c.m,total:k*L,totalFt:k*Lft,rows:k*n,
      coilOk:L<=COIL_MAX||n===1,fits:k*n<=rowsMax});
  }
  var ok=opts.filter(function(o){return o.coilOk&&o.fits});
  if(!ok.length) ok=opts.filter(function(o){return o.coilOk});
  ok.sort(function(a,b){return a.circuits-b.circuits||a.total-b.total});
  var pick=p.loops?opts[p.loops-1]:ok[0];
  var vol=Math.PI*p.D*p.D/4*p.H, rrk=pick.total/vol, rng=RRK[p.T>=46?'thermo':'meso'];
  var perRow=Math.ceil(Math.PI*p.D/SPACING), bRows=Math.ceil(pick.rows/2), br=perRow*bRows, packs=Math.ceil(br/10);
  // pipe that is thermally needed for the heat required (no margin, no rounding to full loops)
  var qmax=pick.m*CP[p.fluid]*(p.tin-p.T)/1000, share=p.q/pick.circuits/qmax;
  var reqL=share<1?-CP[p.fluid]*pick.m/K_L*Math.log(1-share)*pick.circuits:null;
  return {reqL:reqL,loop:loop,qd:qd,opts:opts,pick:pick,vol:vol,rrk:rrk,rrkRange:rng,rrkOk:rrk>=rng[0]&&rrk<=rng[1],rowsMax:rowsMax,
    qInst:pick.circuits*pick.qc,flow:pick.circuits*pick.m,
    brackets:{perRow:perRow,rows:bRows,count:br,packs:packs,ordered:packs*10},
    fittings:{ends:2*pick.circuits,fix:packs*10+12*pick.circuits},
    stackTop:FIRST_ROW+(pick.rows-1)*ROW_PITCH, long:pick.L>COIL_MAX};
}
function water(t){ // density kg/m3 and dynamic viscosity Pa s of water at t (C)
  return {rho:1000.6-0.0128*Math.pow(t,1.76), mu:2.414e-5*Math.pow(10,247.8/(t+273.15-140))};
}
function dpPerM(mdot,idmm,t){ // Darcy-Weisbach, Swamee-Jain, PEX roughness 0.007 mm
  var w=water(t), d=idmm/1000, v=mdot/w.rho/(Math.PI*d*d/4), re=w.rho*v*d/w.mu;
  var f=re<2300?64/re:0.25/Math.pow(Math.log10(0.007/idmm/3.7+5.74/Math.pow(re,0.9)),2);
  return {v:v,dp:f/d*w.rho*v*v/2};
}
function sizeCalpex(mdot,tin,tout,routeM){
  if(tin>80.01) return {tooHot:true};
  var tm=(tin+tout)/2, res={}, kinds=['UNO','DUO'];
  kinds.forEach(function(kind){
    var c=CALPEX.filter(function(r){return r[1]===kind}).map(function(r){var h=dpPerM(mdot,r[3],tm);return {type:r[0],sdr:r[2],id:r[3],coil:r[4],v:h.v,dp:h.dp}})
      .filter(function(r){return r.dp<=200}).sort(function(a,b){return a.id-b.id||(a.sdr==='SDR 9'?-1:1)});
    if(c.length){var s=c[0]; var runs=kind==='UNO'?2:1; s.lenFt=up(routeM*runs*1.05*3.28084,10); s.coils=Math.ceil(s.lenFt/(runs*3.28084*s.coil)-1e-9)*runs; s.runs=runs; res[kind]=s;}
  });
  return res;
}
(function(){
var $=function(i){return document.getElementById(i)};
var FT=3.28084, f0=function(x){return Math.round(x).toLocaleString('en-US')}, f1=function(x){return (Math.round(x*10)/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})};
var toC=function(f){return (f-32)/1.8}, toF=function(c){return c*1.8+32};
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
function row(tb,cells,head){var tr=el('tr');if(head)tb._h=cells;cells.forEach(function(c,i){var d=el(head?'th':'td',null,c);if(!head&&tb._h&&tb._h[i])d.setAttribute('data-l',tb._h[i]);tr.appendChild(d)});tb.appendChild(tr);return tr}
var NS='http://www.w3.org/2000/svg';
function sv(t,a,txt){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e}
function draw(p,r){
  var g=$('fig'),k=r.pick;while(g.firstChild)g.removeChild(g.firstChild);
  var BL='#293D91',DK='#1B2A6B',RD='#C8402F',INK='#16181D',GR='#4A5160',COL=[BL,'#5E70C0',DK,'#8D9BD6'];
  var CON='#C9CDD5',CONd='#A9AEB9',INW='#E7E9EE',SUB='#B79F78';
  var cx=370,rx=205,ry=44,top=128,bot=420,xl=cx-rx,xr=cx+rx,lvl=top+42,Gy=bot+26;
  function add(t,a,txt){var e=sv(t,a,txt);g.appendChild(e);return e}
  function txt(x,y,s,a){a=a||{};a.x=x;a.y=y;if(!a['font-size'])a['font-size']=14;if(!a.fill)a.fill=GR;return add('text',a,s)}
  function badge(x,y,n){add('circle',{cx:x,cy:y,r:12,fill:BL,stroke:'#fff','stroke-width':2});txt(x,y+5,String(n),{'text-anchor':'middle',fill:'#fff','font-weight':700,'font-size':13})}
  function pt(y,t){return [cx+rx*Math.cos(t),y+ry*Math.sin(t)]}
  // ground and heat source building
  add('rect',{x:0,y:Gy,width:900,height:560-Gy,fill:'#EFE9DF'});add('line',{x1:0,y1:Gy,x2:900,y2:Gy,stroke:'#B9AC96','stroke-width':1.5});
  add('ellipse',{cx:cx,cy:bot+4,rx:rx+18,ry:ry+8,fill:'#E2DACB'});
  var hx=742,hw=140,hy=Gy-128;
  add('path',{d:'M'+hx+' '+(hy+22)+' L'+(hx+hw/2)+' '+(hy-6)+' L'+(hx+hw)+' '+(hy+22)+' Z',fill:'#8C93A3'});
  add('rect',{x:hx+8,y:hy+22,width:hw-16,height:Gy-hy-22,fill:'#F4F5F8',stroke:'#8C93A3','stroke-width':1.5});
  add('rect',{x:hx+hw/2-26,y:hy+46,width:52,height:44,rx:4,fill:'#fff',stroke:GR,'stroke-width':1.5});
  add('path',{d:'M'+(hx+hw/2)+' '+(hy+56)+' c-8 10 -10 16 -6 22 c2 4 10 4 12 0 c4 -6 2 -12 -6 -22 z',fill:RD});
  txt(hx+hw/2,hy+38,'Heat source',{'text-anchor':'middle',fill:INK,'font-weight':700,'font-size':13});
  txt(hx+hw/2,Gy-10,'boiler or CHP',{'text-anchor':'middle','font-size':12});
  // diameter
  add('line',{x1:xl,y1:30,x2:xr,y2:30,stroke:GR,'stroke-width':1});add('line',{x1:xl,y1:24,x2:xl,y2:36,stroke:GR});add('line',{x1:xr,y1:24,x2:xr,y2:36,stroke:GR});
  txt(cx,22,'Your digester: Ø '+f0(p.D*FT)+' ft ('+f1(p.D)+' m)',{'text-anchor':'middle',fill:INK,'font-weight':700,'font-size':15});
  // inside of the back wall and floor (front wall cut away)
  add('path',{d:'M'+xl+' '+top+' A'+rx+' '+ry+' 0 0 1 '+xr+' '+top+' L'+xr+' '+bot+' A'+rx+' '+ry+' 0 0 0 '+xl+' '+bot+' Z',fill:INW,stroke:'none'});
  add('ellipse',{cx:cx,cy:bot,rx:rx,ry:ry,fill:'#D9DCE3'});
  // gas roof
  add('path',{d:'M'+(xl-6)+' '+top+' C'+(xl+20)+' '+(top-92)+' '+(xr-20)+' '+(top-92)+' '+(xr+6)+' '+top+' Z',fill:'#F3F4F7',stroke:'#9AA0AD','stroke-width':1.5});
  add('path',{d:'M'+(xl+40)+' '+(top-30)+' C'+(cx-60)+' '+(top-58)+' '+(cx+60)+' '+(top-58)+' '+(xr-40)+' '+(top-30),fill:'none',stroke:'#D3D6DD','stroke-width':1.2});
  txt(cx,top-40,'gas storage roof',{'text-anchor':'middle','font-size':12});
  // rows
  var rows=k.rows, y0=bot-30, avail=y0-(lvl+34), pitch=rows>1?Math.min(30,avail/(rows-1)):0, sw=rows>10?4:6;
  function rowY(i){return y0-i*pitch}
  function arc(y,c,front,w,op){return add('path',{d:'M'+xl+' '+y+' A'+rx+' '+ry+' 0 0 '+(front?0:1)+' '+xr+' '+y,fill:'none',stroke:c,'stroke-width':w,'stroke-linecap':'round',opacity:op})}
  var c,n,y,col,i,m;
  // pipe on the back wall
  for(c=0;c<k.circuits;c++){col=COL[c%COL.length];for(n=0;n<k.loops;n++)arc(rowY(c*k.loops+n),col,false,sw,1)}
  // hangers on the back wall: one holds two rows
  var hx0=null,hy0=null;
  for(m=0;m<7;m++){var t=Math.PI+Math.PI*(m+0.5)/7;
    for(i=0;i<rows;i+=2){var a=pt(rowY(i),t),b=pt(rowY(Math.min(i+1,rows-1)),t);
      add('rect',{x:a[0]-3,y:b[1]-7,width:6,height:a[1]-b[1]+14,rx:2,fill:'#4A5160'});
      if(m===1&&i===((rows-1)>>1)-(((rows-1)>>1)%2)){hx0=a[0];hy0=(a[1]+b[1])/2}}}
  // substrate
  add('path',{d:'M'+xl+' '+lvl+' L'+xl+' '+bot+' A'+rx+' '+ry+' 0 0 0 '+xr+' '+bot+' L'+xr+' '+lvl+' A'+rx+' '+ry+' 0 0 0 '+xl+' '+lvl+' Z',fill:SUB,opacity:.16});
  add('ellipse',{cx:cx,cy:lvl,rx:rx,ry:ry,fill:SUB,opacity:.26,stroke:'#9C855E','stroke-width':1.2});
  txt(xl+18,lvl+5,'substrate level',{'font-size':12,fill:'#6E5A3A'});
  // pipe in front
  for(c=0;c<k.circuits;c++){col=COL[c%COL.length];
    for(n=0;n<k.loops;n++){y=rowY(c*k.loops+n);arc(y,col,true,sw,1);
      if(n<k.loops-1)add('path',{d:'M'+xl+' '+y+' q-12 '+(-pitch/2)+' 0 '+(-pitch),fill:'none',stroke:col,'stroke-width':sw,'stroke-linecap':'round'})}}
  // cut concrete wall: rim, side cut faces, floor slab
  add('path',{d:'M'+xl+' '+top+' A'+rx+' '+ry+' 0 0 1 '+xr+' '+top,fill:'none',stroke:CON,'stroke-width':12});
  add('rect',{x:xl-12,y:top-2,width:12,height:bot-top+2,fill:CON,stroke:CONd,'stroke-width':1});
  add('rect',{x:xr,y:top-2,width:12,height:bot-top+2,fill:CON,stroke:CONd,'stroke-width':1});
  add('path',{d:'M'+(xl-12)+' '+bot+' A'+(rx+12)+' '+(ry+6)+' 0 0 0 '+(xr+12)+' '+bot+' L'+(xr+12)+' '+(bot+12)+' A'+(rx+12)+' '+(ry+6)+' 0 0 1 '+(xl-12)+' '+(bot+12)+' Z',fill:CON,stroke:CONd,'stroke-width':1});
  // connections: wall pass-through, supply and return headers, CALPEX in the ground
  var HS=xr+40,HR=xr+64,ymin=1e9,ymax=-1e9,sealY=null;
  for(c=0;c<k.circuits;c++){col=COL[c%COL.length];
    var yA=rowY(c*k.loops),yB=rowY(c*k.loops+k.loops-1),one=k.loops===1,ys=yA+(one?5:0),yr=yB-(one?5:0),yRet=one?yA-5:yB;
    if(!one){ // the circuit leaves at the right after its last loop, enters at the first
      ys=yA;yr=yB}
    add('line',{x1:xr,y1:ys,x2:HS,y2:ys,stroke:RD,'stroke-width':4});
    add('line',{x1:xr,y1:yr,x2:HR,y2:yr,stroke:'#fff','stroke-width':8});add('line',{x1:xr,y1:yr,x2:HR,y2:yr,stroke:BL,'stroke-width':4});
    add('rect',{x:xr+2,y:ys-6,width:8,height:12,fill:'#2B2F38'});add('rect',{x:xr+2,y:yr-6,width:8,height:12,fill:'#2B2F38'});
    if(sealY===null)sealY=yr;
    ymin=Math.min(ymin,ys,yr);ymax=Math.max(ymax,ys,yr);
    var lab=rows<=8||c===0||c===k.circuits-1, ym=(yA+yB)/2;
    add('path',{d:'M'+(xl-18)+' '+(yB-6)+' h-7 v'+(yA-yB+12)+' h7',fill:'none',stroke:col,'stroke-width':2});
    if(lab&&pitch*k.loops<34&&rows>1)txt(xl-32,ym+5,'Circuit '+(c+1)+' · '+f0(k.Lft)+' ft',{'text-anchor':'end',fill:INK,'font-weight':700,'font-size':13});
    else if(lab){txt(xl-32,ym,'Circuit '+(c+1),{'text-anchor':'end',fill:INK,'font-weight':700});
      txt(xl-32,ym+16,k.loops+(k.loops>1?' loops · ':' loop · ')+f0(k.Lft)+' ft',{'text-anchor':'end','font-size':12})}}
  add('line',{x1:HS,y1:ymin-4,x2:HS,y2:Gy+30,stroke:RD,'stroke-width':5,'stroke-linecap':'round'});
  add('line',{x1:HR,y1:ymin-4,x2:HR,y2:Gy+30,stroke:'#fff','stroke-width':9});
  add('line',{x1:HR,y1:ymin-4,x2:HR,y2:Gy+30,stroke:BL,'stroke-width':5,'stroke-linecap':'round'});
  // CALPEX
  var cy2=Gy+40;
  add('path',{d:'M'+(HS-10)+' '+(Gy+22)+' Q'+(HS-10)+' '+cy2+' '+(HS+20)+' '+cy2+' L'+(hx+34)+' '+cy2+' L'+(hx+34)+' '+(Gy-2),fill:'none',stroke:'#3A4150','stroke-width':22,'stroke-linejoin':'round'});
  add('path',{d:'M'+HS+' '+(Gy+26)+' Q'+HS+' '+(cy2-5)+' '+(HS+20)+' '+(cy2-5)+' L'+(hx+29)+' '+(cy2-5)+' L'+(hx+29)+' '+(Gy-2),fill:'none',stroke:RD,'stroke-width':3.5});
  add('path',{d:'M'+HR+' '+(Gy+30)+' Q'+HR+' '+(cy2+5)+' '+(HR+12)+' '+(cy2+5)+' L'+(hx+39)+' '+(cy2+5)+' L'+(hx+39)+' '+(Gy-2),fill:'none',stroke:'#8FA0E0','stroke-width':3.5});
  txt((HR+hx)/2+20,cy2+34,'CALPEX pre-insulated pipe'+(p.route>0?' · '+f0(p.route*FT)+' ft route':''),{'text-anchor':'middle',fill:INK,'font-weight':600,'font-size':13});
  // legend supply / return
  txt(HS-6,ymin-30,'hot in',{'text-anchor':'end',fill:RD,'font-weight':700,'font-size':12});
  txt(HR+8,ymin-30,'back out',{fill:BL,'font-weight':700,'font-size':12});
  // loop callout
  var lp=pt(rowY(0),Math.PI*0.62);
  add('line',{x1:lp[0],y1:lp[1]+3,x2:lp[0]-30,y2:Gy+52,stroke:GR,'stroke-width':1});
  txt(lp[0]-34,Gy+68,'1 loop = once around the wall = '+f0(r.loop*FT)+' ft ('+f1(r.loop)+' m)',{'text-anchor':'middle',fill:INK,'font-weight':600,'font-size':13});
  // numbered callouts (explained below the figure)
  var b1=pt(rowY(0),Math.PI*0.35);badge(b1[0],b1[1]+20,1);
  if(hx0!==null)badge(hx0-18,hy0,2);
  badge(xr+6,sealY-22,3);
  badge(HR+22,(ymin+Gy)/2,4);
  badge(hx-30,cy2,5);
  g.setAttribute('aria-label','Cutaway of your digester: '+k.circuits+(k.circuits>1?' heating circuits':' heating circuit')+' of '+k.loops+(k.loops>1?' loops':' loop')+' each, '+rows+(rows>1?' rows':' row')+' of BIOFLEX on hangers on the inside wall, connected through the wall and by CALPEX to the heat source');
}
function read(){
  var unit=$('qunit').value, q=parseFloat($('q').value), kw=unit==='kw'?q:unit==='mbh'?q*1000/3412.142:q/3412.142;
  var proc=$('proc').value, T=proc==='meso'?100:proc==='thermo'?125:parseFloat($('tproc').value);
  return {D:parseFloat($('dia').value)/FT,H:parseFloat($('depth').value)/FT,T:toC(T),TF:T,tin:toC(parseFloat($('tin').value)),tinF:parseFloat($('tin').value),
    q:kw,v:parseFloat($('vel').value),fluid:$('fluid').value,margin:parseFloat($('margin').value),loops:parseInt($('loops').value,10),route:parseFloat($('route').value)/FT,wall:$('wall').value,name:$('pname').value.trim()};
}
function check(p){
  var e=[];
  if(!(p.D>=3&&p.D<=60)) e.push('Enter the inside diameter of the digester, 10 to 195 ft.');
  if(!(p.H>=1.5&&p.H<=30)) e.push('Enter the liquid depth, 5 to 98 ft.');
  if(!(p.q>0)) e.push('Enter the heat the heating system has to deliver.');
  if(!(p.TF>=60&&p.TF<=150)) e.push('Enter a process temperature between 60 and 150 °F.');
  if(!(p.tinF>=p.TF+10&&p.tinF<=230)) e.push('The supply temperature must be at least 10 °F above the process temperature and at most 230 °F.');
  if(!(p.route>=0)) e.push('Enter the route length to the heat source in ft (0 if not needed).');
  return e;
}
var last='';
function run(){
  var p=read(), errs=check(p), out=$('out'), msg=$('msg');
  msg.textContent=errs.join(' '); out.hidden=errs.length>0; if(errs.length){return}
  var r=sizeBioflex(p), k=r.pick, gpmC=k.m/RHO*15850.3, gpm=gpmC*k.circuits;
  $('h-len').textContent=f0(k.totalFt)+' ft';
  $('h-sub').textContent=k.circuits+(k.circuits>1?' coils of ':' coil of ')+f0(k.Lft)+' ft ('+f0(k.Lft/FT)+' m)'+(k.circuits>1?' each':'')+', 2 in (DN 50) BIOFLEX';
  $('h-circ').textContent=k.circuits+' × '+k.loops;
  $('h-circ-sub').textContent=(k.circuits>1?'heating circuits':'heating circuit')+' × '+(k.loops>1?'loops':'loop')+' around the wall';
  $('h-br').textContent=f0(r.brackets.ordered);
  $('h-br-sub').textContent='BIOFLEX hangers, '+r.brackets.packs+' packs of 10';
  draw(p,r);
  var pin=$('pin');pin.textContent='';
  [['Digester',f0(p.D*FT)+' ft inside diameter ('+f1(p.D)+' m), '+f0(p.H*FT)+' ft liquid depth ('+f1(p.H)+' m)'],['Process temperature',f0(p.TF)+' °F ('+f0(p.T)+' °C)'],['Heat into the digester',f0(p.q*3412.142)+' BTU/h ('+f0(p.q)+' kW), design margin '+Math.round(p.margin*100)+'%'],
   ['Heating water',f0(p.tinF)+' °F supply ('+f0(p.tin)+' °C), '+(p.fluid==='glycol'?'water with 35% glycol':'water')+', '+f1(p.v*FT)+' ft/s ('+p.v+' m/s)'],['Route to the heat source',f0(p.route*FT)+' ft ('+f0(p.route)+' m)'],['Wall connection',p.wall==='client'?'By the client: end fitting inside, client pipe through the wall':'BRUGG complete: pipe bends through the wall']].forEach(function(x){row(pin,x)});
  $('pmeta').textContent=(p.name?p.name+' · ':'')+new Date().toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'});
  var need=$('need');need.textContent='';
  var exact=k.total*FT, rows3=[['Thermally needed for your heat',r.reqL?r.reqL*FT:null,'Pipe that transfers '+f0(p.q*3412.142)+' BTU/h at your temperatures, without margin','steel'],
    ['Full loops around the wall',exact,k.circuits+' × '+k.loops+(k.loops>1?' loops of ':' loop of ')+f0(r.loop*FT)+' ft, plus 6.6 ft per circuit for the two ends','mid'],
    ['To order',k.totalFt,'Each coil rounded up to the next 10 ft: '+k.circuits+' × '+f0(k.Lft)+' ft','blue']];
  rows3.forEach(function(x){ if(x[1]==null) return;
    var d=el('div','nrow'), t=el('div','nt'); t.appendChild(el('b',null,x[0])); t.appendChild(el('span',null,x[2]));
    var bw=el('div','nb'), b=el('i',x[3]); b.style.width=Math.max(4,Math.round(x[1]/k.totalFt*100))+'%'; bw.appendChild(b);
    d.appendChild(t); d.appendChild(bw); d.appendChild(el('em',null,f0(x[1])+' ft')); need.appendChild(d)});
  $('needt').textContent=r.reqL?'Why more than the thermal length? A loop always runs once around the whole wall, so the pipe comes in full loops. The extra surface is your reserve: this layout delivers '+f0(r.qInst*3412.142)+' BTU/h, '+Math.round((r.qInst/p.q-1)*100)+'% above the heat required.':'';
  var kv=$('kv');kv.textContent='';
  [['Heat required',f0(p.q*3412.142)+' BTU/h ('+f0(p.q)+' kW)'],
   ['Design heat incl. '+Math.round(p.margin*100)+'% margin',f0(r.qd*3412.142)+' BTU/h ('+f0(r.qd)+' kW)'],
   ['Heat delivered by this layout',f0(r.qInst*3412.142)+' BTU/h ('+f0(r.qInst)+' kW)'],
   ['Supply / return temperature',f0(p.tinF)+' / '+f0(toF(k.tout))+' °F ('+f0(p.tin)+' / '+f0(k.tout)+' °C)'],
   ['Flow per circuit / total',f0(gpmC)+' / '+f0(gpm)+' gpm ('+f1(k.m/RHO*3600)+' / '+f1(r.flow/RHO*3600)+' m³/h)'],
   ['Length of one loop',f0(r.loop*FT)+' ft ('+f1(r.loop)+' m)'],
   ['Rows on the wall',k.rows+' rows, 10 in apart; top row '+f1(r.stackTop*FT)+' ft above the floor'],
   ['Pipe per digester volume',(Math.round(r.rrk*124.19)/10)+' ft per 1,000 gal ('+(Math.round(r.rrk*1000)/10)+' cm per m³); usual range '+(Math.round(r.rrkRange[0]*124.19)/10)+' to '+(Math.round(r.rrkRange[1]*124.19)/10)+' ft per 1,000 gal ('+r.rrkRange[0]*100+' to '+r.rrkRange[1]*100+' cm per m³)']
  ].forEach(function(x){row(kv,x)});
  var notes=$('notes');notes.textContent='';
  function note(t){notes.appendChild(el('li',null,t))}
  if(r.long) note(k.loops>1?'A coil of '+f0(k.Lft)+' ft is above the usual limit of 492 ft (150 m) for a single coil. Choose fewer loops per circuit, or ask BRUGG to check the coil size.':'One loop of this digester is longer than 492 ft (150 m), the usual limit for a single coil. BRUGG will check the coil size for shipping.');
  if(!k.fits) note('This layout needs '+k.rows+' rows; with 10 in spacing only '+r.rowsMax+' rows fit below the liquid level. Raise the supply temperature or ask BRUGG for a hanger for more rows.');
  if(!r.rrkOk) note(r.rrk<r.rrkRange[0]?'The pipe length per digester volume is below the usual range. This is common for large, well insulated tanks; BRUGG will confirm the heat demand.':'The pipe length per digester volume is above the usual range. Check the heat demand, or raise the supply temperature.');
  if(p.fluid==='glycol') note('Calculated with a 35% glycol mix (specific heat 3,542 J/kg·K).');
  note('Coil lengths are rounded up to the next 10 ft and include 6.6 ft (2 m) per circuit for the two pipe ends.');
  var pk=$('pkg');pk.textContent='';row(pk,['Qty','Item','Article no.','Note'],true);
  var C=k.circuits, B=p.wall!=='client', rowsP=[[f0(k.totalFt)+' ft','BIOFLEX pipe BFX CNW 60/66, 2 in (DN 50), AISI 316L','1014439',C+(C>1?' coils of ':' coil of ')+f0(k.Lft)+' ft']];
  if(B){rowsP.push([2*C,'BFX end fitting GRAPA-S NPT 2" with pipe sleeve','3001102','2 per circuit; the sleeve sits in the wall']);}
  else{rowsP.push([2*C,'2" BIOFLEX NPT end fitting (GRAPA-S, 2 in NPT)','1014614','2 per circuit, inside the tank']);}
  rowsP.push([r.brackets.packs+' packs','BIOFLEX hangers: support RBF 60 type A 200/250, pack of 10 ('+r.brackets.ordered+' pcs)','1014631',r.brackets.rows+(r.brackets.rows>1?' rows × ':' row × ')+r.brackets.perRow+' supports, one every 3.3 ft (1.0 m)']);
  if(B){rowsP.push([2*C,'Support RBF 60 type B 200/250 (bending support)','1014626','2 per circuit, at the wall, mounted 2.8 in (70 mm) higher']);
    rowsP.push([2*C+(2*C>1?' sets':' set'),'Gasket insert type A WD 85-94, set of 2, for core hole 5.9 in (150 mm)','1014623','1 set per wall pass-through, 2 per circuit']);}
  rowsP.push([1,'DN 50 assembly tool B-NPT','1014283','One per site']);
  if(B){rowsP.push(['By client','Core holes 5.9 in (150 mm) and 2 in NPT piping outside the tank','',2*C+' core holes']);}
  else{rowsP.push(['By client','2 in NPT 90° elbow (union) and rigid pipe through the wall','','2 per circuit']);
    rowsP.push(['By client','Core holes and wall seal','','Option from BRUGG: gasket insert type A WD 55-64 for 2 in pipe, core hole 4.9 in (125 mm), 1014620']);}
  rowsP  .forEach(function(x){var tr=row(pk,x); if(x[0]==='By client') tr.className='bycl'});
  $('pkgt').textContent='BIOFLEX hangers hold two rows each and are counted at one every 3.3 ft (1.0 m) of tank circumference, rounded up to full packs of 10. All fittings have 2 in NPT threads. '+(B?'Wall connection BRUGG complete: the pipe bends through the wall in one piece; bending supports type B are mounted 2.8 in (70 mm) higher, and each pass-through is sealed with one gasket insert set.':'Wall connection by the client: the BIOFLEX pipe ends inside the tank; the elbow, the rigid pipe through the wall and the wall seal are supplied by the client.');
  $('key3').textContent=B?'The pipe bends out through a 5.9 in (150 mm) core hole in one piece. The pipe sleeve is sealed with BRUGG gasket inserts; the end fitting with 2 in NPT thread sits outside, where you can reach it.':'The pipe ends inside the tank with a 2 in NPT end fitting. Your rigid elbow and pipe take the water through the wall; core hole and wall seal are by the client.';
  Array.prototype.forEach.call(document.querySelectorAll('.wo'),function(c){var on=c.getAttribute('data-v')===p.wall;c.classList.toggle('on',on);if(on&&$('wosum'))$('wosum').textContent=c.querySelector('.wohead b').textContent;c.setAttribute('aria-pressed',on?'true':'false');c.querySelector('.wobtn').textContent=on?'Selected':'Choose this'});
  var cx=$('cpx'),ct=$('cpxt');cx.textContent='';ct.textContent='';
  if(!(p.route>0)){ct.textContent='Enter the route length between heat source and digester to get the pre-insulated pipe for the connection.'}
  else{
    var c=sizeCalpex(r.flow,p.tin,k.tout,p.route);
    if(c.tooHot){ct.textContent='Your supply temperature is above 176 °F (80 °C), the continuous operating temperature of CALPEX (maximum 203 °F (95 °C), fluctuating). Use CASAFLEX, the flexible stainless steel pre-insulated pipe rated for 302 °F (150 °C). BRUGG sizes it for you: '+f0(gpm)+' gpm over a route of '+f0(p.route*FT)+' ft.'}
    else if(!c.UNO&&!c.DUO){ct.textContent='The total flow of '+f0(gpm)+' gpm is above the CALPEX range at 200 Pa/m. BRUGG will propose PREMANT or parallel lines.'}
    else{
      ct.textContent='Sized for the total flow of '+f0(gpm)+' gpm at no more than 200 Pa/m (0.9 ft of head per 100 ft). Length is the route plus 5%, rounded up to the next 10 ft.';
      row(cx,['Option','CALPEX type','Order length','Velocity','Pressure loss'],true);
      ['UNO','DUO'].forEach(function(kind){var s=c[kind]; if(!s) return;
        row(cx,[kind==='UNO'?'Two single pipes (supply and return)':'One twin pipe (supply and return in one jacket)','CALPEX PUR-KING '+kind+' '+s.type+' ('+s.sdr+')',f0(s.lenFt)+' ft'+(kind==='UNO'?' in total':''),f1(s.v*FT)+' ft/s',f0(s.dp)+' Pa/m'])});
    }
  }
  var al=$('alt');al.textContent='';row(al,['Loops per circuit','Circuits','Coil length','Total pipe','Heat delivered','Return','Remark'],true);
  r.opts.forEach(function(o){var tr=row(al,[o.loops,o.circuits,f0(o.Lft)+' ft',f0(o.totalFt)+' ft',f0(o.circuits*o.qc*3412.142)+' BTU/h',f0(toF(o.tout))+' °F',(o===k?'Selected':'')+(!o.coilOk?' Coil over 492 ft':'')+(!o.fits?' Too many rows':'')]); if(o===k) tr.className='sel'});
  last='BIOFLEX sizing request'+(p.name?' - '+p.name:'')+'\n\nDigester: '+f0(p.D*FT)+' ft diameter, '+f0(p.H*FT)+' ft liquid depth, process '+f0(p.TF)+' F\nHeat required: '+f0(p.q*3412.142)+' BTU/h ('+f0(p.q)+' kW), margin '+Math.round(p.margin*100)+'%\nSupply temperature: '+f0(p.tinF)+' F, '+(p.fluid==='glycol'?'35% glycol':'water')+', velocity '+f1(p.v*FT)+' ft/s\n\nResult: '+f0(k.totalFt)+' ft BIOFLEX, '+k.circuits+' circuit(s) x '+k.loops+' loop(s), coil length '+f0(k.Lft)+' ft\nBIOFLEX hangers: '+r.brackets.ordered+' ('+r.brackets.packs+' packs of 10), end connectors: '+r.fittings.ends+'\nWall connection: '+(p.wall==='client'?'by the client (end fitting inside, client pipe through the wall)':'BRUGG complete (pipe bends through the wall, sleeve and gasket inserts)')+'\nFlow: '+f0(gpm)+' gpm total, return '+f0(toF(k.tout))+' F\nRoute to heat source: '+f0(p.route*FT)+' ft\n\nPlease check the sizing and send a quote.\n';
  $('mail').href='mailto:sales.bpna@brugg.com?subject='+encodeURIComponent('BIOFLEX sizing request'+(p.name?' - '+p.name:''))+'&body='+encodeURIComponent(last);
}
$('proc').addEventListener('change',function(){$('tprocw').hidden=$('proc').value!=='custom'});
$('form').addEventListener('submit',function(e){e.preventDefault();run();$('out').scrollIntoView({behavior:'smooth',block:'start'})});
Array.prototype.forEach.call(document.querySelectorAll('#form input,#form select'),function(i){i.addEventListener('change',function(){if(!$('out').hidden) run()})});
var accs=[].slice.call(document.querySelectorAll('#out details.acc')),accst=null;function accOpen(){if(accst)return;accst=accs.map(function(d){return d.open});accs.forEach(function(d){d.open=true})}function accBack(){if(!accst)return;accs.forEach(function(d,i){d.open=accst[i]});accst=null}window.addEventListener('beforeprint',accOpen);window.addEventListener('afterprint',accBack);$('print').addEventListener('click',function(){accOpen();window.print()});
Array.prototype.forEach.call(document.querySelectorAll('.wo'),function(c){function pick(){$('wall').value=c.getAttribute('data-v');run()}c.addEventListener('click',pick);c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick()}})});
run();
})();

