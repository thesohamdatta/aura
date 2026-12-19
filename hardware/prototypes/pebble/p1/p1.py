"""AURA P1. Millimetres. CAD fit study, unpowered dummy components only."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
import struct
import cadquery as cq

OUT = Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)
WP = cq.Workplane
# Rear view. +Y goes to the cord. Z0 is the outward face.
R, H, WALL, SEAM, GAP = 22., 20., 1.6, 8.7, .25
RI = R - WALL
FLOOR, TRAY, PLATE, BOARD = 1.6, 6.4, 7.4, 8.4
EDGE, PORT_Z = -16.25, 14.
LED_X, LED_Y = (-5.8928, 5.8420), EDGE + 3.8608
POSTS = [(-14.15, 8.25), (14.15, 8.25)]
# Placeholder pair. Each cavity gets 0.20 radial and 0.10 axial allowance per half.
MD, MT = 12., 2.
POCKET = MD/2 + .2
HALF = MT/2 + .1
CUP = HALF + .85
JOINT = H - .30 - CUP

def disc(r, lo, hi, x=0, y=0):
    return WP('XY').circle(r).extrude(hi-lo).translate((x,y,lo))

def block(x,y,lo,w,l,hi,fillet=0,edges='|Z'):
    a=WP('XY').box(w,l,hi-lo,centered=(True,True,False))
    if fillet:
        a=a.edges(edges).fillet(fillet)
    return a.translate((x,y,lo))

def cord_channel(y):
    # A thin leader threads laterally under the bridge, through two rear slots.
    bore=WP('YZ').center(y,H-2.6).circle(1.15).extrude(5,both=True)
    for x in [-4.7,4.7]:
        bore=bore.union(block(x,y,H-3.95,3.8,4.8,H+2,1.7))
    return bore


def front():
    # Thin shadow line at the join. The flat land under the cell stays uninterrupted.
    a = disc(R,0,SEAM).edges('<Z').fillet(5.35).edges('>Z').chamfer(.22)
    a = a.cut(disc(RI,FLOOR,11).edges('<Z').fillet(2.0))
    for x,y in POSTS:
        a = a.union(disc(2.45,1,TRAY,x,y)).cut(disc(.8,2.5,8,x,y))
    for side in (-1,1):
        for y in (-2,7):
            a = a.union(block(side*11.1,y,1,1.35,5,TRAY,.35))
        a = a.union(block(0,side*16.1,1,9,1.4,TRAY,.45))
    # Close the unused lower part of the service slot as the two shells meet.
    tongue = disc(R,SEAM-.65,11.65).cut(disc(RI,6,13))
    return a.union(tongue.intersect(block(-21,-1,6,6,6.15,12)))

def tray():
    # Slim the rim, leaving the battery fully shielded and the closure posts supported.
    a = disc(18.75,TRAY,PLATE)
    a = a.cut(block(18,0,5,11,10,9,1.25)).cut(block(12.5,-7,5,3.5,5.6,9,.8))
    for x,y in POSTS:
        a = a.cut(disc(1.2,6,9,x,y))
    for sign in (-1,1):
        for y in (-11.6,1.1):
            a = a.union(block(sign*7.8,y,TRAY,1.6,3.4,BOARD,.3))
            a = a.union(block(sign*9.75,y,TRAY,1.2,3.4,10.3,.3))
        a = a.union(block(sign*5.9,EDGE-.8,TRAY,1.8,1,10.55,.25))
    a = a.union(block(0,5.84,TRAY,11,1.3,10.4,.35))
    # Fixed lower switch seat. The top and sides are on the rear shell.
    return a.union(block(-16,-1,TRAY,3.5,7.2,10.85,.55))

def cup():
    # Three identical prints, open side up. Two oppose each other in the backing puck.
    return disc(9,0,CUP).edges('<Z').fillet(.65).cut(disc(POCKET,.85,CUP+1))

def rear():
    skin = disc(R,SEAM,H).edges('>Z').fillet(5.5).edges('<Z').chamfer(.22)
    a = skin.cut(disc(RI,8,H-WALL).edges('>Z').fillet(3.9))
    # Locating lip, broken only at the switch and coax lead.
    lip = disc(RI-GAP,SEAM-1.0,SEAM+.85).cut(disc(19.,6,12))
    bridge = disc(RI+.3,SEAM,SEAM+.85).cut(disc(19.,6,12))
    a = a.union(bridge).union(lip)
    for x,y in POSTS:
        a = a.union(disc(2.45,PLATE,19.1,x,y))
        a = a.cut(disc(1.18,6,21,x,y)).cut(disc(2.1,17.8,21,x,y))
    # The recessed land centres the common cup behind the disc.
    a = a.union(disc(10.4,JOINT-.85,19.2)).cut(disc(9.25,14,JOINT))
    a = a.cut(disc(POCKET,14,JOINT+HALF)).cut(disc(9.5,H-.30,21))
    a = a.union(block(0,15.45,H-5.1,15.2,7.4,H-1,2).intersect(skin))
    a = a.cut(cord_channel(15.45))
    for x in LED_X:
        a = a.cut(disc(.85,15,21,x,LED_Y))
    for sign in (-1,1):
        a = a.union(block(sign*7.95,-9.3,15.75,1.5,3.2,19,.35))
    # Open the actuator slot to the seam so a prewired switch can drop in axially.
    a = a.union(block(-16.55,-1,9.6,8.15,11.8,17.3,1).intersect(skin))
    a = a.cut(block(-16.8,-1,6,5.9,9.2,16,.38))
    a = a.cut(block(-21,-1,6,8,6.8,15.35,.45,'|X'))
    a = a.cut(block(-12,-1,8,4.5,6.6,14.7))
    a = a.cut(WP('YZ').center(4.5,13.6).circle(.8).extrude(25))
    # Removable cable in a split notch for off-body antenna trials.
    a = a.cut(block(21,0,6,7,2.6,11.3,.5,'|X'))
    return a.cut(block(0,-23,PORT_Z-4.2,13,14,PORT_Z+4.2,1,'|Y'))

def references():
    return dict(cell=block(0,0,FLOOR,20,30,FLOOR+4,.7),
                sense=block(0,EDGE+21.135/2,BOARD,17.78,21.135,BOARD+7.05,1.905),
                usb=block(0,EDGE-.90,12.4,8.98,1.8,15.6,.7,'|Y'),
                switch_body=block(-16.8,-1,11,5,8.5,15.7),
                slider=block(-21,-1,12.2,3.4,2.7,14.6),
                magnet=disc(MD/2,JOINT-MT/2,JOINT+MT/2),
                puck_magnet=disc(MD/2,H+.8+CUP-MT/2,H+.8+CUP+MT/2))

def assembly():
    c = cup()
    return dict(front=front(),tray=tray(),rear=rear(),
                cover=c.translate((0,0,JOINT-CUP)),
                puck=c.translate((0,0,H+.8)),
                lid=c.rotate((0,0,0),(1,0,0),180).translate((0,0,H+.8+2*CUP)))

def validate_mesh(path):
    raw=path.read_bytes()
    edges=Counter()
    for t in struct.iter_unpack('<12fH',raw[84:]):
        a,b,c=t[3:6],t[6:9],t[9:12]
        assert len({a,b,c})==3, path
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n==1 and edges[v,u]==1 for (u,v),n in edges.items()), path
    return len(edges)//3

def clear(label, volumes, obstacles):
    for volume in volumes:
        for name, item in obstacles.items():
            overlap = volume.val().intersect(item.val()).Volume()
            assert overlap < 1e-5, (label,name,overlap)

def verify(parts, refs):
    all_items = {**parts,**refs}
    pairs = list(combinations(all_items.items(),2))
    for (n,a),(m,b) in pairs:
        clear(n,[a],{m:b})
    # Full insertion envelope up to the nominal connector face.
    plug = block(0,EDGE-1.8-7.5,PORT_Z-4,11,15,PORT_Z+4)
    clear('plug',[plug],all_items)
    # Movement along Y and straight approach of the switch through the rear seam.
    slider = block(-21,-1,12.2,3.4,5.7,14.6)
    clear('switch travel',[slider],{n:v for n,v in parts.items()})
    clear('switch insertion',[block(-16.8,-1,0,5,8.5,15.7),block(-21,-1,0,3.4,5.7,14.6)],
          {'rear':parts['rear']})
    # Two simulated 0.8 mm high leads from the BAT pads. Keep the tray continuous.
    paths = []
    for y in [EDGE+8.255,EDGE+10.16]:
        paths.extend([block(8.18,y,7.5,8.27,.8,8.3),block(11.85,y,3,.8,.8,8.3)])
    clear('lead path',paths,all_items)
    clear('external lead slot',[block(18,0,9.05,11,1.5,10.55)],all_items)
    clear('optical axes',[disc(.65,15.46,22,x,LED_Y) for x in LED_X],parts)
    # Check approach from the rear with the switch in the saddle and the cap fitted.
    fixed = {n:all_items[n] for n in ['front','tray','cell','sense','usb']}
    for dz in (8,4,2,1,.5,.25):
        moving = [all_items[n].translate((0,0,dz)) for n in ['rear','cover','switch_body','slider']]
        clear('approach '+str(dz),moving,fixed)
    return dict(pairs=len(pairs),plug_mm=[11,8,15],slider_travel_mm=3,lead_height_mm=.8,
                optical_pitch_mm=round(LED_X[1]-LED_X[0],4),approach_samples_mm=[8,4,2,1,.5,.25,0])

def build():
    parts = assembly()
    refs = references()
    checks = verify(parts,refs)
    print('Envelope checks',checks)
    # Take the test section directly from the finished rim. The flat cut ends face the bed.
    coupon = parts['rear'].intersect(block(0,-21,6,19,8,22)).rotate((0,0,0),(1,0,0),-90)
    prints = dict(front=parts['front'],tray=parts['tray'],
                  rear=parts['rear'].rotate((0,0,0),(1,0,0),180),cup=cup(),usb_test=coupon)
    inventory = {}
    for name,part in prints.items():
        assert len(part.solids().vals()) == 1 and part.val().isValid(), name
        bb = part.val().BoundingBox()
        file = OUT / (name+'.stl')
        part.translate((0,0,-bb.zmin)).val().exportStl(str(file),.04,.16,relative=True)
        inventory[name] = dict(quantity=3 if name=='cup' else 1,facets=validate_mesh(file),
                               size_mm=[round(v,3) for v in (bb.xlen,bb.ylen,bb.zlen)])
    asm = cq.Assembly(name='Aura_P1')
    colors = dict(cell=(.97,.72,.26),sense=(.08,.45,.37),tray=(.5,.73,.78),
                  magnet=(.5,.43,.61),puck_magnet=(.5,.43,.61))
    for n,p in {**parts,**refs}.items():
        default = (.95,.95,.94) if n in parts else (.28,.33,.37)
        asm.add(p,name=('REF_' if n in refs else '')+n,color=cq.Color(*colors.get(n,default)))
    file = OUT/'Aura_P1.step'
    asm.export(str(file))
    back = cq.importers.importStep(str(file)).solids().vals()
    assert len(back)==13 and all(s.isValid() for s in back)
    p0 = cq.importers.importStep(str(OUT.parents[1]/'out'/'Aura_P0.step')).solids().vals()
    assert len(p0)==13
    baseline = sum(s.Volume() for s in p0[:6])
    now = sum(s.val().Volume() for s in parts.values())
    assert now < baseline
    report = dict(scope='Nominal rigid geometry only. Excludes supports and physical tolerances.',
                  solids=len(back),checks=checks,meshes=inventory,p0_mm3=round(baseline,2),p1_mm3=round(now,2),
                  reduction_percent=round((1-now/baseline)*100,2))
    (OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)

if __name__=='__main__':
    build()
