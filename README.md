# Mechatronics

## Preliminary dimensioned drawing set

Open [the six-sheet A3 PDF](drawings/window_cleaning_robot_dimensioned.pdf).

1. Overall orthographic arrangement.
2. Enlarged module and schematic rack/pinion detail.
3. Travel envelope, crossing sequence and unresolved design checks.
4. Enlarged chamber dimension chains and reported depth stack.
5. Frame section, wheel, pinion axial view and holder bearing pair.
6. Dimensioned mullion-crossing chain and report dimension register.

Dimensions use the supplied **8.40 kg baseline** report, not the older reference images or the incompletely sized optimized scenario. This is a dimensioned conceptual envelope, not a CAD-derived fabrication drawing or verified climbing-machine design. The fixed-frame pane-fit conflict, incomplete depth packaging, mass allocation and LC2 load-share issue are explicitly flagged in the PDF.

Rebuild with Python 3:

```sh
pip install -r drawings/requirements.txt
python drawings/make_drawings.py
```

Print at A3 actual size for the stated view scales. Dimensions govern.
