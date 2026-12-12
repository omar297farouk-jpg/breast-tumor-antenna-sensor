#!/usr/bin/env python3
"""Reproduce the measured S11 figure and the summary numbers from the VNA sweep.

Reads measurement/vna_s11_sweep_2-8GHz.csv (the file the vector network analyzer
exported: tab separated, two comment lines, then freq[Hz] and Trc4_S11[dB]) and
writes analysis/s11_measured.png. Run from the repository root:

    python3 analysis/plot_s11.py

Requires numpy and matplotlib.
"""

import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSV = os.path.join(ROOT, "measurement", "vna_s11_sweep_2-8GHz.csv")
OUT = os.path.join(HERE, "s11_measured.png")

F_DESIGN_GHZ = 5.8        # ISM design frequency
F_CST_GHZ = 5.786         # simulated resonance, CST Microwave Studio
LEVEL_DB = -10.0          # matching criterion


def load(path):
    freq, s11 = [], []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            try:
                freq.append(float(parts[0]))
                s11.append(float(parts[1]))
            except ValueError:
                continue
    if not freq:
        sys.exit("no samples read from %s" % path)
    order = np.argsort(freq)
    return np.array(freq)[order] / 1e9, np.array(s11)[order]


def crossing(f, s, index, step, level=LEVEL_DB):
    """Frequency where the trace crosses `level`, walking from the null outwards."""
    j = index
    while 0 <= j + step < len(f) and s[j] < level:
        j += step
    a, b = j - step, j
    t = (level - s[a]) / (s[b] - s[a])
    return f[a] + t * (f[b] - f[a])


def main():
    f, s = load(CSV)
    i = int(np.argmin(s))
    f_min, s_min = f[i], s[i]

    f_lo = crossing(f, s, i, -1)
    f_hi = crossing(f, s, i, +1)
    bw_mhz = (f_hi - f_lo) * 1e3

    gamma = 10 ** (s_min / 20.0)
    vswr = (1 + gamma) / (1 - gamma)
    step_mhz = np.median(np.diff(f)) * 1e3

    print("samples                : %d" % len(f))
    print("span                   : %.3f to %.3f GHz" % (f[0], f[-1]))
    print("sample spacing         : %.2f MHz" % step_mhz)
    print("minimum S11            : %.2f dB at %.4f GHz" % (s_min, f_min))
    print("shift from design      : %.1f MHz" % ((F_DESIGN_GHZ - f_min) * 1e3))
    print("shift from CST 5.786   : %.1f MHz" % ((F_CST_GHZ - f_min) * 1e3))
    print("-10 dB band            : %.4f to %.4f GHz, %.1f MHz"
          % (f_lo, f_hi, bw_mhz))
    print("VSWR at resonance      : %.2f" % vswr)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.2, 6.4),
                                   gridspec_kw={"height_ratios": [1.15, 1]})

    ax1.plot(f, s, color="#1f3b73", lw=0.9)
    ax1.set_xlim(f[0], f[-1])
    ax1.set_ylim(-24, 2)
    ax1.set_xlabel("Frequency (GHz)")
    ax1.set_ylabel(r"$S_{11}$ (dB)")
    ax1.set_title("Measured $S_{11}$ of the 1x4 array, full sweep", fontsize=10)
    ax1.grid(True, color="0.85", lw=0.6)

    ax2.plot(f, s, color="#1f3b73", lw=1.2)
    ax2.axhline(LEVEL_DB, color="0.45", lw=0.8, ls="--")
    ax2.axvspan(f_lo, f_hi, color="#1f3b73", alpha=0.10)
    ax2.axvline(F_CST_GHZ, color="#a33", lw=0.8, ls=":")
    ax2.plot([f_min], [s_min], marker="o", ms=4, color="#a33")
    ax2.annotate("%.2f dB at %.4f GHz" % (s_min, f_min),
                 xy=(f_min, s_min), xytext=(f_min - 0.155, s_min - 1.0),
                 fontsize=8, color="#a33")
    ax2.text((f_lo + f_hi) / 2, -7.2, "%.1f MHz" % bw_mhz,
             ha="center", fontsize=8, color="0.35")
    ax2.text(5.868, -11.4, "dotted line:\nCST simulation\n5.786 GHz",
             fontsize=7.5, color="#a33", va="top", ha="left", linespacing=1.4)
    ax2.set_xlim(5.6, 6.0)
    ax2.set_ylim(-24, 2)
    ax2.set_xlabel("Frequency (GHz)")
    ax2.set_ylabel(r"$S_{11}$ (dB)")
    ax2.set_title("Resonance on an expanded scale", fontsize=10)
    ax2.grid(True, color="0.85", lw=0.6)

    fig.tight_layout()
    fig.savefig(OUT, dpi=200)
    print("wrote %s" % os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
