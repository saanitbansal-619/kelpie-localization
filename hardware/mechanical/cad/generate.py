import cadquery as cq, math, pathlib, csv, trimesh
from cadquery import exporters
P=pathlib.Path(__file__).parent
R=250/math.sqrt(3); B=21.99/2; O=B+6; Z=(0,0,1)
def cyl(r,h,p,d=Z): return cq.Solid.makeCylinder(r,h,cq.Vector(*p),cq.Vector(*d))
def box(x,y,z,p): return cq.Workplane('XY').box(x,y,z).val().translate(p)
def ring(ro,ri,h,p,d=Z): return cyl(ro,h,p,d).cut(cyl(ri,h+2,tuple(p[i]-d[i] for i in range(3)),d))
def lock(s,p,d):
    # radial M4 clearance and captive hex nut pocket, inserted from outside
    v=cq.Vector(*d); a=cq.Vector(*p); outer=a+v*23
    boss=cyl(6,13,(a+v*10).toTuple(),d)
    s=s.fuse(boss).cut(cyl(2.25,15,(a+v*9).toTuple(),d))
    # hex recess 7.3 across flats, 4 mm deep, open at outer end
    plane=cq.Plane(origin=outer.toTuple(),normal=d)
    nut=cq.Workplane(plane).polygon(6,7.3/math.cos(math.pi/6)).extrude(-4).val()
    return s.cut(nut)
def socket(p,d):
    s=cyl(O,31,p,d).cut(cyl(B,25,p,d)); return s
# hub center z=0, mouths radial 43 and down 43
hub=cq.Workplane('XY').sphere(23).val()
for a in (0,120,240):
    d=(math.cos(math.radians(a)),math.sin(math.radians(a)),0); p=tuple(43*t for t in d)
    hub=hub.fuse(cyl(O,31,p,tuple(-t for t in d)))
    hub=lock(hub,tuple(32*t for t in d),(0,0,1))
hub=hub.fuse(cyl(O,31,(0,0,-43),Z)); hub=lock(hub,(0,0,-32),(1,0,0))
for a in (0,120,240):
    d=(math.cos(math.radians(a)),math.sin(math.radians(a)),0); hub=hub.cut(cyl(B,25,tuple(43*t for t in d),tuple(-t for t in d)))
hub=hub.cut(cyl(B,25,(0,0,-43),Z))
# upper local mouth x=0, sensor x=43; tip reference z=0; rear grip z=33..43
# socket axis z=0 to preserve hub plane; compact vertical web required to reach rear grip
upper=socket((0,0,0),(1,0,0)); upper=lock(upper,(12,0,0),(0,0,1))
upper=upper.fuse(box(15,16,37,(31,0,18.5)))
upper=upper.fuse(ring(12,8,10,(43,0,33)))
upper=upper.cut(box(20,13,12,(52,0,38)))
# ensure no bridge intrudes sensor bore
upper=upper.cut(cyl(8,45,(43,0,-1)))
# TPU upper C insert, OD 16.2, ID 11.8, opening 9.5
ui=ring(8.1,5.9,10,(0,0,0)).cut(box(12,9.5,12,(8,0,5)))
# lower local mouth z=0, downward socket; sensor rear z=-52, tip -95
lower=socket((0,0,0),(0,0,-1)); lower=lock(lower,(0,0,-12),(1,0,0))
# rear collar at z=-52..-42? sensor rear -52, grip -62..-52; cable exits open gap -31..-52
lower=lower.fuse(box(9,23,29,(-10,0,-43)))
# collar half fixed x negative; ears along y; hard stop at x=0
collar=ring(12,8,10,(0,0,-62)).fuse(box(12,36,10,(0,0,-57)))
# remove central bore again after ears
collar=collar.cut(cyl(8,12,(0,0,-63)))
for y in (-14,14): collar=collar.cut(cyl(2.25,30,(-15,y,-57),(1,0,0)))
fixed=collar.intersect(box(30,50,20,(-15,0,-57)))
cap=collar.intersect(box(30,50,20,(15,0,-57)))
lower=lower.fuse(fixed).cut(cyl(8,12,(0,0,-63)))
for y in (-14,14): lower=lower.cut(cyl(2.25,30,(-15,y,-57),(1,0,0)))
# two TPU half liners, same part twice
li=ring(8,5.95,10,(0,0,0)).intersect(box(20,20,12,(-10,0,5)))
# TPU clip with cable channel (nominal 5 mm), snap opening
clip=ring(14,10.6,10,(0,0,0)).cut(box(16,13,12,(13,0,5)))
clip=clip.fuse(box(10,10,10,(-15,0,5))).cut(cyl(2.65,12,(-17,0,-1))).cut(box(7,3.5,12,(-21,0,5)))
parts={'ABS/central_hub':hub,'ABS/upper_mount':upper,'ABS/lower_mount_body':lower,'ABS/lower_collar_cap':cap,'TPU/upper_insert':ui,'TPU/lower_liner_half':li,'TPU/cable_clip':clip}
for name,s in parts.items():
    s=s.clean(); assert s.isValid() and len(s.Solids())==1,(name,len(s.Solids()),s.isValid())
    # move to bed and positive coordinates
    b=s.BoundingBox(); s=s.translate((-b.xmin,-b.ymin,-b.zmin))
    material, stem = name.split('/'); step_path = P/'step'/material.lower()/(stem+'.step'); stl_path = P/'stl'/material.lower()/(stem+'.stl'); step_path.parent.mkdir(parents=True, exist_ok=True); stl_path.parent.mkdir(parents=True, exist_ok=True); exporters.export(s,str(step_path)); exporters.export(s,str(stl_path),tolerance=.025,angularTolerance=.12)
    m=trimesh.load(stl_path); m.merge_vertices(digits_vertex=5); m.update_faces(m.nondegenerate_faces()); m.update_faces(m.unique_faces()); m.remove_unreferenced_vertices(); m.export(stl_path); assert m.is_watertight and m.is_winding_consistent,(name,m.is_watertight)
    print(name, m.extents.round(2),round(m.volume,1))
# nominal tip reference upper z=0, lower z=-400; mouth lower z=-305
sh=[hub]; mouth=R-43
for a in (0,120,240):
    d=(math.cos(math.radians(a)),math.sin(math.radians(a)),0)
    def place(s):return s.translate((mouth,0,0)).rotate((0,0,0),(0,0,1),a)
    sh += [place(upper),place(ui.translate((43,0,33))),cyl(21.34/2,mouth+25-18,tuple(18*t for t in d),d),cyl(6,43,(R*d[0],R*d[1],0))]
sh += [lower.translate((0,0,-305)),cap.translate((0,0,-305)),li.translate((0,0,-367)),li.rotate((0,0,0),(0,0,1),180).translate((0,0,-367)),cyl(21.34/2,312,(0,0,-330)),cyl(6,43,(0,0,-400))]
asm = P/'assembly'/'full_frame.step'; asm.parent.mkdir(parents=True, exist_ok=True); exporters.export(cq.Compound.makeCompound(sh),str(asm))
print('cuts',mouth+25-18,312)
