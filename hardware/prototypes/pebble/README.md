# Aura Pebble · P0 enclosure specification

**Status — digital fit study.** Print test pieces and empty shells only.
Hold powered tests and wear trials until the relevant checks below pass.

![CAD render of the smooth front, rear shell and removable shirt backing puck](preview.jpg)

## Product and use

Build a compact, circular voice pendant for a standard white PLA printer.
Give the outward face one uninterrupted surface.
Let the wearer change attachments without tools or access to the battery.

- **Necklace.** Feed a thin replaceable leader through one rear slot, under the bridge and out the other slot.
  Fit the white braided cord through that loop. Use a breakaway clasp at the neck.
- **Shirt.** Remove the leader. Place the pendant outside the garment and the capped backing puck inside.
  One captive disc in each half provides attraction. A shallow rear circle locates the puck against thin fabric.
- **Controls.** With the rear facing you, the switch sits on the left and USB-C points down.
  Lift the pendant to check its two rear indicators. Fabric can obscure both during wear.

Retain the XIAO ESP32-S3 Sense expansion board and microphone. Remove the camera module and ribbon.
Exclude a camera aperture, front lights, a projecting hook, exposed magnets and a heatsink from P0.
Keep the existing case, firmware and app unchanged. Defer waterproofing, production tooling and certification.

## Packaging and dimensions

![Centre section from the STEP model showing the separate load paths and the backing puck](section.svg)

All dimensions are millimetres. View the rear with the cord at twelve o’clock.
The origin sits at the centre of the outer front plane. Positive X points right, Y up and Z toward the wearer.

| Feature | P0 nominal | Decision or check |
| --- | --- | --- |
| Body | Ø44 × 20 | Excludes removable puck. Measure thickness after dry fit. |
| Outer edge | Front R5.8, rear R5.0 | Planar centres with round shoulders. Inspect the highlight after finishing. |
| Split | Z9.85, skirt overlap 1.5, radial gap 0.25 | Near midline for P0. Move rearward after verifying connector clearance. |
| Main wall and floor | 1.7 and 1.8 | Measure after finishing. Keep joint and optical surfaces masked. |
| Cell dummy | 20 × 30 × 4, Z2.35–6.35 | Nominal 0.75 gap to separator. Confirm full taped envelope and vendor allowance. |
| Separator | Ø37.84, plate Z7.1–8.2 | Rails and posts carry closure loads around the pouch. |
| Sense envelope | 17.78 × 21.135 × 7.05, Z8.2–15.25 | Combined height assumed. Check both boards, solder and connector. |
| Fastening | X ±14.15, Y 8.25 | Two rear Ø2.36 clearances, Ø4.2 counterbores and Ø1.6 pilots. Select screws by test. |
| Rear recess | Ø19.2 × 0.45 | Disc pocket Ø12.4. Check coverage and retention. |
| Backing puck | Ø18.5 × 3.9 | Two Ø12 × 2 disc placeholders total. Illustrated fabric gap 0.8. |
| Cord | Ø2.3 transverse bore, Y15.45 | Test the leader separately from the thicker necklace. |
| Switch | 5 × 8.5 × 4.7 dummy | Add final lower restraint after measuring body, terminals and travel. |
| Microphone | Ø1.6 right edge, Y4.5, Z13.4 | Provisional inlet. Verify acoustic path and isolation from clothing noise. |

The cell listing conflicts on capacity. Treat the pictured 402030 dimensions as a fit hypothesis.
Confirm the installed cell, protection, polarity, lead exit and charging limits independently.
Disc diameter and grade remain unknown. Check real hardware before sizing either pocket.
A round magnet can rotate. Validate slip through actual clothing, including the printed skins and recess.

### USB and the indicators

Place the PCB bottom edge at Y −16.25. Centre the connector at X0.
The rounded USB opening measures 12.6 × 6 with R2 corners at Z13.8.
The reference mouth ends at Y −17.65, about 4.35 inside the maximum rim.
Test full cable seating against that setback. Relieve the outer rim locally if the plug shoulder bottoms out.

| Rear view | X | Y | Opening |
| --- | ---: | ---: | --- |
| User LED D3 | −5.8928 | −12.3892 | Ø1.70 |
| Charge LED CHG0 | +5.8420 | −12.3892 | Ø1.70 |

The nominal separation is **11.7348 mm centre to centre**.
The [Seeed base PCB layout](https://github.com/Seeed-Studio/OPL_Kicad_Library/blob/b0035c51eb0348bb3e165fdb2f2765fa3d1d17bd/Seeed%20Studio%20XIAO%20ESP32S3/ESP32S3.kicad_pcb) supplies the two footprint centres.
Convert KiCad positions with `x = 148.5011 − X` and `y = −16.25 + Y − 94.4361`.
Use these numbers for registration only. Check the actual board revision and sight lines with the daughterboard installed.
Route separate light guides if either emitter is hidden. Check leakage through white PLA.

## Make the first fit sample

Open the [STEP assembly](out/Aura_P0.step) in a CAD viewer. Hide all seven REF_ solids before reviewing printed parts.
The [source](prototype.py) uses CadQuery 2.7.0. From this folder, run the following in an isolated Python environment.

```sh
python -m pip install cadquery==2.7.0
python prototype.py
```

The generator overwrites STEP, STL and JSON outputs. Regenerate illustrations separately after geometry changes.
Inspect each slice in millimetres at 100% scale.
Start with white PLA, a 0.4 nozzle, 0.16 layers and three perimeters. Tune for the actual printer.

1. Print the [strip](out/gauge_strip.stl) and [key](out/gauge_key.stl) flat.
   With the marker at upper left, try 0.15, 0.25 and 0.35 radial clearances from left to right.
2. Print the [bridge](out/cord_test.stl) and [port](out/plug_test.stl). Lay the port sample on its broad face.
   Deburr and cycle five times. The port sample checks the opening alone. Test the full setback in the shell.
3. Slice the [front](out/front.stl) face down and [separator](out/separator.stl) rails up.
   Trial the [rear](out/rear.stl) exterior down. Review supports around the recess, slots, rounded shoulders and bosses.
   Keep support material removable. Avoid trapped supports inside the tunnel.
4. Print the [rear disc cover](out/magnet_cover.stl), [puck](out/puck.stl) and [cap](out/puck_cap.stl) flat.
   Verify dummy disc capture. The covers need secure retention before any real magnet test.
5. Seat the inert cell, separator and dummy board. Route mock leads through the relief.
   Check the switch, cable shoulder and screw stops. Close without force. Inspect for pressure marks after reopening.
6. Check seam consistency under raking light. Finish only bare shells. Repeat fits after sanding or coating.

### Verification and release

The [check report](out/checks.json) records ten closed, consistently oriented meshes and thirteen reimported STEP solids.
The generator checks 78 nominal pairs for overlap above a numerical tolerance of 0.00001 cubic millimetres.
Those checks exclude cables, solder, screws, antenna, fabric, optical paths, retention forces and printer variation.
P0 requires physical evidence before release. Keep results and revision identifiers in [tracker #88](https://github.com/thesohamdatta/aura/issues/88).

| Ticket | Depends on | Evidence required |
| --- | --- | --- |
| [#89](https://github.com/thesohamdatta/aura/issues/89) | Start | Measure components and confirm the board datum twice. |
| [#90](https://github.com/thesohamdatta/aura/issues/90) | Start | Log five cycles per coupon with material and slicer settings. |
| [#91](https://github.com/thesohamdatta/aura/issues/91) | 89, 90 | Open and close five times without pinching wires or marking the dummy. |
| [#92](https://github.com/thesohamdatta/aura/issues/92) | 89, 91 | Cycle cable and switch ten times each. Verify light paths, antenna clearance and audio. |
| [#93](https://github.com/thesohamdatta/aura/issues/93) | 89, 91 | Test weighted dummy per fabric. Log 10 swaps, 10 minutes vertical and 30 movements. |
| [#94](https://github.com/thesohamdatta/aura/issues/94) | 92, 93 | Record camera-free boot, audio, wireless, charging and thermal results. Document the release decision. |

Reject loose magnets, cracking, release, sharp edges, trapped leads or cell compression.
Keep small magnets away from children. Review implant interference risks before considering chest wear.
Confirm battery protection and limits before energizing. Check camera-free firmware and compare open versus enclosed audio and radio performance.
Run separate supervised charging and streaming tests off-body. Record ambient, cell and rear surface temperatures against predefined limits.
Keep wear trials on hold if any limit, retention test or component identity remains unresolved.

### Engineering references

- [Seeed XIAO ESP32-S3 Sense resources](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/#resources)
- [Lithium polymer handling precautions](https://www.dynamis-batterien.de/fileadmin/user_upload/batterie/service/DYNAMIS-LP_Handling-Precautions.pdf)
- [CPSC magnet safety](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets)
- [FDA guidance on magnets and implanted devices](https://www.fda.gov/radiation-emitting-products/cell-phones/magnets-cell-phones-and-smart-watches-may-affect-pacemakers-and-other-implanted-medical-devices)
