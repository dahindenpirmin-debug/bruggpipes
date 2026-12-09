"""Contact page: the visitor picks a product, then a state or province, and gets the right contact.
District energy products -> BRUGG Pipes district energy sales; fuel and industry products -> local distributors, manufacturer's rep and BRUGG Pipes industry sales."""
import json, os, html, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e=lambda x: html.escape(str(x or ''))
HQ={'company':'BRUGG Pipesystems LLC','street':'23828 W. County Farm Rd.','city':'Joliet, IL 60431, USA','phone':'+1 815 927 7355','email':'sales.bpna@brugg.com'}
LI='https://www.linkedin.com/in/'
TEAM={'dhs':[{'person':'Thomas Brown','title':'National Sales Manager Pre-Insulated Pipesystems','loc':'Chicago, IL','phone':'+1 815 927 7357','email':'sales.bpna@brugg.com','img':'/media/team-thomas-brown.jpg','li':LI+'thomas-brown-a1343013/'},
             {'person':'Griffith Sellnow','title':'National Sales Manager Pre-Insulated Pipesystems','loc':'Chicago, IL','phone':'+1 815 927 7358','email':'sales.bpna@brugg.com','img':'/media/team-griffith-sellnow.jpg','li':LI+'griffith-sellnow-043a81b4/'}],
      'ins':[{'person':'Jason Ruiz','title':'Director, Sales North America (Industry)','loc':'Pennsylvania','phone':'+1 815 927 7359','email':'sales.bpna@brugg.com','img':'/media/team-jason-ruiz.jpg','li':LI+'jasoneruiz/'}],
      'service':[{'person':'Brandon Lovering','title':'Service & Operations Manager','loc':'Georgia','phone':'+1 815 927 7360','email':'sales.bpna@brugg.com','img':'/media/team-brandon-lovering.jpg','li':''}]}
HOURS='Monday to Thursday 6:30 AM to 4:00 PM Central Time, Friday closed'
PRODUCTS=[('premant','PREMANT','Rigid steel pipe, district heating mains','dhs','/media/premant.png'),
          ('casaflex','CASAFLEX','Flexible stainless steel, up to 302 °F','dhs','/media/casaflex.jpg'),
          ('calpex','CALPEX','Flexible PEX-a, heating and cooling','dhs','/media/calpex.png'),
          ('armopex','ARMOPEX','Flexible reinforced PE-Xa, higher pressure','dhs','/media/armopex.jpg'),
          ('bioflex','BIOFLEX','Biogas digester heating','bio','/media/bioflex.png'),
          ('secon-x','SECON-X','Double-wall fuel pipe, underground','ins','/media/secon-x.png'),
          ('flexwell-hl','FLEXWELL-HL','Double-wall fuel pipe, above and below ground','ins','/media/flexwell-hl.png')]
ISO='<svg viewBox="0 0 76 88" aria-hidden="true"><circle cx="38" cy="44" r="33" fill="#3A3F4B"/><circle cx="38" cy="44" r="28" fill="#E9DFC8"/><circle cx="38" cy="44" r="16" fill="#8C93A3"/><circle cx="38" cy="44" r="12" fill="#fff"/></svg>'
def _usdate(iso):
    """2026-11-09 -> November 9, 2026 (US date in the footer line)"""
    import datetime
    try: d=datetime.date.fromisoformat(iso); return f'{d.strftime("%B")} {d.day}, {d.year}'
    except ValueError: return e(iso)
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
        tiles+=f'<button type="button" class="pt pt-{bu}" data-p="{slug}" data-bu="{bu}" aria-pressed="false"><span class="pim">{pic}</span><b>{e(name)}</b><small>{e(line)}</small></button>'
    C['team']=TEAM; C['products']={s:{'name':n,'bu':b} for s,n,_,b,_ in PRODUCTS}
    data=json.dumps(C,ensure_ascii=False).replace('</','<\\/')
    def card(x):
        li=f'<a class="cb li" href="{e(x["li"])}" target="_blank" rel="noopener noreferrer" aria-label="{e(x["person"])} on LinkedIn">in</a>' if x.get('li') else ''
        loc=f'<span class="cloc">{e(x["loc"])}</span>' if x.get('loc') else ''
        return (f'<article class="ccard"><img class="cav" src="{x["img"]}" alt="{e(x["person"])}" width="72" height="84" loading="lazy">'
                f'<div class="cbody"><b class="cname">{e(x["person"])}</b><span class="crole">{e(x["title"])}</span>{loc}'
                f'<span class="cacts"><a class="cb" href="tel:{_tel(x["phone"])}">{e(x["phone"])}</a><a class="cb" href="mailto:{e(x["email"])}">Email</a>{li}</span></div></article>')
    team=''.join(card(x) for k in ('dhs','ins','service') for x in TEAM[k])
    body=f'''<div class="wrap intro cintro"><p class="crumb"><a href="../">Products</a> / Contact</p><h1>Find your BRUGG Pipes contact.</h1>
<p class="sub">Choose your product and your state or province. We show you who to call. In a hurry? <a href="tel:{_tel(HQ["phone"])}">{e(HQ["phone"])}</a></p></div></header>
<main>
<section id="finder" class="cfind"><div class="wrap">
<div class="cstep" id="s1"><p class="snum"><span>1</span>Which product are you interested in?</p>
<div class="ptiles"><p class="pglab g1">District heating and cooling</p><p class="pglab g2">Industry, fuel and biogas</p>{tiles}</div></div>
<div class="cstep" id="s2"><p class="snum"><span>2</span>Where is your project?</p>
<div class="cgrid"><div class="cmapbox"><label class="sr" for="csel">State or province</label><select id="csel"><option value="">Select your state or province</option>{opts}</select><p class="chint">Choose your state or province from the list, or tap the map.</p>{svg}
<ul class="clegend" id="clegend" hidden><li><i class="d"></i>Local distributor</li><li><i class="r"></i>Manufacturer's representative</li><li><i class="n"></i>BRUGG Pipes directly</li></ul></div>
<aside class="cres" id="cres" aria-live="polite"><div class="cwait"><p class="wt">Your contact appears here.</p><p>Pick your product above, then your state on the map or in the list.</p></div></aside></div></div>
</div></section>
<section id="team" class="cteam"><div class="wrap"><p class="eyebrow">BRUGG Pipes North America</p><h2>Your sales and service team</h2><div class="tgrid">{team}</div></div></section>
<section id="hq" class="chq"><div class="wrap"><div class="hqbox"><img class="hqimg" src="/media/hq-joliet.jpg" alt="BRUGG Pipes headquarters, production and warehouse in Joliet, Illinois" width="756" height="530" loading="lazy">
<div class="hqtxt"><p class="eyebrow">Headquarters, production and warehouse</p><h2>{e(HQ["company"])}</h2><p class="addr">{e(HQ["street"])}<br>{e(HQ["city"])}</p>
<div class="hqlinks"><a class="hql" href="tel:{_tel(HQ["phone"])}"><small>Phone</small><b>{e(HQ["phone"])}</b></a><a class="hql" href="mailto:{e(HQ["email"])}"><small>Email</small><b>{e(HQ["email"])}</b></a><div class="hql"><small>Receiving hours</small><b>{e(HOURS)}</b></div></div></div></div></div></section>
<script type="application/json" id="cdata">{data}</script>
<script src="../assets/contacts.js" defer></script>'''
    h=page('Contact: BRUGG Pipes North America','../',[('Find your contact','#finder'),('Team','#team'),('Headquarters','#hq')],body,f'Distributor and representative list as of {_usdate(C["source"][-15:-5])}.','Find the right BRUGG Pipes contact for your product and state: sales managers, distributors and manufacturer\'s representatives in the United States and Canada.')
    h=h.replace('</head>','<link rel="stylesheet" href="../assets/contacts.css"></head>',1)   # in the head, so the page does not jump when the styles arrive
    h=re.sub(r'<section id="contact" class="contact">.*?</section>\n','',h,count=1,flags=re.S)
    os.makedirs(ROOT+'/site/contact',exist_ok=True)
    open(ROOT+'/site/contact/index.html','w',encoding='utf-8').write(h)
