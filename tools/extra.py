"""Applications overview and reference collection. Built from data/groups/*.json; no facts of its own."""
import json, os, html, glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e=lambda s: html.escape(str(s or ''))
ORDER=['premant','casaflex','calpex','armopex','bioflex','secon-x','flexwell-hl','inducon']
def groups():
    G={}
    for s in ORDER:
        p=f'{ROOT}/data/groups/{s}.json'
        if os.path.isfile(p): G[s]=json.load(open(p,encoding='utf-8'))
    return G
def refcard(x,slug,name):
    return (f'<article class="refc" data-p="{slug}"><img src="{e(x["image"])}" alt="{e(x.get("title"))}, {e(x.get("place"))}" width="396" height="264" loading="lazy"><div class="refb">'
            f'<p class="refm">{e(x.get("place"))} · {e(x.get("year"))}</p><h3>{e(x.get("title"))}</h3><p class="reft">{e(x.get("text"))}</p>'
            f'<p class="refp"><a href="../{slug}/">{e(name)}</a></p><a class="refl" href="{e(x["url"])}" target="_blank" rel="noopener noreferrer" aria-label="{e(x.get("link") or "Project report on bruggpipes.com")}: {e(x.get("title"))}">{e(x.get("link") or "Project report on bruggpipes.com")}</a></div></article>')
FEAT_CSS='<style>.feat{padding:44px 0 46px;background:var(--tint)}.featg{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:34px;align-items:start}.featpics{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);grid-template-rows:repeat(3,auto);gap:8px}.featpics img{display:block;width:100%;height:100%;object-fit:cover;background:#E6E9F1}.featpics .big{grid-column:1;grid-row:1/4;min-height:0}.featpics .sm{grid-column:2;aspect-ratio:1/1}.feat .flag{display:inline-block;background:var(--blue);color:#fff;font:700 12px var(--body);letter-spacing:.1em;text-transform:uppercase;padding:5px 10px;margin:0 0 12px}.feat h2{margin:0 0 12px;font-size:clamp(26px,2.6vw,36px);line-height:1.15}.feat .ftxt{font-size:16.5px;line-height:1.55;margin:0 0 18px}.ffacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:0 0 16px;padding:0;list-style:none}.ffacts li{background:#fff;border-left:4px solid var(--blue);padding:11px 14px}.ffacts b{display:block;font:700 21px/1.2 var(--display);color:var(--blue)}.ffacts span{display:block;font-size:14px;color:var(--ink);margin-top:2px}.feat .fnote{font-size:15px;font-weight:600;margin:0 0 18px}.feat .cta{display:flex;flex-wrap:wrap;gap:10px}.feat.alt{background:#fff}.feat.alt .featg>.featpics{order:2}.feat.alt .ffacts li{background:var(--tint)}.featmore{background:var(--tint);padding:0 0 34px}.fmrow{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:10px}.fmc{display:grid;grid-template-columns:96px minmax(0,1fr);gap:16px;align-items:center;background:#fff;border:1.5px solid var(--line);padding:10px;text-decoration:none;color:var(--ink)}.fmc:hover{border-color:var(--blue)}.fmc img{width:96px;height:96px;object-fit:cover;display:block}.fmc b{display:block;font:700 18px var(--display);color:var(--blue);margin-bottom:3px}.fmc span{font-size:15px;line-height:1.4}@media (max-width:900px){.featg{grid-template-columns:1fr;gap:22px}.feat.alt .featg>.featpics{order:0}.fmrow{grid-template-columns:1fr}}@media (max-width:420px){.ffacts{grid-template-columns:1fr}}</style>'
def _feat(F,G,root,slug,home,n):
    im=F.get('images') or []
    pics=''.join(f'<img class="{"big" if i==0 else "sm"}" src="{e(u)}" alt="{e(a)}" loading="lazy" width="768" height="1024">' for i,(u,a) in enumerate(im[:4]))
    facts=''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in F.get('facts') or [])
    btn=(f'<a class="btn solid" href="{root}{slug}/#references">See the {e(G.get("name"))} system</a>' if home else '')+f'<a class="btn" href="{root}contact/#{slug}">Find your contact</a>'
    return (f'<section class="feat{" alt" if n%2 else ""}" id="us-reference{"" if n==0 else "-"+str(n+1)}"><div class="wrap featg"><div class="featpics">{pics}</div><div><p class="flag">{e(F.get("eyebrow"))} · {e(G.get("name"))}</p><h2>{e(F.get("title"))}</h2>'
            f'<p class="ftxt">{e(F.get("text"))}</p><ul class="ffacts">{facts}</ul><p class="fnote">{e(F.get("note"))}</p><div class="cta">{btn}</div></div></div></section>')
def feature(G,root,slug,home=False):
    """featured U.S. references of a product group (references.featured, one or a list). home=True: the first one in full, the others as a short row."""
    F=(G.get('references') or {}).get('featured')
    if not F: return ''
    F=F if isinstance(F,list) else [F]
    if not home: return FEAT_CSS+''.join(_feat(x,G,root,slug,False,n) for n,x in enumerate(F))
    out=FEAT_CSS+_feat(F[0],G,root,slug,True,0)
    if len(F)>1:
        out+='<section class="featmore"><div class="wrap"><p class="eyebrow">More U.S. projects</p><div class="fmrow">'+''.join(f'<a class="fmc" href="{root}{slug}/#us-reference-{n+2}"><img src="{e(x["images"][0][0])}" alt="" loading="lazy" width="120" height="120"><span><b>{e(x.get("name"))}</b>{e(x.get("short"))}</span></a>' for n,x in enumerate(F[1:]))+'</div></div></section>'
    return out
APPS=[
 ('heating','District heating','Hot water networks for campuses, cities and utilities. Rigid steel for the mains, flexible pipe from the coil for branches and house connections.',
  [('premant','Rigid, steel','Up to 291 °F (144 °C)'),('casaflex','Flexible, stainless steel','Up to 302 °F (150 °C), also steam condensate'),('calpex','Flexible, PEX-a','176 °F (80 °C) continuous'),('armopex','Flexible, reinforced PE-Xa','185 °F (85 °C), 174 psi (12 bar)')],
  [('Find your system','../#finder'),('Open the configurator','../configurator/')]),
 ('cooling','District cooling and chilled water','Chilled water lines between plant and buildings, pre-insulated at the factory.',
  [('calpex','Flexible, PEX-a','Heating and chilled water'),('premant','Rigid, steel','Heating and cooling mains')],
  [('Open the configurator','../configurator/')]),
 ('biogas','Biogas and digester heating','Heating pipe inside the digester and the insulated line from the heat source to the tank.',
  [('bioflex','Flexible stainless steel heating pipe','For digesters'),('calpex','Flexible, PEX-a','From the heat source to the digester')],
  [('Size your digester heating','../bioflex/sizing.html')]),
 ('fuel','Fuel systems','Double-wall fuel pipe for retail gas stations, marinas, generators, DEF and industry.',
  [('secon-x','Stainless steel in a plastic secondary pipe','Underground, UL 971A'),('flexwell-hl','Two stainless steel pipes, one inside the other','Above and below ground, 2 h fire rating (UL 1369)')],
  [('Find your distributor','../contact/')]),
]
APPREF={'heating':['premant','casaflex','calpex','armopex','inducon'],'cooling':[],'biogas':[],'fuel':['flexwell-hl']}
def build(page):
    G=groups()
    allrefs=[(s,G[s].get('name') or s.upper(),x) for s in ORDER if s in G for x in ((G[s].get('references') or {}).get('items') or [])]
    allrefs.sort(key=lambda t:-int(t[2].get('year') or 0))
    # ---------- references ----------
    prods=[s for s in ORDER if any(a==s for a,_,_ in allrefs)]
    chips='<button type="button" class="chip on" data-f="all" aria-pressed="true">All ('+str(len(allrefs))+')</button>'+''.join(f'<button type="button" class="chip" data-f="{s}" aria-pressed="false">{e(G[s].get("name"))} ({sum(1 for a,_,_ in allrefs if a==s)})</button>' for s in prods)
    body=(f'<div class="wrap intro"><p class="crumb"><a href="../">Products</a> / References</p><h1>Reference projects.</h1><p class="sub">{len(allrefs)} projects built with BRUGG pipe systems. Choose a product to narrow the list.</p></div></header>\n<main>'
          ''.join(feature(G[x],'../',x,False) for x in ORDER if x in G)+f'<section id="projects" class="xsec"><div class="wrap"><div class="chips" role="group" aria-label="Filter by product">{chips}</div><div class="refs" id="reflist">'+''.join(refcard(x,s,n) for s,n,x in allrefs)+
          '</div><p class="refnote">Projects in Europe, from the project reports and case studies of the BRUGG Group. Reports and case studies open in a new tab.</p></div></section>'
          '<script src="../assets/extra.js" defer></script>')
    h=page('References: BRUGG Pipes North America','../',[('Projects','#projects')],body,'Reference projects from the project reports on bruggpipes.com.','Reference projects built with PREMANT, CASAFLEX, CALPEX, ARMOPEX, FLEXWELL-HL and INDUCON.')
    h=h.replace('</head>','<link rel="stylesheet" href="../assets/extra.css"></head>',1)
    os.makedirs(ROOT+'/site/references',exist_ok=True); open(ROOT+'/site/references/index.html','w',encoding='utf-8').write(h)
    hp=ROOT+'/site/index.html'; t=open(hp,encoding='utf-8').read(); fx=''.join(feature(G[x],'',x,True) for x in ORDER if x in G)
    if fx and 'id="us-reference"' not in t: open(hp,'w',encoding='utf-8').write(t.replace('<main>','<main>\n'+fx,1))
    # ---------- applications ----------
    secs=''
    for key,title,lead,ps,btns in APPS:
        cards=''.join(f'<a class="apc" href="../{s}/"><span class="apim"><img src="{e(G[s].get("card_image"))}" alt="" loading="lazy"></span><b>{e(G[s].get("name"))}</b><span>{e(kind)}</span><small>{e(val)}</small></a>' for s,kind,val in ps if s in G)
        n=sum(1 for a,_,_ in allrefs if a in APPREF[key])
        links=''.join(f'<a class="btn" href="{u}">{e(t)}</a>' for t,u in btns)+(f'<a class="btn" href="../references/">{n} reference project{"s" if n!=1 else ""}</a>' if n else '')
        secs+=f'<section id="{key}" class="xsec apsec"><div class="wrap"><h2>{e(title)}</h2><p class="lead">{e(lead)}</p><div class="apgrid">{cards}</div><div class="aplinks">{links}</div></div></section>'
    body=('<div class="wrap intro"><p class="crumb"><a href="../">Products</a> / Applications</p><h1>Find the pipe system for your application.</h1><p class="sub">Start from what you are building. Each application lists the BRUGG systems that fit.</p></div></header>\n<main>'+secs)
    h=page('Applications: BRUGG Pipes North America','../',[(t,'#'+k) for k,t,_,_,_ in APPS],body,'','Pipe systems by application: district heating, district cooling, biogas and fuel systems.')
    h=h.replace('</head>','<link rel="stylesheet" href="../assets/extra.css"></head>',1)
    os.makedirs(ROOT+'/site/applications',exist_ok=True); open(ROOT+'/site/applications/index.html','w',encoding='utf-8').write(h)
