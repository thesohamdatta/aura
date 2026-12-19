# Pebble P1 mechanical review

Use the [Seeed ESP32-S3 series datasheet][sheet] as the nominal reference. Verify each dimension against the installed revision before releasing a shell.

## Keep both boards

The microphone lives on the expansion board. Remove the camera and retain the board, connector and microphone clearance.
Seeed specifies a 21 × 17.8 × 5 mm base and a 15.3 × 17.8 mm expansion footprint.
The 15 mm overall height includes the camera. Measure the remaining stack from its support plane.
Check microphone alignment and both LED sight lines with the rear shell installed. [Sections 7.1 and 7.6][sense]

## Test the cable and solder joints

The connector extends 1.80 ± 0.10 mm beyond the PCB.
Seeed recommends an 11 × 8 mm opening and 15 mm insertion clearance. [Table 7-5][usb]
Test the actual plug shoulder through the curved rim. Confirm full engagement and withdrawal without moving the board.

Keep the battery shield intact. Give the underside solder joints space above it.
For a 17.78 mm PCB width, both battery pads lie approximately 4.45 mm right of centre in rear view with USB down.
BAT+ sits 10.16 mm from the USB edge, BAT− sits 8.255 mm from it. [Tables 7-8 and 7-9][pads]
Check the assembled lead exit with a dummy pouch before closing.

## Check the antenna before shrinking the case

The A-02 antenna body measures 37.4 × 17.5 mm. Allow 5 mm bending clearance for its 80 mm cable. [Table 7-7][rf]
Its flat rectangular envelope needs a 41.29 mm diagonal. That exceeds the 40.6 mm nominal [P0 bore][p0].
Confirm the supplied antenna variant and placement before claiming fit.
Keep the radiating area clear of battery and metal. Compare wireless performance with and without the magnetic puck. [Section 8.2.2][layout]

[sheet]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=73
[sense]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=82
[usb]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=78
[pads]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=81
[rf]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=79
[layout]: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf#page=87
[p0]: https://github.com/thesohamdatta/aura/blob/6d103bedfcfd1ed87959946afcb8f81ff4a3f089/hardware/prototypes/pebble/prototype.py#L11-L20
