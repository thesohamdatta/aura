# Aura Pebble P1

**Bench prototype for unpowered fit checks.** Start with the [USB rim sample](out/usb_test.stl).
Keep the cell and magnets inert. The enclosure has no clearance for a confirmed internal antenna yet.

![CAD rendering of P1 showing the unmarked front, recessed rear and detachable shirt puck](preview.jpg)

[Assembly video](assembly.mp4) · [STEP assembly](out/Aura_P1.step) · [Mechanical references](FINDINGS.md) · [Design brief #96](https://github.com/thesohamdatta/aura/issues/96)

## What changed

Keep the camera-free Sense expansion board, the front battery, the downward port and the left slider in rear view.
Use the same white polylactic acid (PLA) and two rear fastener positions.
Keep the split below the port. A shallow bevel makes small joint offsets less conspicuous.

| Feature | [P0](../README.md) | P1 |
| --- | --- | --- |
| Body without puck | Ø44 × 20 mm | Ø44 × 20 mm |
| Unique print designs / total pieces | 6 / 6 | 4 / 6 |
| Solid volume with backer | 12.068 cm³ | 10.842 cm³ |
| Opening at the rim | 12.6 × 6 mm | 13 × 8.4 mm |
| Space below circuit board | 0 mm | 1 mm |
| Switch capture | Open below | Tray supports base, rear pocket limits lift |
| Magnet covers | Three distinct shapes | One cup printed three times |

The [checks](out/checks.json) compare the same six printed solids per revision. P1 removes 10.16% of nominal plastic volume.
No extra purchased hardware enters the design. Reuse the two screws, cord, breakaway clasp and magnet pair after confirming dimensions.
Use identical slicer profiles and include supports, rejected samples and finishing when comparing actual cost.

## Cross-section and constraints

![CAD section through the port, battery, tray, camera-free Sense stack and shared magnet seats](section.svg)

View from behind with the cord at twelve o’clock. Positive X goes right, Y toward the cord and Z toward the wearer.
Measure Z from the front face. The stepped split sits at 8.7 mm. Its lip allows 0.25 mm radial clearance.

- **Cell.** The 20 × 30 × 4 mm dummy ends at Z5.6. The shield starts at Z6.4.
  The 0.8 mm allowance requires verification against the actual taped pouch and its supplier limits.
  The tray sits on rails and screw posts. Keep closure force off the pouch.
- **Board.** Four pads raise the board above the continuous 1 mm shield. Rear stops leave 0.30 mm above the dummy edges.
  The 7.05 mm stack assumption leaves 0.35 mm beneath the central cup.
  Check real solder, microphone, expansion connector and antenna plug before closing.
- **Wires.** Run the dummy battery leads along the right edge and through the tray opening near X11.85, Y−7.
  The two checked channels represent straight 0.8 mm leads. Confirm bends, strain relief and switch terminal routing by hand.
- **Power and charge.** Test the 5 × 8.5 × 4.7 mm switch dummy through 3 mm travel.
  Fit the actuator through the open seam. The front tongue fills the lower slot.
  The socket face sits 3.95 mm inside the outer radius. Verify the cable shoulder and full insertion.
- **Light and sound.** Keep the [board-derived indicator spacing](../README.md#usb-and-the-indicators) of 11.7348 mm.
  The two Ø1.7 bores face rearward. The right Ø1.6 acoustic opening remains provisional.
  Check both light paths and the microphone against the installed board.
- **Antenna.** The A-02 flat outline needs a 41.29 mm diagonal. The largest cylindrical cavity spans 40.8 mm.
  The 2.6 mm right seam notch admits a loose coaxial lead for external bench routing.
  Keep the radiator outside for this trial. The slot provides no strain relief or sealing.

## Print and dry fit

Use millimetres at 100% scale. Start with a 0.4 mm nozzle, 0.16 mm layers and three perimeters.
Check the [printing guidance](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) and inspect bridges in your slicer.
Reuse the [P0 gauges](../README.md#make-the-first-fit-sample) for the lip and cord. The new port replaces the old plug test.

| File | Qty | Orientation and purpose |
| --- | ---: | --- |
| [USB test](out/usb_test.stl) | 1 trial | Flat cut end down. The rim segment retains the full curved opening. |
| [Front](out/front.stl) | 1 | Smooth face down. Check rounding, tongue and pilot holes. |
| [Tray](out/tray.stl) | 1 | Flat barrier down. Deburr the lead path. |
| [Rear](out/rear.stl) | 1 | Outside down. Inspect the centre recess and shoulders for removable supports. |
| [Cup](out/cup.stl) | 3 | Open side up. Keep mating lands flat. |

1. Try the actual USB-C cable through the sample. Check seating against a disconnected board at the specified setback.
   The test piece checks the rim only. Repeat insertion with the board captured in the full shell.
2. Seat one Ø12 × 2 dummy disc inside the rear. Fit a cup open-side inward over the disc.
   Pair the remaining cups mouth to mouth around another dummy. Mark attracting faces before any later permanent closure.
   The cup lands require a validated bond. They have no positive latch. Reject separation or accessible magnets.
3. Load the dummy cell and tray. Seat the board, dress the mock leads and fit the switch into the rear.
   Lower the rear along Z. Stop at resistance. Reopen and inspect the dummy for contact marks.
4. Verify driver access, head depth, screw length and pilot fit on scrap before fastening.
   The pilots measure Ø1.6 × 3.9 mm. The Ø4.2 counterbores start 2.2 mm below the rear plane.
5. Thread a removable leader through the Ø2.3 bridge and loop the white cord through it.
   Test attachment changes on a weighted dummy over padding. Keep the breakaway clasp.

## Reproduce and check

Use Python 3.12 from this folder with the [P0 STEP baseline](../out/Aura_P0.step) in place.

```sh
python -m pip install cadquery==2.7.0
python p1.py
```

The [generator](p1.py) overwrites geometry and check results. Keep assertions enabled.
The static illustration and video show this revision only. The coloured components represent occupied space.
The model excludes actual screws, wire bends, antenna, cord, adhesives, plug tolerances and heat.

The generator checks 78 rigid pairs and seven discrete closure positions, including seated.
The port accepts an 11 × 8 × 15 mm reference volume in CAD.
Additional checks cover switch insertion and stroke, the lead corridors, rear optical axes and the antenna exit.
The generator reopens 13 STEP solids and checks paired edges on five meshes.
Sampled positions cannot prove a continuous assembly path. Physical testing remains open under [#88](https://github.com/thesohamdatta/aura/issues/88).

Keep live cells and loose magnets out of the trial. Use the [existing release checks](../README.md#verification-and-release) before any powered or wearable evaluation.
