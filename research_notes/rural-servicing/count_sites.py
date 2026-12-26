# Step 2 of the rural house count. Reads bld.pkl from tag_buildings.py, groups rural
# buildings into house sites and prints counts by council, zone and suburb.
# The 20% and 30% shed discounts in the report are applied by hand to these outputs.
import pickle,math
from collections import defaultdict,Counter
B=pickle.load(open('bld.pkl','rb'))
print(Counter(b[3] for b in B))
zc=Counter((b[5]) for b in B); print(zc.most_common(40))
RURAL={'Rural','Rural Living','Productive Rural Landscape','Rural Horticulture','Rural Shack Settlement','Rural Settlement','Conservation','Rural Intensive Enterprise','Rural Aquaculture','Peri-Urban','Hills Face','Remote Areas','Deferred Urban','Open Space','Rural Neighbourhood','Residential Park','Caravan and Tourist Park','Tourism Development','Golf Course Estate'}
pickle.dump(None,open('/dev/null','wb'))
# cluster buildings >=40m2 in rural-type zones, link distance 100m
def cluster(pts,dist=100):
    # pts: list of (x_m,y_m,idx)
    cell=dist; grid=defaultdict(list)
    for i,(x,y) in enumerate(pts): grid[(int(x//cell),int(y//cell))].append(i)
    par=list(range(len(pts)))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i,(x,y) in enumerate(pts):
        cx,cy=int(x//cell),int(y//cell)
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                for j in grid[(cx+dx,cy+dy)]:
                    if j>i and (pts[j][0]-x)**2+(pts[j][1]-y)**2<=dist*dist:
                        a,b=f(i),f(j)
                        if a!=b: par[a]=b
    return [f(i) for i in range(len(pts))]
lat0=-35.45; kx=111320*math.cos(math.radians(lat0)); ky=110950
res=defaultdict(lambda:[0,0,0])
bysub=defaultdict(lambda:[0,0])
ZR=['Rural','Rural Living','Productive Rural Landscape','Rural Horticulture','Rural Shack Settlement','Rural Settlement','Conservation','Rural Neighbourhood','Deferred Urban']
for L in ['ALEXANDRINA','VICTOR HARBOR','YANKALILLA']:
    S=[b for b in B if b[3]==L and b[5] in ZR and b[2]>=40]
    pts=[(b[0]*kx,b[1]*ky) for b in S]
    cl=cluster(pts)
    groups=defaultdict(list)
    for c,b in zip(cl,S): groups[c].append(b)
    for g in groups.values():
        big=max(b[2] for b in g)
        z=Counter(b[5] for b in g).most_common(1)[0][0]; s=Counter(b[4] for b in g).most_common(1)[0][0]
        res[(L,z)][0]+=1
        if big>=120: res[(L,z)][1]+=1; bysub[(L,s)][0]+=1
        res[(L,z)][2]+=len(g)
tot=defaultdict(int)
for (L,z),v in sorted(res.items()):
    print(f"{L:14} {z:28} clusters={v[0]:5} with>=120m2={v[1]:5} buildings={v[2]:6}"); tot[L]+=v[1]
print(dict(tot))
print('top rural suburbs:',sorted(((v[0],k) for k,v in bysub.items()),reverse=True)[:45])
# town zones by suburb: building count >=80m2 in non-rural zones
t=Counter()
for b in B:
    if b[5] not in ZR and b[2]>=80: t[(b[3],b[4])]+=1
print('town bldgs by suburb:',sorted(((v,k) for k,v in t.items()),reverse=True)[:60])
