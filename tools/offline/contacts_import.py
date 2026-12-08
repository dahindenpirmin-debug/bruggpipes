"""Offline: converts the distributor / rep spreadsheet into data/contacts.json for the contact page.
Usage: python3 tools/offline/contacts_import.py "data/contacts/<file>.xlsx"   (needs openpyxl)"""
import sys, json, re, os, openpyxl
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAMES={'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming',
 'AB':'Alberta','BC':'British Columbia','MB':'Manitoba','NB':'New Brunswick','NL':'Newfoundland and Labrador','NS':'Nova Scotia','NT':'Northwest Territories','NU':'Nunavut','ON':'Ontario','PE':'Prince Edward Island','QC':'Quebec','SK':'Saskatchewan','YT':'Yukon'}
CA={'AB','BC','MB','NB','NL','NS','NT','NU','ON','PE','QC','SK','YT'}
def c(x):
    x=re.sub(r'\s+',' ',str(x or '')).strip(); return x.replace('Flordia','Florida')
def url(x):
    x=c(x)
    if not x: return ''
    return x if x.startswith('http') else 'https://'+x
wb=openpyxl.load_workbook(sys.argv[1],data_only=True); ws=wb.worksheets[0]
hdr=None; out={'source':os.path.basename(sys.argv[1]),'regions':{k:{'name':v,'country':'CA' if k in CA else 'US'} for k,v in NAMES.items()},'distributors':[],'reps':[],'hq':[]}
for r in ws.iter_rows(values_only=True):
    r=[c(x) for x in r]
    if r and r[0]=='BU': hdr=r; continue
    if not hdr or not any(r): continue
    d=dict(zip(['bu','type','company','city','state','phone','email','web','person','remarks'],r))
    d['web']=url(d['web']); st=d['state'].upper()
    if st not in NAMES: print('unknown state',d); continue
    d['state']=st
    t=d['type'].lower()
    if t.startswith('dist'): out['distributors'].append({k:d[k] for k in ('bu','company','city','state','phone','email','web')})
    elif 'rep' in t:
        cov=[x.strip().upper() for x in re.split(r'[,;/ ]+',d['remarks']) if x.strip()]
        out['reps'].append({'bu':d['bu'],'company':d['company'],'person':d['person'],'city':d['city'],'state':st,'phone':d['phone'],'email':d['email'],'web':d['web'],'covers':[x for x in cov if x in NAMES]})
    elif t=='hq': out['hq'].append({'bu':d['bu'],'company':d['company'],'person':d['person'],'city':d['city'],'state':st,'phone':d['phone'],'email':d['email']})
# merge duplicate entries: same state and same phone number, or same company, city and state
def key(x): return (x['state'], re.sub(r'\D','',x['phone'])[:10] or re.sub(r'[^a-z0-9]','',x['company'].lower())+x['city'].lower())
merged={}; dup=0
for x in out['distributors']:
    k=key(x)
    if k not in merged: merged[k]=dict(x); continue
    dup+=1; m=merged[k]
    for f in ('email','web'):
        if not m[f] and x[f]: m[f]=x[f]
    if len(x['company'])>len(m['company']) and x['company'].lower().startswith(m['company'].lower().split()[0]): m['company']=x['company']
    if x['city'] and x['city'].lower() not in m['city'].lower(): m['city']=m['city']+' and '+x['city']
out['distributors']=list(merged.values()); print(dup,'duplicates merged')
json.dump(out,open(ROOT+'/data/contacts.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out['distributors']),'distributors,',len(out['reps']),'reps,',len(out['hq']),'HQ contacts')
