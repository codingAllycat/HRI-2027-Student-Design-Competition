import csv,collections,statistics as st,sys
X='x/'
stops={r['stop_id']:r for r in csv.DictReader(open(X+'stops.txt'))}
trips={r['trip_id']:r for r in csv.DictReader(open(X+'trips.txt'))}
def parent(s): return stops[s]['parent_station'] or s
# times[(svc,parent,dirsuffix,route)] = list of minutes
T=collections.defaultdict(list)
for r in csv.DictReader(open(X+'stop_times.txt')):
    t=trips[r['trip_id']]; h,m,s=map(int,r['departure_time'].split(':'))
    T[(t['service_id'],parent(r['stop_id']),r['stop_id'][-1],t['route_id'])].append(h*60+m+s/60)
windows={'AM':('Weekday',7*60,9*60),'Mid':('Weekday',11*60,15*60),'Eve':('Weekday',20*60,22*60),'Night':('Weekday',25*60,29*60),'Sat':('Saturday',11*60,15*60),'Sun':('Sunday',11*60,15*60)}
def hw(lst,a,b):
    # include times across day wrap for night: times>=24h appear as 24+; also early-morning 1-5 from service day start (0-5) 
    xs=sorted(x for x in lst if a<=x<b)
    if len(xs)<2: return None
    return (b-a)/len(xs)  # average headway
import pickle
res=collections.defaultdict(dict)
keys=set((p,d,rt) for (_,p,d,rt) in T)
for p,d,rt in keys:
    for w,(svc,a,b) in windows.items():
        lst=T.get((svc,p,d,rt),[])
        if w=='Night':
            lst2=[x for x in T.get(('Weekday',p,d,rt),[])]
            xs=[x for x in lst2 if 25*60<=x<29*60]+[x+24*60 for x in lst2 if 60<=x<300]
            v=(240/len(xs)) if len(xs)>=2 else None
        else:
            v=hw(lst,a,b)
        res[(p,d,rt)][w]=v
pickle.dump((res,{k:v['stop_name'] for k,v in stops.items()}),open('res.pkl','wb'))
print(len(res))
