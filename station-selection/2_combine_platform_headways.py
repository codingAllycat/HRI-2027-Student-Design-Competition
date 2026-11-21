import pickle,collections,csv
res,names=pickle.load(open('res.pkl','rb'))
W=['AM','Mid','Eve','Night','Sat','Sun']
S=collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(float)))  # S[p][d][w]=trains/min
routes=collections.defaultdict(set)
for (p,d,rt),v in res.items():
    routes[p].add(rt)
    for w in W:
        if v[w]: S[p][d][w]+=1/v[w]
out=[]
for p in S:
    row={'id':p,'name':names[p],'routes':''.join(sorted(routes[p]))}
    for w in W:
        vals=[1/S[p][d][w] for d in S[p] if S[p][d][w]>0]
        row[w]=round(sum(vals)/len(vals),1) if vals else None
    out.append(row)
csv.DictWriter(open('station_headways.csv','w'),fieldnames=['id','name','routes']+W).writeheader()
w=csv.DictWriter(open('station_headways.csv','a'),fieldnames=['id','name','routes']+W)
for r in sorted(out,key=lambda r:-(r['Mid'] or 0)): w.writerow(r)
print(len(out))
