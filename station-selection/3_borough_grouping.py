import csv,statistics as st
stops={r['stop_id']:r for r in csv.DictReader(open('x/stops.txt'))}
def inpoly(x,y,P):
    c=False
    for i in range(len(P)):
        x1,y1=P[i];x2,y2=P[i-1]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
MAN=[(-74.03,40.69),(-73.97,40.705),(-73.968,40.745),(-73.94,40.775),(-73.928,40.80),(-73.933,40.835),(-73.905,40.875),(-73.93,40.885),(-73.96,40.84),(-74.03,40.76)]
def border(lat):  # Brooklyn west of this lon
    pts=[(40.74,-73.93),(40.735,-73.92),(40.70,-73.875),(40.69,-73.868),(40.68,-73.86),(40.65,-73.855),(40.58,-73.855)]
    for (a,la),(b,lb) in zip(pts,pts[1:]):
        if b<=lat<=a: return lb+(la-lb)*(lat-b)/(a-b)
    return -73.855
def boro(sid):
    s=stops[sid]; y=float(s['stop_lat']); x=float(s['stop_lon'])
    if sid.startswith('S'): return 'SI'
    if inpoly(x,y,MAN): return 'Manhattan'
    if y>40.80 and x>-73.935: return 'Bronx'
    if y<40.74 and x<border(y): return 'Brooklyn'
    return 'Queens'
rows=list(csv.DictReader(open('station_headways.csv')))
for r in rows:
    r['b']=boro(r['id'])
    for k in ['AM','Mid','Eve','Night','Sat','Sun']: r[k]=float(r[k]) if r[k] else None
import collections
G=collections.defaultdict(list)
for r in rows:
    if r['routes'] in ('GS','FS','H') or r['b']=='SI': continue
    G[r['b']].append(r)
for b,L in G.items():
    mid=[r['Mid'] for r in L if r['Mid']]; sat=[r['Sat'] for r in L if r['Sat']]
    print(b,len(L),'mid median',st.median(mid),'sat median',st.median(sat),'mid>=8:',sum(m>=7.95 for m in mid),'sat>=12:',sum(s>=11.95 for s in sat))
for b in ['Manhattan','Brooklyn']:
    L=sorted(G[b],key=lambda r:-((r['Mid'] or 0)*5+(r['Sat'] or 0)*2))
    print('==',b)
    for r in L[:22]: print(r['name'],r['routes'],r['AM'],r['Mid'],r['Eve'],r['Sat'],r['Sun'])
csv.DictWriter(open('boro.csv','w'),fieldnames=list(rows[0].keys())).writeheader()
w=csv.DictWriter(open('boro.csv','a'),fieldnames=list(rows[0].keys()))
for r in rows: w.writerow(r)
