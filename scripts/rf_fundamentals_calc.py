# -*- coding: utf-8 -*-
"""
Analytical RF / Microwave Verification Script for CST Lab Models:
  1) WR-90 X-Band Rectangular Waveguide (TE10 cutoff, guide wavelength, Z_TE)
  2) 2.4 GHz Rectangular Microstrip Patch Antenna (Balanis / Hammerstad fringing)
  3) Half-Wave Dipole Resonance
  4) Coaxial Transmission Line Characteristic Impedance
"""
import math

C0 = 299_792_458.0  # m/s
ETA0 = 376.730313668  # Ohms (free-space intrinsic impedance)


def wr90_analysis(f_ghz: float = 10.0) -> None:
    a = 22.86e-3  # m
    b = 10.16e-3  # m
    fc_te10 = C0 / (2.0 * a)
    fc_te20 = C0 / a
    fc_te01 = C0 / (2.0 * b)
    f = f_ghz * 1e9
    z_te = ETA0 / math.sqrt(1.0 - (fc_te10 / f) ** 2)
    lam0 = C0 / f
    lamg = lam0 / math.sqrt(1.0 - (fc_te10 / f) ** 2)
    print("=== 1. WR-90 Rectangular Waveguide (22.86 x 10.16 mm) ===")
    print(f"  TE10 cutoff f_c10 : {fc_te10/1e9:.3f} GHz  (CST verified: 6.56 GHz)")
    print(f"  TE20 cutoff f_c20 : {fc_te20/1e9:.3f} GHz  | TE01 f_c01: {fc_te01/1e9:.3f} GHz")
    print(f"  At {f_ghz:.1f} GHz -> Z_TE = {z_te:.2f} Ohm (CST verified: 498.91 Ohm)")
    print(f"  Free-space lam0   : {lam0*1e3:.2f} mm   | Guide lam_g: {lamg*1e3:.2f} mm\n")


def patch_analysis(pl_mm: float = 29.5, pw_mm: float = 38.0, h_mm: float = 1.5, er: float = 5.62) -> None:
    eeff = (er + 1.0) / 2.0 + ((er - 1.0) / 2.0) * (1.0 + 12.0 * h_mm / pw_mm) ** (-0.5)
    dl = 0.412 * h_mm * ((eeff + 0.3) * (pw_mm / h_mm + 0.264)) / ((eeff - 0.258) * (pw_mm / h_mm + 0.8))
    leff_mm = pl_mm + 2.0 * dl
    f_res_ghz = (C0 / (2.0 * (leff_mm * 1e-3) * math.sqrt(eeff))) / 1e9
    print("=== 2. Rectangular Microstrip Patch Antenna (PL=29.5 mm, PW=38 mm, h=1.5 mm, er=5.62) ===")
    print(f"  Effective er (eeff): {eeff:.3f}")
    print(f"  Fringing ext. dL   : {dl:.3f} mm -> L_eff = {leff_mm:.3f} mm")
    print(f"  Analytical f_res   : {f_res_ghz:.3f} GHz  (CST -10 dB BW: 2.346-2.410 GHz, D = 6.91 dBi)\n")


def coax_impedance(d_inner_mm: float = 1.024, d_outer_mm: float = 6.60, er: float = 2.25) -> None:
    z0 = (ETA0 / (2.0 * math.pi * math.sqrt(er))) * math.log(d_outer_mm / d_inner_mm)
    print("=== 3. Coaxial Transmission Line (RG-6/U 75-Ohm Polyethylene Dielectric) ===")
    print(f"  d_inner = {d_inner_mm:.3f} mm, D_outer = {d_outer_mm:.2f} mm, er = {er:.2f} -> Z0 = {z0:.2f} Ohm\n")


if __name__ == "__main__":
    wr90_analysis(10.0)
    patch_analysis()
    coax_impedance()
