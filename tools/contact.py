"""Contact page: the visitor picks a product, then a state or province, and gets the right contact.
District energy products -> BRUGG Pipes district energy sales; fuel and industry products -> local distributors, manufacturer's rep and BRUGG Pipes industry sales."""
import json, os, html, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e=lambda x: html.escape(str(x or ''))
HQ={'company':'BRUGG Pipesystems LLC','street':'23828 W. County Farm Rd.','city':'Joliet, IL 60431, USA','phone':'+1 815 927 7355','email':'sales.bpna@brugg.com'}
TEAM={'dhs':[{'person':'Thomas Brown','title':'National Sales Manager Pre-Insulated Pipesystems','phone':'+1 815 927 7357','email':'sales.bpna@brugg.com'},
             {'person':'Griffith Sellnow','title':'National Sales Manager Pre-Insulated Pipesystems','phone':'+1 815 927 7358','email':'sales.bpna@brugg.com'}],
      'ins':[{'person':'Jason Ruiz','title':'Director, Sales North America (Industry)','phone':'+1 815 927 7359','email':'sales.bpna@brugg.com'}],
      'service':[{'person':'Brandon Lovering','title':'Service & Operations Manager','phone':'+1 815 927 7360','email':'sales.bpna@brugg.com'}]}
PRODUCTS=[('premant','PREMANT','Rigid steel pipe, district heating mains','dhs','/media/premant.png'),
          ('casaflex','CASAFLEX','Flexible stainless steel, up to 302 °F','dhs','/media/casaflex.jpg'),
          ('calpex','CALPEX','Flexible PEX-a, heating and cooling','dhs','/media/calpex.png'),
          ('armopex','ARMOPEX','Flexible reinforced PE-Xa, higher pressure','dhs','/media/armopex.jpg'),
          ('bioflex','BIOFLEX','Biogas digester heating','dhs','/media/bioflex.png'),
          ('isobrugg','ISOBRUGG','Steel casing pipe, high-temperature water and steam','dhs',''),
          ('secon-x','SECON-X','Double-wall fuel pipe, underground','ins','/media/secon-x.png'),
          ('flexwell-hl','FLEXWELL-HL','Double-wall fuel pipe, above and below ground','ins','/media/flexwell-hl.png')]
ISO='<svg viewBox="0 0 76 88" aria-hidden="true"><circle cx="38" cy="44" r="33" fill="#3A3F4B"/><circle cx="38" cy="44" r="28" fill="#E9DFC8"/><circle cx="38" cy="44" r="16" fill="#8C93A3"/><circle cx="38" cy="44" r="12" fill="#fff"/></svg>'
def _tel(p): d=re.sub(r'\D','',p); return '+'+(d if len(d)==11 else '1'+d)
def build(page):
    M=json.load(open(ROOT+'/data/map-na.json',encoding='utf-8')); C=json.load(open(ROOT+'/data/contacts.json',encoding='utf-8'))
    dist={}; rep=set()
    for d in C['distributors']: dist[d['state']]=dist.get(d['state'],0)+1
    for r in C['reps']: rep.update(r['covers'])
    paths=''; labels=''; calls=''
    for r in M['regions']:
        i=r['id']; nm=C['regions'].get(i,{}).get('name',i); cov='d' if dist.get(i) else ('r' if i in rep else 'n')
        paths+=f'<path class="rg" data-id="{i}" data-cov="{cov}" d="{r["d"]}" tabindex="0" role="button" aria-label="{e(nm)}"><title>{e(nm)}</title></path>'
        if r.get('callout'):
            x,y=r['callout']
            calls+=f'<g class="co" data-id="{i}" data-cov="{cov}" tabindex="0" role="button" aria-label="{e(nm)}"><line x1="{r["cx"]}" y1="{r["cy"]}" x2="{x-14}" y2="{y-4}"/><rect x="{x-14}" y="{y-15}" width="44" height="20" rx="2"/><text x="{x+8}" y="{y-1}">{i}</text></g>'
        elif r.get('area',0)>1400: labels+=f'<text class="lb" x="{r["cx"]}" y="{r["cy"]+4}">{i}</text>'
    _h=[r for r in M['regions'] if r['id']=='HI'][0]; _n=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',_h['d'])]
    _xs,_ys=_n[0::2],_n[1::2]; hi=[min(_xs)-10,min(_ys)-10,max(_xs)-min(_xs)+20,max(_ys)-min(_ys)+20]
    svg=(f'<svg viewBox="70 100 {M["w"]-70} {M["h"]-100}" class="namap" role="group" aria-label="Map of the United States and Canada">'
         f'<rect class="inset" x="{hi[0]}" y="{hi[1]}" width="{hi[2]}" height="{hi[3]}"/>{paths}<g class="lbs" aria-hidden="true">{labels}</g>{calls}</svg>')
    opts=''.join(f'<option value="{k}">{e(v["name"])}</option>' for k,v in sorted(C['regions'].items(),key=lambda kv:(kv[1]['country']!='US',kv[1]['name'])))
    tiles=''
    for slug,name,line,bu,img in PRODUCTS:
        pic=f'<img src="{img}" alt="" loading="lazy">' if img else ISO
        tiles+=f'<button type="button" class="pt" data-p="{slug}" data-bu="{bu}" aria-pressed="false">{pic}<span><b>{e(name)}</b><small>{e(line)}</small></span></button>'
    C['team']=TEAM; C['products']={s:{'name':n,'bu':b} for s,n,_,b,_ in PRODUCTS}
    data=json.dumps(C,ensure_ascii=False).replace('</','<\\/')
    body=f'''<div class="wrap intro cintro"><p class="crumb"><a href="../">Products</a> / Contact</p><h1>Find your BRUGG Pipes contact.</h1>
<p class="sub">Two clicks: your product, then your state or province.</p></div></header>
<main>
<section id="finder" class="cfind"><div class="wrap">
<div class="cstep" id="s1"><p class="snum"><span>1</span>Which product are you interested in?</p>
<div class="pgrps"><div class="pgrp"><p class="pglab">District heating and cooling</p><div class="ptiles">{''.join(t for t in tiles.split('</button>') if 'data-bu="dhs"' in t and t).replace('</span>','</span></button>')}</div></div>
<div class="pgrp fuel"><p class="pglab">Fuel and industry</p><div class="ptiles ft">{''.join(t for t in tiles.split('</button>') if 'data-bu="ins"' in t and t).replace('</span>','</span></button>')}</div></div></div></div>
<div class="cstep off" id="s2"><p class="snum"><span>2</span>Where is your project?</p>
<div class="cgrid"><div class="cmapbox"><label class="sr" for="csel">State or province</label><select id="csel" disabled><option value="">Select your state or province</option>{opts}</select>{svg}
<ul class="clegend" id="clegend" hidden><li><i class="d"></i>Local distributor</li><li><i class="r"></i>Manufacturer's representative</li><li><i class="n"></i>BRUGG Pipes directly</li></ul></div>
<aside class="cres" id="cres" aria-live="polite"><div class="cwait"><p>Pick your product first, then click your state on the map or choose it from the list.</p></div></aside></div></div>
</div></section>
<section id="hq" class="chq"><div class="wrap"><div class="hqbox"><div><p class="eyebrow">Headquarters</p><h2>{e(HQ["company"])}</h2><p class="addr">{e(HQ["street"])}<br>{e(HQ["city"])}</p></div>
<div class="hqlinks"><a href="tel:{_tel(HQ["phone"])}"><small>Phone</small><b>{e(HQ["phone"])}</b></a><a href="mailto:{e(HQ["email"])}"><small>Email</small><b>{e(HQ["email"])}</b></a>
<a href="tel:{_tel(TEAM["service"][0]["phone"])}"><small>Service and operations</small><b>{e(TEAM["service"][0]["person"])}, {e(TEAM["service"][0]["phone"])}</b></a></div></div></div></section>
<script type="application/json" id="cdata">{data}</script>
<script src="../assets/contacts.js" defer></script>
<link rel="stylesheet" href="../assets/contacts.css">'''
    h=page('Contact: BRUGG Pipes North America','../',[('Find your contact','#finder'),('Headquarters','#hq')],body,f'Distributor and representative list as of {e(C["source"][-15:-5])}.','Find the right BRUGG Pipes contact for your product and state: sales managers, distributors and manufacturer\'s representatives in the United States and Canada.')
    h=re.sub(r'<section id="contact" class="contact">.*?</section>\n','',h,count=1,flags=re.S)
    os.makedirs(ROOT+'/site/contact',exist_ok=True)
    open(ROOT+'/site/contact/index.html','w',encoding='utf-8').write(h)
