# RoboSub V6 mechanical manufacturing notes

Supplied V6 exports. Geometry was not edited or regenerated during repository cleanup. Historical V2 CAD is in `archive/cad_v2/`.

| Kind | Location |
| --- | --- |
| ABS STEP | hardware/mechanical/cad/step/abs/ |
| TPU STEP | hardware/mechanical/cad/step/tpu/ |
| ABS STL | hardware/mechanical/cad/stl/abs/ |
| TPU STL | hardware/mechanical/cad/stl/tpu/ |
| Assembly STEP | hardware/mechanical/cad/assembly/full_frame.step |
| Generator | hardware/mechanical/cad/generate.py |

The supplied manufacturing note follows unchanged except for the assembly path above.

# RoboSub V6 — main components only
Units: mm. STL files for GrabCAD Print; STEP files for CAD editing. cad/assembly/full_frame.step is reference only, not a print. generate.py regenerates models using CadQuery and trimesh.

## Print quantities
ABS: central_hub x1, upper_mount x3, lower_mount_body x1, lower_collar_cap x1.
TPU 92A: upper_insert x3, lower_liner_half x2, cable_clip x4. Total 15 printed pieces, seven unique designs. No testers.
Suggested ABS solid fill, machine-managed settings; 0.254 mm layer if available. Review support and orientation in GrabCAD; STL coordinates are positive, not optimized print orientations. Keep support out of bores where possible; remove all support before assembly.

## Geometry and PVC
V2 source confirms 21.34 PVC OD and 21.99 socket bore. V6 uses 6 mm nominal socket walls, 25 mm engagement at both ends, 31 mm socket length. Hub mouths 43 mm from origin. Upper mount mouth to sensor axis 43 mm. Radial PVC cut 108.34 mm x3. Vertical PVC cut 312 mm x1. Total 637.01 mm excluding kerf. Dry assemble main parts before cutting; verify actual socket seating and sensor positions. Hub axis and nominal sensor tip reference plane z=0. Lower tip reference z=-400. Upper tip references at radius 144.3376, angles 0/120/240. Actual acoustic phase center not specified in datasheet; measure/confirm and update localization coordinates as necessary. The upper mount needs a short vertical web because hub axis is at the nominal tip plane while the grip is at the rear. Lower mount has a short side web for cable exit, with coaxial PVC and sensor.

## Hardware and assembly
8 M4 x 0.7 x 16 mm socket head screws and 8 standard M4 hex nuts for PVC retention (7.3 mm across-flats pockets, 4.5 mm holes). Verify screw length and nut fit; hold nut seated while tightening; use light pressure only, do not crush PVC. Two additional M4 x 20 mm screws, two nuts and optional washers for lower collar. Collar halves meet at hard stops; screws do not touch sensor. Install TPU halves first, route cable through open side, then close collar. Upper inserts slide/snap into C holder. Cable clips have nominal 5.3 mm cable channel; check cable diameter and avoid pinching. No drilling or glue intended. Stainless hardware preferred.

## Critical limitations
S1 datasheet p6 gives standard body 12 x 43 mm; p4 warns thin-wall PZT can crack under asymmetric pressure. Rear 10 mm gripping band is a design assumption, not manufacturer-approved. Upper TPU nominal ID 11.8 mm; lower 11.9 mm. Do not install actual sensors until safe grip region and pressure are confirmed. Collar stops limit closure, but axial retention remains friction-based; no positive shoulder was confirmed. Check retention using the actual main parts and a suitable non-sensitive surrogate or manufacturer-approved method before submersion; no separate tester files supplied. Do not suspend sensor by cable. Confirm wet retention, TPU fit, cable clearance, and acoustic performance. CAD solid validity and STL watertightness checked; no physical fit, load, acoustic, or slicer validation performed. Assembly STEP uses simplified solid pipe and sensor envelopes, not manufacturer CAD; excludes cable clips/hardware. 
