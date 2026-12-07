"""Document overview for the content manager: /admin/documents/ (generated on every build)."""
import json, os, re, html, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE=ROOT+'/site'
e=lambda x: html.escape(str(x if x is not None else ''))
MON={m:i for i,m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],1)}
NAME=re.compile(r'^(\d+(?:\.\d+)?)_([A-Z]{2,5})_(.+)_(\d{4}) ([A-Z][a-z]{2})\.([A-Za-z0-9]+)$')
def pages(path):
    if not path.lower().endswith('.pdf'): return None
    try:
        b=open(path,'rb').read()
        m=re.findall(rb'/Type\s*/Pages\b[^>]*?/Count\s+(\d+)',b) or re.findall(rb'/Count\s+(\d+)[^>]*?/Type\s*/Pages\b',b)
        if m: return max(int(x) for x in m)
        n=len(re.findall(rb'/Type\s*/Page(?![s\w])',b)); return n or None
    except Exception: return None
def size(n):
    return f'{n/1048576:.1f} MB' if n>=1048576 else f'{max(1,round(n/1024))} KB'
def load(kind):
    out=[]
    for f in sorted(os.listdir(f'{ROOT}/data/{kind}')):
        if f.endswith('.json'):
            g=json.load(open(f'{ROOT}/data/{kind}/{f}',encoding='utf-8')); out.append((f[:-5],g))
    return out
def build():
    today=datetime.date.today(); rows=[]; prods=[]
    for kind,coll in (('groups','groups'),('academy','academy')):
        for slug,g in load(kind):
            if kind=='groups' and g.get('status')!='live': continue
            name=g.get('name') or g.get('title') or slug; prods.append((slug,name))
            for d in g.get('documents') or []:
                fp=SITE+(d.get('file') or ''); ok=bool(d.get('file')) and os.path.isfile(fp)
                dn=d.get('download_name') or ''; m=NAME.match(dn); issues=[]
                if not ok: issues.append('File missing')
                if not dn: issues.append('No download name')
                elif not m: issues.append('Name does not follow the rule')
                age=None
                if m:
                    try: age=(today.year-int(m.group(4)))*12+today.month-MON[m.group(5)]
                    except KeyError: issues.append('Month not recognised')
                    if age is not None and age>12: issues.append(f'Edition {m.group(4)} {m.group(5)}: older than 12 months')
                if re.search(r'\bdraft\b',(d.get('note') or '')+' '+(d.get('title') or ''),re.I): issues.append('Marked as draft')
                if (d.get('file') or '').startswith('http'): ok=True; issues=[i for i in issues if i!='File missing']
                ext=(os.path.splitext(d.get('file') or '')[1][1:] or '').upper()
                rows.append(dict(slug=slug,name=name,coll=coll,title=d.get('title') or '',desc=d.get('description') or '',note=d.get('note') or '',
                    file=d.get('file') or '',dn=dn,stage=m.group(1) if m else '',code=m.group(2) if m else '',ed=f'{m.group(5)} {m.group(4)}' if m else '',
                    ext=ext,size=size(os.path.getsize(fp)) if ok and os.path.isfile(fp) else '',pages=pages(fp) if ok and os.path.isfile(fp) else None,
                    lib=d.get('library') or '',issues=issues))
    n=len(rows); bad=sum(1 for r in rows if r['issues'])
    opts=''.join(f'<option value="{e(s)}">{e(nm)}</option>' for s,nm in prods)
    stages=sorted({r['stage'] for r in rows if r['stage']},key=lambda x:float(x))
    sopt=''.join(f'<option value="{e(s)}">Stage {e(s)}</option>' for s in stages)
    tr=''
    for r in rows:
        st='<span class="ok">OK</span>' if not r['issues'] else ''.join(f'<span class="warn">{e(i)}</span>' for i in r['issues'])
        edit=f'/admin/#/collections/{r["coll"]}/entries/{r["slug"]}'
        tr+=(f'<tr data-p="{e(r["slug"])}" data-s="{e(r["stage"])}" data-i="{1 if r["issues"] else 0}" data-q="{e((r["name"]+" "+r["title"]+" "+r["dn"]+" "+r["desc"]).lower())}">'
             f'<td data-l="Product"><b>{e(r["name"])}</b></td><td data-l="Stage">{e(r["stage"]) or "–"}</td>'
             f'<td data-l="Document"><b>{e(r["title"])}</b><small>{e(r["desc"])}</small></td>'
             f'<td data-l="Download name"><code>{e(r["dn"]) or "–"}</code></td><td data-l="Edition">{e(r["ed"]) or "–"}</td>'
             f'<td data-l="File">{e(r["ext"])}{" · "+e(r["size"]) if r["size"] else ""}{" · "+str(r["pages"])+" p." if r["pages"] else ""}</td>'
             f'<td data-l="Check">{st}</td>'
             f'<td data-l="Actions" class="act"><a href="{e(r["file"])}" target="_blank" rel="noopener">Open</a><a href="{e(edit)}">Edit or replace</a></td></tr>')
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'none'; form-action 'none'; base-uri 'self'; object-src 'none'">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>BRUGG Pipes: document management</title><link rel="icon" href="/media/logo.png"><link rel="stylesheet" href="docs.css"></head>
<body><header><img src="/media/logo.png" alt="BRUGG Pipes"><div><b>Document management</b><span>All documents on bruggpipes-us, with checks. Built {stamp}.</span></div>
<nav><a href="/admin/">Content manager</a><a href="/">Site</a></nav></header>
<main>
<section class="kpi"><div><b>{n}</b><span>documents</span></div><div><b>{len(prods)}</b><span>products and courses</span></div><div class="{ 'bad' if bad else 'good'}"><b>{bad}</b><span>need attention</span></div><div><b>{n-bad}</b><span>OK</span></div></section>
<section class="how"><h2>How to</h2><ol>
<li><b>Replace a document:</b> click <i>Edit or replace</i>, open the document in the list, choose the new file, adjust the download name and the edition month, then <i>Publish</i>. The site rebuilds in about two minutes.</li>
<li><b>Add a document:</b> open the product in the content manager, <i>Data sheets and documents</i>, <i>Add</i>.</li>
<li><b>Naming rule:</b> <code>[Stage]_[Code]_[Document]_[Year Month].pdf</code>, for example <code>3_CPX_Technical Data Sheet_2026 Nov.pdf</code>.</li>
<li><b>Before publishing:</b> footer without street address; every metric value also in imperial units; no draft wording.</li></ol></section>
<section class="filters" aria-label="Filter"><label>Product<select id="fp"><option value="">All</option>{opts}</select></label>
<label>Stage<select id="fs"><option value="">All</option>{sopt}</select></label>
<label class="chk"><input type="checkbox" id="fi"> Only documents that need attention</label>
<label class="q">Search<input type="search" id="fq" placeholder="Title, file name, product"></label><span id="cnt" aria-live="polite"></span></section>
<div class="tw"><table><thead><tr><th>Product</th><th>Stage</th><th>Document</th><th>Download name</th><th>Edition</th><th>File</th><th>Check</th><th>Actions</th></tr></thead><tbody id="tb">{tr}</tbody></table></div>
<p class="fine">Login for changes: the content manager uses your GitHub account with write access to the repository. Every change is a commit and can be undone.</p>
</main><script src="docs.js"></script></body></html>'''
    os.makedirs(SITE+'/admin/documents',exist_ok=True)
    open(SITE+'/admin/documents/index.html','w',encoding='utf-8').write(page)
    return n,bad
if __name__=='__main__': print(build())
