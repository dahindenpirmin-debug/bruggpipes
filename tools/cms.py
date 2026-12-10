import re
# executed by build.py: everything that comes from data/groups and data/academy (edited in the admin area)
JS_OLD="v.poster='media/poster-'+t.dataset.v+'.jpg';v.src='media/'+t.dataset.v+'.mp4';"
JS_NEW="v.poster=t.dataset.poster;v.src=t.dataset.src;"
def _label(f):
    x=os.path.splitext(f)[1].lower()
    return {'.pdf':'Download PDF','.docx':'Download Word','.doc':'Download Word','.xlsx':'Download Excel','.pptx':'Download PowerPoint','.zip':'Download ZIP','.dwg':'Download DWG'}.get(x,'Download')
def _size(f):
    """file size for the download button, so a visitor on a phone knows what they load"""
    try: b=os.path.getsize(SITE+str(f))
    except OSError: return ''
    return f' · {b/1048576:.1f} MB' if b>=972800 else f' · {max(1,round(b/1024))} KB'
DGRP_CSS='<style>.dgrp{border-top:2px solid var(--ink)}.dgrp:last-of-type{border-bottom:2px solid var(--ink)}.dgrps{margin-top:40px}.dgrp>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) auto 24px;gap:16px;align-items:center;min-height:64px;padding:6px 0}.dgrp>summary::-webkit-details-marker{display:none}.dgrp>summary b{font:700 20px var(--display)}.dgrp>summary span{font-size:14px;color:var(--grey);white-space:nowrap}.dgrp>summary i{width:12px;height:12px;border-right:2.5px solid var(--blue);border-bottom:2.5px solid var(--blue);transform:rotate(45deg);justify-self:center;margin-top:-6px;transition:transform .15s}.dgrp[open]>summary i{transform:rotate(-135deg);margin-top:6px}.dgrp>summary:hover b{color:var(--blue)}.dgrp>summary:focus-visible{outline:3px solid var(--blue);outline-offset:2px}.dgrp .docs{margin:0;border-top:1px solid var(--line)}.dgrp .docs li:last-child{border-bottom:0}.dgrp .dnote{margin:0;padding:12px 0 0;font-size:14.5px;color:var(--grey)}@media print{.dgrp>summary i{display:none}}</style>'
DGROUPS=[('Overview','ov'),('Technical data','td'),('Specification and submittal','sp'),('Installation','in'),('Installation: accessories and tools','ia'),('Certificates','ce')]
def _dgroup(x):
    n=str(x.get('download_name') or ''); m=re.match(r'(\d+)',n)
    if not m: return 'ce' if re.search(r'certif|EPD',n+' '+str(x.get('title') or ''),re.I) else 'td'
    k=int(m.group(1))
    if k<=2: return 'ov'
    if k==3: return 'td'
    if k<=6: return 'sp'
    return 'ia' if 'ccessor' in str(x.get('section') or '') else 'in'
def _doc_li(x):
    n=e(x.get('download_name') or os.path.basename(x['file']))
    return f'<li><div><b>{e(x.get("title") or n)}</b><span>{e(x.get("description"))}</span></div><em>{e(x.get("note"))}</em><a class="dl" href="{e(x["file"])}" target="_blank" rel="noopener" download="{n}" data-file="{e(x["file"])}" data-name="{n}" aria-label="{_label(x["file"])}{_size(x["file"])}: {e(x.get("title") or n)}">{_label(x["file"])}{_size(x["file"])}</a></li>'
def _dgrp(title,count,inner,opened=False,gid=''):
    return f'<details class="dgrp"{" open" if opened else ""}{(" id="+chr(34)+gid+chr(34)) if gid else ""}><summary><b>{e(title)}</b><span>{count} {"document" if count==1 else "documents"}</span><i aria-hidden="true"></i></summary>{inner}</details>'
def doc_groups(D,G):
    """product pages: documents sorted by sales step into collapsible groups; the first group is open"""
    out=''; first=True
    for title,key in DGROUPS:
        xs=[x for x in D if _dgroup(x)==key]
        if key=='ce':
            C=G.get('certificates') or {}; cs=[x for x in (C.get('items') or []) if str(x.get('url') or '').startswith('https://www.bruggpipes.com/')]
            inner=''.join(_doc_li(x) for x in xs)+''.join(f'<li><div><b>{e(x.get("title"))}</b><span>{e(x.get("description"))}</span></div><em>{e(x.get("note"))}</em><a class="dl" href="{e(x["url"])}" target="_blank" rel="noopener noreferrer" aria-label="Open PDF on bruggpipes.com: {e(x.get("title"))}">Open PDF</a></li>' for x in cs)
            if not inner: continue
            note=f'<p class="dnote">{e(C.get("intro"))}</p>' if cs and C.get('intro') else ''
            out+=_dgrp('Certificates and test reports' if cs else 'Certificates',len(xs)+len(cs),note+f'<ul class="docs"{" style=margin-top:12px" if note else ""}>{inner}</ul>',first,'certificates'); first=False; continue
        if not xs: continue
        out+=_dgrp(title,len(xs),'<ul class="docs">'+''.join(_doc_li(x) for x in xs)+'</ul>',first); first=False
    return DGRP_CSS+'<div class="dgrps">'+out+'</div>'
def doc_lists(D,h3style=' style="margin-top:30px"'):
    secs=[]
    for x in D:
        s=x.get('section') or ''
        if not secs or secs[-1][0]!=s: secs.append((s,[]))
        secs[-1][1].append(x)
    out=''
    for s,xs in secs:
        if s: out+=f'<h3 class="sub"{h3style}>{e(s)}</h3>'
        out+='<ul class="docs"'+(' style="margin-top:14px"' if s else '')+'>'+''.join(_doc_li(x) for x in xs)+'</ul>'
    return out
EXAMS_ON=False   # online tests of the academy courses: set to True once Netlify e-mail notifications for the forms are configured
def exams_off(h):
    """replace the online test of a course page with a notice; modules, photos and documents stay"""
    note='<p class="lead">The online test is paused for the moment. To take the test, contact BRUGG Pipes: <a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a> or <a href="tel:+18159277355">+1 815 927 7355</a>. All modules remain available.</p>'
    return re.sub(r'(<section id="test"[^>]*><div class="wrap"><p class="eyebrow">.*?</h2>).*?(</div></section>)',lambda m:m.group(1)+note+m.group(2),h,count=1,flags=re.S)
def cert_list(G):
    """links to certificates published on bruggpipes.com (group key "certificates": intro, items with title, description, note, url)"""
    C=G.get('certificates') or {}; xs=[x for x in (C.get('items') or []) if str(x.get('url') or '').startswith('https://www.bruggpipes.com/')]
    if not xs: return ''
    out='<h3 class="sub" id="certificates" style="margin-top:56px">Certificates and test reports</h3>'+(f'<p class="fine" style="margin:8px 0 0">{e(C.get("intro"))}</p>' if C.get('intro') else '')+'<ul class="docs" style="margin-top:18px">'
    for x in xs:
        out+=f'<li><div><b>{e(x.get("title"))}</b><span>{e(x.get("description"))}</span></div><em>{e(x.get("note"))}</em><a class="dl" href="{e(x["url"])}" target="_blank" rel="noopener noreferrer" aria-label="Open PDF on bruggpipes.com: {e(x.get("title"))}">Open PDF</a></li>'
    return out+'</ul>'
REF_CSS='<style>.refs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:34px}.refc{display:flex;flex-direction:column;background:#fff;border:1.5px solid var(--line)}.refc img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#E6E9F1}.refb{display:flex;flex-direction:column;flex:1;padding:16px 18px 18px}.refm{font:700 12px var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--blue);margin:0 0 6px}.refc h3{font:700 19px/1.25 var(--display);margin:0 0 8px}.refc p.reft{font-size:15px;line-height:1.5;color:var(--ink);margin:0 0 14px}.refc a{margin-top:auto;font:600 14.5px var(--body);color:var(--blue);min-height:44px;display:inline-flex;align-items:center}.refmore{margin-top:22px}.refmore>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border:1.5px solid var(--blue);color:var(--blue);font:600 15px var(--body)}.refmore>summary::-webkit-details-marker{display:none}.refmore[open]>summary{display:none}.refmore .refs{margin-top:0}.refnote{margin:18px 0 0;font-size:14px;color:var(--grey)}@media (max-width:1000px){.refs{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:620px){.refs{grid-template-columns:1fr}}</style>'
def ref_section(G):
    """reference projects of a product group (key "references": items with place, year, title, text, image, url)"""
    xs=[x for x in ((G.get('references') or {}).get('items') or []) if str(x.get('url') or '').startswith(('https://www.bruggpipes.com/','/'))]
    import extra; feat=extra.feature(G,'../',str(G.get('_slug') or (G.get('name') or '').lower().split()[0]))
    if not xs and not feat: return ''
    def card(x): return (f'<article class="refc"><img src="{e(x["image"])}" alt="{e(x.get("title"))}, {e(x.get("place"))}" width="396" height="264" loading="lazy"><div class="refb"><p class="refm">{e(x.get("place"))} · {e(x.get("year"))}</p><h3>{e(x.get("title"))}</h3><p class="reft">{e(x.get("text"))}</p>'
                         f'<a href="{e(x["url"])}" target="_blank" rel="noopener noreferrer" aria-label="{e(x.get("link") or "Project report on bruggpipes.com")}: {e(x.get("title"))}">{e(x.get("link") or "Project report on bruggpipes.com")}</a></div></article>')
    first,rest=xs[:3],xs[3:]
    more=(f'<details class="refmore"><summary>Show {len(rest)} more project{"s" if len(rest)!=1 else ""}</summary><div class="refs">'+''.join(card(x) for x in rest)+'</div></details>') if rest else ''
    n=G.get('name') or ''
    return (feat.replace('id="us-reference"','id="references"',1)+REF_CSS+f'<section id="references-more">' if feat else REF_CSS+f'<section id="references">')+(f'<div class="wrap"><p class="eyebrow">Reference projects</p><h2>{e(n)} in the ground.</h2>'
            f'<div class="refs">'+''.join(card(x) for x in first)+'</div>'+more+'<p class="refnote">Projects in Europe, from the project reports and case studies of the BRUGG Group. Reports and case studies open in a new tab. <a href="../references/">All reference projects</a></p></div></section>')
def apply_group(h,G,p):
    V=items(G,'videos'); D=items(G,'documents'); inst=[x for x in V if x['id']!='product']
    have={x['id'] for x in D}
    for x in (G.get('documents') or []):   # links to documents that are not available yet
        if x.get('id') and x['id'] not in have: h=re.sub(r'<a class="dl sm" href="'+re.escape(x['id'])+r'"[^>]*>.*?</a>','',h,flags=re.S)
    if not any(x['id']=='product' for x in V):
        h=re.sub(r'<section id="video">.*?</section>\s*','',h,count=1,flags=re.S).replace('<a class="btn solid" href="#video">Watch the video</a>','<a class="btn solid" href="#why">Advantages</a>').replace('<section id="why" style="padding-top:0">','<section id="why">')
    if not inst:
        h=re.sub(r'<div class="inst"><div class="videobox">.*?</div>\s*<div><div class="tabs"[^>]*>.*?</div>(?=<div class="mlinks">)','<div><div>',h,count=1,flags=re.S)
        h=re.sub(r'(<section id="installation".*?<p class="lead">)(.*?)(</p>)',lambda m:m.group(1)+' '.join(x for x in re.split(r'(?<=[.!?])\s+',m.group(2)) if 'video' not in x.lower() and x.strip()!='Pick yours.')+m.group(3),h,count=1,flags=re.S)
    if D: h=re.sub(r'(<h2>Everything you need, one file each\.</h2>).*?(<p id="dlmsg")',lambda m:m.group(1)+doc_groups(D,G)+m.group(2),h,count=1,flags=re.S)
    rs=ref_section(G)
    if rs and 'id="references"' not in h: h=re.sub(r'(<section id="documents")',lambda m:rs+m.group(1),h,count=1)
    if inst:
        tabs=''.join(f'<button type="button" class="tab{" on" if i==0 else ""}" id="tab-{e(x["id"])}" data-v="{e(x["id"])}" data-src="{e(x["file"])}" data-poster="{e(x.get("poster"))}" aria-pressed="{"true" if i==0 else "false"}"><b>{e(x.get("title"))}</b><span>{e(x.get("description"))}</span><em>{e(x.get("duration"))}</em></button>' for i,x in enumerate(inst))
        h=re.sub(r'(<div class="tabs" role="group" aria-label="[^"]*">).*?(</div>\s*<div class="mlinks">)',lambda m:m.group(1)+tabs+m.group(2),h,count=1,flags=re.S)
        h=re.sub(r'(<video id="instvideo"[^>]*?) poster="[^"]*" src="[^"]*"',lambda m:f'{m.group(1)} poster="{e(inst[0].get("poster"))}" src="{e(inst[0]["file"])}"',h,count=1)
    for x in V:
        h=h.replace(f'"media/{x["id"]}.mp4"','"'+e(x['file'])+'"').replace(f'"media/poster-{x["id"]}.jpg"','"'+e(x.get('poster'))+'"')
    for x in D:
        if x['id'].startswith('docs/'): h=h.replace('"'+x['id']+'"','"'+e(x['file'])+'"')
    assert JS_OLD in h or 'id="instvideo"' not in h,p   # pages without an installation video carry no player script
    return h.replace(JS_OLD,JS_NEW)
def hide_missing_videos(h):
    def f(m):
        if exists(m.group(2)): return m.group(0)
        return (f'<img src="{m.group(1)}" alt="">' if m.group(1) and exists(m.group(1)) else '')+'<p class="soon">This video follows shortly.</p>'
    return re.sub(r'<video[^>]*? poster="([^"]*)" src="([^"]*)"[^>]*></video>',f,h)
def _figs(V):
    return ('<div class="vids'+(' one' if len(V)==1 else '')+'">'+''.join(f'<figure><div class="videobox"><video controls preload="none" poster="{e(x.get("poster"))}" src="{e(x["file"])}"></video></div><figcaption><b>{e(x.get("title"))}</b>'+' · '.join(y for y in (e(x.get('description')),e(x.get('duration'))) if y)+'</figcaption></figure>' for x in V)+'</div>') if V else ''
def _band(G):
    k=[x for x in (G.get('key_figures') or []) if isinstance(x,dict) and x.get('value')][:4]
    return ('<div class="wrap"><div class="band">'+''.join(f'<div><b>{e(x["value"])}</b><span>{e(x.get("label"))}</span></div>' for x in k)+'</div></div>') if k else ''
def _hero(crumb,eyebrow,h1,sub,img,alt,cta):
    pic=f'<div class="heroimg"><img src="{e(img)}" alt="{e(alt)}"></div>' if img else '<div></div>'
    return f'<div class="wrap"><p class="crumb">{crumb}</p><div class="herogrid"><div><p class="eyebrow">{eyebrow}</p><h1>{e(h1)}</h1><p class="sub">{e(sub)}</p><div class="cta">{cta}</div></div>{pic}</div></div>'
STD_FOOT='Values from the BRUGG Pipes Technical Data Sheets. Subject to technical changes.'
def build_extra():
    # product groups created in the admin area (no hand-built page)
    for slug,G in GROUPS.items():
        if G.get('legacy') or G.get('status')!='live': continue
        if slug in ('assets','admin','academy','configurator','data','fonts','media','uploads'): print('skipped reserved name:',slug); continue
        V=items(G,'videos'); D=items(G,'documents')
        body=_hero(f'<a href="../">Products</a> / <b>{e(G["name"])}</b>','Cooling and cold water' if G.get('category')=='cooling' else 'Local and district heating',G.get('tagline') or G['name'],G.get('description'),G.get('hero_image'),G['name'],
            ('<a class="btn solid" href="#videos">Videos</a>' if V else '')+('<a class="btn" href="#documents">Downloads</a>' if D else ''))+_band(G)+'</header>\n<main>'
        if V: body+=f'<section id="videos"><div class="wrap"><p class="eyebrow">Videos</p><h2>Product and installation videos.</h2>{_figs(V)}</div></section>'
        if D: body+=f'<section id="documents"><div class="wrap"><p class="eyebrow">Documents</p><h2>Everything you need, one file each.</h2>{doc_groups(D,G)}</div></section>'
        os.makedirs(f'{SITE}/{slug}',exist_ok=True)
        open(f'{SITE}/{slug}/index.html','w',encoding='utf-8').write(page(f'{G["name"]} by BRUGG Pipes','../',[('All products','../'),('Videos','#videos'),('Downloads','#documents'),('Configurator','../configurator/'),('Academy','../academy/'),('Contact','https://www.bruggpipes.com/us/contact/')],body,STD_FOOT,f'{G["name"]} by BRUGG Pipes: videos and documents.'))
    # academy overview
    os.makedirs(SITE+'/academy',exist_ok=True); cards=''
    for n,(slug,A) in enumerate(sorted(ACADEMY.items(),key=lambda kv:(kv[1].get('order') or 99,kv[0])),1):
        M=items(A,'modules'); D=items(A,'documents')
        what=e(A.get('summary')) if A.get('summary') else f'{len(M)} video modules'
        prod=GROUPS.get(A.get('product') or '',{}).get('name')
        cards+=f'<a class="card wide" href="{slug}/"><div class="pic"><img src="{e(A.get("cover") or "/media/logo.png")}" alt="{e(A["title"])}"></div><div class="txt"><span class="no">{n}</span><h3>{e(A["title"])}</h3><span class="tag">{e(A.get("audience") or "Course")}</span>'+(f' <span class="tag heat">Part of {e(prod)}</span>' if prod else '')+f'<ul><li>{e(A.get("description"))}</li><li>{what}'+(f' · {len(D)} documents' if D else '')+'</li></ul><span class="go">Open course</span></div></a>'
    # installation library: every installation video and manual of the live product groups, by category
    CATS=[('general','General installation','Unloading, trench, laying and commissioning: the whole job for each system.'),('connections','End connections and fittings','Connecting the pipe ends to the building or plant pipework.'),('joints','Joints, branches and casings','Straight joints, T-branches, elbows and their insulation shells in the trench.'),('tools','Tools','Laying, unwinding and service tools.')]
    lib={k:[] for k,_,_ in CATS}
    for slug,G in sorted(GROUPS.items(),key=lambda kv:(kv[1].get('order') or 99,kv[0])):
        if G.get('status')!='live': continue
        V=items(G,'videos'); D=items(G,'documents'); byid={d['id']:d for d in D}; used=set()
        for v in V:
            if v.get('library') in lib:
                d=byid.get(v.get('manual') or ''); used.add(d['id']) if d and d.get('library')==v['library'] else None
                lib[v['library']].append((G['name'],slug,v.get('title'),v.get('description'),v,d))
        for d in D:
            if d.get('library') in lib and d['id'] not in used: lib[d['library']].append((G['name'],slug,d.get('title'),d.get('description'),None,d))
    def _pages(d):
        m=re.search(r'(\d+) pages?',d.get('note') or '')
        if m: return m.group(0)
        n=d.get('pages'); return (f'{n} page'+('s' if n!=1 else '')) if n else ''
    def _row(name,slug,title,desc,v,d):
        t=re.sub(r'^Installation Manual[\s,]*','',title or ''); t=(t[:1].upper()+t[1:]) if t else 'Installation manual'
        if not v and 'manual' not in t.lower() and 'nload' not in t: t+=' (manual)'
        o=f'<li data-g="{slug}"><span class="tag">{e(name)}</span><div><b>{e(t)}</b><span>{e(desc)}</span></div><p class="act">'
        if v: o+=f'<a class="dl sm" href="/{slug}/?v={e(v["id"])}#installation">Video'+(f' · {e(v.get("duration"))}' if v.get('duration') else '')+'</a>'
        if d: n=e(d.get('download_name') or os.path.basename(d['file'])); o+=f'<a class="dl sm" href="{e(d["file"])}" target="_blank" rel="noopener" download="{n}">Manual (PDF)'+(f' · {_pages(d)}' if _pages(d) else '')+'</a>'
        if d and d.get('course'): o+=f'<a class="dl sm solid" href="{e(d["course"])}">Online course</a>'
        return o+'</p></li>'
    nlib=sum(len(x) for x in lib.values())
    libhtml='<style>.lib{list-style:none;margin:18px 0 0;padding:0;border-top:2px solid var(--ink)}.lib li{display:grid;grid-template-columns:150px 1fr auto;gap:18px;align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}.lib .tag{justify-self:start}.lib b{display:block;font:700 16.5px var(--body)}.lib div span{font-size:14.5px;color:var(--grey)}.lib .act{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;margin:0}.libcat{margin-top:44px}.libcat h3{font:700 22px var(--body);margin:0 0 4px}.libcat>p{color:var(--grey);margin:0;font-size:15px}.chips{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}.chips a{font:700 13px var(--body);padding:8px 12px;border:1.5px solid var(--blue);color:var(--blue);text-decoration:none}.chips a:hover{background:var(--blue);color:#fff}.chips i{font-style:normal}.chips{margin-top:14px}.libfilter{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:26px}.libfilter span{font:700 11.5px var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--grey);margin-right:6px}.libfilter button{font:700 13.5px var(--body);padding:9px 14px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer}.libfilter button:hover{border-color:var(--blue)}.libfilter button.on{background:var(--blue);border-color:var(--blue);color:#fff}[hidden]{display:none!important}#libcount{margin:10px 0 0;min-height:1.4em}@media (max-width:760px){.lib li{grid-template-columns:1fr;gap:8px}.lib .act{justify-content:flex-start}}</style>'
    gl=[]
    for k,_,_ in CATS:
        for x in lib[k]:
            if (x[1],x[0]) not in gl: gl.append((x[1],x[0]))
    libhtml+='<div class="libfilter" id="libfilter" role="group" aria-label="Filter by product"><span>Product</span><button type="button" class="on" data-g="" aria-pressed="true">All</button>'+''.join(f'<button type="button" data-g="{g}" aria-pressed="false">{e(n)}</button>' for g,n in gl)+'</div>'
    libhtml+='<div class="chips">'+''.join(f'<a href="#lib-{k}" data-cat="{k}">{e(t)} (<i>{len(lib[k])}</i>)</a>' for k,t,_ in CATS if lib[k])+'</div><p class="note" id="libcount" aria-live="polite"></p>'
    for k,t,sub in CATS:
        if lib[k]: libhtml+=f'<div class="libcat" id="lib-{k}"><h3>{e(t)}</h3><p>{e(sub)}</p><ul class="lib">'+''.join(_row(*x) for x in lib[k])+'</ul></div>'
    body='''<div class="wrap intro"><p class="eyebrow">BRUGG Pipes Academy</p><h1>Training for planners, engineers and installers</h1><p class="sub">Online courses on pre-insulated pipe systems. Free to use, at your own pace.</p></div></header>
<main>
<section id="courses" style="padding-top:20px"><div class="wrap"><p class="eyebrow">Courses</p><h2>Pick a course.</h2><div class="grid">'''+cards+'''</div><p class="note">On-site and live online training for your crew: ask us at sales.bpna@brugg.com.</p></div></section>'''+(f'<section id="installation" class="tinted"><div class="wrap"><p class="eyebrow">Installation library</p><h2>Every installation manual and video, by task.</h2><p class="lead">{nlib} manuals and videos for all BRUGG Pipes systems on this site. Pick the task, then the product.</p>{libhtml}</div></section><script src="/assets/library.js" defer></script>' if nlib else '')
    open(SITE+'/academy/index.html','w',encoding='utf-8').write(page('BRUGG Pipes Academy','../',[('All products','../'),('Courses','#courses'),('Installation library','#installation'),('Configurator','../configurator/'),('Contact','https://www.bruggpipes.com/us/contact/')],body,'Course content is general training material and does not replace project engineering or local codes.','BRUGG Pipes Academy: online courses on pre-insulated pipe systems.'))
    for slug,A in ACADEMY.items():
        M=items(A,'modules'); D=items(A,'documents'); os.makedirs(f'{SITE}/academy/{slug}',exist_ok=True)
        if A.get('legacy') and os.path.exists(f'{SRC}/{slug.split("-")[0]}.html'):
            h=open(f'{SRC}/{slug.split("-")[0]}.html',encoding='utf-8').read()
            h=re.sub(r'<section id="exercises".*?</section>\s*','',h,count=1,flags=re.S)
            h=h.replace('<a href="#exercises">Exercises</a>','').replace('<a class="btn" href="#exercises">Go to the exercises</a>','<a class="btn" href="#documents">Downloads</a>')
            h=h.replace(', one final test with your result on screen, and three route-planning exercises with solutions.',' and one final test with your result on screen.')
            h=re.sub(r'<div><b>3</b><span>exercises with plan and solution</span></div>','',h)
            h=re.sub(r'(<section id="documents".*?<h2>).*?(</h2>).*?(<p id="dlmsg")',lambda m:m.group(1)+'Read more.'+m.group(2)+doc_lists(D)+m.group(3),h,count=1,flags=re.S)
            for x in M: h=h.replace(f'"media/{x["id"]}.mp4"','"'+e(x['file'])+'"').replace(f'"media/poster-{x["id"]}.jpg"','"'+e(x.get('poster'))+'"')
            for a,b in [('"media/intro-product.mp4"','"/premant/media/product.mp4"'),('"media/poster-intro.jpg"','"/premant/media/poster-product.jpg"'),('"media/install.mp4"','"/premant/media/install-pipe.mp4"'),('"media/poster-install.jpg"','"/premant/media/poster-install-pipe.jpg"'),('"media/logo.png"','"/media/logo.png"'),('"media/hero.jpg"','"/premant/media/hero.jpg"'),('url(fonts/','url(/premant/fonts/'),('url(media/hero.jpg)','url(/premant/media/hero.jpg)')]: h=h.replace(a,b)
            h=h.replace('<a class="brand" href="#top">','<a class="brand" href="../../">')
            h=h.replace('<a href="https://www.bruggpipes.com/us/products/" target="_blank" rel="noopener">All products</a>','<a href="../../">All products</a><a href="../">Academy</a>')
            h=re.sub(r'<p class="crumb">.*?</p>',f'<p class="crumb"><a href="../../" style="color:inherit">Products</a> / <a href="../" style="color:inherit">Academy</a> / <b>{e(A["title"])}</b></p>',h,count=1,flags=re.S)
            h=h.replace('<a href="#contact">Contact</a>','<a href="/contact/">Contact</a>')
            h=h.replace('<a href="https://www.bruggpipes.com/us/t-c/">Terms and conditions</a></p>','<a href="https://www.bruggpipes.com/us/t-c/">Terms and conditions</a></p>'+SOC)
            h=re.sub(r'<title>.*?</title>',f'<title>{e(A["title"])}: BRUGG Pipes Academy</title><link rel="icon" href="/media/logo.png">',h,count=1)
            h=h.replace('<meta charset="utf-8">','<meta charset="utf-8">'+CSPMETA,1)
            for x in (A.get('modules') or []): h=h.replace(f'"media/{x.get("id")}.mp4"','"'+e(x.get('file'))+'"').replace(f'"media/poster-{x.get("id")}.jpg"','"'+e(x.get('poster'))+'"')
            h=hide_missing_videos(h)
            h=restyle(h,'../../','academy',A['title']+': BRUGG Pipes Academy',A.get('description') or A['title'])
            js=[]; h=re.sub(r'<script>(.*?)</script>',lambda m:(js.append(m.group(1)),'')[1],h,flags=re.S)
            open(f'{SITE}/academy/{slug}/course.js','w',encoding='utf-8').write('"use strict";\n'+'\n'.join(js))
            h=h.replace('</body>','<script src="course.js" defer></script>\n</body>')
        elif A.get('source') and os.path.exists(f'{SRC}/{A["source"]}.html'):
            # hand-built self-training course (body from src/, script from src/<source>.js; same header, contact and footer as all pages)
            body=open(f'{SRC}/{A["source"]}.html',encoding='utf-8').read().replace('<!--DOCS-->',doc_lists(D))
            prod=GROUPS.get(A.get('product') or '',{}).get('name')
            h=page(f'{A["title"]}: BRUGG Pipes Academy','../../',[('Academy','../'),('Modules','#m1'),('Certification test','#test'),('Downloads','#documents')]+([(prod,f'../../{A["product"]}/')] if prod else []),body,'Training material based on the BRUGG INDUCON operating instructions (version 01, January 14, 2026). Metric values govern. The online test is the theory part of the INDUCON certification; welding additionally requires the hands-on training by BRUGG.',A.get('description') or A['title'])
            if os.path.exists(f'{SRC}/{A["source"]}.js'):
                open(f'{SITE}/academy/{slug}/course.js','w',encoding='utf-8').write('"use strict";\n'+open(f'{SRC}/{A["source"]}.js',encoding='utf-8').read())
                h=h.replace('</body>','<script src="course.js" defer></script>\n</body>')
        else:
            body=_hero(f'<a href="../../">Products</a> / <a href="../">Academy</a> / <b>{e(A["title"])}</b>','BRUGG Pipes Academy',A['title'],A.get('description'),A.get('cover'),A['title'],'<a class="btn solid" href="#modules">Start</a>')+'</header>\n<main>'
            body+=f'<section id="modules"><div class="wrap"><p class="eyebrow">Modules</p><h2>{len(M)} video modules.</h2>{_figs(M)}</div></section>'
            if D: body+=f'<section id="documents"><div class="wrap"><p class="eyebrow">Documents</p><h2>Read more.</h2>{doc_lists(D)}</div></section>'
            h=page(f'{A["title"]}: BRUGG Pipes Academy','../../',[('Academy','../'),('Modules','#modules'),('Downloads','#documents'),('Contact','https://www.bruggpipes.com/us/contact/')],body,'Course content is general training material and does not replace project engineering or local codes.',A.get('description') or A['title'])
        if not EXAMS_ON: h=exams_off(h)
        open(f'{SITE}/academy/{slug}/index.html','w',encoding='utf-8').write(h)
    open(SITE+'/robots.txt','w').write('User-agent: *\nDisallow: /admin/\n')
    body='<div class="wrap intro"><p class="eyebrow">Page not found</p><h1>This page does not exist.</h1><p class="sub">The address may have changed. Start again from the product overview.</p><div class="cta"><a class="btn solid" href="/">All products</a><a class="btn" href="/configurator/">Configurator</a></div></div></header>\n<main>'
    open(SITE+'/404.html','w',encoding='utf-8').write(page('Page not found: BRUGG Pipes','/',[],body,STD_FOOT,'Page not found.'))
