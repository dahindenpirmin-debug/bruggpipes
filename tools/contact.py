"""Contact page: map of the US and Canada, click a state or province to see distributors, manufacturer's reps and BRUGG Pipes contacts."""
import json, os, html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e=lambda x: html.escape(str(x or ''))
TEAM={'ins':[{'bu':'INS','company':'BRUGG Pipesystems LLC','person':'Jason Ruiz','title':'Director, Sales North America (Industry)','phone':'+1 815 927 7359','email':'sales.bpna@brugg.com'}],
      'dhs':[{'bu':'DHS','company':'BRUGG Pipesystems LLC','person':'Thomas Brown','title':'National Sales Manager Pre-Insulated Pipesystems','phone':'+1 815 927 7357','email':'sales.bpna@brugg.com'},
             {'bu':'DHS','company':'BRUGG Pipesystems LLC','person':'Griffith Sellnow','title':'National Sales Manager Pre-Insulated Pipesystems','phone':'+1 815 927 7358','email':'sales.bpna@brugg.com'}]}
def _ini(n): return ''.join(w[0] for w in n.split()[:2]).upper()
def _tel(p): import re; d=re.sub(r'\D','',p); return '+'+(d if len(d)==11 else '1'+d)
def _person(n,title,phone):
    return f'<li><span class="av" aria-hidden="true">{_ini(n)}</span><div><b>{e(n)}</b><small>{e(title)}</small><a href="tel:{_tel(phone)}">Tel. {e(phone)}</a></div></li>'
def sales_block():
    hq=('<article class="cbox"><p class="ctag">Headquarters</p><h3>BRUGG Pipesystems LLC</h3><p class="addr">3411 Turkey Mountain Road<br>Rome, GA 30162, USA</p>'
        '<p class="lns"><a href="tel:+18159277355">Tel. +1 815 927 7355</a><a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a></p><ul class="ppl">'
        +_person('Jason Ruiz','Director, Sales North America (Industry)','+1 815 927 7359')+_person('Brandon Lovering','Service & Operations Manager','+1 815 927 7360')+'</ul></article>')
    de=('<article class="cbox"><p class="ctag">District Energy Solutions</p><h3>Chicago, IL</h3><p class="addr">PREMANT, CASAFLEX, CALPEX, ARMOPEX and BIOFLEX</p>'
        '<p class="lns"><a href="tel:+18159277355">Tel. +1 815 927 7355</a><a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a></p><ul class="ppl">'
        +_person('Thomas Brown','National Sales Manager Pre-Insulated Pipesystems','+1 815 927 7357')+_person('Griffith Sellnow','National Sales Manager Pre-Insulated Pipesystems','+1 815 927 7358')+'</ul></article>')
    wh=('<article class="cbox"><p class="ctag">Production Site &amp; Warehouse</p><h3>BRUGGROVANCO</h3><p class="addr">23828 W. County Farm Rd.<br>Joliet, IL 60431, USA</p>'
        '<p class="lns"><a href="tel:+18159277355">Tel. +1 815 927 7355</a></p><dl class="hrs"><dt>Receiving hours</dt><dd>Monday to Thursday, 6:30 AM to 4:00 PM</dd><dd>Friday closed</dd></dl></article>')
    return f'<section id="sales" class="csales"><div class="wrap"><p class="eyebrow">How to reach BRUGG Pipes</p><h2>Sales and service in North America.</h2><div class="cboxes">{hq}{de}{wh}</div></div></section>'
def build(page):
    M=json.load(open(ROOT+'/data/map-na.json',encoding='utf-8')); C=json.load(open(ROOT+'/data/contacts.json',encoding='utf-8'))
    dist={}; rep={}
    for d in C['distributors']: dist[d['state']]=dist.get(d['state'],0)+1
    for r in C['reps']:
        for s in r['covers']: rep[s]=1
    paths=''; labels=''; calls=''
    for r in M['regions']:
        i=r['id']; R=C['regions'].get(i,{}); nm=R.get('name',i); n=dist.get(i,0)
        cls='rg d' if n else ('rg r' if i in rep else 'rg')
        lab=f'{nm}: '+(f'{n} distributor{"s" if n!=1 else ""}' if n else ("manufacturer's representative" if i in rep else 'contact BRUGG Pipes'))
        paths+=f'<path class="{cls}" data-id="{i}" d="{r["d"]}" tabindex="0" role="button" aria-label="{e(lab)}"><title>{e(lab)}</title></path>'
        if r.get('callout'):
            x,y=r['callout']
            calls+=f'<g class="co {cls[3:] or "n"}" data-id="{i}" tabindex="0" role="button" aria-label="{e(lab)}"><line x1="{r["cx"]}" y1="{r["cy"]}" x2="{x-14}" y2="{y-4}"/><rect x="{x-14}" y="{y-15}" width="44" height="20" rx="2"/><text x="{x+8}" y="{y-1}">{i}</text></g>'
        elif r.get('area',0)>1400:
            labels+=f'<text class="lb" x="{r["cx"]}" y="{r["cy"]+4}">{i}</text>'
    hi=[r for r in M['regions'] if r['id']=='HI'][0]['inset']
    svg=(f'<svg viewBox="70 100 {M["w"]-70} {M["h"]-100}" class="namap" role="group" aria-label="Map of the United States and Canada. Select a state or province.">'
         f'<rect class="inset" x="{hi[0]}" y="{hi[1]}" width="{hi[2]}" height="{hi[3]}"/>{paths}<g class="lbs" aria-hidden="true">{labels}</g>{calls}</svg>')
    opts=''.join(f'<option value="{k}">{e(v["name"])}</option>' for k,v in sorted(C['regions'].items(),key=lambda kv:(kv[1]['country']!='US',kv[1]['name'])))
    C['hq']=TEAM['ins']+TEAM['dhs']
    data=json.dumps(C,ensure_ascii=False).replace('</','<\\/')
    body=f'''<div class="wrap intro cintro"><p class="crumb"><a href="../">Products</a> / Contact</p><p class="eyebrow">Contact</p><h1>How to reach BRUGG Pipes in North America.</h1>
<p class="sub">Talk to our sales team directly, or find your local fuel system distributor and manufacturer's representative on the map.</p></div></header>
<main>
{sales_block()}
<section class="cmaphead"><div class="wrap"><p class="eyebrow">Fuel and industry: SECON-X and FLEXWELL-HL</p><h2>BRUGG Pipes is close to you: find your local contact.</h2><p class="lead">Click your state or province.</p></div></section>
<section id="map" class="cmap"><div class="wrap"><div class="cgrid">
<div class="cmapbox"><div class="cpick"><label for="csel">State or province</label><select id="csel"><option value="">Select…</option>{opts}</select></div>
{svg}
<ul class="clegend" aria-label="Legend"><li><i class="d"></i>Local distributor</li><li><i class="r"></i>Manufacturer's representative</li><li><i class="n"></i>Contact BRUGG Pipes directly</li></ul></div>
<aside class="cpanel" id="cpanel" aria-live="polite"><div class="cempty"><h2>Select a state or province</h2><p>Or call us: <a href="tel:+18159277355">+1 815 927 7355</a>, <a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a>.</p></div></aside>
</div></div></section>
<script type="application/json" id="cdata">{data}</script>
<script src="../assets/contacts.js" defer></script>
<link rel="stylesheet" href="../assets/contacts.css">'''
    h=page('Contact: BRUGG Pipes North America','../',[('Sales and service','#sales'),('Find your local contact','#map')],body,f'Distributor and representative list as of {e(C["source"][-15:-5])}.','Find BRUGG Pipes distributors, manufacturer\'s representatives and sales contacts in the United States and Canada.')
    os.makedirs(ROOT+'/site/contact',exist_ok=True)
    open(ROOT+'/site/contact/index.html','w',encoding='utf-8').write(h)
