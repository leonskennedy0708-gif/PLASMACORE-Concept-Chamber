# PLASMACORE-01 concept chamber CAD

**Concept model only — not a fabrication drawing.** Vacuum strength, buckling,
flange standards, welds, sealing, feedthrough ratings, thermal loads, plasma
compatibility, RF safety and 2 kV DC safety require qualified engineering review.

## Paper inputs preserved as supplied
- Chamber: 300 mm high, 360 mm diameter.
- Parallel electrodes: top anode, bottom cathode/target; 60 mm gap, adjustable
  concept range up to 100 mm.
- Graphite tile on bottom electrode.
- Diagnostic port classes: 35 CF and 63 CF.
- Radial diagnostic measurement plane 30 mm above the bottom electrode.
- 13.56 MHz RF up to 600 W with matching network; 2 kV DC bias.
- Turbo/rotary pumping; Pirani, Penning and cold-cathode gauges; MFCs and RGA.
- Ceramic sensor chip replaces the Langmuir probe.

## Assumptions (editable in config.json)
304L stainless shell; 5 mm wall; removable 18 mm flanges; 220 mm flange OD;
194 mm bolt circle; 12 x 10 mm flange holes. Electrodes 140 mm diameter and
15 mm thick. Graphite tile 130 mm diameter and 5 mm thick. Five ports with
editable angles, z positions and tube lengths. Simplified CF envelope sizes,
one 25 mm viewport with 8 mm window. Alumina chip 30 x 20 x 1 mm; carrier
42 x 30 x 5 mm; 5 mm key; 2 mm retaining clip; 24 x 2 mm protective window;
2 mm shutter; 12/8 mm arm OD/ID. Three SMA feedthrough envelopes (S11, S21,
temperature). External equipment sizes are simplified assumed envelopes.

## Coordinates
Z is chamber axis; internal bottom is z=0; inner radius 180 mm. Measurement
plane is 30 mm above the top face of the bottom electrode. Chip advances to
95 mm radius, outside the 70 mm electrode radius. Confirm this interpretation
against the source paper and process design.

## Run
Use the Python environment with CadQuery installed:
`python -m pip install -r requirements.txt`
`python build.py`
`python build.py --view`

Exports: output/geometry STEP, combined STL, component STLs and build_report.json.
CF geometry is illustrative, not standards-certified. Automated checks are
screening checks only; they do not establish collision-free motion, vacuum
integrity, RF performance or fabrication readiness.
