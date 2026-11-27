# Infrared Spectroscopy of Planetary Nebulae with the Spitzer Space Telescope

Python scripts used to analyse mid-infrared spectra of planetary nebulae (PNe) observed with the **Spitzer Space Telescope** (IRS, low resolution) and to compare the observed emission lines with a grid of **synthetic ionic ratios** computed with the photoionization code [Cloudy](https://gitlab.nublado.org/cloudy/cloudy).

This work was developed as part of a **physics undergraduate final-year project**.

---

## Scientific context

Fine-structure lines of neon and argon in the mid-infrared are useful probes of the ionization structure of a nebula. Because they are only weakly affected by extinction and by the electron temperature, ratios such as

$$\frac{[\mathrm{Ne\,III}]\ 15.5\,\mu\mathrm{m}}{[\mathrm{Ne\,II}]\ 12.8\,\mu\mathrm{m}}$$

are sensitive mainly to the hardness of the ionizing radiation, i.e. to the **effective temperature of the central star**. Comparing observed ratios with photoionization models lets us constrain the properties of the central star and of the nebula.

The project has two parts:

1. **Observed spectrum** – plot of the Spitzer/IRS spectrum of the PN **M 1-37**, with identification of the main features (PAH bands, H recombination lines, [Ar II], [Ar III], [Ne II]).
2. **Model grid** – [Ne III]/[Ne II] ratio as a function of the stellar effective temperature for Cloudy models with different densities, luminosities and abundance sets.

---

## Results

### Spitzer/IRS spectrum of M 1-37

![Spectrum of M 1-37](esp_m137_menor.png)

The spectrum shows PAH emission bands (6.2, 7.7, 8.6 and 11.3 µm), hydrogen recombination lines and the forbidden lines [Ar II] 6.98 µm, [Ar III] 8.99 µm and [Ne II] 12.8 µm, the strongest line in this range.

### [Ne III]/[Ne II] from the Cloudy grid

![NeIII/NeII ratio for the partial abundance models](N1_N2.png)

Models with the `partial` abundance set, for all densities and luminosities of the grid.

![NeIII/NeII ratio for different abundance sets](solar_vs_sulfur_curves.png)

Comparison between abundance sets (`partial`, `S0.2` and `S5`) for densities 3 and 4.

**How to read the model plots**

| Visual element | Grid parameter | Values |
|----------------|----------------|--------|
| Color          | Density `n`    | 2 (azure), 3 (green), 4 (orange), 5 (red) |
| Line style     | Luminosity `L` | 2 (`-.`), 3 (`-`), 4 (`--`) |
| Marker         | Abundance set  | `partial` (none), `S0.2` (●), `S5` (▼) |

The ratio rises steeply with temperature, peaks around 100–120 × 10³ K (when Ne²⁺ dominates) and then decreases as neon is ionized to higher stages (Ne⁴⁺ and above).

---

## Repository structure

```
.
├── m137_maior.py              # Plots the Spitzer/IRS spectrum of M 1-37
├── plotting_function.py       # Plots [Ne III]/[Ne II] curves from the Cloudy grid
├── esp_m137_menor.png         # Output: spectrum of M 1-37
├── N1_N2.png                  # Output: model ratios, 'partial' abundances
├── solar_vs_sulfur_curves.png # Output: model ratios, abundance comparison
├── requirements.txt
└── README.md
```

---

## Installation

Requires Python 3.8+.

```bash
git clone https://github.com/<your-user>/astrophysics-ionic-ratio-comparison.git
cd astrophysics-ionic-ratio-comparison
pip install -r requirements.txt
```

## Usage

Place the input files in the repository folder and run:

```bash
python m137_maior.py         # -> esp_m137_menor.png
python plotting_function.py  # -> N1_N2.png and solar_vs_sulfur_curves.png
```

---

## Input data

### Observed spectrum – `low-res_M_1-37.tbl`

Plain-text table with three columns:

| Column | Content |
|--------|---------|
| 1 | Wavelength (µm) |
| 2 | Flux |
| 3 | Flux uncertainty |

### Model grid – `Modelos (5).csv`

> **Note:** the model grid is **not included** in this repository. It was produced by a former collaborator and is not publicly available. The scripts are kept here to document the analysis.

`;`-separated file without header. The columns used by the scripts are:

| Column | Description |
|--------|-------------|
| `numero` | Model number |
| `abund`  | Abundance set (`partial`, `S0.2`, `S5`) |
| `n`      | Density parameter of the model |
| `L`      | Luminosity parameter of the model |
| `Teff`   | Effective temperature of the central star (10³ K) |
| `co_<line>`, `flux_<line>` | Pair of columns for each emission line; `flux_*` holds the **log₁₀** of the line flux |

Lines available in the grid: [Ar II] 6.98 µm, [Ar III] 8.99 µm, [Ar V] 7.9 and 13.1 µm, [Ne II] 12.8 µm, [Ne III] 15.5 and 36.0 µm, [Ne V] 14.3 and 24.3 µm.

Since fluxes are stored in log₁₀, the ratio is computed as

```python
ratio = 10**flux_ne3 / 10**flux_ne2
```

---

## References

- Houck, J. R. et al. (2004), *The Infrared Spectrograph (IRS) on the Spitzer Space Telescope*, ApJS, 154, 18.
- Ferland, G. J. et al., *Cloudy* photoionization code – <https://gitlab.nublado.org/cloudy/cloudy>
