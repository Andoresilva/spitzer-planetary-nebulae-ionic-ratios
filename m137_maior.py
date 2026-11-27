"""
Spitzer/IRS low-resolution spectrum of the planetary nebula M 1-37.

Plots the observed spectrum (with flux errors) and marks the main emission
features: PAH bands, hydrogen recombination lines and fine-structure lines
of [Ar II], [Ar III] and [Ne II].

Input : low-res_M_1-37.tbl  -> columns: wavelength (µm), flux, flux error
Output: esp_m137_menor.png
"""

import numpy as np
import matplotlib.pyplot as plt

INPUT_FILE = "low-res_M_1-37.tbl"
OUTPUT_FILE = "esp_m137_menor.png"

# Identified features:
# (label, wavelength [µm], marker ymin, marker ymax, label position (x, y))
FEATURES = [
    ("PAH",       6.20, 0.4, 1.0, (6.0, 1.5)),
    ("[ArII]",    6.98, 1.4, 2.5, (6.5, 2.6)),
    ("H 6-3",     7.50, 0.3, 4.0, (7.3, 4.2)),
    ("PAH",       7.70, 0.3, 2.0, (7.6, 2.2)),
    ("PAH",       8.60, 0.2, 3.0, (8.4, 3.2)),
    ("[Ar III]",  9.00, 0.2, 1.0, (8.7, 1.2)),
    ("PAH",      11.30, 0.6, 4.0, (11.1, 4.2)),
    ("H 6-7",    12.40, 0.6, 3.0, (11.8, 3.2)),
    ("[NeII]",   12.80, 5.0, 5.4, (12.5, 5.5)),
]


def main():
    # Read the spectrum
    data = np.loadtxt(INPUT_FILE, dtype=float)
    wavelength, flux, flux_err = data[:, 0], data[:, 1], data[:, 2]

    fig, ax = plt.subplots(figsize=(15, 12))

    # Spectrum in black, error bars in red
    ax.errorbar(wavelength, flux, yerr=flux_err,
                color="black", linestyle="solid", linewidth=2,
                ecolor="red", capsize=2)

    # Dashed markers and labels for each identified feature
    for label, x, ymin, ymax, text_pos in FEATURES:
        ax.vlines(x, ymin, ymax, colors="black", linestyles="--", linewidths=2)
        ax.annotate(label, text_pos, fontsize=24)

    # Labels and axis style
    ax.set_title("M 1-37", fontsize=26, fontweight="bold")
    ax.set_xlabel(r"Comprimento de onda ($\mu$m)", fontsize=26, fontweight="bold")
    ax.set_ylabel(r"Fluxo [Jy sr$^{-1}$]", fontsize=26, fontweight="bold")
    ax.tick_params(direction="in", which="both",
                   bottom=True, top=True, left=True, right=True, labelsize=18)
    ax.minorticks_on()

    fig.savefig(OUTPUT_FILE, dpi=200, pad_inches=0.2, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
