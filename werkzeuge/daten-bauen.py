import json,re,html,unicodedata,datetime
R='raw/';now='2026-12-25T18:40:00Z';DR='https://www.dartsrankings.com/'
def table(f):
  out=[]
  for r in re.findall(r'(?s)<tr.*?</tr>',open(R+f).read()):
    c=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip() for x in re.findall(r'(?s)<td[^>]*>(.*?)</td>',r)]
    if c and c[0].isdigit(): out.append(c)
  return out
nat={}
for k,v in {'ENG':"Luke Littler;Luke Humphries;Ross Smith;James Wade;Nathan Aspinall;Ryan Searle;Stephen Bunting;Chris Dobey;Rob Cross;Andrew Gilding;Ryan Joyce;Dave Chisnall;Joe Cullen;Justin Hood;Michael Smith;Luke Woodhouse;James Hurrell;Callan Rydz;Scott Williams;Ritchie Edhouse;Beau Greaves;Ricky Evans;Bradley Brooks;Tommy Morris;Cam Crabtree;Archie Self;Jack Drayton;Ian White;Connor Scutt",'NED':"Gian van Veen;Wessel Nijman;Danny Noppert;Kevin Doets;Jermaine Wattimena;Michael van Gerwen;Dirk van Duijvenbode;Niels Zonneveld;Raymond van Barneveld;Maik Kuivenhoven;Richard Veenstra",'WAL':"Gerwyn Price;Jonny Clayton",'NIR':"Josh Rock;Daryl Gurney;Brendan Dolan;Mickey Mansell",'SCO':"Gary Anderson;Cameron Menzies;Peter Wright;Alan Soutar",'GER':"Martin Schindler;Niko Springer;Ricardo Pietreczko;Gabriel Clemens;Max Hopp;Lukas Wenig",'POL':"Krzysztof Ratajski;Sebastian Bialecki",'IRL':"William O'Connor;Keane Barry",'BEL':"Mike De Decker;Kim Huybrechts",'CZE':"Karel Sedlacek;Adam Gawlas",'SWE':"Jeffrey de Graaf",'AUS':"Damon Heta",'AUT':"Mensur Suljovic",'LAT':"Madars Razma",'HKG':"Man Lok Leung",'NOR':"Cor Dekker",'ESP':"Cristo Reyes"}.items():
  for n in v.split(';'): nat[n]=k
rk=lambda f,i,j,n:[{'r':int(c[0]),'name':c[i],'nat':nat.get(c[i],''),'money':round(float(c[j])*1000)} for c in table(f)[:n]]
def w(p,d): json.dump(d,open('db/'+p+'.json','w'),ensure_ascii=False)
w('feed/rankingWorld',{'asOf':now,'sources':[DR],'rows':rk('oom.html',2,3,999),'note':'Live-Rangliste während der WM, das bisher sichere WM-Preisgeld ist eingerechnet. Offizieller Stand vor der WM: 29. November 2026.'})
w('feed/rankingEurope',{'asOf':now,'sources':[DR+'eurotour'],'rows':rk('eurotour.html',1,2,64),'note':'Endstand nach 15 Turnieren der European Tour 2026.'})
sl=lambda s:re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()).strip('-')
ET=['Poland Darts Open','European Darts Trophy','Belgian Darts Open','German Darts Grand Prix','European Darts Grand Prix','Austrian Darts Open','International Darts Open','Baltic Sea Darts Open','Slovak Darts Open','European Darts Open','Hungarian Darts Trophy','Czech Darts Open','Flanders Darts Trophy','Swiss Darts Trophy','Dutch Darts Championship']
MW={'World Masters':('Luke Littler','World Masters'),'UK Open':('Luke Littler','UK Open'),'World Matchplay':('Luke Littler','World Matchplay'),'World Grand Prix':('Luke Humphries','World Grand Prix'),'European Championship':('Ross Smith','European Championship'),'Grand Slam of Darts':('Gerwyn Price','Grand Slam of Darts'),'Players Championship Finals':('Martin Schindler','Players Championship Finals')}
bd=json.load(open('bd.json'))
# Gegenprobe: Major-Sieger muss die hoechste Praemie haben
for ev,(n,_) in MW.items():
  top=max((v,p) for p,d in bd.items() for dt,e,v in d['rows'] if e==ev); print(ev,top,'OK' if top[1]==n else 'KONFLIKT '+n)
extra={'Luke Littler':['World Championship 2025/26 (Finale 3. Januar 2026)','Premier League'],'Ross Smith':['World Series of Darts Finals']}
avg=dict(zip("Luke Littler;Luke Humphries;Gerwyn Price;Gary Anderson;Chris Dobey;Wessel Nijman;Michael van Gerwen;Kevin Doets;Dirk van Duijvenbode;Jonny Clayton".split(';'),[101.86,101.07,99.37,98.67,97.66,97.64,96.84,96.57,96.05,96.02]))
ytd={c[1]:round(float(c[2])*1000) for c in table('yeartodate2026.html')}
for n,d in bd.items():
  T=[MW[e][1] for dt,e,v in d['rows'] if e in MW and MW[e][0]==n]
  T=extra.get(n,[])+T+[ET[int(e[2:])-1]+' (European Tour)' for dt,e,v in d['rows'] if e[:2]=='ET' and v>=35]
  pcs=sorted(int(e[2:]) for dt,e,v in d['rows'] if e[:2]=='PC' and v>=15 and e[2:].isdigit())
  T+=[f'Players Championship {i}' for i in pcs]
  wm=sum(v for dt,e,v in d['rows'] if dt=='2026.01.03')
  note='Das Preisgeld umfasst die Ranglistenturniere der Saison 2026 samt bisher sicherem Geld der laufenden WM.'
  if wm: note+=f' Nicht enthalten sind {format(int(wm*1000),',').replace(',','.')} £ aus der WM 2025/26, die am 3. Januar 2026 endete.'
  note+=' Einzelne World-Series-Turniere, Teamwettbewerbe und Turniere außerhalb der PDC-Rangliste fehlen in der Titelzählung.'
  o={'name':n,'nat':nat.get(n,''),'year':2026,'titles':T,'titleCount':len(T),'asOf':now,'sources':[DR+'yeartodate2026']}
  if T:o['sources'].append('https://www.pdc-europe.tv/news/die-sieger-der-pdc-protour-2026')
  if n in ytd:o['moneyYear']=ytd[n]
  else: print('kein YTD',n)
  if n in avg:
    o['avgYear']=avg[n];o['avgAsOf']='2026-08-06';note+=' Der Average hat den Stand vom 6. August 2026.'
    o['sources'].append('https://dartsnews.com/pdc/luke-littler-clear-of-luke-humphries-in-yearly-average-rankings-michael-van-gerwen-down-surprisingly-low-in-7th')
  o['note']=note;w('players/'+sl(n),o)
EV='World Darts Championship 2026/27';M=[]
def m(d,t,a,b,sa=None,sb=None,rd='3. Runde',note=None):
  M.append({k:v for k,v in dict(date=d,start=f'{d}T{t}:00+01:00' if t else None,event=EV,round=rd,a=a,b=b,sa=sa,sb=sb,status='done' if sa is not None else 'planned',note=note).items() if v is not None})
for a,b,x,y,s in [('Niko Springer','Ryuta Arihara',3,1,0),('Ryan Joyce','Nitin Kumar',3,0,0),('Raymond Smith','Alan Soutar',2,3,0),('Luke Woodhouse','Man Lok Leung',2,3,0),('Wessel Nijman','Max Hopp',0,3,1),('Ryan Searle','Cam Crabtree',1,3,1),('Michael van Gerwen','Keane Barry',3,1,1),('Damon Heta','Dave Chisnall',1,3,1)]: m('2026-12-23',None,a,b,x,y,'2. Runde',['Nachmittagssession','Abendsession'][s])
for d,l in {'2026-12-27':[('Adam Gawlas','Jermaine Wattimena'),('Cor Dekker','Kevin Doets'),('Callan Rydz','Rob Cross'),('Martin Schindler','Krzysztof Ratajski'),('Beau Greaves','Jack Drayton'),('Luke Littler','Scott Williams')],'2026-12-28':[('Alan Soutar','Niko Springer'),('Archie Self','Andrew Gilding'),('Justin Hood','Gary Anderson'),('Ross Smith','Niels Zonneveld'),('Luke Humphries','Ritchie Edhouse'),('Gian van Veen','Daryl Gurney')],'2026-12-29':[('Cam Crabtree','Man Lok Leung'),('Max Hopp','Dave Chisnall'),('Stephen Bunting','Raymond van Barneveld'),('Michael van Gerwen','Ryan Joyce')]}.items():
  for (a,b),t in zip(l,['13:45','15:15','16:45','20:15','21:45','23:15']): m(d,t,a,b,note=None if t in('13:45','20:15') else 'Uhrzeit ungefähr')
left=set(re.sub('<[^>]+>','',re.findall(r'<td[^>]*>(.*?)</td>',r)[2]) for r in re.findall(r'(?s)<tr class=.stillin.*?</tr>',open(R+'oom.html').read()))
pl=[x for q in M if q['status']=='planned' for x in(q['a'],q['b'])];print('Paarungen = verbliebene 32:',set(pl)==left,len(pl))
w('feed/matches',{'asOf':now,'sources':['https://www.sport1.de/news/darts-sport/pdc-darts-wm/2026/12/darts-wm-2027-spielplan-der-dritten-runde-mit-schindler-springer-hopp-steht-fest','https://www.skysports.com/darts/news/13622245/world-darts-championship-2027-schedule-fixtures-results-and-order-of-play-from-alexandra-palace-as-luke-littler-defends-title','https://sports.yahoo.com/general/articles/world-darts-championship-schedule-results-124647443.html'],'items':M})
S=[]
def s(d,t,l,sp): S.append({'start':f'{d}T{t}:00+01:00','label':l,'tv':[{'name':'Sport1','time':sp,'kind':'Free-TV'},{'name':'DAZN','kind':'Stream, Abo'},{'name':'DAZN Darts Channel bei Pluto TV','kind':'Stream, kostenlos'}]})
for a in [('12-27','13:30','3. Runde, Nachmittag','13:00'),('12-27','20:00','3. Runde, Abend','19:30'),('12-28','13:30','3. Runde, Nachmittag','13:00'),('12-28','20:00','3. Runde, Abend','18:30'),('12-29','13:30','3. Runde, Nachmittag','13:00'),('12-29','20:00','3. Runde und Achtelfinale, Abend','19:30'),('12-30','13:30','Achtelfinale, Nachmittag','13:00'),('12-30','20:00','Achtelfinale, Abend','19:30')]: s('2026-'+a[0],*a[1:])
for a in [('01-01','13:30','Viertelfinale, Nachmittag','13:00'),('01-01','20:00','Viertelfinale, Abend','19:30'),('01-02','20:30','Halbfinale','18:30'),('01-03','21:00','Finale','19:00')]: s('2027-'+a[0],*a[1:])
w('feed/events',{'asOf':now,'sources':['https://www.dartn.de/news/dart-wm-2027-tv-sendezeiten/','https://www.kicker.de/der-spielplan-der-darts-wm-2027-1276609/artikel','https://www.netzwelt.de/news/261645-darts-wm-2027-komplett-kostenlos-dazn-zeigt-ab-11-dezember-session-gratis-pluto-tv.html','https://www.pdc-europe.tv/turniere/erfurt-darts-gala-2027'],'items':[{'name':EV,'tour':'PDC','venue':'Alexandra Palace, London','from':'2026-12-11','to':'2027-01-03','prize':'5 Mio. £ Gesamtpreisgeld','note':'Weihnachtspause vom 24. bis 26. Dezember. Sendezeiten gelten für Deutschland. Für den Nachmittag des 27. Dezember nennt dartn.de an anderer Stelle 14 Uhr. Für Österreich und die Schweiz lagen keine belastbaren Sendezeiten vor.','sessions':S},{'name':'Erfurt Darts Gala 2027','tour':'PDC Europe','venue':'Messe Erfurt','from':'2027-01-09','to':'2027-01-09','note':'Nächster Termin der PDC Europe, ein Schauturnier. In den kommenden sieben Tagen steht dort kein Turnier an.','sessions':[]}]})
P='https://www.pdc-europe.tv/news/'
w('feed/news',{'asOf':now,'items':[
{'title':'Dritte Runde angesetzt: Schindler eröffnet den Sonntagabend','summary':'Martin Schindler trifft am 27. Dezember auf Krzysztof Ratajski. Niko Springer spielt am 28. Dezember gegen Alan Soutar, Max Hopp am 29. Dezember gegen Dave Chisnall.','url':'https://www.sport1.de/news/darts-sport/pdc-darts-wm/2026/12/darts-wm-2027-spielplan-der-dritten-runde-mit-schindler-springer-hopp-steht-fest'},
{'title':'Max Hopp schlägt Wessel Nijman mit 3:0','summary':'Der Deutsche wirft den Niederländer, der 2026 acht ProTour-Titel gewann, in der zweiten WM-Runde ohne Satzverlust aus dem Turnier.','url':'https://www.dartn.de/news/dart-wm-2027-hopp-brilliert-gegen-nijman/'},
{'title':'Super League wächst auf 32 Spieler','summary':'Die PDC Europe erweitert das Feld ihrer Super League zur Saison 2027 von 24 auf 32 Teilnehmer.','date':'2026-12-18','url':P+'hylo-pdc-europe-super-league-wird-2027-auf-32-spieler-erweitert'},
{'title':'Martin Schindler vor der WM: neues Selbstvertrauen nach dem Major-Sieg','summary':'Der 30-Jährige ging nach dem Gewinn der Players Championship Finals mit der besten Ausgangslage seiner Karriere in die WM.','date':'2026-12-11','url':P+'jetzt-geht-es-erst-richtig-los-martin-schindler-ist-bereit-fur-das-nachste-kapitel'},
{'title':'Next Gen 2027 mit neuer Ligaphase','summary':'Jeder Teilnehmer erhält mindestens drei Spiele pro Turnier. Geplant sind 15 Turniere an sieben Wochenenden mit 126.750 Euro Preisgeld.','date':'2026-12-11','url':P+'pdc-europe-next-gen-2027-neue-ligaphase-garantiert-mehr-spielzeit-season-pass-verkauf-startet'},
{'title':'Niko Springer will in London den Knoten lösen','summary':'Mit einem European-Tour-Titel und einem Platz in den Top 32 im Rücken peilte der 26-Jährige seinen ersten WM-Sieg an.','date':'2026-12-10','url':P+'zuruck-zu-sich-selbst-niko-springer-will-im-ally-pally-das-nachste-kapitel-schreiben'},
{'title':'Schindler gewinnt als erster Deutscher ein TV-Ranglistenturnier der PDC','summary':'Im Finale der Players Championship Finals drehte er gegen Kevin Doets einen 0:4-Rückstand und gewann 11:8.','date':'2026-11-30','url':P+'historischer-triumph-martin-schindler-gewinnt-die-players-championship-finals'}]})
