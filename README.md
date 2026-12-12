# Breast-Tumor Detection Antenna Sensor at 5.8 GHz

A 1 x 4 array of slotted rectangular microstrip patch antennas on RT Duroid 5880, used as a
monostatic microwave radar for breast-tumor detection. The antenna transmits and receives
through the same port and reads its own reflection coefficient, S11. A tumor in its near field
loads the aperture, and that loading shows up in the position and the depth of the resonance.

The sensor was designed, simulated independently in CST Microwave Studio and Ansys HFSS,
fabricated on the same laminate, and measured against a breast-equivalent phantom assembled
from household materials.

**Author:** Omar Mohamed Farouk  
Suez Canal University, Faculty of Engineering, Communications and Electronics Engineering Department, May 2026.

The design follows Chaturvedi, Maddirala and Kumar (2025). See [references](references/).

## The physical principle

At 5.8 GHz the permittivity of breast fat is 4.5 and that of tumor tissue is 60, with
conductivities of 0.42 and 5.8 S/m. A tumor therefore presents a contrast of more than thirteen
to one against the fat around it, and it does so without ionizing radiation, which is what makes
repeated screening safe. That dielectric contrast, not density and not X-ray attenuation, is the
quantity the sensor responds to.

The sensor is a monostatic radar: one antenna, one port, and the reflection coefficient at that
port referred to 50 ohm. Whatever lies in the near field of the aperture changes the input
impedance, and the change appears in the S11 trace as a movement of the null frequency and a
change in the null depth. No image is reconstructed and no reconstruction algorithm is needed
to say that something has changed.

The element starts as an ordinary rectangular patch resonant at 6.9 GHz. Four rectangular slots
cut into its non-radiating edges force the surface current to travel a longer path, which brings
the resonance down to 5.8 GHz and leaves the element about 35% smaller than a conventional
patch at that frequency: 15 x 14.8 mm against roughly 20 mm. Four elements are fed from one
50 ohm port through a corporate network of quarter-wave transformers (50 to 100 ohm split,
70.71 ohm transformers, lambda_g / 4 = 9.60 mm), so the array radiates as one aperture. The
footprint is 38 x 92 mm.

Everything sits on one layer of RT Duroid 5880 (relative permittivity 2.2, loss tangent 0.001,
0.508 mm thick), thin enough to conform to the curve of a breast.

## Results

Simulation and measurement of the array in free space. The operating band is the 5.725 to
5.875 GHz ISM allocation, and all three resonances sit inside it.

| Quantity                | CST Microwave Studio | Ansys HFSS | Measured |
|-------------------------|----------------------|------------|----------|
| Resonant frequency      | 5.786 GHz            | 5.780 GHz  | 5.7745 GHz |
| Minimum S11             | -34.58 dB            | -26.93 dB  | -21.92 dB |
| -10 dB bandwidth        | not reported         | 38.8 MHz   | 43.8 MHz |
| VSWR at resonance       | 1.038                | 1.09       | 1.17 |

Each VSWR number has its own origin: 1.038 simulated in CST at 5.786 GHz, 1.09 simulated in
HFSS at 5.780 GHz, and 1.17 measured, computed from the exported VNA sweep at 5.7745 GHz. The CST
minimum falls at 5.786 GHz, the same frequency as its S11 resonance, as it must: -34.58 dB of
return loss is a VSWR of 1.038.

![CST simulated VSWR from 2 to 8 GHz, minimum 1.038 at 5.786 GHz](simulation/cst/cst_vswr_2-8GHz.jpg)

Radiation, in free space: peak directivity 12.49 dBi, gain 11.9 dBi, radiation efficiency 90.3%.
On the phantom the gain falls to 2.1 dBi and the efficiency to 32.5%. The missing power has gone
into the tissue, which is the point of the exercise.

Phantom study, CST. The phantom is a hemisphere of radius 56 mm with a 4 mm skin layer, fat to a
radius of 52 mm, and a spherical tumor of radius 12.5 mm sitting 10 mm below the skin; the array
is held 3 mm off the surface.

| Quantity                    | Free space | Tumor present |
|-----------------------------|------------|---------------|
| Resonant frequency          | 5.786 GHz  | 5.792 GHz     |
| Minimum S11                 | -34.58 dB  | -15.59 dB     |

So a tumor moves the resonance up by 6 MHz and raises the return loss by 19 dB. Moving the tumor
off the array axis shifts the resonance down; growing it at a fixed position shifts it up. Both
trends come from this project's own simulation study; the published study reports them with the
opposite sign, which the report notes.

Specific absorption rate, CST, 1 g average: 0.739 W/kg, against the 1.6 W/kg limit of
IEEE C95.1-1999, or about 46% of it. The absorption concentrates in the tumor, which is a safety
consideration and also an opportunity, since a local rise in absorption is a local rise in
temperature.

Measurement against simulation. The measured null is 11.5 MHz below the simulated one out of
5774.5 MHz, a fraction of a percent, and the measured null is 12.7 dB shallower. The dominant
cause of the shallower null is the SMA connector, which is not in the simulation model and adds
a parasitic inductance at the feed point; PCB tolerances and the real dielectric constant of the
laminate contribute the rest. For a sensor the position of the null matters and its absolute depth
does not, so this is a good agreement.

## Repository layout

```
.
├── docs/
│   ├── report.pdf            full project report, 16 pages
│   ├── report.tex
│   ├── project-notes.pdf     condensed notes, 6 pages
│   ├── project-notes.tex
│   └── figures/              the eleven figures report.tex includes
├── simulation/
│   ├── hfss/breast_antenna_array.hfss    Ansys HFSS project, HFSS v15
│   └── cst/
│       ├── breast_antenna_array.cst      CST Studio Suite 2024 project
│       └── cst_vswr_2-8GHz.jpg           VSWR plot exported from that project
├── measurement/
│   └── vna_s11_sweep_2-8GHz.csv          exported VNA sweep, 1500 points
├── analysis/
│   ├── plot_s11.py                       reads the CSV, prints the numbers, draws the figure
│   └── s11_measured.png                  output of that script
└── references/
    └── README.md                         the paper the design follows
```

The two written documents are the report and a shorter set of project notes. Both are LaTeX,
11 pt, A4, and they share one layout. The network analyzer screen capture used as Figure 10 of the
report is `docs/figures/vna.jpg`.

## Reproducing

**The measured figure and the numbers in the tables.** From the repository root:

```
python3 analysis/plot_s11.py
```

Needs numpy and matplotlib. The script reads `measurement/vna_s11_sweep_2-8GHz.csv`, prints the
minimum, its frequency, the -10 dB band, the shift from the 5.786 GHz simulation and the VSWR at
resonance, and writes `analysis/s11_measured.png`. Its output on the delivered sweep:

```
samples                : 1500
span                   : 2.000 to 8.000 GHz
sample spacing         : 4.00 MHz
minimum S11            : -21.92 dB at 5.7745 GHz
shift from design      : 25.5 MHz
shift from CST 5.786   : 11.5 MHz
-10 dB band            : 5.7524 to 5.7962 GHz, 43.8 MHz
VSWR at resonance      : 1.17
```

**The documents.** In `docs/`:

```
pdflatex report.tex && pdflatex report.tex
pdflatex project-notes.tex && pdflatex project-notes.tex
```

Two passes each, for the cross-references. No packages beyond a standard TeX Live installation.
The figures sit in `docs/figures/`, which is what the graphics path in `report.tex` points at.

**The simulations.** The two archives are the models themselves, not exports. Open the HFSS
project in Ansys Electronics Desktop (HFSS v15 or later; it will offer to migrate the project)
and the CST project in CST Studio Suite 2024 or later. They are not scripted, and the results in
the report were produced from these models by hand.

## Notes on the data

- **The sweep samples at 4 MHz.** The sampled minimum is therefore a lower bound on the depth of
  the true null, since a dip between two sample points can be deeper than either. The frequency of
  the null, which is what the sensor uses, is unaffected.
- **The depth of the measured null comes from the exported trace**, -21.92 dB at 5.7745 GHz.
  The instrument display in `docs/figures/vna.jpg` reads -20.868 dB at its marker of 5.77647 GHz,
  and the project slides quote -26.1 dB at 5.775 GHz. Every measured number here is taken from
  the trace in `measurement/`; the frequencies agree to about 1 MHz, the depths do not.
- **The -10 dB bandwidth is 43.8 MHz**, measured from the exported sweep: it crosses -10 dB at
  5.7524 GHz and again at 5.7962 GHz. That file is the authority for every measured number in
  this repository, and the figure in `analysis/` is drawn from it.
- **The published paper is not in the repository.** It is a copyrighted IEEE publication; it is
  cited instead, here and in `references/`.
- **What the study does not cover.** The phantom is a homogeneous model of skin and fat, without
  the glandular structure of a real breast. The measurement rests on a single quantity, S11, from
  a single port.

## Licence

The code, the scripts and the simulation files are MIT, copyright 2026 Omar Mohamed Farouk.
See [LICENSE](LICENSE).

The report and the Project Notes in `docs/` are copyright 2026 Omar Mohamed Farouk, all rights
reserved. If you use this work, cite it rather than redistribute those two documents.

## Reference

D. Chaturvedi, V. L. B. Maddirala, and A. Kumar, "Design of rectangular slotted-patch antenna
array-sensor for breast-tumor detection," *IEEE Latin America Transactions*, vol. 23, no. 11,
pp. 1143-1149, Nov. 2025.
