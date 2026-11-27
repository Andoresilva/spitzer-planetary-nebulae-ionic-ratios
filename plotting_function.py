"""
[Ne III] 15.5 µm / [Ne II] 12.8 µm ratio from a grid of Cloudy
photoionization models of planetary nebulae.

Figure 1 (N1_N2.png):
    'partial' abundance models, all densities and luminosities.
Figure 2 (solar_vs_sulfur_curves.png):
    'partial', 'S0.2' and 'S5' abundance models, densities 3 and 4.

Visual encoding:
    color      -> density (n)
    line style -> luminosity (L)
    marker     -> abundance set (figure 2 only)

Note: the model data file is not public (see README).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MODELS_FILE = "Modelos (5).csv"

COLUMNS = [
    "numero", "abund", "n", "L", "Teff",
    "co_ArII", "flux_ArII", "co_ArIII", "flux_ArIII",
    "co_Ar5", "flux_Ar5", "co_Ar5_13", "flux_Ar5_13",
    "co_ne2", "flux_ne2", "co_ne3", "flux_ne3",
    "co_ne3_36", "flux_ne3_36", "co_ne5", "flux_ne5",
    "co_ne5_24", "flux_ne5_24",
]

# Plot style for each grid parameter
DENSITY_COLORS = {2: "xkcd:azure", 3: "xkcd:green", 4: "xkcd:orange", 5: "xkcd:red"}
LUMINOSITY_LINESTYLES = {2: "-.", 3: "-", 4: "--"}
ABUNDANCE_MARKERS = {"partial": "", "S0.2": "o", "S5": "v"}


def load_models(path=MODELS_FILE):
    """Read the Cloudy model grid (';'-separated, no header)."""
    return pd.read_csv(path, delimiter=";", header=None, names=COLUMNS)


def plot_curve(ax, df, abundance, density, luminosity,
               color, linestyle, marker="", verbose=False):
    """
    Plot [Ne III]/[Ne II] versus Teff for one (abundance, density, luminosity)
    combination. Fluxes in the file are log10 values, so the linear ratio is
    10**flux_ne3 / 10**flux_ne2.
    """
    subset = df[(df["abund"] == abundance)
                & (df["n"] == density)
                & (df["L"] == luminosity)].sort_values("Teff")

    teff = subset["Teff"].to_numpy()
    ratio = 10.0 ** subset["flux_ne3"].to_numpy() / 10.0 ** subset["flux_ne2"].to_numpy()

    if verbose:
        for i, (t, ne3, ne2) in enumerate(zip(teff, subset["flux_ne3"], subset["flux_ne2"])):
            print("==> ", i, t, ne3, ne2)

    ax.plot(teff, ratio, marker=marker, linestyle=linestyle, color=color)


def format_axes(ax, ylabel, title=""):
    """Common axis style for both figures."""
    ax.set_yscale("log")
    ax.set_xlim(20, 400)
    ax.set_ylim(0.1, 100)
    ax.tick_params(direction="in", which="both",
                   bottom=True, top=True, left=True, right=True,
                   length=10, labelsize=20)
    ax.minorticks_on()
    ax.set_title(title, fontsize=20, fontweight="bold")
    ax.set_xlabel(r"Temperatura (10 $^3$K)", fontsize=30, fontweight="bold")
    ax.set_ylabel(ylabel, fontsize=30, fontweight="bold")


def figure_partial_abundance(df, output="N1_N2.png"):
    """Figure 1: 'partial' abundance, all densities and luminosities."""
    fig, ax = plt.subplots(figsize=(15, 12))

    for L, linestyle in LUMINOSITY_LINESTYLES.items():
        for n, color in DENSITY_COLORS.items():
            plot_curve(ax, df, "partial", n, L, color, linestyle)

    format_axes(ax, ylabel="[NeIII]/[NeII]")
    fig.savefig(output, dpi=200, pad_inches=0.2, bbox_inches="tight")
    plt.close(fig)


def figure_abundance_comparison(df, output="solar_vs_sulfur_curves.png",
                                densities=(3, 4)):
    """Figure 2: 'partial' vs 'S0.2' vs 'S5' abundances, densities 3 and 4."""
    fig, ax = plt.subplots(figsize=(15, 12))

    for abundance, marker in ABUNDANCE_MARKERS.items():
        for L, linestyle in LUMINOSITY_LINESTYLES.items():
            for n in densities:
                plot_curve(ax, df, abundance, n, L,
                           DENSITY_COLORS[n], linestyle, marker)

    format_axes(
        ax,
        ylabel=r"[NeIII]$_{15.5\,\mu\mathrm{m}}$/[NeII]$_{12.8\,\mu\mathrm{m}}$",
        title=r"$f_d$ & $f_S$",
    )
    fig.savefig(output, dpi=200, pad_inches=0.2, bbox_inches="tight")
    plt.close(fig)


def main():
    df = load_models()
    figure_partial_abundance(df)
    figure_abundance_comparison(df)


if __name__ == "__main__":
    main()
