"""Aura Pebble P0. Millimetres, bench fit only. Run with CadQuery 2.7.0."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
import struct
import cadquery as cq

OUT = Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)
# Looking into the rear, +X right, +Y up, +Z toward the wearer.
R, H, WALL, SEAM, GAP = 22., 20., 1.7, 9.85, .25
CELL_X, CELL_Y, CELL_Z = 20., 30., 4.
MD, MT = 12., 2.0  # unverified magnet pair
EDGE = -16.25     # USB end of PCB
BOARD_W, BOARD_L = 17.78, 21.135
LED_X = (-5.8928, 5.8420)  # D3, CHG0 after rotating to USB-down
LED_Y = EDGE + 3.8608
POSTS = [(-14.15, 8.25), (14.15, 8.25)]
FLOOR, TRAY, PLATE = 1.8, 7.1, 1.1
RI = R-WALL
ZUSB, USB_W, USB_H = 13.8, 12.6, 6.
POCKET = MD/2+.2
WP = cq.Workplane

def disc(r, lo, hi, x=0, y=0):
    return WP('XY').circle(r).extrude(hi-lo).translate((x,y,lo))

def block(x,y,lo,w,l,hi,fillet=0,edges='|Z'):
    a=WP('XY').box(w,l,hi-lo,centered=(True,True,False))
    if fillet:
        a=a.edges(edges).fillet(fillet)
    return a.translate((x,y,lo))

def port():
    return block(0,-21,ZUSB-USB_H/2,USB_W,11,ZUSB+USB_H/2,2,'|Y')

def cord_channel(y):
    # A thin leader threads laterally under the bridge, through two rear slots.
    bore=WP('YZ').center(y,H-2.6).circle(1.15).extrude(5,both=True)
    for x in [-4.7,4.7]:
        bore=bore.union(block(x,y,H-3.95,3.8,4.8,H+2,1.7))
    return bore

def front_shell():
    body=disc(R,0,SEAM).edges('<Z').fillet(5.8)
    cavity=disc(RI,FLOOR,SEAM+1).edges('<Z').fillet(4.1)
    body=body.cut(cavity)
    for x,y in POSTS:
        body=body.union(disc(2.55,1.0,TRAY,x,y)).cut(disc(.8,2.55,TRAY+1,x,y))
    # The perimeter rails support the plate, leaving the pouch unloaded.
    for side in [-1,1]:
        body=body.union(block(side*(CELL_X/2+1.25),0,1.4,1.5,21,TRAY,.5))
        body=body.union(block(0,side*(CELL_Y/2+1.25),1.4,11,1.5,TRAY,.5))
    return body.union(block(0,0,1.65,17,24,FLOOR+.55,2))

def carrier():
    s=disc(18.92,TRAY,TRAY+PLATE)
    for x,y in POSTS:
        s=s.cut(disc(1.2,TRAY-1,TRAY+PLATE+1,x,y))
    for side in [-1,1]:
        s=s.union(block(side*(BOARD_W/2+.95),-6,TRAY,1.3,13,TRAY+3,.4))
    s=s.union(block(0,EDGE+BOARD_L+1,TRAY,12,1.4,TRAY+3,.5))
    for x in [-5.4,5.4]:
        s=s.union(block(x,EDGE-.75,TRAY,1.7,.95,TRAY+2.7,.35))
    return s.cut(block(10.9,-8,6,4.4,6,12,1))

def rear_shell():
    s=disc(R,SEAM,H).edges('>Z').fillet(5.)
    s=s.cut(disc(RI,SEAM-1,H-WALL).edges('>Z').fillet(3.3))
    # Short locating skirt and shoulder. The shoulder overlaps the shell.
    s=s.union(disc(RI-GAP,SEAM-1.5,SEAM+.9).cut(disc(RI-1.4,8,13)))
    s=s.union(disc(RI+.35,SEAM,SEAM+.95).cut(disc(RI-1.4,9,13)))
    for x,y in POSTS:
        s=s.union(disc(2.55,TRAY+PLATE,H-.9,x,y))
        s=s.cut(disc(1.18,6,H+1,x,y)).cut(disc(2.1,H-2.2,H+2,x,y))
    # Recessed magnetic seat, inner stop and separate retainer.
    s=s.union(disc(POCKET+1.5,H-1.4-MT,H-.8))
    s=s.cut(disc(POCKET,H-2-MT,H-1.25)).cut(disc(9.6,H-.45,H+1))
    # Isolated cord channel, accessible without separating the shells.
    s=s.union(block(0,15.45,H-5.1,15.2,7.4,H-1,2).intersect(disc(R,0,H).edges('>Z').fillet(5)))
    s=s.cut(cord_channel(15.45))
    for x in LED_X:
        s=s.cut(disc(.85,H-5,H+1,x,LED_Y))
    # Switch saddle opens toward the assembly plane.
    s=s.union(block(-16.65,-1,10.65,8.1,11.8,17.2,1).intersect(disc(RI+.55,9,H)))
    s=s.cut(block(-16.8,-1,9.5,5.9,9.2,16,.4))
    s=s.cut(block(-20.9,-1,11.7,10,6.6,15.1,1.1,'|X'))
    # Relief for contacts and leads.
    s=s.cut(block(-12,-1,9.4,4.4,6.6,14))
    mic=WP('YZ').center(4.5,13.4).circle(.8).extrude(25)
    return s.cut(mic).cut(port())

def puck():
    b=disc(9.25,0,MT+1.9).edges('%CIRCLE').fillet(.8)
    b=b.cut(disc(POCKET,.8,MT+3)).cut(disc(7.75,MT+1,MT+3))
    return b,disc(7.5,MT+1,MT+1.9)

def coupons():
    # A ring key seats in one of three labelled-by-order sockets on the strip.
    strip=block(0,0,0,51,17,1.4,2)
    for x,g in zip([-17,0,17],[.15,.25,.35]):
        strip=strip.union(disc(7.6,1,3.5,x).cut(disc(6+g,.8,4,x)))
    strip=strip.cut(disc(1,-1,3,-23.4,6.6))
    key=disc(7.6,0,1.4).union(disc(6,1.4,2.9).cut(disc(4.8,1,4)))
    bridge=block(0,0,H-5.1,17,9,H,1).cut(cord_channel(0))
    plug=block(0,-21,ZUSB-5,18,3,ZUSB+5,1,'|Y').cut(port())
    return dict(gauge_strip=strip,gauge_key=key,cord_test=bridge,plug_test=plug)

def validate_mesh(path):
    raw=path.read_bytes()
    edges=Counter()
    for t in struct.iter_unpack('<12fH',raw[84:]):
        a,b,c=t[3:6],t[6:9],t[9:12]
        assert len({a,b,c})==3, path
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n==1 and edges[v,u]==1 for (u,v),n in edges.items()), path
    return len(edges)//3

def build():
    parts=dict(front=front_shell(),separator=carrier(),rear=rear_shell(),
               magnet_cover=disc(POCKET+1.35,H-2.3-MT,H-1.4-MT))
    base,cap=puck()
    parts.update(puck=base.translate((0,0,H+.8)),puck_cap=cap.translate((0,0,H+.8)))
    refs=dict(cell=block(0,0,FLOOR+.55,CELL_X,CELL_Y,FLOOR+.55+CELL_Z,.7),
              sense=block(0,EDGE+BOARD_L/2,8.2,BOARD_W,BOARD_L,15.25,1.905),
              usb=block(0,EDGE-.7,12.2,9,1.4,15.4,.7,'|Y'),
              switch_body=block(-16.8,-1,11,5,8.5,15.7),
              slider=block(-21.0,-1,12.2,3.4,2.7,14.6),
              magnet=disc(MD/2,H-1.3-MT,H-1.3),
              puck_magnet=disc(MD/2,H+1.6,H+1.6+MT))
    all_items={**parts,**refs}
    report={'units':'mm','scope':'Nominal dry fit only. See README for omissions.','parts':{}}
    for n,p in {**parts,**coupons()}.items():
        assert p.val().isValid() and len(p.solids().vals())==1,n
        bb=p.val().BoundingBox()
        # Native assembly orientation. Lower to build plane before slicing.
        file=OUT/(n+'.stl')
        p.translate((0,0,-bb.zmin)).val().exportStl(str(file),.045,.16,relative=True)
        report['parts'][n]=dict(size=[round(v,3) for v in (bb.xlen,bb.ylen,bb.zlen)],
                               facets=validate_mesh(file))
    pairs=0
    for (a,p),(b,q) in combinations(all_items.items(),2):
        v=p.val().intersect(q.val()).Volume()
        assert v<1e-5,(a,b,v)
        pairs+=1
    report['non_overlapping_pairs']=pairs
    asm=cq.Assembly(name='Aura_P0')
    for n,p in all_items.items():
        color=(.94,.94,.91) if n in parts else (.25,.32,.36)
        if n=='cell': color=(.89,.67,.18)
        if n=='sense': color=(.07,.29,.23)
        if n=='separator': color=(.56,.72,.75)
        asm.add(p,name=('REF_' if n in refs else '')+n,color=cq.Color(*color))
    path=OUT/'Aura_P0.step'
    asm.export(str(path))
    back=cq.importers.importStep(str(path))
    assert len(back.solids().vals())==len(all_items)
    report['step_solids']=len(all_items)
    (OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)

if __name__=='__main__':
    build()
