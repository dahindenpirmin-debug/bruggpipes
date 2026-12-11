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
REF_CSS='<style>.refs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:26px}.refc{display:flex;flex-direction:column;background:#fff;border:1.5px solid var(--line)}.refc[hidden]{display:none}.refi{position:relative}.refi img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#E6E9F1}.refus{position:absolute;left:0;top:14px;background:var(--blue);color:#fff;font:700 12px var(--body);letter-spacing:.1em;text-transform:uppercase;padding:6px 11px}.refb{display:flex;flex-direction:column;flex:1;padding:16px 18px 18px}.refp{margin:0 0 10px;font-size:13.5px}.refp a,.refp span{display:inline-block;background:var(--tint);color:var(--blue);font-weight:700;padding:4px 9px;text-decoration:none}.refm{font:700 12px var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--blue);margin:0 0 6px}.refc h3{font:700 19px/1.25 var(--display);margin:0 0 8px}.reft{font-size:15px;line-height:1.5;color:var(--ink);margin:0 0 12px}.refl{margin-top:auto;font:600 14.5px var(--body);color:var(--blue);min-height:44px;display:inline-flex;align-items:center}.refls{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:12px}.refls .refl{margin-top:0}.refpdf{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border:1.5px solid var(--blue);color:var(--blue);font:700 13px var(--body);letter-spacing:.06em;text-decoration:none}.refpdf:hover{background:var(--blue);color:#fff}.refmore{margin-top:22px}.refmore>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border:1.5px solid var(--blue);color:var(--blue);font:600 15px var(--body)}.refmore>summary::-webkit-details-marker{display:none}.refmore[open]>summary{display:none}.refmore .refs{margin-top:0}.refnote{margin:18px 0 0;font-size:14px;color:var(--grey)}.reflines{margin:12px 0 0;padding:0;list-style:none;border-top:1.5px solid var(--ink)}.reflines a{display:grid;grid-template-columns:170px 110px minmax(0,1fr);gap:14px;align-items:baseline;padding:11px 4px;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink);min-height:44px}.reflines a:hover{background:var(--tint)}.reflines b{color:var(--blue);font:700 16px var(--body)}.reflines em{font-style:normal;font-size:14px;color:var(--grey)}.reflines span{font-size:15px;line-height:1.4}.refall{margin-top:22px}.reftile{background:var(--tint);border-color:var(--tint);text-decoration:none;color:var(--ink);justify-content:center}.reftile:hover{border-color:var(--blue)}.reftile .refb{flex:0 1 auto}.reftile b{font:700 30px/1.15 var(--display);color:var(--blue);margin:0 0 10px}.reftile .refl{text-decoration:underline}@media (max-width:1000px){.refs{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:620px){.refs{grid-template-columns:1fr}.reflines a{grid-template-columns:1fr;gap:2px}}</style>'
def us_items(G,slug=None):
    """U.S. projects of a product group; with slug also those of other groups that name it in the field also"""
    own=list((G.get('references') or {}).get('us') or [])
    if not slug: return own
    return own+[x for s,g in groups().items() if s!=slug for x in ((g.get('references') or {}).get('us') or []) if slug in (x.get('also') or [])]
def eu_items(G):
    xs=[x for x in ((G.get('references') or {}).get('items') or []) if x.get('id') or str(x.get('url') or '').startswith(('https://www.bruggpipes.com/','/'))]
    for x in xs:   # every reference has its own article; the id comes from the picture name
        if not x.get('id'): x['id']=os.path.splitext(os.path.basename(x['image']))[0]
    return xs
def all_refs(G):
    """every reference as (slug, product name, item, is_us): U.S. projects first, then newest first"""
    out=[(s,G[s].get('name') or s.upper(),x,True) for s in ORDER if s in G for x in us_items(G[s])]
    eu=[(s,G[s].get('name') or s.upper(),x,False) for s in ORDER if s in G for x in eu_items(G[s])]
    eu.sort(key=lambda t:-int(t[2].get('year') or 0))
    return out+eu
def refcard(x,slug,name,root,us=False,plink=True):
    """one card for every reference, on every page"""
    img=x['images'][0][0] if x.get('images') else x['image']
    meta=e(x.get('place'))+(' · '+e(x.get('year')) if x.get('year') else '')
    prod=f'<a href="{root}{slug}/">{e(name)}</a>' if plink else f'<span>{e(name)}</span>'
    link=f'<a class="refl" href="{root}references/{e(x["id"])}/" aria-label="Read the reference: {e(x.get("name") or x.get("title"))}">Read the reference</a>'
    if x.get('pdf') and os.path.isfile(ROOT+'/site'+x['pdf']): link='<span class="refls">'+link+f'<a class="refpdf" href="{e(x["pdf"])}" download="{e(x.get("download"))}" aria-label="Reference sheet as PDF: {e(x.get("name") or x.get("title"))}">PDF</a></span>'
    return (f'<article class="refc" data-p="{" ".join([slug]+list(x.get("also") or []))}"><div class="refi"><img src="{e(img)}" alt="{e(x.get("title"))}, {e(x.get("place"))}" width="396" height="264" loading="lazy">{"<span class=refus>U.S. project</span>" if us else ""}</div><div class="refb">'
            f'<p class="refp">{prod}</p><p class="refm">{meta}</p><h3>{e(x.get("title"))}</h3><p class="reft">{e(x.get("text"))}</p>{link}</div></article>')
def lines(G,A,href):
    """overview: one line per product line"""
    out=''
    for s in [s for s in ORDER if any(a==s for a,_,_,_ in A)]:
        xs=[t for t in A if t[0]==s]
        out+=f'<li><a href="{href}#{s}" data-f="{s}"><b>{e(xs[0][1])}</b><em>{len(xs)} project{"s" if len(xs)!=1 else ""}</em><span>{" · ".join(e(t[2].get("title")) for t in xs[:2])}</span></a></li>'
    return f'<ul class="reflines" aria-label="Reference projects by product line">{out}</ul>'
def home_section(G):
    """reference section of the home page: three projects, U.S. projects first"""
    A=all_refs(G)
    if not A: return ''
    return (REF_CSS+'<section id="references"><div class="wrap"><h2>References</h2><div class="refs">'+''.join(refcard(x,s,n,'',u) for s,n,x,u in A[:3])+
            '</div><div class="cta refall"><a class="btn solid" href="references/">All references</a></div></div></section>')
def detail(page,G,slug,x,us=True):
    """article page of a reference; the same layout for every project"""
    name=x.get('label') or G.get('name') or slug.upper(); im=x.get('images') or [[x.get('image'),x.get('title')]]
    t=x.get('title') or ''; nm=x.get('name') or t
    facts=''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in x.get('facts') or [])
    secs=''.join(f'<h2>{e(h)}</h2><p>{e(c)}</p>' for h,c in x.get('sections') or [['Project',x.get('text')]])
    tab=x.get('table') or [[a,b] for a,b in (('Location',x.get('place')),('Year',x.get('year')),('Pipe system',name)) if b]
    rows=''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in tab)
    pics=''.join(f'<figure><img src="{e(u)}" alt="{e(a)}" loading="lazy" width="900" height="1200"><figcaption>{e(a)}</figcaption></figure>' for u,a in im[1:])
    vids=''.join(f'<figure class="rdvid"><video controls muted playsinline preload="none" poster="{e(po)}" src="{e(f)}"></video><figcaption>{e(c)}</figcaption></figure>' for f,po,c in x.get('videos') or [])
    pdf=f'<a class="btn solid" href="{e(x["pdf"])}" download="{e(x.get("download"))}">Download the reference sheet (PDF)</a>' if x.get('pdf') and os.path.isfile(ROOT+'/site'+x['pdf']) else ''
    rep=f'<a class="btn solid" href="{e(x["url"])}" target="_blank" rel="noopener noreferrer">Project report on bruggpipes.com</a>' if str(x.get('url') or '').startswith('https://') else ''
    h1=x.get('headline') or (x['name']+': '+t[0].lower()+t[1:]+'.' if x.get('name') else t+'.')
    flag=("U.S. reference project" if us else "Reference project")+' · '+name+('' if us else ' · '+str(x.get('place') or '')+(' · '+str(x.get('year')) if x.get('year') else ''))
    src=x.get('source') or ('Source: project report on bruggpipes.com.' if rep else '')
    more=(f'<section id="photos" class="xsec"><div class="wrap"><p class="eyebrow">On site</p><div class="rdpics">{pics}{vids}</div></div></section>' if pics or vids else '')
    body=(f'<div class="wrap intro"><p class="crumb"><a href="../../">Products</a> / <a href="../">References</a> / {e(nm)}</p><p class="rdflag">{e(flag)}</p><h1>{e(h1)}</h1>'+(f'<p class="sub">{e(x.get("text"))}</p>' if x.get('sections') else '')+'</div></header>\n<main>'
          f'<section id="project" class="xsec"><div class="wrap rdg"><div class="rdhero"><img src="{e(im[0][0])}" alt="{e(im[0][1])}" width="900" height="600"></div><div>'+(f'<ul class="rdfacts">{facts}</ul>' if facts else '')+f'<div class="rdtxt">{secs}</div><div class="cta">{pdf}{rep}<a class="btn" href="../../contact/#{slug}">Find your contact</a></div></div></div></section>'
          f'<section id="data" class="xsec rdalt"><div class="wrap"><p class="eyebrow">Project data</p><table class="rdtab"><tbody>{rows}</tbody></table><p class="refnote">{e(src)}</p></div></section>'+more+
          f'<section class="xsec" style="padding-top:0"><div class="wrap"><div class="cta" style="margin-top:26px"><a class="btn" href="../../{slug}/">The {e(G.get("name"))} system</a><a class="btn" href="../">All references</a></div></div></section>')
    tabs=[('Project','#project'),('Project data','#data')]+([('On site','#photos')] if more else [])
    h=page(f'{nm}: {name} reference project','../../',tabs,body,'',f'{nm}. Reference project with {name}.')
    h=h.replace('</head>','<link rel="stylesheet" href="../../assets/extra.css"></head>',1)
    os.makedirs(f'{ROOT}/site/references/{x["id"]}',exist_ok=True); open(f'{ROOT}/site/references/{x["id"]}/index.html','w',encoding='utf-8').write(h)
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
APPREF={'heating':['premant','casaflex','calpex','armopex','inducon'],'cooling':[],'biogas':['bioflex'],'fuel':['flexwell-hl']}
def build(page):
    G=groups()
    A=all_refs(G); allrefs=[(a,b,c) for a,b,c,_ in A]
    for s_,n_,x_,u_ in A:
        detail(page,G[s_],s_,x_,u_)
    prods=[s for s in ORDER if any(a==s for a,_,_ in allrefs)]
    chips='<button type="button" class="chip on" data-f="all" aria-pressed="true">All ('+str(len(A))+')</button>'+''.join(f'<button type="button" class="chip" data-f="{s}" aria-pressed="false">{e(G[s].get("name"))} ({sum(1 for a,_,c in allrefs if a==s or s in (c.get("also") or []))})</button>' for s in prods)
    body=(f'<div class="wrap intro"><p class="crumb"><a href="../">Products</a> / References</p><h1>Reference projects.</h1><p class="sub">{len(A)} projects built with BRUGG pipe systems. U.S. projects come first. Choose a product to narrow the list.</p></div></header>\n<main>'
          +REF_CSS+f'<section id="overview" class="xsec" style="padding-bottom:0"><div class="wrap"><p class="eyebrow">Overview by product line</p>{lines(G,A,"")}</div></section><section id="projects" class="xsec"><div class="wrap"><div class="chips" role="group" aria-label="Filter by product">{chips}</div><div class="refs" id="reflist">'+''.join(refcard(x,s,n,'../',u) for s,n,x,u in A)+
          '</div><p class="refnote">U.S. projects are listed first.</p></div></section>'
          '<script src="../assets/extra.js" defer></script>')
    h=page('References: BRUGG Pipes North America','../',[('Overview','#overview'),('Projects','#projects')],body,'','Reference projects built with PREMANT, CASAFLEX, CALPEX, ARMOPEX, FLEXWELL-HL and INDUCON.')
    h=h.replace('</head>','<link rel="stylesheet" href="../assets/extra.css"></head>',1)
    os.makedirs(ROOT+'/site/references',exist_ok=True); open(ROOT+'/site/references/index.html','w',encoding='utf-8').write(h)
    hp=ROOT+'/site/index.html'; t=open(hp,encoding='utf-8').read(); fx=home_section(G)
    if fx and 'id="references"' not in t: open(hp,'w',encoding='utf-8').write(t.replace('<section id="contact" class="contact">',fx+'\n<section id="contact" class="contact">',1))   # at the end of the home page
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
