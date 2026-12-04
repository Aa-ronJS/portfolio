"""Simple no-screw rest for Samsung The Freestyle: a tray the projector lies in,
plus loose props that hook into notches under the tray to set the tilt.
pip install manifold3d trimesh ; python3 make_simple.py
"""
import numpy as np, trimesh
from manifold3d import Manifold

R_IN  = 48.2    # trough radius (projector body is 95.2 mm across)
WALL  = 4.0
LEN   = 125.0   # trough length
STOP  = 4.0     # end plate thickness
FLOOR = 10.0    # trough floor above the table
RUN_X, RUN_W = 28.0, 8.0     # runner centre offset and width
PITCH, NOTCH = 8.0, 3.0      # notch spacing and depth
BLOCK = (76.0, 28.0, 44.0)   # main prop: width, and its two usable heights
BAR_H = 12.0                 # low prop height

R_OUT = R_IN + WALL; C = FLOOR + R_IN
WRAP = 90      # how far the sides come up, degrees from the bottom (90 = half-pipe)
TOP = C - R_IN*np.cos(np.radians(WRAP))
LIP = 20.0     # height of the back lip above the trough floor
def box(x0,x1,y0,y1,z0,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_y(r,y0,y1,z,n=180): return Manifold.cylinder(y1-y0,r,r,n).rotate([-90,0,0]).translate([0,y0,z])
def vee_x(x0,x1,y,z,d):   # 90-degree V prism along x, point at depth d
    s=d*np.sqrt(2); return Manifold.cube([x1-x0,s,s]).translate([0,-s/2,-s/2]).rotate([45,0,0]).translate([x0,y,z])

Y1 = STOP+LEN
outer = cyl_y(R_OUT,0,Y1,C)
for sx in (-1,1): outer += box(sx*RUN_X-RUN_W/2, sx*RUN_X+RUN_W/2, 0, Y1, 0, 18)
tray = (outer ^ box(-100,100,-1,Y1+1,0,TOP)) - cyl_y(R_IN,STOP,Y1+1,C)
tray -= cyl_y(R_IN,-1,STOP+1,C) ^ box(-100,100,-2,STOP+2,FLOOR+LIP,200)   # back is a lip, not a full wall
for a in (-75,-55,-18,0,18,55,75):          # air slots under the projector
    tray -= box(-4.5,4.5,STOP+12,Y1-12,-5,FLOOR+3).translate([0,0,-C]).rotate([0,a,0]).translate([0,0,C])
y=30.0
while y < Y1-4:
    tray -= vee_x(-60,60,y,0,NOTCH); y+=PITCH

def prop(w,d,h,ridges):
    p = box(-w/2,w/2,-d/2,d/2,0,h)
    if 'top' in ridges:  p += vee_x(-w/2,w/2,0,h,NOTCH-0.4) ^ box(-w,w,-9,9,h-0.01,h+9)
    if 'side' in ridges: p += vee_x(-w/2,w/2,0,0,NOTCH-0.4).rotate([90,0,0]).translate([0,d/2,h/2]) ^ box(-w,w,d/2-0.01,d/2+9,0,h)
    return p
W,H1,H2 = BLOCK
block = prop(W,H1,H2,('top','side'))      # stand it up: 44 high; lay it down: 28 high
bar   = prop(W,22,BAR_H,('top',))

def save(m,name):
    me=m.to_mesh(); t=trimesh.Trimesh(me.vert_properties[:,:3],me.tri_verts)
    assert t.is_watertight,name; t.export(name); print(name,np.round(t.extents,1),"vol %.0f cm3"%(t.volume/1000)); return t
if __name__=="__main__":
    # tray is exported standing on its end plate, which is how it should be printed
    save(tray.rotate([90,0,0]).translate([0,0,0]),"simple_tray.stl")
    save(block + bar.translate([0,45,0]),"simple_props.stl")
    save(tray,"_tray_asused.stl"); save(block,"_block.stl")
