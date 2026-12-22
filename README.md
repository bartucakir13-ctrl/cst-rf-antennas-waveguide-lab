# CST Studio Suite — RF Antennas, Waveguide & Transmission Line Lab

**Analytical Electromagnetics & Full-Wave 3D EM Verification in CST Studio Suite**  
*Bartu Çakır — Electronics & Communication Engineering, Kocaeli University*

This repository documents analytical calculations and full-wave 3D electromagnetic simulations performed in **CST Studio Suite** across four fundamental RF/microwave structures:
1. **WR-90 X-Band Rectangular Waveguide (`8.2–12.4 GHz`)**
2. **2.4 GHz Inset-Fed Rectangular Microstrip Patch Antenna**
3. **Half-Wave Dipole Antenna (`L = 150 mm`)**
4. **RG-6/U Coaxial Transmission Line (`1–3 GHz`)**

---

## 1. WR-90 X-Band Rectangular Waveguide (`TE10` Mode)

- **Dimensions:** `a = 22.86 mm` (0.90 in), `b = 10.16 mm` (0.40 in), `L = 50 mm`, air-filled (`εr = 1`).
- **Analytical Verification vs. CST 3D EM:**
  - `TE10` Cutoff Frequency: $f_c = \frac{c}{2a} = \mathbf{6.56\text{ GHz}}$ *(verified directly on CST S21 transition & impedance asymptote)*
  - `TE10` Wave Impedance at `10 GHz`: $Z_{TE} = \frac{377}{\sqrt{1 - (6.56/10)^2}} = \mathbf{499.3\ \Omega}$ *(analytical)* vs. **`498.9 Ω`** *(CST port reference impedance)*!

<p align="center">
  <img src="figures/wr90_waveguide/wr90_3d_model.png" width="32%" alt="WR-90 3D waveguide model" />
  <img src="figures/wr90_waveguide/wr90_efield_te10_3d.png" width="32%" alt="WR-90 TE10 3D E-field" />
  <img src="figures/wr90_waveguide/wr90_efield_te10_cross.png" width="32%" alt="WR-90 TE10 cross-section E-field" />
</p>

<p align="center">
  <img src="figures/wr90_waveguide/wr90_s_parameters.png" width="49%" alt="WR-90 S-parameters" />
  <img src="figures/wr90_waveguide/wr90_reference_impedance_10ghz.png" width="49%" alt="WR-90 wave impedance verified at 10 GHz" />
</p>

---

## 2. 2.4 GHz Inset-Fed Microstrip Patch Antenna

- **Geometry (`εr = 5.62, h = 1.5 mm, t_cu = 0.03 mm`):** Patch `PL = 29.5 mm`, `PW = 38.0 mm`, substrate `59 × 76 mm`, inset-fed `50 Ω` microstrip feed line (`InL = 9 mm, InW = 0.74 mm`).
- **Full-Wave CST Results:**
  - **-10 dB Impedance Bandwidth:** **`2.346 – 2.410 GHz`** (`~64.4 MHz`, `2.7%` fractional BW), `S11 < -25 dB` at resonance, `Z0 = 50 Ω`.
  - **Farfield Directivity (`2.4 GHz`, `Phi = 90°`):** **`6.91 dBi`** main lobe magnitude (`0.0°` direction), **`80.0°`** 3-dB beamwidth, **`-13.5 dB`** side-lobe level.

<p align="center">
  <img src="figures/patch_antenna_2p4ghz/patch_3d_inset_fed.png" width="48%" alt="2.4 GHz inset-fed patch antenna 3D model" />
  <img src="figures/patch_antenna_2p4ghz/patch_surface_current.png" width="48%" alt="2.4 GHz patch surface current distribution" />
</p>

<p align="center">
  <img src="figures/patch_antenna_2p4ghz/patch_s11_bandwidth.png" width="52%" alt="2.4 GHz patch S11 return loss bandwidth" />
  <img src="figures/patch_antenna_2p4ghz/patch_farfield_directivity_6p91dbi.png" width="44%" alt="2.4 GHz patch farfield directivity polar plot" />
</p>

---

## 3. Half-Wave Dipole Antenna (Feed-Gap Detuning Analysis)

- **Geometry:** Total dipole length `L = 150 mm` (`λ/2` ideal for `1 GHz`), wire radius `R = 2.5 mm`, feed gap `20 mm`, `50 Ω` discrete port.
- **Key Observation:** Full-wave CST simulation yields deep impedance matching (`S11 ≈ -35 dB`) shifted downward to **`0.80 GHz`** due to finite conductor radius (`R/λ`) and wide feed-gap capacitive loading — verified alongside polar `S11` locus and E/H-field patterns.

<p align="center">
  <img src="figures/halfwave_dipole/dipole_3d_model.png" width="32%" alt="Half-wave dipole 3D CST model" />
  <img src="figures/halfwave_dipole/dipole_s11_resonance.png" width="38%" alt="Half-wave dipole S11 magnitude" />
  <img src="figures/halfwave_dipole/dipole_s11_polar.png" width="26%" alt="Half-wave dipole S11 polar plot" />
</p>

---

## 4. RG-6/U Coaxial Transmission Line (`TEM` Mode, `1–3 GHz`)

- **Analysis:** Modeled radial TEM electric field distribution, coaxial conductor surface current flow, return loss (`S11 < -65 dB`), and port reference impedance across `1–3 GHz`.

<p align="center">
  <img src="figures/coax_rg6/coax_3d_model.png" width="32%" alt="Coaxial line 3D CST model" />
  <img src="figures/coax_rg6/coax_efield_tem.png" width="32%" alt="Coaxial line TEM E-field" />
  <img src="figures/coax_rg6/coax_surface_current.png" width="32%" alt="Coaxial line surface current" />
</p>

---

## Analytical Verification Script

Run `scripts/rf_fundamentals_calc.py` to reproduce all analytical cutoff frequencies, wave impedances, patch fringing corrections (`ΔL`, `ε_eff`), and coaxial impedance formulas:

```bash
python scripts/rf_fundamentals_calc.py
```
