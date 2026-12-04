"""Replacement tilt cradle for Samsung The Freestyle (bolts to the two side pivots).
Edit the numbers below and re-run:  pip install manifold3d trimesh matplotlib ; python3 make_stand.py
"""
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection

# ---- measurements you can change (mm) ----
GAP        = 97.0   # clear distance between the two arms (projector body is 95.2)
PIVOT_UP   = 90.0   # pivot centre above the top of the base plate (needs > ~82 to swing fully)
ARM_T      = 6.0    # arm thickness at the pivot
HEAD_R     = 11.0   # radius of the round arm end (keep <= 13 so the USB-C plug clears)
HOLE_D     = 6.8    # clearance for 1/4"-20 screw (6.35 mm)
SLEEVE_OD  = 10.0   # sleeve the arm turns on (same size as the metal post)
ARM_HOLE   = 10.4   # hole in the arm, runs on the sleeve
RUBBER_T   = 1.4    # sleeve stands this far past the arm; a ~2 mm rubber washer gets squeezed to this
FLANGE_T   = 1.5    # sleeve flange between post and arm
BASE_X, BASE_Y, BASE_T = 132.0, 100.0, 6.0
ARM_FOOT_Y = 60.0   # arm width where it meets the base
RIB        = 10.0   # how far the outer stiffening rib sticks out at the base
NUT_AF     = 11.5   # 1/4"-20 hex nut across flats (7/16" = 11.1) + clearance
# ------------------------------------------

def box(x0,x1,y0,y1,z0,z1):
    return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_x(r,x0,x1,y,z,n=96):
    return Manifold.cylinder(x1-x0,r,r,n).rotate([0,90,0]).translate([x0,y,z])
def cyl_z(r,z0,z1,x=0,y=0,n=96):
    return Manifold.cylinder(z1-z0,r,r,n).translate([x,y,z0])
def hull(*ms): return Manifold.batch_hull(list(ms))

PZ = BASE_T + PIVOT_UP
def arm(sign):
    xi = GAP/2; xo = xi + ARM_T
    blade = hull(box(xi,xo,-ARM_FOOT_Y/2,ARM_FOOT_Y/2,BASE_T-1,BASE_T+1),
                 cyl_x(HEAD_R,xi,xo,0,PZ))
    rib = hull(box(xo-1,xo+RIB,-5,5,BASE_T-1,BASE_T+1),
               box(xo-1,xo+0.01,-5,5,PZ-HEAD_R-8,PZ-HEAD_R-7))
    a = (blade+rib) - cyl_x(ARM_HOLE/2,xi-1,xo+RIB+1,0,PZ)
    return a if sign>0 else a.mirror([1,0,0])

r=10
base = hull(*[cyl_z(r,0,BASE_T,sx*(BASE_X/2-r),sy*(BASE_Y/2-r)) for sx in(-1,1) for sy in(-1,1)])
boss = cyl_z(14,0,11)
stand = base + boss + arm(1) + arm(-1)
stand -= cyl_z(HOLE_D/2,-1,12)                              # tripod screw hole
stand -= cyl_z(NUT_AF/2/np.cos(np.pi/6),5,12,n=6)           # nut pocket (drop nut in from top)
for sx in(-1,1):
    for sy in(-1,1):                                        # recesses for 10 mm stick-on rubber feet
        stand -= cyl_z(5.5,-1,1.0,sx*(BASE_X/2-14),sy*(BASE_Y/2-14))

def ring(od,idd,t): return cyl_z(od/2,0,t) - cyl_z(idd/2,-1,t+1)
def sleeve():   # top-hat: flange sits on the post side, arm turns on the tube
    return (cyl_z(8,0,FLANGE_T) + cyl_z(SLEEVE_OD/2,0,FLANGE_T+ARM_T+RUBBER_T)) - cyl_z(HOLE_D/2,-1,30)
parts=[]
for k in range(2):
    y=k*24
    parts += [sleeve().translate([0,y,0])]
    parts += [ring(SLEEVE_OD,HOLE_D,t).translate([6+14*t,y,0]) for t in (1,2,3)]   # post packers 1/2/3 mm
    parts += [ring(SLEEVE_OD,HOLE_D,0.4).translate([64,y,0])]                      # sleeve extender (looser)
    parts += [ring(19,ARM_HOLE+0.2,0.4).translate([84,y,0])]                       # shim under rubber (tighter)
spacers = Manifold.compose(parts)
# fit test: just the top of one arm, laid flat (10 min print)
test = (arm(1) ^ box(0,200,-50,50,PZ-HEAD_R-14,PZ+50)).rotate([0,90,0])
bb = test.bounding_box(); test = test.translate([-bb[0],0,-bb[2]])

def save(m,name):
    mesh=m.to_mesh(); t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert t.is_watertight, name
    t.export(name); print(name, np.round(t.extents,1), "mm, volume %.0f cm3"%(t.volume/1000)); return t
if __name__=="__main__":
    save(stand,"freestyle_cradle.stl"); save(spacers,"pivot_small_parts.stl"); save(test,"fit_test_arm_tip.stl")
