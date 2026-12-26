# Step 1 of the rural house count (see reports/Rural servicing business.md, section 11).
# Tags each Microsoft building footprint with council, suburb and planning zone.
# Run from a folder holding the footprint tiles (*.csv.gz, quadkeys 311220302/303/320/321
# from https://minedbuildings.z5.web.core.windows.net/global-buildings/dataset-links.csv),
# with the Data SA LGA, Suburbs and PDCodeZones shapefiles unzipped under ../lu/.
# Needs: pip install pyshp shapely. Writes bld.pkl.
import gzip,json,math,pickle,sys,glob
sys.path.insert(0,'../lu')
import shapefile
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
BB=(138.05,-35.75,139.15,-35.10)
def load(path):
    r=shapefile.Reader(path); out=[]
    for i in range(len(r)):
        s=r.shape(i)
        if s.shapeType==0: continue
        b=s.bbox
        if b[2]<BB[0] or b[0]>BB[2] or b[3]<BB[1] or b[1]>BB[3]: continue
        g=shape(s.__geo_interface__)
        if not g.is_valid: g=g.buffer(0)
        out.append((r.record(i).as_dict(),g))
    return out
lga=load('../lu/LGA/LGA_GDA2020'); sub=load('../lu/Suburbs/Suburbs_GDA2020'); zon=load('../lu/PDCodeZones/PDCodeZones_GDA2020')
tl,ts,tz=[STRtree([g for _,g in x]) for x in (lga,sub,zon)]
def find(t,items,p,key):
    for j in t.query(p):
        if items[j][1].contains(p): return items[j][0][key]
out=[]
for f in glob.glob('*.csv.gz'):
    for line in gzip.open(f,'rt'):
        try: o=json.loads(line)
        except: continue
        g=shape(o['geometry']); c=g.centroid
        l=find(tl,lga,c,'abbname')
        if l not in('ALEXANDRINA','VICTOR HARBOR','YANKALILLA'): continue
        m2=g.area*(111320*math.cos(math.radians(c.y)))*110950
        out.append((c.x,c.y,m2,l,find(ts,sub,c,'suburb'),find(tz,zon,c,'name')))
print(len(out)); pickle.dump(out,open('bld.pkl','wb'))
