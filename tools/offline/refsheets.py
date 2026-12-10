"""Reference sheets (PDF, US Letter) for the U.S. reference projects. Run locally: python3 tools/offline/refsheets.py
Reads references.us in data/groups/*.json; writes the files named in "pdf". Needs Playwright with Chrome and Pillow (not needed for the site build)."""
import json, os, glob, html, base64, io, asyncio, datetime
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
e=lambda s: html.escape(str(s or ''))
def logo(white):
    im=Image.open(ROOT+'/site/media/logo.png').convert('RGB'); a=im.convert('L').point(lambda v:255-v)
    out=Image.new('RGBA',im.size,(255,255,255,0)); out.paste(Image.new('RGB',im.size,'#FFFFFF') if white else im,(0,0),a)
    b=io.BytesIO(); out.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
CSS='''@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Inter,Arial,sans-serif;color:#16181D;font-size:9.6pt;line-height:1.5}
.pg{width:8.5in;height:11in;position:relative;page-break-after:always;overflow:hidden}.in{padding:0 .6in}
.head{background:#293D91;color:#fff;padding:.42in .6in .4in}.head img{height:.5in;display:block;margin-bottom:.3in}.lab{font-size:8pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin:0 0 .09in}
.head h1{font-size:23pt;line-height:1.14;margin:0 0 .08in;font-weight:700;max-width:6.6in}.head p.pl{margin:0;font-size:10.4pt}
.g1{display:grid;grid-template-columns:3.15in 1fr;gap:.34in;margin-top:.34in}.g1 img{width:3.15in;height:4.2in;object-fit:cover;display:block}
.lead{font-size:10.4pt;line-height:1.5;margin:0 0 .2in}.facts{display:grid;grid-template-columns:1fr 1fr;gap:.1in;margin:0;padding:0;list-style:none}.facts li{background:#EEF1F8;padding:.13in .15in}.facts b{display:block;color:#293D91;font-size:13pt;line-height:1.15;margin-bottom:.03in}.facts span{font-size:8.6pt;line-height:1.35;display:block}
.sl{color:#293D91;font-size:8pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin:.26in 0 .07in}.secs h2{font-size:11pt;margin:.14in 0 .03in}.secs p{margin:0}
.h2{display:flex;justify-content:space-between;align-items:center;border-bottom:1.2pt solid #16181D;padding:.42in 0 .1in;margin:0 .6in;font-size:8.6pt;font-weight:700}.h2 img{height:.3in}
table{width:100%;border-collapse:collapse;border-top:1.2pt solid #16181D}th,td{text-align:left;vertical-align:top;padding:.065in .04in;border-bottom:.6pt solid #C9CED8;font-size:8.8pt;line-height:1.4}th{width:1.45in;font-weight:700}
.pics{display:grid;grid-template-columns:repeat(3,1fr);gap:.16in}.pics figure{margin:0}.pics img{width:100%;height:3.5in;object-fit:cover;display:block}.pics figcaption{font-size:7.6pt;color:#4A5160;line-height:1.35;margin-top:.05in}
.box{background:#EEF1F8;padding:.16in .2in;margin-top:.26in;display:flex;justify-content:space-between;gap:.3in;align-items:center}.box b{color:#293D91;font-size:11pt}.box span{font-size:9pt}
.foot{position:absolute;left:.6in;right:.6in;bottom:.34in;border-top:.6pt solid #C9CED8;padding-top:.08in;font-size:6.6pt;color:#4A5160;display:flex;justify-content:space-between;gap:.2in;white-space:nowrap}.src{position:absolute;left:.6in;right:.6in;bottom:.62in;font-size:7pt;color:#4A5160}'''
def sheet(G,x,date,us=True):
    name=x.get('label') or G.get('name'); im=x['images']; src=lambda u:'file://'+ROOT+'/site'+u
    foot=lambda n:f'<p class="src">{e(x.get("source"))}</p><div class="foot"><span>Reference project: {e(x["name"])}</span><span>Page {n} of 2</span><span>BRUGG Pipes · bruggpipes.com · sales.bpna@brugg.com · +1 815 927 7355</span><span>{date}</span></div>'
    facts=''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in x['facts'])
    secs=''.join(f'<h2>{e(h)}</h2><p>{e(t)}</p>' for h,t in x['sections'])
    rows=''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a,b in x['table'])
    pics=''.join(f'<figure><img src="{src(u)}"><figcaption>{e(a)}</figcaption></figure>' for u,a in im[1:4])
    t=x['title']
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Reference project: {e(x["name"])}</title><style>{CSS}</style></head><body>'
            f'<div class="pg"><div class="head"><img src="{logo(True)}" alt="BRUGG Pipes"><p class="lab">{"U.S. reference project" if us else "Reference project"} · {e(name)}</p><h1>{e(x.get("headline") or x["name"]+": "+t[0].lower()+t[1:]+".")}</h1><p class="pl">{e(x["name"])+" · " if x.get("headline") else ""}{e(x.get("place"))}{" · "+e(x.get("year")) if x.get("year") else ""} · {e(x.get("application"))}</p></div>'
            f'<div class="in"><div class="g1"><img src="{src(x.get("sheet_image") or im[0][0])}"><div><p class="lead">{e(x["text"])}</p><ul class="facts">{facts}</ul><p class="sl">Project data</p><table>{rows}</table></div></div></div>{foot(1)}</div>'
            f'<div class="pg"><div class="h2"><span>{e(name)} reference project · {e(x["name"])}</span><img src="{logo(False)}" alt="BRUGG Pipes"></div><div class="in"><div class="secs" style="margin-top:.2in">{secs}</div><p class="sl">On site</p><div class="pics">{pics}</div>'
            f'<div class="box"><b>Planning a similar project?</b><span>sales.bpna@brugg.com · +1 815 927 7355 · bruggpipes.com</span></div></div>{foot(2)}</div></body></html>')
async def main():
    from playwright.async_api import async_playwright
    date=datetime.date.today().strftime('%B %Y')
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        for f in sorted(glob.glob(ROOT+'/data/groups/*.json')):
            G=json.load(open(f,encoding='utf-8'))
            R=G.get('references') or {}
            for x,us in [(x,True) for x in R.get('us') or []]+[(x,False) for x in R.get('items') or []]:
                if not x.get('pdf'): continue
                tmp=f'/tmp/refsheet-{x["id"]}.html'; open(tmp,'w',encoding='utf-8').write(sheet(G,x,date,us))
                pg=await b.new_page(); await pg.goto('file://'+tmp); await pg.wait_for_load_state('networkidle')
                out=ROOT+'/site'+x['pdf']; os.makedirs(os.path.dirname(out),exist_ok=True)
                await pg.pdf(path=out,width='8.5in',height='11in',print_background=True); await pg.close(); print(out)
        await b.close()
asyncio.run(main())
