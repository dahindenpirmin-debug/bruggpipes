import re,os,html,json,math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=ROOT+'/src'; SITE=ROOT+'/site'; DATA=json.load(open(ROOT+'/data/products.json',encoding='utf-8'))
CAD='https://brugg.partcommunity.com/3d-cad-models/brugg-pipes?info=brugg&amp;cwid=6173&amp;languageIso=en'
def esc(x): return html.escape(x,quote=False)
def render_table(s):
    def td(c,first):
        if isinstance(c,list): return f'<td><b>{esc(c[0])}</b> <i>({esc(c[1])})</i></td>' if first else f'<td>{esc(c[0])} <i>({esc(c[1])})</i></td>'
        return f'<td><b>{esc(c)}</b></td>' if first else f'<td>{esc(c)}</td>'
    st=' style="min-width:520px"' if len(s['columns'])<=3 else ''
    return f'<table{st}><tr>'+''.join(f'<th>{esc(c)}</th>' for c in s['columns'])+'</tr>'+''.join('<tr>'+''.join(td(c,i==0) for i,c in enumerate(r))+'</tr>' for r in s['rows'])+'</table>'
def _load(d): return {f[:-5]:json.load(open(f'{ROOT}/data/{d}/{f}',encoding='utf-8')) for f in sorted(os.listdir(f'{ROOT}/data/{d}')) if f.endswith('.json')}
GROUPS=_load('groups'); ACADEMY=_load('academy')
CSP="default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; font-src 'self'; connect-src 'self'; form-action 'none'; base-uri 'none'; object-src 'none'"
CSPMETA='<meta http-equiv="Content-Security-Policy" content="'+CSP+'">'
def sl(x): return re.sub(r'[^a-z0-9]+','-',str(x).lower()).strip('-')
MISSING=[]
def exists(f): return (not str(f).startswith('/')) or os.path.exists(SITE+str(f))
def items(G,key):
    out=[]
    for i,x in enumerate(G.get(key) or []):
        if not isinstance(x,dict) or not x.get('file'): continue
        if not exists(x['file']): MISSING.append(x['file']); continue
        x=dict(x); x['id']=x.get('id') or (sl(x.get('title') or os.path.basename(x['file']))+'-'+str(i)); out.append(x)
    return out
def e(x): return html.escape(str(x or ''))
class _V(dict):
    def __missing__(s,k): return ('','','','')
TABLES={p:{s['title']:render_table(s) for s in P['series']} for p,P in DATA['products'].items()}
def rd(p): return open(f'{SRC}/{p}.html',encoding='utf-8').read()
base=rd('casaflex')
css=re.search(r'<style>(.*?)</style>',base,re.S).group(1)
css=re.sub(r'@font-face\{[^}]*\}','',css).replace('url(media/hero.jpg)','none')
ff=''.join("@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:swap;src:url(../fonts/%s-latin-%d-normal.woff2) format('woff2')}\n"%(n,w,f,w)
  for n,f,ws in [('Inter','inter',(400,500,600,700)),('Inter Tight','inter-tight',(600,700,800)),('Roboto Condensed','roboto-condensed',(400,700))] for w in ws)
extra='''
/* ---- site pages: overview and sub-product pages ---- */
.crumb a{color:var(--grey)}.util a.ext:after{content:" \\2197"}
.grid{display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:22px;margin-top:40px}
.card{display:flex;flex-direction:column;border:1.5px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;position:relative;transition:border-color .15s,box-shadow .15s,transform .15s}
.card:hover{border-color:var(--blue);box-shadow:0 22px 44px -28px rgba(27,42,107,.65);transform:translateY(-2px)}
.card .pic{position:relative;display:flex;align-items:flex-end;justify-content:center;height:168px;padding:14px 18px 0;background:var(--tint);overflow:hidden}
.card .pic>img:first-child{height:100%;width:auto;max-width:100%;object-fit:contain;object-position:bottom;mix-blend-mode:multiply}
.card .usa{position:absolute;left:14px;top:14px;width:44px}
.card .txt{padding:20px 22px 0;flex:1}
.card h3{font:700 22px/1.2 var(--body);margin:10px 0 6px}.card h3 a{color:var(--blue);text-decoration:none}
.card .line{font-size:14.5px;line-height:1.45;color:var(--ink);font-weight:500;margin:0;height:42px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}.card .pic svg{margin-bottom:14px}
.tag{display:inline-block;font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;padding:3px 7px;color:var(--blue);background:var(--tint)}.tag.heat{color:#B03626;background:#FBEDEA}
.card ul{list-style:none;margin:14px 0 0;padding:0;font-size:14px;color:var(--grey);font-weight:400}.card li{padding:7px 0;border-top:1px solid var(--line)}.card .facts li{display:flex;justify-content:space-between;gap:14px;align-items:baseline}.card .facts span{color:var(--grey);white-space:nowrap}.card .facts b{font-weight:600;color:var(--ink);text-align:right}
.card .foot{padding:18px 22px 20px;margin-top:auto}
.go{display:block;font:700 14px var(--body);color:#fff;background:var(--blue);padding:12px 16px;text-align:center;text-decoration:none}.go:after{content:" \\2192"}.go:hover{background:#1B2A6B}
.card .more{display:flex;gap:0 8px;justify-content:center;margin:4px 0 -10px;font-size:13.5px;font-weight:600;white-space:nowrap;height:44px;overflow:hidden;flex-wrap:wrap}.card .more a{color:var(--blue);text-decoration:none;line-height:20px;padding:12px 8px;min-width:44px;text-align:center}.card .more a:hover{text-decoration:underline;text-underline-offset:3px}
.card.help{background:var(--blue);border-color:var(--blue);color:#fff;padding:26px 22px 20px;justify-content:flex-start}.card.help .eyebrow{color:#fff;opacity:.8;margin:0 0 10px}.card.help h3{color:#fff;font-size:24px;margin:0 0 12px}.card.help p{font-size:15px;line-height:1.5;margin:0}.card.help .go{margin-top:auto;background:#fff;color:var(--blue)}
.card .no{min-width:24px;height:24px;padding:0 5px;background:var(--blue);color:#fff;font:700 12px/24px var(--body);text-align:center}
.card.wide{padding:22px 20px 20px;gap:14px}.card.wide .pic{height:auto;padding:0;background:none;display:block}.card.wide .pic>img:first-child{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border:1px solid var(--line);mix-blend-mode:normal}.card.wide .txt{padding:0}.card.wide .no{float:right;margin-left:10px}.card.wide h3{color:var(--blue)}.card.wide .go{margin-top:14px}
.subp{border-top:1px solid var(--line);padding:64px 0}.subp:first-of-type{border-top:0}
.subhead{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:start}
.facts{list-style:none;margin:0;padding:0;font-size:15.5px}.facts li{display:grid;grid-template-columns:44% 1fr;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}.facts li span{color:var(--grey)}.facts li b{font-weight:600}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.dl{display:inline-block;padding:11px 16px;border:1.5px solid var(--blue);color:var(--blue);font:700 14px var(--body);text-decoration:none;white-space:nowrap}.dl:hover,.dl.solid{background:var(--blue);color:#fff}.dl.solid:hover{background:var(--blue-deep)}
.vids{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:34px}.vids.one{grid-template-columns:minmax(0,760px)}.vids figure{margin:0}.vids figcaption{margin-top:10px;font-size:14.5px;color:var(--grey)}.vids figcaption b{display:block;color:var(--ink);font-weight:700;font-size:16.5px}
.figs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:34px}.figs.three{grid-template-columns:repeat(3,1fr)}.figs figure{margin:0}.figs img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#f2f3f5}.figs.photo img{object-fit:cover}.figs figcaption{margin-top:10px;font-size:14.5px;color:var(--grey)}.figs figcaption b{display:block;color:var(--ink);font-weight:700;font-size:16px}
.acc{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:30px}.acc article{display:grid;grid-template-columns:170px 1fr;gap:16px;border:1.5px solid var(--line);padding:14px}.acc img{width:170px;aspect-ratio:16/9;object-fit:cover}.acc h4{font:700 16.5px/1.25 var(--body)}.acc p{margin:4px 0 10px;font-size:14px;color:var(--grey)}.acc .links{margin-top:0;gap:8px}.acc .dl{padding:7px 11px;font-size:13px;cursor:pointer;background:none}.acc .dl:hover{background:var(--blue)}
.player{max-width:860px;margin-top:30px}.player p{margin:10px 0 0;font-size:15px;color:var(--grey)}.player p b{color:var(--ink)}
.social a{font-weight:600;color:var(--blue) !important}
.note{font-size:13px;color:var(--grey);max-width:95ch;margin:18px 0 0}
.intro{padding-top:38px;padding-bottom:46px}.intro h1{max-width:22ch}
@media (max-width:980px){.grid{grid-template-columns:1fr 1fr}.subhead{grid-template-columns:1fr;gap:26px}.figs,.figs.three{grid-template-columns:1fr 1fr}.acc{grid-template-columns:1fr}}
@media (max-width:640px){.grid,.vids{grid-template-columns:1fr}.acc article{grid-template-columns:1fr}.acc img{width:100%}.facts li{grid-template-columns:1fr;gap:2px}}
'''
open(f'{SITE}/assets/site.css','w',encoding='utf-8').write(ff+css+extra)

CONTACT='https://www.bruggpipes.com/us/contact/'
def chrome_head(root,active):
    main=[('Products',root,'products',0),('Configurator',root+'configurator/','configurator',0),('Academy',root+'academy/','academy',0),('References',root+'references/','references',0),('CAD / BIM library',CAD,None,1),('Contact',root+'contact/','contact',0)]
    t=''.join(f'<a href="{h}"'+(' class="ext" target="_blank" rel="noopener"' if x else (' class="on" aria-current="page"' if k==active else ''))+f'>{l}</a>' for l,h,k,x in main)
    return f'<button type="button" class="mbtn" aria-expanded="false" aria-controls="mainnav"><span class="mbars" aria-hidden="true"></span><span class="mtxt">Menu</span></button><div class="hnav"><nav class="util" aria-label="Contact"><a href="tel:+18159277355">+1 815 927 7355</a><a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a><a href="https://www.bruggpipes.com/us/" target="_blank" rel="noopener">bruggpipes.com</a></nav><nav class="tabs3" id="mainnav" aria-label="Main">{t}</nav></div></div></div>'
def subnav(tabs):
    a=[(l,h) for l,h in tabs if h.startswith('#')]
    return ('<nav class="subnav" aria-label="On this page"><div class="wrap"><span>On this page</span>'+''.join(f'<a href="{h}">{l}</a>' for l,h in a)+'</div></nav>') if a else ''
SOCIAL='<p class="links social"><a href="https://www.facebook.com/bruggpipes" target="_blank" rel="noopener">Facebook</a><a href="https://www.youtube.com/c/BRUGGPipes" target="_blank" rel="noopener">YouTube</a><a href="https://www.bruggpipes.com/linkedin" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.instagram.com/bruggpipes" target="_blank" rel="noopener">Instagram</a><a href="https://twitter.com/BRUGG_Pipes" target="_blank" rel="noopener">X</a></p>'
def footer(root,note):
    live=[(k,G) for k,G in sorted(GROUPS.items(),key=lambda kv:(kv[1].get('order') or 99,kv[0])) if G.get('status')=='live' and not G.get('parent')]
    prods=''.join(f'<li><a href="{root}{k}/">{e(G["name"])}</a></li>' for k,G in live)
    x=' target="_blank" rel="noopener"'
    return f'''<footer class="site-footer"><div class="fwrap"><div class="fgrid">
<div class="fbrand"><a href="{root}"><img src="/media/logo.png" alt="BRUGG Pipes" width="150"></a><p class="group">A BRUGG GROUP COMPANY</p><p>Flexible and pre-insulated pipe systems for North America.</p>
<p class="fcontact"><a href="tel:+18159277355">+1 815 927 7355</a><a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a><a href="https://www.bruggpipes.com/us/"{x}>bruggpipes.com</a></p></div>
<nav aria-label="Products"><h2 class="fh">Products</h2><ul>{prods}</ul></nav>
<nav aria-label="Tools and training"><h2 class="fh">Tools and training</h2><ul><li><a href="{root}applications/">Applications</a></li><li><a href="{root}references/">References</a></li><li><a href="{root}configurator/">Configurator</a></li><li><a href="{root}bioflex/sizing.html">BIOFLEX sizing tool</a></li><li><a href="{root}academy/">Academy</a></li><li><a href="{root}academy/#installation">Installation library</a></li><li><a href="https://brugg.partcommunity.com/3d-cad-models/brugg-pipes?info=brugg&amp;cwid=6173&amp;languageIso=en"{x}>CAD / BIM library</a></li></ul></nav>
<nav aria-label="Company"><h2 class="fh">Company</h2><ul><li><a href="{root}contact/">Contact and distributors</a></li><li><a href="https://www.bruggpipes.com/us/legal-notice/"{x}>Legal notice</a></li><li><a href="https://www.bruggpipes.com/us/privacy-policy/"{x}>Privacy policy</a></li><li><a href="https://www.bruggpipes.com/us/compliance/"{x}>Compliance</a></li><li><a href="https://www.bruggpipes.com/us/t-c/"{x}>Terms and conditions</a></li></ul></nav>
</div></div><div class="fbar"><div class="fwrap"><p class="fnote">{note}</p>{SOCIAL}</div></div></footer>'''
def headtags(title,desc):
    return f'<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" type="image/png" href="/favicon.png"><meta property="og:type" content="website"><meta property="og:site_name" content="BRUGG Pipes North America"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="https://bruggpipes-us.netlify.app/media/og.jpg"><link rel="stylesheet" href="/assets/chrome.css"><noscript><style>.mbtn{{display:none!important}}.tabs3{{display:flex!important}}</style></noscript>'
RANGE_CSS="""<style>
details.rng{border-top:1px solid var(--line,#C9CED8);margin:0}details.rng:last-of-type{border-bottom:1px solid var(--line,#C9CED8)}
details.rng>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:16px;padding:18px 4px;font:700 19px/1.3 var(--body,Inter),sans-serif;color:var(--ink,#16181D)}
details.rng>summary::-webkit-details-marker{display:none}
details.rng>summary:hover span,details.rng>summary:focus-visible span{color:var(--blue,#293D91)}details.rng>summary:focus-visible{outline:2px solid var(--blue,#293D91);outline-offset:2px}
details.rng>summary em{font:600 13.5px var(--body,Inter),sans-serif;font-style:normal;color:var(--grey,#4A5160);background:var(--tint,#EEF1F8);padding:4px 9px;white-space:nowrap}
details.rng>summary:after{content:"";margin-left:auto;flex:0 0 auto;width:11px;height:11px;border-right:2.5px solid var(--blue,#293D91);border-bottom:2.5px solid var(--blue,#293D91);transform:rotate(45deg);transition:transform .2s;margin-right:6px}
details.rng[open]>summary:after{transform:rotate(-135deg)}details.rng>.scroll{margin:0 0 22px}
.rng-all{display:flex;justify-content:flex-end;margin:26px 0 6px}.rng-all a{font:600 14px var(--body,Inter),sans-serif;color:var(--blue,#293D91);cursor:pointer;text-decoration:underline}
@media print{details.rng>.scroll{display:block}}
</style>"""
def collapse_ranges(h):
    """turn every size table in the Range section into a closed, expandable block (title + number of sizes)"""
    m=re.search(r'<section id="range".*?</section>',h,re.S)
    if not m: return h
    sec=m.group(0)
    def rep(t):
        title,table=t.group(1),t.group(2)
        body=re.search(r'<tbody>(.*?)</tbody>',table,re.S)
        rows=len(re.findall(r'<tr',body.group(1) if body else table))-(0 if body else 1)
        lbl=f'{rows} size{"s" if rows!=1 else ""}' if rows>0 else 'Table'
        if re.search(r'accessor|connection|fitting|component',title,re.I): lbl=f'{rows} item{"s" if rows!=1 else ""}'
        return f'<details class="rng"><summary><span>{title}</span><em>{lbl}</em></summary><div class="scroll">{table}</div></details>'
    new,n=re.subn(r'<h3 class="sub">(.*?)</h3>\s*<div class="scroll">(<table.*?</table>)\s*</div>',rep,sec,flags=re.S)
    if not n: return h
    if n>1: new=new.replace('<details class="rng">','<p class="rng-all"><a href="#range" data-rng="toggle">Show all sizes</a></p><details class="rng">',1)
    return h.replace(sec,new).replace('</head>',RANGE_CSS+'</head>',1)
def restyle(h,root,active,title,desc,extra_tabs=()):
    """give a hand-built page the common header, section navigation and footer"""
    old=re.search(r'<nav class="tabs3".*?</nav>',h,re.S).group(0)
    tabs=[(html.unescape(l),u) for u,l in re.findall(r'<a href="(#[^"]+)">(.*?)</a>',old) if u!='#contact']
    if 'id="references"' in h and not any(u=='#references' for _,u in tabs):
        k=next((i for i,t in enumerate(tabs) if t[1]=='#documents'),len(tabs)); tabs.insert(k,('References','#references'))
    if 'id="video"' in h and not any(u=='#video' for _,u in tabs):
        k=next((i for i,t in enumerate(tabs) if t[1]=='#documents'),len(tabs)); tabs.insert(k,('Video','#video'))
    h=re.sub(r'<div class="hnav">.*?</nav></div></div></div>',lambda m:chrome_head(root,active),h,count=1,flags=re.S)
    if '</header>' not in h: h=h.replace('<main>','</header>\n<main>',1)
    h=h.replace('</header>','</header>\n'+subnav(tabs),1)
    f=re.search(r'<footer.*?</footer>',h,re.S).group(0); note=re.findall(r'<p>(.*?)</p>',f,re.S)[-1]
    h=h.replace(f,footer(root,note))
    h=re.sub(r'<link rel="icon"[^>]*>','',h)
    # search engines and link previews show this line; same text as the og:description that was already there
    md='' if '<meta name="description"' in h else f'<meta name="description" content="{e(desc)}">'
    return h.replace('</head>',md+headtags(title,desc)+'</head>',1)
def page(title,root,tabs,body,footline,desc):
    active='references' if ('References' in title or 'reference project' in title) else 'configurator' if 'Configurator' in title else ('academy' if 'Academy' in title else ('contact' if title.startswith('Contact') else 'products'))
    body=body.replace('</header>','</header>\n'+subnav(tabs),1)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">{CSPMETA}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{root}assets/site.css">{headtags(title,desc)}</head><body>
<header class="top" id="top"><div class="hd"><div class="wrap hrow"><a class="brand" href="{root}"><img src="/media/logo.png" alt="BRUGG Pipes"><span>A BRUGG GROUP COMPANY</span></a>
{chrome_head(root,active)}
{body}
<section id="contact" class="contact"><div class="wrap"><p class="eyebrow" style="color:#fff">Contact</p><h2>Send us your route. We size it and price it.</h2><p class="lead">BRUGG Pipes supports your project with pressure-loss and heat-loss sizing, routing and installer training.</p>
<div class="ways"><a href="mailto:sales.bpna@brugg.com"><small>Email</small><b>sales.bpna@brugg.com</b></a><a href="tel:+18159277355"><small>Phone</small><b>+1 815 927 7355</b></a><a href="{root}contact/"><small>Find your local contact</small><b>Distributors and representatives</b></a></div></div></section>
</main>
{footer(root,footline)}
<script src="{root}assets/site.js" defer></script>
</body></html>"""

SOC=''

# ---------- cost comparison: the calculation behind every bar, shown on hover, focus or tap ----------
def _flex(name,exc,hrs,cost,inst):
    return [exc,hrs,cost,inst]
RIG375=dict(exc=('Rigid, welded: excavation',[('Trench width','44 in (112 cm)'),('Why','working space for welding'),('Route','375 ft (114 m)'),('Excavation and backfill','157 cu yd (120 m³)')]),
  hrs=('Rigid, welded: labor hours',[('Trench, crew of 3','90 h'),('Laying 20 pipe lengths','24 h'),('Field welds, 30 × 2.5 h','75 h'),('Joint casings, 26 × 1.5 h','39 h'),('Total','228 h')]),
  cost=('Rigid, welded: labor cost',[('Trench labor, 90 h × $120','$10,800'),('Pipe installation, 138 h × $120','$16,560'),('Total','$27,360')]),
  inst=('Rigid, welded: pipe installation',[('Laying','24 h'),('Field welds','75 h'),('Joint casings','39 h'),('Installation labor','138 h'),('Two pipefitters, 8 h days','7 days')]))
COSTTIPS={
 'calpex':[[RIG375['exc'],('CALPEX: excavation',[('Trench width','25.6 in (65 cm)'),('Trench depth','35.4 in (90 cm)'),('Excavation and backfill','88 cu yd (67 m³)'),('Against rigid','−44 %')])],
   [RIG375['hrs'],('CALPEX: labor hours',[('Trench, crew of 3','50 h'),('Laying two coils','8 h'),('End connections, 4 × 2.5 h','10 h'),('Field welds, joint casings','none'),('Total','68 h')])],
   [RIG375['cost'],('CALPEX: labor cost',[('Trench labor, 50 h × $120','$6,000'),('Pipe installation, 18 h × $120','$2,160'),('Total','$8,160'),('Saving','$19,200 (−70 %)')])],
   [RIG375['inst'],('CALPEX: pipe installation',[('Laying two coils','8 h'),('End connections, 4 × 2.5 h','10 h'),('Installation labor','18 h'),('On site','1 day')])]],
 'casaflex':[[RIG375['exc'],('CASAFLEX: excavation',[('Trench width','26 in (65 cm)'),('Trench depth','35 in (90 cm)'),('Excavation and backfill','88 cu yd (67 m³)'),('Against rigid','69 cu yd less')])],
   [RIG375['hrs'],('CASAFLEX: labor hours',[('Trench, crew of 3','51 h'),('Unrolling both coils','12 h'),('Connection fittings, 4 × 1.5 h','6 h'),('Field welds, joint casings','none'),('Total','69 h')])],
   [RIG375['cost'],('CASAFLEX: labor cost',[('Trench labor, 51 h × $120','$6,120'),('Pipe installation, 18 h × $120','$2,160'),('Total','$8,280'),('Saving','$19,080 (−70 %)')])],
   [RIG375['inst'],('CASAFLEX: pipe work on site',[('Unrolling both coils','12 h'),('Connection fittings, 4 × 1.5 h','6 h'),('Installation labor','18 h'),('On site','1 day')])]],
 'armopex':[[('Rigid, welded: excavation',[('Trench width, two pipes','44 in'),('Route','400 ft (122 m)'),('Excavation','166 cu yd')]),('ARMOPEX: excavation',[('Trench width, two pipes','26 in'),('Route','400 ft (122 m)'),('Excavation','93 cu yd')])],
   [('Rigid, welded: labor hours',[('Trench, crew of 3','96 h'),('Pipe work: lay, weld, insulate, loop','146 h'),('of which field welds','32'),('of which joint casings','28'),('Total','242 h')]),('ARMOPEX: labor hours',[('Trench, crew of 3','54 h'),('Uncoil and lay, 4 h × 4 people','16 h'),('Clamp connections, 8 × 2 h','16 h'),('Joint casings, 2 × 1.5 h','3 h'),('Total','89 h')])],
   [('Rigid, welded: labor cost',[('Trench labor, 96 h × $120','$11,520'),('Pipe installation, 146 h × $120','$17,520'),('Total','$29,040')]),('ARMOPEX: labor cost',[('Trench labor, 54 h × $120','$6,480'),('Pipe installation, 35 h × $120','$4,200'),('Total','$10,680'),('Saving','$18,360 (−63 %)')])],
   [('Rigid, welded: pipe installation',[('Lay, weld, insulate joints, expansion loop','146 h'),('Field welds','32'),('Joint casings','28'),('Expansion loop','1')]),('ARMOPEX: pipe installation',[('Uncoil and lay, 4 h × 4 people','16 h'),('Clamp connections, 8 × 2 h','16 h'),('Joint casings, 2 × 1.5 h','3 h'),('Total','35 h')])]],
 'bioflex':[[('BIOFLEX: installation time',[('Work in the tank','unroll, clamp, two end fittings'),('Joints in the substrate','none'),('Installation time','8 h')]),('Welded steel: installation time',[('Work in the tank','bend, weld, pickle, pressure test each section'),('Installation time','80 h')]),('PEX / plastic: installation time',[('Work in the tank','many supports and manifolds'),('Circuits, wall penetrations','13, 26'),('Installation time','120 h')])],
   [('BIOFLEX: pipe for 100 kW',[('Heat transfer surface factor','1.5'),('Circuits, wall penetrations','1, 2'),('Pipe','476 ft (145 m)')]),('Welded steel: pipe for 100 kW',[('Heat transfer surface factor','1.0'),('Pipe, calculated from the factor','about 715 ft (218 m)')]),('PEX / plastic: pipe for 100 kW',[('Heat transfer surface factor','0.4'),('Circuits, wall penetrations','13, 26'),('Pipe','3,071 ft (936 m)')])],
   [('BIOFLEX: joints in the substrate',[('Pipe','one continuous length'),('Joints','0')]),('Welded steel: joints in the substrate',[('Pipe lengths','about 20 ft each'),('Pipe','about 715 ft'),('Welds or threads','about 36')]),('PEX / plastic: joints in the substrate',[('On the wall','0'),('Cast in concrete','not accessible')])]]}
def cost_tips(h,slug):
    T=COSTTIPS.get(slug)
    m=re.search(r'<section id="cost".*?</section>',h,re.S)
    if not T or not m: return h
    sec=m.group(0); pairs=re.findall(r'<div class="pair">.*?<div class="leg">',sec,re.S)
    if len(pairs)!=len(T): return h
    out=sec
    for pr,tp in zip(pairs,T):
        bars=re.findall(r'<div class="bar [^>]*>.*?</div>',pr,re.S)
        if len(bars)!=len(tp): return h
        new=pr
        for k,(b,(ttl,rows)) in enumerate(zip(bars,tp)):
            pos='tl' if k==0 else ('tr' if k==len(bars)-1 else 'tc')
            tip=f'<span class="tip {pos}" role="tooltip"><strong>{e(ttl)}</strong>'+''.join(f'<span class="r'+(' sum' if l in ('Total','Saving','Installation time','Pipe','Joints','Welds or threads') else '')+f'"><span>{e(l)}</span><span>{e(v)}</span></span>' for l,v in rows)+'</span>'
            new=new.replace(b,b.replace('<div class="bar ','<div tabindex="0" class="bar has-tip ',1)[:-6]+tip+'</div>',1)
        out=out.replace(pr,new,1)
    out=re.sub(r'(<div class="cost[^"]*">.*?</div></div></div>)',r'\1<p class="tiphint">Move the pointer over a bar, or tap it, to see the calculation behind it.</p>',out,count=1,flags=re.S)
    return h.replace(sec,out,1)

# ---------- product explorer: picture with numbered parts on the left, description on the right ----------
# per product: (title, one line, x %, y % on the picture, rows of the System table that belong to the part)
EXPLORER={
 'premant':[('Service pipe','Welded steel pipe. It carries the hot water.',29,19,['Service pipe']),('Insulation','Polyurethane foam, bonded to steel pipe and jacket.',17,31,['Insulation']),('Jacket pipe','PE-HD. It protects the insulation in the ground.',20,70,['Jacket pipe']),('Leak detection','Wires in the foam report moisture along the whole route.',20.4,6.5,['Leak detection'])],
 'casaflex':[('Carrier pipe','Corrugated stainless steel. It carries the medium and takes up its own expansion.',35,29,['Carrier pipe','Steam condensate','Thermal expansion']),('Leak detection','Monitoring wires in the foam report moisture.',23,28,['Leak detection']),('Insulation','PIR foam with barrier film.',31,40,['Insulation']),('Reinforcement','Metal mesh under the jacket.',29,50,['Reinforcement']),('Outer jacket','Corrugated polyethylene. It protects the pipe in the ground.',22,78,['Outer jacket'])],
 'calpex':[('Carrier pipe','PEX-a with oxygen barrier. It carries the water.',66,36,['Carrier pipe','Pipe series','Maximum operating temperature']),('Insulation','Polyurethane foam, bonded to pipe and jacket.',46.5,33,['Insulation']),('Outer jacket','Corrugated polyethylene. It protects the insulation in the ground.',45,75,['Outer jacket']),('UNO or DUO','One carrier pipe per jacket, or supply and return in one jacket.',57,14,[]),('Flexible, from the coil','The pipe follows the route and takes up its own expansion.',22,93,['Thermal expansion','Connections'])],
 'armopex':[('Carrier pipe','PE-Xa. It carries the water.',12.4,36.6,['Carrier pipe']),('Oxygen barrier','Aluminum foil around the carrier pipe.',25.9,37.6,['Oxygen barrier']),('Reinforcement','Aramid mesh. It takes the pressure.',34.6,44.6,['Reinforcement','Operating pressure']),('Insulation','Polyurethane foam.',54.8,71.3,['Insulation']),('Outer jacket','Corrugated polyethylene. It protects the pipe in the ground.',87.5,57.4,['Outer jacket'])],
 'bioflex':[('Heating pipe','Corrugated stainless steel, in one length along the tank wall.',88,39,['Pipe','Size','Material','Wall thickness']),('Pipe supports','Brackets hold the loops at the wall.',22,37,['Pipe supports']),('End fitting','Screwed on with hand tools. No welding on the pipe.',72,60,['Connection']),('Self-compensating','The corrugation takes up thermal expansion.',47,49,['Thermal expansion'])],
 'secon-x':[('Primary pipe','Corrugated stainless steel. It carries the fuel.',79,31,['Primary pipe','Corrosion protection']),('Secondary pipe','Plastic pipe around the primary pipe. It contains a leak.',45,62,['Secondary pipe','Secondary containment, closed service','Secondary containment, open service']),('Interstitial space','Channels between the two pipes, for leak monitoring over the full length.',91,13,['Leak monitoring, vacuum','Leak monitoring, pressure','Monitoring'])],
 'flexwell-hl':[('Primary pipe','Corrugated stainless steel. It carries the medium.',72,18,['Primary pipe','Operating pressure, primary pipe']),('Secondary pipe','A second stainless steel pipe around the first. The space between them is monitored.',52,36,['Secondary pipe','Interstitial space','Permanent monitoring, secondary pipe']),('Jacket','Polyethylene. It protects the steel against corrosion.',28,62,['Corrosion protection'])]}
XP_WIDE={'casaflex','premant'}
def explorer(h,slug):
    P=EXPLORER.get(slug); m=re.search(r'<section id="system".*?</section>',h,re.S)
    if not P or not m: return h
    sec=m.group(0); im=re.search(r'<div class="figure[^"]*"><img [^>]*></div>',sec); tb=re.search(r'<table class="kv">(.*?)</table>',sec,re.S)
    if not im or not tb or '<div class="two">' not in sec: return h
    rows=re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>',tb.group(1),re.S); val={html.unescape(re.sub(r'<[^>]+>','',a)).strip():(a,b) for a,b in rows}; used=set()
    spots='';lis=''
    for n,(t,line,x,y,keys) in enumerate(P,1):
        dl=''.join(f'<dt>{val[k][0]}</dt><dd>{val[k][1]}</dd>' for k in keys if k in val); used.update(k for k in keys if k in val)
        spots+=f'<button type="button" class="xp-hs" data-i="{n}" style="left:{x}%;top:{y}%" aria-label="{n}: {e(t)}">{n}</button>'
        lis+=f'<li data-i="{n}"><button type="button"><span class="n">{n}</span><span><b>{e(t)}</b><span class="short">{e(line)}</span>'+(f'<span class="more"><span><dl>{dl}</dl></span></span>' if dl else '')+'</span></button></li>'
    rest=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows if html.unescape(re.sub(r'<[^>]+>','',a)).strip() not in used)
    out=sec.replace(im.group(0),'<div class="xp-stage">'+re.search(r'<img [^>]*>',im.group(0)).group(0)+spots+'</div>',1)
    out=out.replace(tb.group(0),f'<ul class="xp-parts">{lis}</ul>'+(f'<h2 class="xp-h">Operating data</h2><table class="kv">{rest}</table>' if rest else ''),1)
    out=re.sub(r'\s*<ol class="legend">.*?</ol>','',out,count=1,flags=re.S)
    wide=' wide' if slug in XP_WIDE else ''   # landscape pictures get a wider picture column
    out=out.replace('<div class="two">','<p class="xp-hint">Move the pointer over a number or a line, or tap it, to see what each part is.</p><div class="two xp'+wide+'">',1)
    return h.replace(sec,out,1).replace('</body>','<script src="/assets/explorer.js" defer></script>\n</body>',1)

SHOW_FINDER=os.environ.get('SHOW_FINDER','1')=='1'   # set SHOW_FINDER=0 to build without the section
# ---------- overview: find your system (heating by temperature, fuel by medium) ----------
def finder_html():
    L=[(k,G) for k,G in GROUPS.items() if G.get('status')=='live' and G.get('finder')]
    heat=sorted([(k,G) for k,G in L if G['finder'].get('t')],key=lambda kv:-(kv[1]['finder'].get('peak') or kv[1]['finder']['t']))
    fuel=[(k,G) for k,G in L if G['finder'].get('media')]
    if not heat and not fuel: return ''
    MAX=400.0; pc=lambda v:f'{v/MAX*100:.2f}%'
    CHK='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.6 3.6 7.4-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    SVC=[('chw','Chilled water','Chilled water','40 to 55 °F','#2F7FD9','On request'),('ltw','Low-temp water','Low-temperature water (LTW)','up to 250 °F','#E8A33A','Not for this service'),('mtw','Medium-temp water','Medium-temperature water (MTW)','250 to 350 °F','#D9622F','Not for this service'),('htw','High-temp water','High-temperature water (HTW)','above 350 °F','#A3241A','Not for this service'),('cond','Steam condensate','Steam condensate','return lines','#5F6675','Not for this service')]
    sb=''.join(f'<button type="button" class="hz" data-s="{k}" data-n="{e(full)}" data-no="{no}" style="--c:{c}" aria-pressed="false"><b>{e(n)}</b><span>{e(t)}</span></button>' for k,n,full,t,c,no in SVC)
    rows=''
    for k,G in heat:
        f=G['finder']; t=f['t']; pk=f.get('peak'); sv=f.get('service') or []; keys=[x[0] for x in SVC]; cells=''
        for n,kk in enumerate(keys):
            cov=kk in sv; first=cov and (n==0 or keys[n-1] not in sv); last=cov and (n==len(keys)-1 or keys[n+1] not in sv)
            cells+=f'<span class="sc{" cov" if cov else ""}{" first" if first else ""}{" last" if last else ""}" data-s="{kk}"></span>'
        rows+=(f'<a class="srow" href="{k}/" data-svc="{e("|".join(sv))}"><span class="sn"><b>{e(G["name"])}</b><i>{e(f.get("kind",""))}</i><span class="fs" data-no="On request"></span></span>{cells}'
               f'<span class="sv"><b>{t} °F</b><i>'+(f'peak {pk} °F<br>' if pk else '')+f'{e(f.get("p",""))}</i></span></a>')
    tcards=''.join(f'<a class="tc" href="{k}/" data-t="{G["finder"]["t"]}" data-peak="{G["finder"].get("peak") or ""}" data-svc="{e("|".join(G["finder"].get("service") or []))}"><span class="tst"></span><img src="{e(G.get("card_image") or "/media/logo.png")}" alt="{e(G["name"])} pipe" loading="lazy"><b>{e(G["name"])}</b><i>{e(G["finder"].get("kind",""))}</i><em>{G["finder"]["t"]} °F continuous<small>{e(G["finder"].get("peak_text") or (("Peak "+str(G["finder"]["peak"])+" °F, short term") if G["finder"].get("peak") else ""))}</small><small>{e(G["finder"].get("p",""))}</small></em></a>' for k,G in heat)
    ISOSVG='<svg viewBox="0 0 76 88" role="img" aria-label="Steel casing pipe, cross-section"><circle cx="38" cy="44" r="33" fill="#3A3F4B"/><circle cx="38" cy="44" r="28" fill="#E9DFC8"/><circle cx="38" cy="44" r="16" fill="#8C93A3"/><circle cx="38" cy="44" r="12" fill="#fff"/></svg>'
    tcards+=(f'<a class="tc tciso" href="{quote_href("ISOBRUGG steel casing pipe")}" data-t="752" data-peak="" data-svc="ltw|mtw|htw"><span class="tst"></span>{ISOSVG}<b>ISOBRUGG</b><i>Rigid, steel casing pipe for high-temperature hot water and steam</i>'
             '<em>752 °F continuous<small>Up to 928 psi (PN 64), ¾" to 40"</small><small class="go2">Send us your specs →</small></em></a>')
    ticks=''.join(f'<span>{v}{" °F" if v in (100,400) else ""}</span>' for v in (100,150,200,250,300,350,400))
    hb=('<div class="fbox"><p class="fstep"><span>Heating and cooling</span></p><h3>What is your supply temperature?</h3><div class="tsl" id="tsl">'
        '<div class="tmodes" role="group" aria-label="Service"><button type="button" class="tm on" data-mode="hot" aria-pressed="true">Hot water</button><button type="button" class="tm" data-mode="chw" aria-pressed="false">Chilled water</button><button type="button" class="tm" data-mode="cond" aria-pressed="false">Steam condensate</button></div>'
        f'<div class="tslider" id="tslider"><output id="tout" for="trange">180 °F</output><input type="range" id="trange" min="100" max="400" step="5" value="180" aria-label="Supply temperature in degrees Fahrenheit"><div class="tticks" aria-hidden="true">{ticks}</div></div>'
        f'<p class="fmsg" id="tmsg" aria-live="polite">Move the slider to your supply temperature.</p><div class="tres">{tcards}</div></div>'
        '<p class="ffine">Continuous operating temperature per system. Water classes (LTW, MTW, HTW) as used by ASHRAE.</p></div>') if heat else ''
    FUELCOL={'Gasoline':'#16181D','Diesel':'#1E8A4C','Ethanol blends':'#E9B800','Biodiesel':'#7A9A2E','DEF':'#1F6FD6','Marine fuel':'#0F7C8C','Jet fuel':'#6B7280','LPG':'#E0702B'}
    DROP='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6c3.4 4.3 6.3 7.7 6.3 11.4a6.3 6.3 0 0 1-12.6 0c0-3.7 2.9-7.1 6.3-11.4z" fill="currentColor"/></svg>'
    media=[]
    for k,G in fuel:
        for m in G['finder']['media']:
            if m not in media: media.append(m)
    APPS=[('Retail gas station','Tank to dispenser'),('Marina','Floating docks, tides'),('Generator','Emergency power, day tanks'),('DEF','Diesel exhaust fluid'),('Industry','Plants and tank farms'),('LPG','Liquefied petroleum gas')]
    fb=''
    if fuel:
        ab=''.join(f'<button type="button" class="ap" data-a="{e(n)}" aria-pressed="false"><b>{e(n)}</b><span>{e(t)}</span></button>' for n,t in APPS)
        fc=''.join(f'<a class="tc" href="{k}/" data-apps="{e("|".join(G["finder"].get("apps") or []))}"><span class="tst"></span><img src="{e(G.get("card_image") or "/media/logo.png")}" alt="{e(G["name"])} pipe" loading="lazy"><b>{e(G["name"])}</b><i>{e(G["finder"].get("kind",""))}</i><em>{e((G["finder"].get("where","")).split(", ")[0])}<small>{e(", ".join((G["finder"].get("where","")).split(", ")[1:]))}</small></em></a>' for k,G in fuel)
        fb=(f'<div class="fbox"><p class="fstep"><span>Fuel and industry</span></p><h3>Where does your fuel line run?</h3><div class="aps" id="apppick" role="group" aria-label="Application">{ab}</div>'
            f'<p class="fmsg" id="appmsg" aria-live="polite">Pick your application to see which system fits.</p><div class="tres two">{fc}</div>'
            '<p class="ffine">Gasoline, diesel, ethanol blends, biodiesel, DEF, marine and jet fuel. Confirm your medium and installation with us.</p></div>')
    bio=GROUPS.get('bioflex'); bioh='<a class="fbio" href="bioflex/"><b>Heating a biogas digester?</b><span>BIOFLEX: one stainless steel pipe along the tank wall, no welds inside.</span><em>Open BIOFLEX</em></a>' if bio and bio.get('status')=='live' else ''
    css=('<style>.finder{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:30px;align-items:stretch}'
     '.fbox{background:#fff;padding:30px 30px 24px;box-shadow:0 1px 0 var(--line),0 24px 48px -36px rgba(27,42,107,.55);border-top:4px solid var(--blue);display:flex;flex-direction:column}'
     '.fstep{margin:0 0 6px;font:700 11.5px var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}.fbox h3{font:700 23px/1.2 var(--body);margin:0 0 20px;letter-spacing:-.005em}'
     '.hzs{display:flex;flex-wrap:wrap;gap:8px}.hz{display:grid;grid-template-columns:auto 1fr;column-gap:9px;align-items:center;text-align:left;padding:9px 14px 9px 11px;border:1.5px solid var(--line);background:#fff;cursor:pointer;font:inherit;border-radius:999px;transition:border-color .15s,background .15s,box-shadow .15s}'
     '.hz i{grid-row:1/3;width:12px;height:12px;border-radius:50%;background:var(--c)}.hz b{font:700 13.5px/1.2 var(--body);color:var(--ink)}.hz span{font-size:11.5px;color:var(--grey);line-height:1.25}'
     '.hz:hover{border-color:var(--c)}.hz.on{border-color:var(--c);background:var(--c);box-shadow:0 8px 18px -10px var(--c)}.hz.on b,.hz.on span{color:#fff}.hz.on i{background:#fff}.hz:focus-visible,.fz:focus-visible{outline:2px solid var(--ink);outline-offset:2px}'
     '.fchart{position:relative;margin-top:24px;--nc:172px;--vc:138px}.fgl{position:absolute;top:0;bottom:26px;left:var(--nc);right:var(--vc);background:linear-gradient(90deg,transparent calc(25% - .5px),var(--line) calc(25% - .5px),var(--line) calc(25% + .5px),transparent calc(25% + .5px),transparent calc(50% - .5px),var(--line) calc(50% - .5px),var(--line) calc(50% + .5px),transparent calc(50% + .5px),transparent calc(75% - .5px),var(--line) calc(75% - .5px),var(--line) calc(75% + .5px),transparent calc(75% + .5px));border-left:1px solid var(--line);border-right:1px solid var(--line);pointer-events:none}'
     '#fband{position:absolute;top:0;bottom:0;background:var(--bc,transparent);opacity:0;transition:opacity .2s,left .25s,width .25s;min-width:6px}#fband.on{opacity:.2}'
     '.frow{position:relative;display:grid;grid-template-columns:var(--nc) 1fr var(--vc);align-items:center;padding:13px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink);transition:opacity .2s}.frow:first-of-type{border-top:0}.frow:hover .fn b{text-decoration:underline}'
     '.fn{position:relative;padding-right:12px}.fn b{display:block;font:700 15.5px/1.25 var(--body);color:var(--blue)}.fn i{display:block;font-style:normal;font-size:12px;color:var(--grey);line-height:1.3}'
     '.fc{display:none;width:20px;height:20px;border-radius:50%;background:#1E8A4C;color:#fff;align-items:center;justify-content:center}.fc svg{width:14px;height:14px}.frow .fc{position:absolute;left:-28px;top:1px}.frow.yes .fc,.fr.yes .fc{display:inline-flex}'
     '.fs{display:none;font-size:11.5px;font-weight:600;color:var(--grey);margin-top:2px}.frow.no .fs{display:block}.frow.no .fs:before{content:attr(data-no)}'
     '.ft{position:relative;height:26px}.fb{position:absolute;left:0;top:9px;height:8px;background:var(--blue);border-radius:0 4px 4px 0}.fp{position:absolute;top:9px;height:8px;background:repeating-linear-gradient(135deg,var(--blue) 0 2px,#C5CCE8 2px 5px);border-radius:0 4px 4px 0}.fd{position:absolute;top:5px;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#fff;border:4px solid var(--blue)}'
     '.fv{text-align:right;padding-left:10px}.fv b{display:block;font:700 18px/1.15 var(--body);font-variant-numeric:tabular-nums}.fv i{display:block;font-style:normal;font-size:11.5px;color:var(--grey);line-height:1.3}'
     '.frow.no{opacity:.38}.frow.yes .fb{background:var(--bc)}.frow.yes .fd{border-color:var(--bc)}.frow.yes .fp{background:repeating-linear-gradient(135deg,var(--bc) 0 2px,#fff 2px 5px)}'
     '.faxis{position:relative;height:26px;margin:0 var(--vc) 0 var(--nc)}.faxis span{position:absolute;top:8px;transform:translateX(-50%);font-size:11px;color:var(--grey);font-variant-numeric:tabular-nums}'
     '.fmsg{font:600 14.5px var(--body);color:var(--ink);margin:16px 0 0;padding:11px 14px;background:var(--tint);min-height:44px}.ffine{font-size:12px;color:var(--grey);margin:auto 0 0;padding-top:14px;line-height:1.45}'
     '.fzs{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.fz{display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 4px 12px;border:1.5px solid var(--line);background:#fff;cursor:pointer;font:600 12.5px/1.2 var(--body);color:var(--ink);transition:border-color .15s,box-shadow .15s,transform .15s}'
     '.fz i{width:40px;height:40px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;transition:transform .15s}.fz i svg{width:20px;height:20px}.fz span{text-align:center}'
     '.fz:hover{border-color:var(--c);transform:translateY(-2px)}.fz.on{border-color:var(--c);box-shadow:inset 0 0 0 1.5px var(--c),0 10px 20px -14px var(--c)}.fz.on i{transform:scale(1.1)}'
     '.frs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}.fr{position:relative;display:flex;flex-direction:column;padding:18px 18px 16px;border:1.5px solid var(--line);text-decoration:none;color:var(--ink);transition:border-color .15s,opacity .2s,box-shadow .15s}.fr:hover{border-color:var(--blue)}'
     '.fr b{font:700 17px var(--body);color:var(--blue)}.fr i{font-style:normal;font-size:13px;color:var(--grey);line-height:1.35;margin-top:3px}.fr em{font-style:normal;font-size:13px;font-weight:600;margin-top:10px;line-height:1.35}.fr u{text-decoration:none;font:700 13px var(--body);color:var(--blue);margin-top:auto;padding-top:12px}.fr u:after{content:" \\2192"}'
     '.fr .fc{position:absolute;right:14px;top:14px}.fr .fs{display:none}.fr.no .fs{display:block;position:absolute;right:14px;top:16px;margin:0}.fr.no .fs:before{content:attr(data-no)}.fr.yes{border-color:#1E8A4C;box-shadow:inset 0 0 0 1.5px #1E8A4C}.fr.no{opacity:.5}'
     '.fbio{display:grid;grid-template-columns:1fr auto;gap:4px 20px;align-items:center;margin-top:26px;padding:18px 22px;background:#fff;border-left:4px solid var(--blue);text-decoration:none;color:var(--ink)}.fbio b{font:700 16px var(--body)}.fbio span{grid-column:1;font-size:14.5px;color:var(--grey)}.fbio em{grid-row:1/3;grid-column:2;font:700 14px var(--body);font-style:normal;color:#fff;background:var(--blue);padding:11px 16px}.fbio em:after{content:" \\2192"}'
     '.svc{--nc:230px;--vc:150px;margin-top:2px}@media (min-width:1081px){.fzs{grid-template-columns:repeat(8,1fr)!important}.frs{max-width:none}}@media (max-width:900px){.svc{--nc:150px;--vc:104px}}.svh,.srow{display:grid;grid-template-columns:var(--nc) repeat(5,minmax(0,1fr)) var(--vc)}.svh{align-items:end}.svh .hzs{grid-column:2/7;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;flex-wrap:nowrap}'
     '.svl{font:700 10.5px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--grey);padding-bottom:10px}.svl.r{text-align:right}'
     '.svc .hz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;text-align:center;border-radius:0;border:0;border-top:6px solid var(--c);border-left:1px solid var(--line);background:var(--tint);padding:11px 4px 12px;min-height:74px;box-shadow:none}.svc .hz:last-child{border-right:1px solid var(--line)}'
     '.svc .hz b{font:700 13px/1.2 var(--body)}.svc .hz span{font-size:11px}.svc .hz:hover{background:#fff}.svc .hz.on{background:var(--c);box-shadow:none}.svc .hz.on b,.svc .hz.on span{color:#fff}'
     '.srow{align-items:stretch;border-top:1px solid var(--line);text-decoration:none;color:var(--ink);transition:opacity .2s}.srow:last-of-type{border-bottom:1px solid var(--line)}.srow:hover .sn b{text-decoration:underline}'
     '.sn{padding:14px 10px 14px 0;align-self:center}.sn b{display:block;font:700 15.5px/1.25 var(--body);color:var(--blue)}.sn i{display:block;font-style:normal;font-size:12px;color:var(--grey);line-height:1.3}.srow.no .fs{display:block}.srow.no .fs:before{content:attr(data-no)}'
     '.sc{position:relative;border-left:1px solid var(--line);min-height:64px}.sc:nth-last-child(2){border-right:1px solid var(--line)}.sc:before{content:"";position:absolute;inset:0;background:var(--bc);opacity:0;transition:opacity .2s}.sc.on:before{opacity:.13}'
     '.sc.cov:after{content:"";position:absolute;left:-1px;right:0;top:50%;height:12px;margin-top:-6px;background:var(--blue);transition:background .2s}.sc.cov.first:after{left:12px;border-radius:6px 0 0 6px}.sc.cov.last:after{right:12px;border-top-right-radius:6px;border-bottom-right-radius:6px}'
     '.srow.yes .sc.cov.on:after{background:var(--bc);height:16px;margin-top:-8px}.srow.no{opacity:.4}'
     '.sv{text-align:right;padding:10px 0 10px 8px;align-self:center}.sv b{display:block;font:700 18px/1.15 var(--body);font-variant-numeric:tabular-nums}.sv i{display:block;font-style:normal;font-size:11.5px;color:var(--grey);line-height:1.3}'
     '@media (max-width:600px){.svc{--nc:0px;--vc:0px}.svl{display:none}.svc .hz{min-height:70px;padding:8px 2px}.svc .hz b{font-size:10.5px}.svc .hz span{font-size:9.5px}.srow{position:relative;padding-top:46px}.sn{position:absolute;left:0;top:0;padding:10px 0 0}.sn i{display:none}.srow.no .sn i{display:none}.sv{position:absolute;right:0;top:0;padding:10px 0 0}.sv i{display:none}.sc{min-height:36px}.srow.no .fs{display:none}.sn b{display:inline}}'
     '.tmodes{display:inline-flex}.tm{font:700 13.5px var(--body);padding:9px 16px;border:1.5px solid var(--blue);background:#fff;color:var(--blue);cursor:pointer}.tm+.tm{border-left:0}.tm.on{background:var(--blue);color:#fff}.tm:focus-visible{outline:2px solid var(--ink);outline-offset:2px}'
     '.tslider{position:relative;margin:14px 6px 0;padding-top:44px}.tslider[hidden]{display:none}#tout{position:absolute;top:0;left:0;transform:translateX(-50%);background:var(--ink);color:#fff;font:700 14px var(--body);padding:6px 11px;white-space:nowrap;pointer-events:none}'
     '#trange{-webkit-appearance:none;appearance:none;display:block;width:100%;height:28px;margin:0;background:transparent;cursor:pointer}#trange::-webkit-slider-runnable-track{height:12px;border-radius:6px;background:linear-gradient(90deg,#F3D08A 0%,#E8A33A 35%,#D9622F 65%,#A3241A 100%)}#trange::-moz-range-track{height:12px;border-radius:6px;background:linear-gradient(90deg,#F3D08A 0%,#E8A33A 35%,#D9622F 65%,#A3241A 100%)}'
     '#trange::-webkit-slider-thumb{-webkit-appearance:none;width:28px;height:28px;margin-top:-8px;border-radius:50%;background:#fff;border:5px solid var(--ink);box-sizing:border-box}#trange::-moz-range-thumb{width:28px;height:28px;border-radius:50%;background:#fff;border:5px solid var(--ink);box-sizing:border-box}#trange:focus-visible{outline:2px solid var(--blue);outline-offset:4px}'
     '.tticks{display:flex;justify-content:space-between;font-size:11.5px;color:var(--grey);margin:2px 6px 0;font-variant-numeric:tabular-nums}'
     '.tres{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:12px}.tc{display:flex;flex-direction:column;border:2px solid var(--line);padding:10px 14px 12px;text-decoration:none;color:var(--ink);transition:opacity .2s,border-color .2s}.tc:hover{border-color:var(--blue)}'
     '.tst{font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--grey);min-height:14px}.tc img{height:96px;width:100%;object-fit:contain;margin:4px 0 6px}.tc b{font:700 16.5px/1.25 var(--body);color:var(--blue)}.tc i{font-style:normal;font-size:12.5px;color:var(--grey);line-height:1.3}.tc em{font-style:normal;font:700 14px var(--body);margin-top:6px}.tc em small{display:block;font-weight:500;font-size:12px;color:var(--grey)}'
     '.tc.yes{border-color:#1E8A4C}.tc.yes .tst{color:#1E6B3E}.tc.peak{border-color:#E8A33A}.tc.peak .tst{color:#8A5A00}.tc.no{opacity:.45}'
     '.tres{grid-template-columns:repeat(2,minmax(0,1fr))!important}.aps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.ap{display:flex;flex-direction:column;gap:2px;text-align:left;padding:9px 12px 10px;border:1.5px solid var(--line);background:#fff;cursor:pointer;font:inherit;min-height:54px;transition:border-color .15s,background .15s}.ap b{font:700 13.5px/1.2 var(--body);color:var(--ink)}.ap span{font-size:11.5px;color:var(--grey);line-height:1.25}.ap:hover{border-color:var(--blue)}.ap.on{background:var(--blue);border-color:var(--blue)}.ap.on b,.ap.on span{color:#fff}.ap:focus-visible{outline:2px solid var(--ink);outline-offset:2px}.tslider{margin-top:10px!important}'
     '@media (max-width:900px){.tres{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:600px){.tm{padding:8px 10px;font-size:12.5px}.tc img{height:70px}}'
     '@media (max-width:1080px){.finder{grid-template-columns:1fr}}'
     '@media (max-width:600px){.fbox{padding:22px 16px 18px}.fbox h3{font-size:20px}.fchart{--nc:0px;--vc:0px}.frow{grid-template-columns:1fr auto;row-gap:6px}.fn{grid-column:1}.fv{grid-column:2;grid-row:1}.ft{grid-column:1/3}.frow .fc{position:static;margin:0 0 4px}.fgl{display:none}.fzs{gap:6px}.fz{font-size:11px;padding:12px 2px 10px}.fz i{width:34px;height:34px}.frs{grid-template-columns:1fr}.fbio{grid-template-columns:1fr}.fbio em{grid-row:auto;grid-column:1;justify-self:start;margin-top:8px}}</style>')
    css+=('<style>/* compact */.hero2{padding-top:20px!important;padding-bottom:22px!important;gap:36px!important}.hero2 h1{font-size:clamp(26px,2.8vw,36px)!important;margin-bottom:10px}.hero2 .sub{font-size:16px;margin-bottom:0}.hero2 .cta{margin-top:18px}.hero2 img{height:250px!important}#finder h2,#products h2{font-size:26px;margin-bottom:0}.finder{gap:16px!important;margin-top:20px!important}.fbox{padding:20px 24px 16px!important}.fbox h3{font-size:19px!important;margin-bottom:12px!important}.fstep{font-size:10.5px!important;margin-bottom:3px!important}.svc .hz{min-height:54px!important;padding:7px 4px 8px!important;border-top-width:5px!important}.svc .hz b{font-size:12.5px!important}.svl{padding-bottom:7px!important}.sc{min-height:44px!important}.sc.cov:after{height:10px!important;margin-top:-5px!important}.srow.yes .sc.cov.on:after{height:14px!important;margin-top:-7px!important}.sn{padding:7px 10px 7px 0!important}.sn b{font-size:14.5px!important}.sv{padding:6px 0 6px 8px!important}.sv b{font-size:16px!important}.sv i{font-size:11px!important}.fmsg{margin-top:12px!important;padding:8px 12px!important;min-height:0!important;font-size:13.5px!important}.ffine{padding-top:10px!important;font-size:11.5px!important}.fz{padding:9px 4px 8px!important;gap:6px!important;font-size:12px!important}.fz i{width:30px!important;height:30px!important}.fz i svg{width:15px!important;height:15px!important}.frs{margin-top:12px!important}.fr{padding:12px 14px 11px!important}.fr b{font-size:15.5px!important}.fr em{margin-top:6px!important}.fr u{padding-top:8px!important}.fbio{margin-top:16px!important;padding:12px 18px!important}#products{padding-top:34px;padding-bottom:44px}.grid{gap:18px!important;margin-top:24px!important}.card .pic{height:140px!important}.card .txt{padding:14px 18px 0!important}.card h3{font-size:19px!important;margin:8px 0 4px!important}.card .line{font-size:13.5px!important;height:39px!important}.card ul{margin-top:10px!important;font-size:13.5px!important}.card li{padding:5px 0!important}.card .foot{padding:12px 18px 14px!important}.go{padding:10px 14px!important}.card .more{margin-top:9px!important}.card li b small{display:block;font:500 11.5px var(--body);color:var(--grey);margin-top:1px}.card li{align-items:baseline}@media (max-width:860px){.hero2 img{height:190px!important}}@media (max-width:600px){.fbox{padding:16px 14px 14px!important}.sc{min-height:30px!important}.srow{padding-top:38px!important}}</style>')
    css+=('<style>/* side by side, compact rows */.tciso{grid-column:1/-1}.tc[hidden]{display:none!important}.tc svg{grid-column:1;grid-row:1/span 4;width:76px;height:88px;align-self:center}.tc .go2{color:var(--blue)!important;font-weight:700!important;margin-top:3px}.finder{grid-template-columns:1.55fr 1fr!important}.fbox{display:flex;flex-direction:column}.fbox .ffine{margin-top:auto}.tc{display:grid!important;grid-template-columns:76px minmax(0,1fr);column-gap:14px;align-content:start;padding:10px 14px 11px 10px!important}.tc img{grid-column:1;grid-row:1/span 4;height:88px!important;width:76px;margin:0!important;align-self:center}.tc .tst,.tc b,.tc i,.tc em{grid-column:2}.tc em{margin-top:4px!important}.tres.two{grid-template-columns:1fr!important}.aps{grid-template-columns:repeat(2,minmax(0,1fr))!important}@media (max-width:1080px){.finder{grid-template-columns:1fr!important}.aps{grid-template-columns:repeat(3,minmax(0,1fr))!important}.tres.two{grid-template-columns:repeat(2,minmax(0,1fr))!important}}@media (max-width:600px){.tres,.tres.two{grid-template-columns:1fr!important}.aps{grid-template-columns:repeat(2,minmax(0,1fr))!important}.tc{grid-template-columns:60px minmax(0,1fr)}.tc img{width:60px;height:70px!important}}</style>')
    return f'<section id="finder" class="tinted" style="padding:26px 0 36px"><div class="wrap"><p class="eyebrow">Find your system</p><h2>Start with what flows through the pipe.</h2>{css}<div class="finder">{hb}{fb}</div>{bioh}</div></section><script src="/assets/finder.js" defer></script>\n'


# ---------- pressure and temperature: chart and table per product, values from the data sheets ----------
PT={
 'calpex':{'h':'How pressure and temperature go together.','lead':'The warmer the water, the lower the permitted pressure. Rated points from the CALPEX Technical Data Sheet.','x':(60,220),'y':(0,180),
   'series':[('ASTM SDR 9, ¾" to 2"','#293D91',[(73.4,160),(180,100),(200,80)],[(210,150,'48 h')]),('Metric SDR 11, 25 to 140 mm','#D9622F',[(73,125),(180,80),(200,65)],[(212,87,'100 h')])],
   'note':'Dots are the rated points; the line between them is for orientation only. Open dots: maximum short-term exposure. Maximum operating temperature 203 °F (95 °C). The two pipe series are rated to different standards: SDR 9 to ASTM F876 and CSA B137.5, SDR 11 to ISO 15875 and EN 15632. For SDR 11 the European CALPEX catalogue lists 6.3 bar (91 psi) at 95 °C (203 °F) for 10 years with a safety factor of 1.3.'},
 'armopex':{'h':'Permissible pressure by temperature and service life.','lead':'Permissible pressure of the reinforced carrier pipe, from the ARMOPEX catalog. The system is rated at 174 psi (12 bar), 185 °F (85 °C) continuous. For 50 years at 185 °F the table gives 171 psi (11.8 bar).','x':(130,220),'y':(0,320),
   'series':[('10 years','#8C93A3',[(140,305),(158,261),(176,232),(185,212),(194,247),(203,232),(212,203)],[]),('30 years','#293D91',[(140,276),(158,232),(176,189),(185,184),(194,222),(203,203),(212,189)],[]),('50 years','#D9622F',[(140,264),(158,222),(176,189),(185,171),(194,203),(203,189),(212,174)],[])],
   'cap':(174,'System rating 174 psi (12 bar)'),
   'note':'Values from the ARMOPEX Product Information, table "Permissible operating pressure over service life". Safety factor 1.5 up to 185 °F and 1.3 from 194 °F, which is why the curves step up there. Temperatures above 185 °F are peak conditions (TS 17889, profile TR4). At 176 °F for 30 years the chart uses the carrier pipe manufacturer\'s lower value of 189 psi (13 bar).'},
 'casaflex':{'h':'Full pressure over the whole temperature range.','lead':'The stainless steel carrier pipe is not derated with temperature. The pressure class is set by the connection fittings.','x':(60,380),'y':(0,420),
   'series':[('PN 25, UNO ¾" to 3"','#293D91',[(68,362),(302,362)],[(356,362,'peak')]),('PN 16, UNO to 4" and DUO','#D9622F',[(68,232),(302,232)],[(356,232,'peak')])],
   'note':'Continuous operating temperature 302 °F (150 °C), peaks to 356 °F (180 °C). Values from the CASAFLEX Technical Data Sheet.'}}
def pt_section(h,slug):
    P=PT.get(slug)
    if not P or '<section id="range"' not in h: return h
    W,H,L,R,T,B=760,390,56,20,30,60
    c2=lambda f:round((f-32)/1.8); b2=lambda q:f'{q/14.5038:.1f}'
    def chart(metric):
        fx=(lambda v:(v-32)/1.8) if metric else (lambda v:v); fy=(lambda v:v/14.5038) if metric else (lambda v:v)
        x0,x1=fx(P['x'][0]),fx(P['x'][1]); y0,y1=fy(P['y'][0]),fy(P['y'][1])
        X=lambda v:L+(fx(v)-x0)/(x1-x0)*(W-L-R); Y=lambda v:H-B-(fy(v)-y0)/(y1-y0)*(H-T-B)
        XX=lambda t:L+(t-x0)/(x1-x0)*(W-L-R); YY=lambda t:H-B-(t-y0)/(y1-y0)*(H-T-B)
        g=''
        if metric: ystep=2 if y1<=13 else 5; xstep=10 if x1-x0<=100 else 20
        else: ystep=50 if y1<=200 else 100; xstep=20 if x1-x0<=180 else 40
        v=0
        while v<=y1+1e-9:
            g+=f'<line x1="{L}" x2="{W-R}" y1="{YY(v):.1f}" y2="{YY(v):.1f}" stroke="#C9CED8" stroke-width="1"/><text x="{L-8}" y="{YY(v):.1f}" text-anchor="end" dominant-baseline="central">{v}</text>'; v+=ystep
        v=(int(x0)//xstep+1)*xstep
        while v<=x1+1e-9:
            g+=f'<line x1="{XX(v):.1f}" x2="{XX(v):.1f}" y1="{T}" y2="{H-B}" stroke="#EEF1F8" stroke-width="1"/><text x="{XX(v):.1f}" y="{H-B+8}" text-anchor="middle" dominant-baseline="hanging">{v}</text>'; v+=xstep
        ux,uy=('°C','bar') if metric else ('°F','psi')
        val=(lambda a,b:f'{b/14.5038:.1f} bar at {(a-32)/1.8:.0f} °C') if metric else (lambda a,b:f'{b} psi at {a:g} °F')
        g+=f'<text x="{W-R}" y="{H-6}" text-anchor="end" font-weight="700">Temperature, {ux}</text><text x="{L-44}" y="{T-9}" font-weight="700">{uy}</text>'
        if P.get('cap'): g+=f'<line x1="{L}" x2="{W-R}" y1="{Y(P["cap"][0]):.1f}" y2="{Y(P["cap"][0]):.1f}" stroke="#16181D" stroke-width="2" stroke-dasharray="6 5"/><text x="{L+8}" y="{Y(P["cap"][0])+6:.1f}" dominant-baseline="hanging" font-weight="700" fill="#16181D">{e(P["cap"][1])}</text>'
        for name,col,pts,short in P['series']:
            g+=f'<polyline fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round" points="'+' '.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in pts)+'"/>'
            for a,b in pts: g+=f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="5.5" fill="{col}" stroke="#fff" stroke-width="2"><title>{e(name)}: {val(a,b)}</title></circle>'
            for a,b,t in short: g+=f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="5.5" fill="#fff" stroke="{col}" stroke-width="3"><title>{e(name)}: {val(a,b)}, {e(t)}</title></circle>'
        lbl='bar over temperature in degrees Celsius' if metric else 'psi over temperature in degrees Fahrenheit'
        return f'<svg class="ptsvg" data-u="{"m" if metric else "i"}"{" hidden" if metric else ""} viewBox="0 0 {W} {H}" role="img" aria-label="Chart of permitted pressure in {lbl}. The values are in the table below." font-family="Inter,Arial,sans-serif" font-size="12" fill="#4A5160">{g}</svg>'
    leg='';rows=''
    for name,col,pts,short in P['series']:
        leg+=f'<span><i style="background:{col}"></i>{e(name)}</span>'
        rows+=''.join(f'<tr><td>{e(name)}</td><td>{a:g} °F ({c2(a)} °C)</td><td>{b} psi ({b2(b)} bar)</td><td>{"Continuous" if not (slug=="armopex" and a>185) else "Peak conditions"}</td></tr>' for a,b in pts)+''.join(f'<tr><td>{e(name)}</td><td>{a:g} °F ({c2(a)} °C)</td><td>{b} psi ({b2(b)} bar)</td><td>Short term, {e(t)}</td></tr>' for a,b,t in short)
    sw='<div class="ptsw" role="group" aria-label="Chart units" hidden><button type="button" class="tm on" data-u="i" aria-pressed="true">°F · psi</button><button type="button" class="tm" data-u="m" aria-pressed="false">°C · bar</button></div>'
    sec=(f'<section id="limits" class="tinted"><div class="wrap"><p class="eyebrow">Pressure and temperature</p><h2>{e(P["h"])}</h2><p class="lead">{e(P["lead"])}</p>'
         f'<div class="ptc"><div class="pthead"><div class="ptleg">{leg}</div>{sw}</div>{chart(False)}{chart(True)}</div>'
         f'<details class="ptd" open><summary>All values as a table, with °C and bar</summary><div class="scroll"><table class="kv ptt"><tr><th>Series</th><th>Temperature</th><th>Pressure</th><th>Condition</th></tr>{rows}</table></div></details><p class="fine">{e(P["note"])}</p></div>'
         '<style>.ptc{background:#fff;padding:18px 20px 10px;margin-top:22px;border-top:4px solid #293D91}.ptc svg{display:block;width:100%;height:auto}.ptleg{display:flex;flex-wrap:wrap;gap:6px 22px;font:600 13.5px Inter,Arial,sans-serif;margin-bottom:8px}.ptleg i{display:inline-block;width:22px;height:4px;vertical-align:middle;margin-right:8px}.ptd{margin-top:14px}.ptd summary{cursor:pointer;font:700 14px Inter,Arial,sans-serif;color:#293D91;padding:8px 0}.ptt{width:100%;background:#fff}.ptt th{text-align:left;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#4A5160;padding:8px 10px;border-bottom:2px solid #16181D}.ptt td{padding:7px 10px;width:auto!important;font-weight:500!important;color:#16181D!important;border-bottom:1px solid #C9CED8}.scroll{overflow-x:auto}.pthead{display:flex;flex-wrap:wrap;gap:10px 20px;justify-content:space-between;align-items:center;margin-bottom:8px}.ptsw{display:inline-flex}.ptsw[hidden],.ptsvg[hidden]{display:none}.ptsw .tm{font:700 13.5px Inter,Arial,sans-serif;padding:8px 14px;border:1.5px solid #293D91;background:#fff;color:#293D91;cursor:pointer}.ptsw .tm+.tm{border-left:0}.ptsw .tm.on{background:#293D91;color:#fff}.ptsw .tm:focus-visible{outline:3px solid #293D91;outline-offset:2px}</style><script src="/assets/chart.js" defer></script></section>\n')
    return h.replace('<section id="range"',sec+'<section id="range"',1)

# ---------- hero actions, delivery / service life / support block (values from BRUGG documents and bruggpipes.com) ----------
WARR='Standard warranty as set out in the BRUGG Pipes General Terms and Conditions.'
SUPPORT={
 'calpex':{'ship':['Coils in one piece, up to 4,315 ft (1,315 m) with the 3.07 in jacket','Flatbed or double drop trailer; the configurator counts the trucks for your line'],
   'life':['ASTM SDR 9 (¾" to 2"): rated to ASTM F876, CSA B137.5 and PPI TR-3 with a design factor of 0.50 (safety factor 2.0) on the long-term hydrostatic strength','Metric SDR 11 (25 to 140 mm): pipe to ISO 15875 and DIN 16892; system to EN 15632, designed for at least 30 years with 29 years at 176 °F (80 °C), 1 year at 194 °F (90 °C) and 100 h at 203 °F (95 °C)','Lower operating temperatures extend the service life (Miner’s rule)']},
 'armopex':{'ship':['Coils in one piece, up to 1,400 ft (427 m) in size 40/91','Unloading and storage as in the Unloading and Storage guide under Downloads'],
   'life':['Designed to CEN/TS 17889, service class TR 4: 29 years at 185 °F (85 °C), 1 year at 212 °F (100 °C) and 100 h at 239 °F (115 °C), 30 years in total','Safety factors 1.5 at operating temperature, 1.3 at maximum temperature, 1.0 at malfunction temperature','Permissible pressures for 1 to 50 years are in the chart above']},
 'casaflex':{'ship':['Coils or drums, in the ordered length in one piece; up to 1,509 ft (460 m) in ¾"','Transport and unloading are planned with your order'],
   'life':['Service life of 30 years at up to 302 °F (150 °C) continuous','The 356 °F (180 °C) peak may be reached twice a year for one hour each','Stainless steel carrier pipe: corrosion resistant and not derated with temperature']},
 'premant':{'ship':['Straight lengths of 20, 39 and 52 ft (6, 12 and 16 m)','Fittings, joint casings and accessories from one manufacturer, delivered with the pipe'],
   'life':['EN 253: ageing at 291 °F (144 °C) corresponds to a calculated service life of 30 years','At typical operating temperatures the service life is considerably longer','Made to EN 253, EN 448, EN 488 and EN 489; ISO 9001 and ISO 14001']},
 'secon-x':{'ship':['1,000 ft (305 m) and more in one piece, no joints in the ground','Lengths and transport are planned with your order'],'life':[]},
 'flexwell-hl':{'ship':['Factory lengths up to 3,000 ft (914 m) in one piece','Lengths and transport are planned with your order'],'life':[]},
 'bioflex':{'ship':['Delivered in coils, one continuous pipe per heating circuit','Brackets and connection parts as a package from the sizing tool'],'life':['Carrier pipe in AISI 316L stainless steel (1.4404), no welds inside the digester']}}
def install_tweaks(h,slug):
    """installation section: file size beside the video length, long manual lists fold after four, cost chart titles one heading level up"""
    def size(m):
        f=SITE+m.group(1)
        return m.group(0) if not os.path.isfile(f) else m.group(0)[:-5]+f' · {os.path.getsize(f)/1048576:.1f} MB</em>'
    h=re.sub(r'data-src="([^"]+\.mp4)"[^>]*>(?:(?!</button>).)*?<em>[^<]*</em>',size,h,flags=re.S)
    def fold(m):
        a=re.findall(r'<a .*?</a>',m.group(2),re.S)
        if len(a)<=4: return m.group(0)
        return m.group(1)+''.join(a[:4])+f'<details class="mmore"><summary>Show all {len(a)} manuals</summary><div class="mlinks">'+''.join(a[4:])+'</div></details></div>'
    h=re.sub(r'(<div class="mlinks">)((?:\s*<a .*?</a>)+)\s*</div>',fold,h,flags=re.S)
    h=re.sub(r'(<div class="pair[^"]*">\s*)<h4>(.*?)</h4>',r'\1<h3>\2</h3>',h,flags=re.S)
    return h
def quote_href(name):
    from urllib.parse import quote
    body=f"Project name:\nLocation (city, state or province):\nSystem: {name}\nService or medium:\nSupply / return temperature:\nOperating pressure:\nPipe sizes and lengths:\nRequired on site by:\n\nCompany:\nName:\nPhone:\n"
    return 'mailto:sales.bpna@brugg.com?subject='+quote(f'Quote request: {name}')+'&amp;body='+quote(body)
QLINE='<span class="qline">or <a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a> · <a href="tel:+18159277355">+1 815 927 7355</a></span>'
def support(h,slug):
    S=SUPPORT.get(slug); G=GROUPS.get(slug) or {}
    if not S: return h
    name=G.get('name',slug.upper()); q=quote_href(name)
    spec=next((d for d in (G.get('documents') or []) if d.get('title')=='Guide Specification'),None)
    # hero: request a quote, get the spec
    i=h.find('<div class="cta">')
    if i>-1:
        j=h.find('</div>',i); add=f'<a class="btn" href="{q}">Request a quote</a>'
        if spec and os.path.exists(SITE+spec['file']): add+=f'<a class="btn" href="{e(spec["file"])}" target="_blank" rel="noopener">Get the spec</a>'
        h=h[:j]+add+h[j:]
    li=lambda xs:''.join(f'<li>{e(x)}</li>' for x in xs)
    sec=('<section id="support"><div class="wrap"><p class="eyebrow">Delivery, service life and support</p><h2>What you can plan with.</h2><div class="sup">'
      f'<div><h3>How it ships</h3><ul>{li(S["ship"])}<li>Lead time and freight are stated in your quote</li></ul></div>'
      f'<div><h3>Service life and warranty</h3><ul>{li(S["life"])}<li>{e(WARR)}</li></ul></div>'
      f'<div><h3>Training and support</h3><ul><li>BRUGG Pipes trains your crew on site or live online. <a href="/contact/#{slug}">Find your contact</a></li><li>Videos and manuals at any time in the <a href="/academy/?product={slug}#installation">Academy</a></li><li>Sizing, routing and questions: <a href="tel:+18159277355">+1 815 927 7355</a>, <a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a></li></ul><p><a class="btn solid" href="{q}">Request a quote</a>{QLINE}</p></div>'
      '</div></div><style>.sup{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:26px}.sup>div{border-top:4px solid var(--blue);background:var(--tint,#EEF1F8);padding:20px 22px 22px}.sup h3{font:700 18px var(--body);margin:0 0 10px}.sup ul{margin:0;padding-left:18px;font-size:15px;line-height:1.5}.sup li{margin:0 0 7px}.sup p{margin:16px 0 0}@media (max-width:900px){.sup{grid-template-columns:1fr}}</style></section>\n')
    k=h.find('<section id="documents"')
    return h[:k]+sec+h[k:] if k>-1 else h

# ---------- product pages: short title, then the product itself (picture with numbered parts) ----------
def slim_hero(h,slug):
    G=GROUPS.get(slug) or {}
    i=h.find('<div class="herogrid">'); b=h.find('<div class="wrap"><div class="band">',i); hd=h.find('</header>',i)
    if i<0 or hd<0 or 'xp-stage' not in h: return h
    blk=h[i:(b if 0<b<hd else hd)]
    ey=re.search(r'<p class="eyebrow">.*?</p>',blk,re.S); h1=re.search(r'<h1>(.*?)</h1>',blk,re.S); cta=re.search(r'<div class="cta">(.*?)</div>',blk,re.S)
    if not h1 or not cta: return h
    t=re.sub(r'<[^>]+>','',h1.group(1)).strip(); name=G.get('name') or t
    desc=re.split(r'\s[–-]\s',t,maxsplit=1)[1] if re.search(r'\s[–-]\s',t) else (G.get('tagline') or t)
    btns=re.findall(r'<a [^>]*>.*?</a>',cta.group(1),re.S)
    q=[x for x in btns if 'Request a quote' in x]; rest=[x.replace('btn solid','btn') for x in btns if 'Request a quote' not in x]
    lab=lambda x:re.sub(r'<[^>]+>','',x).strip()
    dlb=[x for x in rest if lab(x)=='Downloads']; spec=[x for x in rest if lab(x)=='Get the spec']; other=[x for x in rest if x not in dlb and x not in spec]
    if slug in ('secon-x','flexwell-hl'): btns=[f'<a class="btn solid" href="/contact/#{slug}">Find your distributor</a>']
    else: btns=[x.replace('class="btn"','class="btn solid"') for x in q[:1]]
    extra=QLINE if q else ''
    new=(f'<div class="hero-s"><div>{ey.group(0) if ey else ""}<h1>{e(name)}</h1><p class="sub">{e(html.unescape(desc))}</p></div><div class="cta">{"".join(btns)}{extra}</div></div></div>'
         '<style>.hero-s{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px 40px;align-items:end;padding:26px 0 22px}.hero-s h1{font-size:clamp(34px,4.4vw,56px);margin:4px 0 6px;color:var(--blue)}.hero-s .sub{margin:0;font-size:18px;max-width:52ch}.hero-s .cta{margin:0;display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end;max-width:520px}.hero-s .cta .btn{padding:12px 16px;font-size:15px;width:230px;text-align:center;box-sizing:border-box}#system.first{padding-top:26px}#system.first>.wrap>.eyebrow,#system.first>.wrap>h2,#system.first>.wrap>.lead{display:none}.band.after{margin-top:0}.hero-s .cta .qline,.hero-s .cta .cta2{flex:1 0 100%;text-align:right}.cta2{display:flex;flex-wrap:wrap;gap:4px 18px;justify-content:flex-end;font:600 14px var(--body)}.cta2 a{color:var(--blue)}@media (max-width:900px){.hero-s{grid-template-columns:1fr;align-items:start}.hero-s .cta{justify-content:flex-start}.hero-s .cta .qline,.hero-s .cta .cta2{text-align:left;justify-content:flex-start}}</style>')
    band=h[b:hd] if 0<b<hd else ''
    h=h[:i]+new+h[hd:]
    m=re.search(r'<section id="system".*?</section>',h,re.S)
    if not m: return h
    sec=m.group(0); h=h.replace(sec,'',1)
    sec=sec.replace('<section id="system"','<section id="system" data-first="1"',1)
    sec=re.sub(r'<section id="system" data-first="1"( class="([^"]*)")?',lambda mm:'<section id="system" class="'+((mm.group(2)+' ') if mm.group(2) else '')+'first"',sec,count=1)
    k=h.find('<main>'); k=h.find('>',k)+1 if k>-1 else h.find('</header>')+9
    return h[:k]+'\n'+sec+'\n'+(f'<div class="bandwrap">{band}</div>' if band else '')+h[k:]
# ---------- root overview ----------
cards=[]; CARDGRP=[]
for slug,G in sorted(GROUPS.items(),key=lambda kv:(kv[1].get('order') or 99,kv[0])):
    if G.get('status')!='live': continue   # products without a page are not shown
    if G.get('parent'): continue   # accessories are reached from their parent product
    cat=G.get('category')=='cooling'; legacy=bool(G.get('legacy'))
    usa='<img class="usa" src="media/usa.png" alt="Made in USA">' if G.get('made_in_usa') else ''
    tag='<span class="tag">Cooling and cold water</span>' if cat else '<span class="tag heat">Heating</span>'
    if G.get('category')=='fuel': tag='<span class="tag">Fuel and DEF</span>'
    if G.get('category')=='industry': tag='<span class="tag">Fuel and industry</span>'
    line=re.sub(r'^'+re.escape(G['name'].split()[0])+r'[^\u2013-]*\s[\u2013-]\s','',G.get('tagline') or '')
    V=items(G,'videos'); D=items(G,'documents')
    more=[]
    if V: more.append(f'<a href="{slug}/#{"video" if legacy else "videos"}">Videos</a>')
    more.append(f'<a href="{slug}/#range">Sizes</a>' if legacy else '')
    if D: more.append(f'<a href="{slug}/#documents">Downloads</a>')
    for k2,G2 in GROUPS.items():
        if G2.get('parent')==slug and G2.get('status')=='live':
            more.append(f'<a href="{k2}/">{e(G2["name"])}</a>')
    if os.path.exists(f'{SRC}/{slug}-sizing.html'): more.insert(0,f'<a href="{slug}/sizing.html">Sizing tool</a>'); more=[m for m in more if '#range' not in m]
    CARDGRP.append('ins' if G.get('category') in ('fuel','industry') else 'dhs')
    cards.append(f'<article class="card"><a class="pic" href="{slug}/" tabindex="-1" aria-hidden="true"><img src="{e(G.get("card_image") or "/media/logo.png")}" alt="">{usa}</a>'
      f'<div class="txt">{tag}<h3><a href="{slug}/">{e(G["name"])}</a></h3><p class="line">{e(line)}</p><ul class="facts">'+''.join((f'<li><span>{e(b.split(": ",1)[0])}</span><b>{e(b.split(": ",1)[1])}'+(f'<small>{e((G.get("card_metric") or ["","",""])[n])}</small>' if (G.get('card_metric') or ['','',''])[n] else '')+'</b></li>' if ': ' in b else f'<li>{e(b)}</li>') for n,b in enumerate((G.get('card_bullets') or [])[:3]))+f'<li><span>Leak detection</span><b>{e(G.get("card_leak") or "Not part of the system")}</b></li>'+'</ul></div>'
      f'<div class="foot"><a class="go" href="{slug}/">Open product page</a><p class="more">{"".join(more)}</p></div></article>')
CFGPIC='<svg viewBox="0 0 300 190" role="img" aria-label="Route with boiler room and three buildings" style="height:100%;width:auto;max-width:100%"><g fill="none" stroke="#293D91" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M48 150 H128 V92 H206 V44 H262"/><path d="M128 150 H206" stroke="#8C93A3" stroke-dasharray="2 10"/></g><g fill="#fff" stroke="#293D91" stroke-width="4"><rect x="22" y="128" width="44" height="40"/><rect x="108" y="74" width="40" height="36"/><rect x="186" y="74" width="40" height="36"/><rect x="246" y="24" width="40" height="36"/></g><g font-family="Inter,Arial,sans-serif" font-size="11" font-weight="700" fill="#293D91" text-anchor="middle"><text x="44" y="184">Boiler room</text><text x="128" y="66">1</text><text x="206" y="66">2</text><text x="266" y="16">3</text></g></svg>'
CARDGRP.append('dhs'); cards.append('<article class="card tool"><a class="pic" href="configurator/" tabindex="-1" aria-hidden="true">'+CFGPIC+'</a><div class="txt"><span class="tag">Tool</span><h3><a href="configurator/">Configurator</a></h3><p class="line">Size your line in five steps, in imperial or metric units.</p><ul class="facts"><li><span>Units</span><b>Imperial or metric</b></li><li><span>Result</span><b>Sizes, fittings, trucks</b></li><li><span>Output</span><b>PDF and email draft</b></li><li><span>Steps</span><b>Five, guided</b></li></ul></div><div class="foot"><a class="go" href="configurator/">Open the configurator</a><p class="more"><a href="bioflex/sizing.html">BIOFLEX sizing tool</a><a href="academy/">Academy</a></p></div></article>')
HERO2=os.environ.get('HERO2','1')=='1'   # set HERO2=0 for the old text-only hero
body=(f'''<div class="hero3" id="hero3"><div class="s s1"></div><div class="s s2"></div><div class="s s3"></div><div class="s s4"></div><div class="s s5"></div><div class="wrap intro"><p class="eyebrow">BRUGG Pipes North America</p><h1>Flexible pipe systems for heating, cooling, biogas and fuel.</h1>
<p class="sub">Pick your service or fuel and see which system fits. Or let the configurator size your line.</p><div class="cta"><a class="btn solid" href="#finder">Find your system</a><a class="btn" href="configurator/">Open the configurator</a></div></div><button type="button" class="h3p" id="h3p" aria-label="Pause background pictures" aria-pressed="false">II</button><style>.hero3{{position:relative;overflow:hidden;background:#16224f url(media/bg-1.jpg) center/cover;color:#fff;isolation:isolate}}.hero3 .s{{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;z-index:-2;animation:h3f 35s linear infinite,h3z 35s ease-in-out infinite;will-change:opacity,transform}}.hero3:after{{content:'';position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(18,27,66,.9) 0,rgba(18,27,66,.72) 42%,rgba(18,27,66,.18) 100%)}}@keyframes h3f{{0%{{opacity:0}}3.5%{{opacity:1}}20.0%{{opacity:1}}23.5%{{opacity:0}}100%{{opacity:0}}}}@keyframes h3z{{0%{{transform:scale(1.03)}}23.5%{{transform:scale(1.15) translate(-1.6%,-1%)}}100%{{transform:scale(1.15) translate(-1.6%,-1%)}}}}@keyframes h3y{{0%{{transform:scale(1.15) translate(1.6%,1%)}}23.5%{{transform:scale(1.03)}}100%{{transform:scale(1.03)}}}}.hero3{{background-image:image-set(url(media/bg-1.webp) type("image/webp"),url(media/bg-1.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3{{background-image:image-set(url(media/bg-1-960.webp) type("image/webp"),url(media/bg-1.jpg) type("image/jpeg"))}}}}.hero3 .s1{{background-image:url(media/bg-1.jpg)}}.hero3 .s1{{background-image:image-set(url(media/bg-1.webp) type("image/webp"),url(media/bg-1.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3 .s1{{background-image:image-set(url(media/bg-1-960.webp) type("image/webp"),url(media/bg-1.jpg) type("image/jpeg"))}}}}.hero3 .s1,.h3cap .c1{{animation-delay:-1s}}.hero3 .s2{{background-image:url(media/bg-2.jpg)}}.hero3 .s2{{background-image:image-set(url(media/bg-2.webp) type("image/webp"),url(media/bg-2.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3 .s2{{background-image:image-set(url(media/bg-2-960.webp) type("image/webp"),url(media/bg-2.jpg) type("image/jpeg"))}}}}.hero3 .s2,.h3cap .c2{{animation-delay:6s}}.hero3 .s3{{background-image:url(media/bg-3.jpg)}}.hero3 .s3{{background-image:image-set(url(media/bg-3.webp) type("image/webp"),url(media/bg-3.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3 .s3{{background-image:image-set(url(media/bg-3-960.webp) type("image/webp"),url(media/bg-3.jpg) type("image/jpeg"))}}}}.hero3 .s3,.h3cap .c3{{animation-delay:13s}}.hero3 .s4{{background-image:url(media/bg-4.jpg)}}.hero3 .s4{{background-image:image-set(url(media/bg-4.webp) type("image/webp"),url(media/bg-4.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3 .s4{{background-image:image-set(url(media/bg-4-960.webp) type("image/webp"),url(media/bg-4.jpg) type("image/jpeg"))}}}}.hero3 .s4,.h3cap .c4{{animation-delay:20s}}.hero3 .s5{{background-image:url(media/bg-5.jpg)}}.hero3 .s5{{background-image:image-set(url(media/bg-5.webp) type("image/webp"),url(media/bg-5.jpg) type("image/jpeg"))}}@media (max-width:700px){{.hero3 .s5{{background-image:image-set(url(media/bg-5-960.webp) type("image/webp"),url(media/bg-5.jpg) type("image/jpeg"))}}}}.hero3 .s5,.h3cap .c5{{animation-delay:27s}}.hero3 .s2,.hero3 .s4{{animation-name:h3f,h3y}}.hero3 .wrap{{padding-top:78px;padding-bottom:96px;position:relative}}.hero3 .eyebrow{{color:#fff;opacity:.85}}.hero3 h1{{color:#fff;max-width:19ch;font-size:clamp(32px,4.2vw,54px);text-shadow:0 2px 18px rgba(0,0,0,.35)}}.hero3 .wrap .sub{{color:#fff!important;max-width:46ch;opacity:1;font-size:18px;text-shadow:0 1px 10px rgba(0,0,0,.4)}}.hero3{{display:flex;align-items:center;min-height:clamp(430px,64vh,640px)}}.hero3>.wrap{{width:100%}}.hero3 .btn{{border-color:#fff;color:#fff}}.hero3 .btn.solid{{background:#fff;color:var(--blue)}}.hero3 .btn:hover{{background:#fff;color:var(--blue)}}.h3cap span{{position:absolute;right:46px;bottom:0;white-space:nowrap;background:var(--blue);color:#fff;font:500 13px var(--body);padding:10px 16px;opacity:0;animation:h3f 35s linear infinite}}.h3cap b{{font-weight:700;margin-right:10px;letter-spacing:.04em}}.h3p{{position:absolute;right:0;bottom:0;width:46px;height:38px;border:0;background:#16181D;color:#fff;font:700 12px var(--body);cursor:pointer}}.h3p:focus-visible{{outline:2px solid #fff;outline-offset:-4px}}.hero3.paused .s,.hero3.paused .h3cap span{{animation-play-state:paused}}@media (max-width:700px){{.hero3 .wrap{{padding-top:44px;padding-bottom:84px}}.hero3:after{{background:rgba(18,27,66,.74)}}.h3cap span{{font-size:12px;padding:10px 12px}}}}@media (prefers-reduced-motion:reduce){{.hero3 .s,.h3cap span{{animation:none}}.hero3 .s1,.h3cap .c1{{opacity:1}}.h3p{{display:none}}}}</style><div class="h3cap" aria-hidden="true"><span class="c1"><b>CASAFLEX</b>Delivered in coils, Cornell University</span><span class="c2"><b>CASAFLEX</b>Moved into position by hand</span><span class="c3"><b>CASAFLEX</b>In the route of a former steam tunnel</span><span class="c4"><b>CASAFLEX</b>Hot water supply and return at the building</span><span class="c5"><b>CASAFLEX</b>Direct-buried supply and return</span><div>''' if HERO2 else '''<div class="wrap intro"><p class="eyebrow">North America</p><h1>District Heating and Cooling Solutions</h1>
<p class="sub">Pre-insulated pipe systems for North America. Pick a product to open its page with data, videos and documents, or let the configurator size your line.</p><div class="cta"><a class="btn solid" href="configurator/">Open the configurator</a><a class="btn" href="https://www.bruggpipes.com/us/contact/" target="_blank" rel="noopener">Talk to sales</a>''')+f'''</div></div></header>
<main>
{'<div class="viewsw-wrap"><div class="viewsw" id="viewsw" role="tablist" aria-label="View"><button type="button" role="tab" data-v="finder" aria-selected="true" class="on">Find by service or fuel</button><button type="button" role="tab" data-v="products" aria-selected="false">All products</button></div></div><style>.viewsw-wrap{display:none;justify-content:center;padding:12px 16px;background:rgba(238,241,248,.94);position:sticky;top:0;z-index:20;backdrop-filter:blur(6px)}#finder,#products{scroll-margin-top:150px}.viewsw-wrap.js{display:flex}.viewsw-wrap.p{background:#fff}.viewsw{display:inline-flex;border:1.5px solid var(--blue);background:#fff}.viewsw button{font:700 14.5px var(--body);padding:12px 22px;border:0;background:none;color:var(--blue);cursor:pointer}.viewsw button.on{background:var(--blue);color:#fff}.viewsw button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}section[hidden]{display:none!important}@media (max-width:480px){.viewsw button{padding:11px 12px;font-size:13.5px}}</style>' if SHOW_FINDER else ''}{finder_html() if SHOW_FINDER else ''}<section id="products"><div class="wrap"><p class="eyebrow">Products</p><h2>Pipe systems for energy, biogas and fuel.</h2><h3 class="pgh" id="dhs">Heating and cooling</h3><div class="grid">{''.join(c for c,g in zip(cards,CARDGRP) if g=='dhs')}</div><h3 class="pgh" id="ins">Fuel and industry</h3><div class="grid">{''.join(c for c,g in zip(cards,CARDGRP) if g=='ins')}</div><style>.pgh{{font:700 13px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--blue);margin:34px 0 14px;padding-bottom:8px;border-bottom:2px solid var(--blue)}}#products h2+.pgh{{margin-top:18px}}</style></div></section>
<section id="cad"><div class="wrap split cadrow"><div><p class="eyebrow">3D CAD and BIM</p><h2>Models for your drawings, straight from the BRUGG Pipes BIM library.</h2><p class="lead">3D CAD models and BIM objects of BRUGG Pipes products for download in your CAD format. The library opens in English in a new tab; a free account with your business email is required.</p></div><div><a class="btn solid" href="https://brugg.partcommunity.com/3d-cad-models/brugg-pipes?info=brugg&amp;cwid=6173&amp;languageIso=en" target="_blank" rel="noopener">Open the CAD / BIM library</a></div></div></section>'''
open(f'{SITE}/index.html','w',encoding='utf-8').write(page('BRUGG Pipes North America: Product Overview','',[t for t in ([('Find your system','#finder')] if SHOW_FINDER else [])+[('Products','#products'),('Configurator','configurator/'),('Academy','academy/'),('CAD / BIM','#cad'),('Contact','https://www.bruggpipes.com/us/contact/')] if not (HERO2 and t[1].startswith('#'))],body,'Values as on the BRUGG Pipes product overview. Subject to technical changes.','BRUGG Pipes North America: pre-insulated pipe systems for district heating and cooling, with data, videos and documents.'))

exec(open(ROOT+'/tools/cms.py',encoding='utf-8').read())
# ---------- helpers on product pages ----------
def info(p):
    h=rd(p); d={}
    d['band']=re.search(r'<div class="band">.*?</div></div>',h,re.S).group(0)[:-6]
    d['sub']=re.search(r'<p class="sub">(.*?)</p>',h,re.S).group(1)
    d['foot']=re.search(r'<p class="group">.*?</p><p>(.*?)</p>',h,re.S).group(1)
    rng=re.search(r'<section id="range".*?</section>',h,re.S).group(0)
    d['tables']={html.unescape(t):tb for t,tb in re.findall(r'<h3 class="sub"[^>]*>(.*?)</h3><div class="scroll">(<table[^>]*>.*?</table>)</div>',rng,re.S)}
    assert set(d['tables'])==set(TABLES[p]),p
    d['tables']=dict(TABLES[p])
    d['fine']=re.findall(r'<p class="fine">(.*?)</p>',rng,re.S)
    G=GROUPS[p]; d['G']=G; d['V']={x['id']:x for x in items(G,'videos')}; d['D']={x['id']:x for x in items(G,'documents')}
    d['vid']=_V({k:(x.get('title',''),x.get('description',''),x.get('duration',''),os.path.basename(x.get('manual') or '')[:-4]) for k,x in d['V'].items()})
    d['name']={}
    return d
def dl(d,f,label,solid=False):
    x=d['D'].get('docs/'+f)
    if not x: return ''
    return f'<a class="dl{" solid" if solid else ""}" href="{e(x["file"])}" download="{e(x.get("download_name") or os.path.basename(x["file"]))}">{label}</a>'
def vid(d,v,cap=None):
    x=d['V'].get(v)
    if not x: return ''
    dur=(' · '+e(x['duration'])) if x.get('duration') else ''
    return f'<figure><div class="videobox"><video controls preload="none" poster="{e(x.get("poster"))}" src="{e(x["file"])}"></video></div><figcaption><b>{cap or e(x.get("title"))}</b>{e(x.get("description"))}{dur}</figcaption></figure>'
def vids(d,*vs):
    f=[y for y in (vid(d,v) for v in vs) if y]
    return (f'<div class="vids{" one" if len(f)==1 else ""}">'+''.join(f)+'</div>') if f else ''
def facts(*kv): return '<ul class="facts">'+''.join(f'<li><span>{k}</span><b>{v}</b></li>' for k,v in kv)+'</ul>'
def table(tb,keep=None):
    if keep:
        rows=re.findall(r'<tr>.*?</tr>',tb,re.S); tb='<table>'+rows[0]+''.join(r for r in rows[1:] if keep(re.sub(r'<[^>]+>','',re.search(r'<td>(.*?)</td>',r,re.S).group(1))))+'</table>'
    return f'<div class="scroll">{tb}</div>'
def sec(i,eyebrow,name,lead,fx,inner,links): return f'''<section class="subp" id="{i}"><div class="wrap"><div class="subhead"><div><p class="eyebrow">{eyebrow}</p><h2>{name}</h2><p class="lead">{lead}</p><div class="links">{links}</div></div>{fx}</div>{inner}</div></section>'''
def card(n,i,img,name,tag,bullets,wide=False,usa=False):
    u='<img class="usa" src="../media/usa.png" alt="Made in USA">' if usa else ''
    return f'<a class="card{" wide" if wide else ""}" href="#{i}"><div class="pic"><img src="{img}" alt="{name}">{u}</div><div class="txt"><span class="no">{n}</span><h3>{name}</h3><span class="tag">{tag}</span><ul>'+''.join(f'<li>{b}</li>' for b in bullets)+'</ul><span class="go">View details</span></div></a>'
def subpage(p,title,h1,crumbname,intro_count,cards,sections,d,alt):
    return  # sub-product pages are switched off (decision of November 26, 2026); the landing page is the group page
    body=f'''<div class="wrap"><p class="crumb"><a href="../">Products</a> / <b>{crumbname}</b></p>
<div class="herogrid"><div><p class="eyebrow">Local and district heating</p><h1>{h1}</h1><p class="sub">{d['sub']}</p>
<div class="cta"><a class="btn solid" href="#products">Sub-products</a><a class="btn" href="product.html">Full product page</a><a class="btn" href="../configurator/">Configurator</a></div></div>
<div class="heroimg"><img src="media/hero.jpg" alt="{alt}"></div></div></div>
<div class="wrap">{d['band']}</div></div></header>
<main>
<section id="products"><div class="wrap"><p class="eyebrow">{crumbname} family</p><h2>{intro_count}</h2><div class="grid">{''.join(cards)}</div></div></section>
{''.join(sections)}'''
    tabs=[('Sub-products','#products'),('Configurator','../configurator/'),('Academy','../academy/'),('Product page','product.html'),('Installation','product.html#installation'),('Downloads','product.html#documents'),('Contact','https://www.bruggpipes.com/us/contact/')]
    open(f'{SITE}/{p}/index.html','w',encoding='utf-8').write(page(title,'../',tabs,body,d['foot'],f'{crumbname} by BRUGG Pipes: sub-products with data, videos and documents.'))
FULL='<a class="dl" href="product.html">Full product page</a>'

# ---------- CASAFLEX ----------
d=info('casaflex'); T=d['tables']; uno=T['CASAFLEX UNO, PN 16 / PN 25']; duo=T['CASAFLEX DUO, PN 16']
fine=''.join(f'<p class="note">{x}</p>' for x in d['fine'])
defs=[('uno-pn16','CASAFLEX UNO PN 16','Single pipe','¾" to 3" (DN 20 to DN 80)','232 psi (PN 16)','install-uno-pn16','manual-uno-pn16.pdf',uno,lambda s:not s.startswith('4')),
      ('uno-pn25','CASAFLEX UNO PN 25','Single pipe','¾" to 3" (DN 20 to DN 80)','362 psi (PN 25)','install-uno-pn25','manual-uno-pn25.pdf',uno,lambda s:not s.startswith('4')),
      ('uno-dn100','CASAFLEX UNO DN 100','Single pipe','4" (DN 100)','232 psi (PN 16)','install-uno-dn100','manual-uno-dn100.pdf',uno,lambda s:s.startswith('4')),
      ('duo','CASAFLEX DUO','Twin pipe','2 × ¾" to 2 × 2" (DN 20 to DN 50)','232 psi (PN 16)','install-duo','manual-duo.pdf',duo,None)]
cards=[];secs=[]
for n,(i,name,kind,size,pr,v,m,tb,keep) in enumerate(defs,1):
    cards.append(card(n,i,f'media/poster-{v}.jpg',name,kind,[size,pr,'Bolted connection fitting, no field welds'],wide=True))
    secs.append(sec(i,kind,name,f'{size}, {pr}. One narrated installation video and the original installation manual for this connection fitting.',
        facts(('Sizes',size),('Operating pressure',pr),('Installation video',d['vid'][v][2]),('Installation manual','German / English')),
        table(tb,keep)+(fine if i=='duo' else '<p class="note">Values from the CASAFLEX Technical Data Sheet, November 16, 2026.</p>')+vids(d,v),dl(d,m,'Installation manual (PDF)',True)+dl(d,'technical-data-sheet.pdf','Technical Data Sheet (PDF)')+FULL))
subpage('casaflex','CASAFLEX by BRUGG Pipes: Sub-products','CASAFLEX – Flexible Pipe for District Energy and Steam Condensate','CASAFLEX','Four sub-products. Pick yours.',cards,secs,d,'CASAFLEX laid in a curve from the trench into a building')

# ---------- PREMANT ----------
d=info('premant'); T=d['tables']; fine=''.join(f'<p class="note">{x}</p>' for x in d['fine'])
cards=[card(1,'uno','../media/premant.png','PREMANT UNO','Single pipe',['¾" to 40" (DN 20 to DN 1000)','291 °F (144 °C) continuous','22 sizes, three insulation series']),
 card(2,'duo','../media/premant.png','PREMANT DUO','Twin pipe',['2 × ¾" to 2 × 8" (DN 20 to DN 200)','266 °F (130 °C) continuous','11 sizes, two service pipes in one jacket']),
 card(3,'unlincon','media/poster-install-unlincon.jpg','UNLINCON joint casing','Field joint',['Shrink joint casing','Double sealing','Video and manual'],wide=True),
 card(4,'inducon','media/inducon-2.jpg','INDUCON welded joint','Field joint',['Joint casing welded by induction','For groundwater and difficult ground','Casing sizes 3.54 to 47.24 in (90 to 1,200 mm)'],wide=True),
 card(5,'joints','media/casing.jpg','Joints and sleeves','Data',['UNLINCON, LINCON, INDUCON, EWELCON','Design, sizes, technical data','Technical Data Sheet Joints'],wide=True),
 card(6,'installation','media/poster-install-pipe.jpg','Installation and training','Videos',['Pipe installation in ten steps','Online training: planning and statics','Installation Manual'],wide=True)]
secs=[sec('uno','Single pipe','PREMANT UNO','22 single-pipe sizes from ¾" to 40" (DN 20 to DN 1000). Steel service pipe, polyurethane foam and PE jacket, bonded into one unit to EN 253.',
   facts(('Sizes','¾" to 40" (DN 20 to DN 1000)'),('Continuous temperature','291 °F (144 °C)'),('Operating pressure','580 / 362 / 232 psi (40 / 25 / 16 bar), by size*'),('Standards','EN 253, EN 448, EN 488, EN 489, EN 13941')),
   table(T['PREMANT UNO'])+fine+'<p class="note">* At 248 °F (120 °C), UNO: 580 psi (40 bar) for ¾" to 12" (DN 20 to DN 300), 362 psi (25 bar) for 14" to 20" (DN 350 to DN 500), 232 psi (16 bar) for 24" to 32" (DN 600 to DN 800); 36" and 40" on request. DUO: 362 psi (25 bar). Higher temperatures on request.</p>',dl(d,'technical-data-sheet.pdf','Technical Data Sheet (PDF)',True)+dl(d,'catalog-uno.pdf','Catalog UNO (PDF)')+FULL),
 sec('duo','Twin pipe','PREMANT DUO','11 twin-pipe sizes from 2 × ¾" to 2 × 8". Two service pipes in one jacket.',
   facts(('Sizes','2 × ¾" to 2 × 8" (DN 20 to DN 200)'),('Continuous temperature','266 °F (130 °C)'),('Operating pressure','362 psi (25 bar)'),('Standard','EN 15698')),
   table(T['PREMANT DUO, two service pipes in one jacket'])+'',dl(d,'technical-data-sheet.pdf','Technical Data Sheet (PDF)',True)+dl(d,'catalog-duo.pdf','Catalog DUO (PDF)')+FULL),
 sec('unlincon','Field joint','UNLINCON joint casing','Non-crosslinked shrink joint casing. Sealing tape inside, shrink sleeves outside: every casing is sealed twice. Joint casings are installed by trained personnel; BRUGG trains your crew if needed.',
   facts(('Type','Shrink joint casing, double sealing'),('Installation video',d['vid']['install-unlincon'][2]),('Manual','Original (German / English) and English edition')),
   vids(d,'install-unlincon'),dl(d,'manual-unlincon-en.pdf','Manual, English edition (PDF)',True)+dl(d,'manual-unlincon.pdf','Manual, original (PDF)')+dl(d,'technical-data-sheet-joints.pdf','Joints data sheet (PDF)')),
 sec('inducon','Field joint','INDUCON welded joint','For groundwater, pressurized water and difficult ground. A stainless steel mesh band is heated without contact and welds the joint casing to the jacket all the way round. No wires leave the joint, so there is no path for moisture.',
   facts(('Casing pipe sizes','3.54 to 47.24 in (90 to 1,200 mm)'),('Welding generator','WG-2.0, 230 V, run from a power generator'),('Generator weight','19.8 lb (9 kg)'),('Self-training','Online course in the Academy')),
   '<div class="figs three photo"><figure><img src="media/inducon-1.jpg" alt="Welding band on the jacket"><figcaption><b>1. Fit the welding band</b>Patented hooks hold the band without staples or nails. The jacket stays undamaged.</figcaption></figure><figure><img src="media/inducon-2.jpg" alt="Induction coil on the joint casing"><figcaption><b>2. Weld automatically</b>The generator detects the coil and runs the weld. One person carries the 19.8 lb (9 kg) generator.</figcaption></figure><figure><img src="media/inducon-3.jpg" alt="Pressure test of the joint"><figcaption><b>3. Test and record</b>Every joint is pressure tested. Welding data is read out online for the record.</figcaption></figure></div>',
   '<a class="dl solid" href="../academy/inducon/">Online course</a>'+dl(d,'inducon-operating-instructions.pdf','Operating instructions (PDF)')+dl(d,'inducon-brochure.pdf','INDUCON brochure (PDF)')+'<a class="dl" href="https://youtu.be/NgTGAVtfx0I" target="_blank" rel="noopener">INDUCON video on YouTube</a>'+dl(d,'technical-data-sheet-joints.pdf','Joints data sheet (PDF)')),
 sec('joints','Data','Joints and sleeves','UNLINCON, LINCON, INDUCON and EWELCON joint casings, with reduction, fitting and end sleeves: design, sizes and technical data in one data sheet.',
   facts(('Document','Technical Data Sheet Joints, 4 pages')),'',dl(d,'technical-data-sheet-joints.pdf','Technical Data Sheet Joints (PDF)',True)+FULL),
 sec('installation','Videos','Installation and training','Pipe installation from the truck to the backfilled trench in ten steps, and the online training on planning, statics, handling and trench.',
   facts(('Pipe installation video',d['vid']['install-pipe'][2]),('Online training',d['vid']['install-training'][2]),('Installation Manual','8 pages, draft')),
   vids(d,'install-pipe','install-training'),dl(d,'manual-installation.pdf','Installation Manual (PDF)',True)+'<a class="dl" href="product.html#installation">All installation content</a>')]
subpage('premant','PREMANT by BRUGG Pipes: Sub-products','PREMANT – Rigid District Heating Pipe from a Top Manufacturer','PREMANT','Six sub-products and services. Pick yours.',cards,secs,d,'PREMANT pipes stacked on site')

# ---------- CALPEX ----------
d=info('calpex'); T=d['tables']; fine=''.join(f'<p class="note">{x}</p>' for x in d['fine'])
P=[('uno-sdr9','CALPEX PUR-KING UNO, SDR 9','Single pipe, ASTM','CALPEX PUR-KING UNO, SDR 9 (ASTM)','¾" to 2", ASTM F876 / F877, NSF 61','160 psi at 73.4 °F, 100 psi at 180 °F, 80 psi at 200 °F'),
   ('duo-sdr9','CALPEX PUR-KING DUO, SDR 9','Twin pipe, ASTM','CALPEX PUR-KING DUO, SDR 9 (ASTM)','2 × ¾" to 2 × 2", ASTM F876 / F877, NSF 61','160 psi at 73.4 °F, 100 psi at 180 °F, 80 psi at 200 °F'),
   ('uno-sdr11','CALPEX PUR-KING UNO, SDR 11','Single pipe, metric','CALPEX PUR-KING UNO, SDR 11 (metric)','25 to 140 mm carrier pipe','125 psi at 73 °F, 80 psi at 180 °F, 65 psi at 200 °F'),
   ('duo-sdr11','CALPEX PUR-KING DUO, SDR 11','Twin pipe, metric','CALPEX PUR-KING DUO, SDR 11 (metric)','2 × 25 to 2 × 63 mm carrier pipe','125 psi at 73 °F, 80 psi at 180 °F, 65 psi at 200 °F')]
cards=[];secs=[]
for n,(i,name,kind,tt,size,pr) in enumerate(P,1):
    nt=len(re.findall('<tr>',T[tt]))-1
    cards.append(card(n,i,'../media/calpex.png',name,kind,[size,f'{nt} types','203 °F (95 °C) maximum'],usa=False))
    secs.append(sec(i,kind,name,f'{nt} types. PEX-a carrier pipe with EVOH oxygen barrier, polyurethane foam and corrugated LLD-PE jacket in one bonded piece.',
      facts(('Range',size),('Maximum operating temperature','203 °F (95 °C)'),('Pressure',pr),('Thermal expansion','Self-compensating')),
      table(T[tt])+fine,dl(d,'technical-data-sheet.pdf','Technical Data Sheet (PDF)',True)+dl(d,'manual-01.pdf','Installation Manual (PDF)')+FULL))
cards.append(card(5,'installation','media/poster-install-01.jpg','General installation','Video and manual',['Laying, pipe ends, fittings','Wall entry, pressure test',d['vid']['install-01'][2]],wide=True))
cards.append(card(6,'accessories','media/poster-install-02.jpg','Accessories and tools','10 items',['Connecting socket, shells, chamber','Laying, unwinding, press and squeeze-off tools','One video and one manual each'],wide=True))
secs.append(sec('installation','Video and manual','General installation','Laying, pipe ends, fittings, connecting socket, wall entry and pressure test. Installation is done by trained personnel; BRUGG offers training on site or online.',
   facts(('Installation video',d['vid']['install-01'][2]),('Installation Manual','11 pages')),vids(d,'install-01'),dl(d,'manual-01.pdf','Installation Manual (PDF)',True)+'<a class="dl" href="product.html#installation">All installation content</a>'))
acc=''; _acc=[x for k,x in d['V'].items() if k not in ('install-01','product')]
for x in _acc:
    m=os.path.basename(x.get('manual') or '')
    acc+=f'<article><img src="{e(x.get("poster"))}" alt="{e(x.get("title"))}" loading="lazy"><div><h4>{e(x.get("title"))}</h4><p>{e(x.get("description"))} · {e(x.get("duration"))}</p><div class="links"><button type="button" class="dl" data-play="{e(x["file"])}" data-poster="{e(x.get("poster"))}" data-target="accplayer" data-title="{e(x.get("title"))}" data-dur="{e(x.get("duration"))}">Watch video</button>{dl(d,m,"Manual (PDF)") if m else ""}</div></div></article>'
_f=_acc[0] if _acc else {'file':'','poster':'','title':'','duration':''}
secs.append(sec('accessories','Accessories and tools','Joints, shells, chamber and tools','Ten accessories and tools for CALPEX, each with a narrated step-by-step video and its own installation manual.',
   facts(('Items',str(len(_acc))),('Per item','1 video, 1 installation manual (PDF)')),
   f'<div class="player"><div class="videobox"><video id="accplayer" controls preload="none" poster="{e(_f.get("poster"))}" src="{e(_f["file"])}"></video></div><p id="accplayer-cap"><b>{e(_f.get("title"))}</b> · {e(_f.get("duration"))}</p></div><div class="acc">{acc}</div>',FULL))
subpage('calpex','CALPEX by BRUGG Pipes: Sub-products','CALPEX – Flexible Pre-Insulated PEX Pipe for District Heating and Cooling','CALPEX','Four pipe series, general installation and ten accessories.',cards,secs,d,'CALPEX PUR-KING coil on site')

# ---------- ARMOPEX ----------
d=info('armopex'); T=d['tables']; fine=''.join(f'<p class="note">{x}</p>' for x in d['fine'])
cards=[card(1,'uno','../media/armopex.jpg','ARMOPEX UNO','Single pipe',['Seven sizes, 40/91 to 125/182','174 psi (12 bar)','185 °F (85 °C) continuous']),
 card(2,'connectors','media/fit-coupling.png','Clamp connectors','Fittings',['Male thread, weld end','Coupling, T-connector','Installed without special tools'],wide=True),
 card(3,'installation','media/poster-install-en.jpg','Installation','Videos and manual',['Screw fitting, step by step','English narration','Installation Manual, US edition'],wide=True)]
secs=[sec('uno','Single pipe','ARMOPEX UNO','Seven sizes in coils. Aramid-reinforced PE-Xa carrier pipe with aluminum oxygen barrier, PUR foam and LLDPE jacket.',
   facts(('Sizes','40/91 to 125/182'),('Operating pressure','174 psi (12 bar)'),('Continuous temperature','185 °F (85 °C)'),('Peak temperature','239 °F (115 °C) for 100 h')),
   table(T['ARMOPEX UNO'])+fine+'<h3 class="sub">Trench, two pipes</h3>'+table(T['Trench, two pipes']),dl(d,'technical-data-sheet.pdf','Technical Data Sheet (PDF)',True)+dl(d,'catalog.pdf','Catalog (PDF)')+FULL),
 sec('connectors','Fittings','Clamp connectors','Clamp connectors with steel insert, brass clamp and stainless steel bolts, installed without special tools. Also available: 90° house entry bends, pre-insulated T-connections, clip shells, connecting sockets, end caps and wall seals.',
   facts(('System','One screw fitting system for all seven sizes'),('Document','Fittings and Accessories Data, 3 pages')),
   '<div class="figs"><figure><img src="media/fit-thread.png" alt="Clamp connector with male thread"><figcaption><b>Male thread</b>1¼ in to 4 in</figcaption></figure><figure><img src="media/fit-weld.png" alt="Clamp connector with weld end"><figcaption><b>Weld end</b>Steel insert, weldable</figcaption></figure><figure><img src="media/fit-coupling.png" alt="Clamp coupling"><figcaption><b>Coupling</b>Straight or 90°</figcaption></figure><figure><img src="media/fit-tee.png" alt="Clamp T-connector"><figcaption><b>T-connector</b>Branch, equal</figcaption></figure></div>',
   dl(d,'fittings-and-accessories-data.pdf','Fittings and Accessories Data (PDF)',True)+FULL),
 sec('installation','Videos and manual','Installation','One screw fitting system for all seven sizes. The narrated video follows the installation manual step by step. Installation only by trained personnel; training is offered on site or online.',
   facts(('Video, English',d['vid']['install-en'][2]),('Manual','US edition and factory original')),
   vids(d,'install-en'),dl(d,'installation-manual.pdf','Installation Manual, US edition (PDF)',True)+dl(d,'installation-manual-original.pdf','Factory original (PDF)')+dl(d,'unloading-and-storage.pdf','Unloading and Storage (PDF)'))]
subpage('armopex','ARMOPEX by BRUGG Pipes: Sub-products','ARMOPEX – Flexible Pipe for Medium-Pressure District Heating','ARMOPEX','Pipe, connectors and installation.',cards,secs,d,'ARMOPEX pipes in the trench')

# ---------- patch product pages ----------
TITLE={'casaflex':'CASAFLEX by BRUGG Pipes','premant':'PREMANT by BRUGG Pipes','calpex':'CALPEX by BRUGG Pipes','armopex':'ARMOPEX by BRUGG Pipes','bioflex':'BIOFLEX by BRUGG Pipes','secon-x':'SECON-X by BRUGG Pipes','flexwell-hl':'FLEXWELL-HL by BRUGG Pipes','inducon':'INDUCON by BRUGG Pipes'}
for p,t in TITLE.items():
    h=rd(p); N=p.upper()
    h=h.replace('<meta charset="utf-8">','<meta charset="utf-8">'+CSPMETA,1)
    h=re.sub(r'<title>.*?</title>',f'<title>{t}</title><link rel="icon" href="../media/logo.png">',h,count=1)
    h=h.replace('<a class="brand" href="#top">','<a class="brand" href="../">')
    h=h.replace('<a href="https://www.bruggpipes.com/us/products/" target="_blank" rel="noopener">All products</a>',f'<a href="../">All products</a><a href="../configurator/">Configurator</a><a href="../academy/">Academy</a><a href="https://brugg.partcommunity.com/3d-cad-models/brugg-pipes?info=brugg&amp;cwid=6173&amp;languageIso=en" target="_blank" rel="noopener">CAD / BIM library</a>')
    par=GROUPS[p].get('parent')
    crumb=f'<a href="../" style="color:inherit">Products</a> / '+(f'<a href="../{par}/" style="color:inherit">{e(GROUPS[par]["name"])}</a> / <a href="../{par}/#inducon" style="color:inherit">Accessories</a> / ' if par else '')+f'<b>{N}</b>'
    h=re.sub(r'<p class="crumb">.*?</p>',f'<p class="crumb">{crumb}</p>',h,count=1,flags=re.S)
    h=re.sub(r'(<a class="dl[^"]*" href="[^"]+" target="_blank" rel="noopener")( data-file="[^"]+" data-name="([^"]+)")',lambda m:f'{m.group(1)} download="{m.group(3)}"{m.group(2)}',h)
    for t,tb in re.findall(r'<h3 class="sub"[^>]*>(.*?)</h3><div class="scroll">(<table[^>]*>.*?</table>)</div>',h,re.S):
        if html.unescape(t) in TABLES.get(p,{}): h=h.replace(tb,TABLES[p][html.unescape(t)])
    h=apply_group(h,GROUPS[p],p)
    h=collapse_ranges(h)
    h=h.replace(' oncontextmenu="return false"','')
    js=[]
    h=re.sub(r'<script>(.*?)</script>',lambda m:(js.append(m.group(1)),'')[1],h,flags=re.S)
    if not os.path.exists(f'{SITE}/{p}/docs/guide-specification.docx'): h=re.sub(r'<li>(?:(?!</li>).)*guide-specification\.docx(?:(?!</li>).)*</li>','',h,flags=re.S)
    js.append('''(function(){var q=new URLSearchParams(location.search).get('v');if(!q)return;var t=document.querySelector('.tab[data-v="'+q.replace(/[^a-z0-9-]/g,'')+'"]');if(t)t.click();})();''')
    if 'data-rng="toggle"' in h: js.append('''(function(){var a=document.querySelector('[data-rng="toggle"]');if(!a)return;var d=[].slice.call(document.querySelectorAll('details.rng'));function upd(){var o=d.every(function(x){return x.open});a.textContent=o?'Hide all sizes':'Show all sizes';}a.addEventListener('click',function(e){e.preventDefault();var o=!d.every(function(x){return x.open});d.forEach(function(x){x.open=o});upd();});d.forEach(function(x){x.addEventListener('toggle',upd)});})();''')
    open(f'{SITE}/{p}/product.js','w',encoding='utf-8').write('"use strict";\n'+'\n'.join(js))
    h=h.replace('src="media/logo.png"','src="/media/logo.png"')
    h=h.replace('</body>','<script src="product.js" defer></script>\n</body>')
    h=h.replace('<a href="#contact">Contact</a>','<a href="/contact/">Contact</a>').replace('<a href="https://www.bruggpipes.com/us/" target="_blank" rel="noopener"><small>Web</small><b>bruggpipes.com</b></a>','<a href="https://www.bruggpipes.com/us/contact/" target="_blank" rel="noopener"><small>Contact page</small><b>bruggpipes.com/us/contact</b></a>')
    h=h.replace('<a href="https://www.bruggpipes.com/us/t-c/">Terms and conditions</a></p>','<a href="https://www.bruggpipes.com/us/t-c/">Terms and conditions</a></p>'+SOC)
    h=h.replace('<a class="btn" href="#documents">Downloads</a></div>','<a class="btn" href="#documents">Downloads</a><a class="btn" href="../configurator/">Configurator</a></div>',1)
    h=restyle(h,'../','products',t,f'{N} by BRUGG Pipes: data, videos and documents for North America.')
    h=cost_tips(h,p)
    h=explorer(h,p)
    h=pt_section(h,p)
    h=support(h,p)
    h=slim_hero(h,p)
    h=install_tweaks(h,p)
    if p=='inducon': h=h.replace('<div class="cta"><a class="btn solid" href="#video">Watch the video</a>','<div class="cta"><a class="btn solid" href="'+quote_href('INDUCON')+'">Request a quote</a><a class="btn" href="#video">Watch the video</a>',1).replace('Training and certification</a></div>','Training and certification</a>'+QLINE+'</div>',1)
    open(f'{SITE}/{p}/index.html','w',encoding='utf-8').write(h)
# ---------- BIOFLEX sizing tool (calculates in the browser, same header and footer as all pages) ----------
if os.path.exists(SRC+'/bioflex-sizing.html'):
    h=rd('bioflex-sizing')
    h=h.replace('<meta charset="utf-8">','<meta charset="utf-8">'+CSPMETA,1)
    h=re.sub(r'<p class="crumb">.*?</p>','<p class="crumb"><a href="../" style="color:inherit">Products</a> / <a href="./" style="color:inherit">BIOFLEX</a> / <b>Sizing tool</b></p>',h,count=1,flags=re.S)
    h=h.replace('<a class="brand" href="#top">','<a class="brand" href="../">').replace('src="media/logo.png"','src="/media/logo.png"').replace('href="index.html','href="./')
    h=restyle(h,'../','products','BIOFLEX Sizing Tool by BRUGG Pipes','BIOFLEX sizing tool: heating pipe for digesters, calculated in the browser.')
    js=[]
    h=re.sub(r'<script>(.*?)</script>',lambda m:(js.append(m.group(1)),'')[1],h,flags=re.S)
    open(f'{SITE}/bioflex/sizing.js','w',encoding='utf-8').write('"use strict";\n'+'\n'.join(js))
    open(f'{SITE}/bioflex/sizing.html','w',encoding='utf-8').write(h.replace('</body>','<script src="sizing.js" defer></script>\n</body>'))
exec(open(ROOT+'/tools/configurator.py',encoding='utf-8').read())
build_extra()
def _imgsize(pth):
    """pixel size of a PNG, JPEG, GIF or WebP file without any library (the Netlify build has none); (0,0) if unknown"""
    import struct
    try:
        with open(pth,'rb') as f: b=f.read()
    except OSError: return 0,0
    try:
        if b[:8]==b'\x89PNG\r\n\x1a\n': return struct.unpack('>II',b[16:24])
        if b[:6] in (b'GIF87a',b'GIF89a'): return struct.unpack('<HH',b[6:10])
        if b[:4]==b'RIFF' and b[8:12]==b'WEBP':
            if b[12:16]==b'VP8X': return 1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')
            if b[12:16]==b'VP8 ': w,h=struct.unpack('<HH',b[26:30]); return w&0x3fff,h&0x3fff
            if b[12:16]==b'VP8L': v=int.from_bytes(b[21:25],'little'); return (v&0x3fff)+1,((v>>14)&0x3fff)+1
        if b[:2]==b'\xff\xd8':
            i=2
            while i+9<len(b):
                if b[i]!=0xFF: i+=1; continue
                m=b[i+1]
                if m in (0xD8,0x01) or 0xD0<=m<=0xD7: i+=2; continue
                n=struct.unpack('>H',b[i+2:i+4])[0]
                if 0xC0<=m<=0xCF and m not in (0xC4,0xC8,0xCC): h,w=struct.unpack('>HH',b[i+5:i+9]); return w,h
                i+=2+n
    except Exception: pass
    return 0,0
# picture zoom on every public page (products, academy, tools); the script skips logos, icons and pictures inside links
import glob as _g
for _f in _g.glob(SITE+'/**/*.html',recursive=True):
    if '/admin/' in _f or _f.endswith('/404.html'): continue
    _h=open(_f,encoding='utf-8').read()
    _o=_h
    if 'assets/zoom.js' not in _h and '</body>' in _h: _h=_h.replace('</body>','<script src="/assets/zoom.js" defer></script>\n</body>',1)
    # pictures below the first section load only when the visitor scrolls near them (saves mobile data on long product pages)
    _i=[m.start() for m in re.finditer(r'<section\b',_h)]
    if len(_i)>1: _h=_h[:_i[1]]+re.sub(r'(?<!<div class="xp-stage">)<img (?![^>]*\bloading=)(?![^>]*logo)','<img loading="lazy" decoding="async" ',_h[_i[1]:])
    # lazy pictures carry their pixel size, so the browser keeps their place free and the page does not jump while they load
    def _dim(m,_f=_f):
        t=m.group(0)
        if ' width=' in t or ' height=' in t: return t
        s_=re.search(r'\bsrc="([^"?#]+)"',t)
        if not s_ or s_.group(1).startswith(('http','data:')): return t
        pth=SITE+s_.group(1) if s_.group(1).startswith('/') else os.path.normpath(os.path.join(os.path.dirname(_f),s_.group(1)))
        w_,h_=_imgsize(pth)
        if not w_: return t
        return t[:-1]+f' width="{w_}" height="{h_}">'
    _h=re.sub(r'<img loading="lazy"[^>]*>',_dim,_h)
    if _h!=_o: open(_f,'w',encoding='utf-8').write(_h)
import docadmin; _dn,_db=docadmin.build(); print('document management:',_dn,'documents,',_db,'need attention')
# ---------- document list for the BRUGG Product Submittal Tool: the same public files the product pages link to ----------
def _doclist():
    import hashlib
    docs=[]
    for slug,G in GROUPS.items():
        if G.get('status')!='live': continue
        for d in G.get('documents') or []:
            f=d.get('file') or ''
            if not f.startswith('/') or not os.path.isfile(SITE+f): continue
            b=open(SITE+f,'rb').read()
            docs.append({'group':slug,'product':G.get('name') or slug,'title':d.get('title') or '','description':d.get('description') or '','note':d.get('note') or '',
                         'file':f,'name':d.get('download_name') or os.path.basename(f),'size':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    os.makedirs(SITE+'/data',exist_ok=True)
    json.dump({'type':'bruggpipes-documents','format':1,'site':'https://bruggpipes-us.netlify.app','note':'Public documents of the product pages, for the BRUGG Product Submittal Tool. Generated by tools/build.py.','documents':docs},
              open(SITE+'/data/documents.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    return len(docs)
print('document list for the submittal tool:',_doclist(),'documents')
import contact; contact.build(page); print('contact page: ok')
import extra; extra.build(page); print('applications and references pages: ok')
print('built;',len(set(MISSING)),'files referenced in data/ are not in site/ and are hidden')

# ---------- every page with the site header gets the compact sticky header script ----------
for _r,_d,_f in os.walk(SITE):
    for _n in _f:
        if _n.endswith('.html'):
            _p=os.path.join(_r,_n); _h=open(_p,encoding='utf-8').read()
            if 'class="top"' in _h and '/assets/header.js' not in _h and '</body>' in _h:
                open(_p,'w',encoding='utf-8').write(_h.replace('</body>','<script src="/assets/header.js" defer></script>\n</body>',1))
