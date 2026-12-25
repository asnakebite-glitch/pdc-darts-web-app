import re,html,json,glob
MON={m:i+1 for i,m in enumerate('Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split())}
out=[]
def num(s): return float(s.replace('.','').replace(',','.'))
for f in sorted(glob.glob('e-*.html')):
  slug=f[2:-5];t=open(f).read();b=re.sub(r'(?s)<(script|style).*?</\1>','',t)
  h=re.search(r'(?s)<h1[^>]*>(.*?)</h1>',b).group(1);name=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub(r'(?s)<span class="event-sponsor.*?</span>','',h)))).strip()
  cat=re.search(r'event-badge[^>]*>([^<]*)',b).group(1)
  meta=html.unescape(re.search(r'hero-meta[^>]*>([^<]*)',b).group(1));city,dt=meta.split(' · ')
  m=re.match(r'(\d\d)\.(?:-(\d\d)\.)? (\S+) (\d{4})',dt);y,mo=int(m[4]),MON[m[3]]
  fr=f'{y}-{mo:02}-{m[1]}';to=f'{y}-{mo:02}-{m[2] or m[1]}'
  x=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',b)))
  ort=re.search(r'Auf einen Blick Ort (.*?) Termin ',x);st=re.search(r'Status (.*?) Spielplan',x)
  adr=re.search(r'Arena & Anreise (.*?) Route planen',x)
  i=x.find('Wähle deine Session');body=x[i+19:x.find('Arena & Anreise',i)] if i>0 else ''
  S=[]
  P=r'(\d[\d.]*(?:,\d\d)?) (€|PLN|CHF|£|CZK|HUF)(?: - (\d[\d.]*(?:,\d\d)?) (?:€|PLN|CHF|£|CZK|HUF))?'
  for r in re.finditer(r'(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag) (\d\d)\. ([A-ZÄ]\S+) (.*?)Einlass (\d\d:\d\d) · Start (\d\d:\d\d)(.*?)(?=(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag) \d\d\. |$)',body):
    p=re.search(P,r[6]);o={'date':f'{y}-{MON[r[2]]:02}-{r[1]}','label':re.sub(r' · \d\d:\d\d$','',r[3].strip()),'doors':r[4],'start':r[5]}
    if p:o.update(min=num(p[1]),max=num(p[3] or p[1]),cur=p[2])
    S.append(o)
  ext=re.search(r'<a href="(https://[^"]+)"[^>]*class="btn-tickets hero-cta',b)
  info='https://www.pdc-europe.tv/turniere/'+slug
  o={'id':slug if len(slug)<45 else 'next-gen-'+name[-1],'name':name,'cat':cat,'from':fr,'to':to,'venue':ort[1].split(', ')[0] if ort else '','city':city,'address':adr[1] if adr else '','status':st[1] if st else '','infoUrl':info,'ticketUrl':html.unescape(ext[1]) if ext else (info+'#spielplan' if cat!='Next Gen' else ''),'sessions':S}
  p=[s for s in S if 'min' in s]
  if p:o.update(min=min(s['min'] for s in p),max=max(s['max'] for s in p),cur=p[0]['cur'])
  out.append(o)
out.sort(key=lambda o:o['from']);json.dump(out,open('../cal.json','w'),ensure_ascii=False)
for o in out: print(o['from'],o['to'],o['cat'],'|',o['name'],'|',o['venue'],'|',o['address'],'|',o['status'],'|',o.get('min'),o.get('max'),o.get('cur'),len(o['sessions']),'/',sum('min' in s for s in o['sessions']),o['ticketUrl'][:60])
