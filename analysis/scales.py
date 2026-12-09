#!/usr/bin/env python3
"""Order-of-magnitude scales behind the first records of Mass Confusion. Standard library only.

Every number this script prints is written to analysis/results/scales.csv and nothing is random,
so no seed is needed. tests/test_scales.py regenerates the table and compares it with the saved file.

    python analysis/scales.py            print and write the table
    python analysis/scales.py --check    regenerate and compare with the saved table

Constants are CODATA 2022 (exact SI values where defined). Cosmological inputs are Planck 2018
(H0 = 67.4 km/s/Mpc, Omega_Lambda = 0.685, Omega_m = 0.315, Omega_c h^2 = 0.120, Omega_b h^2 = 0.0224)
and the radial-acceleration scale g_dagger = 1.20e-10 m/s^2 of McGaugh, Lelli and Schombert (2016);
see the source records for how far each was read.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "scales.csv")

# CODATA 2022
c = 299792458.0
h = 6.62607015e-34
hbar = h / (2 * math.pi)
G = 6.67430e-11
m_e = 9.1093837139e-31
m_p = 1.67262192595e-27
k_B = 1.380649e-23
e = 1.602176634e-19
alpha = 7.2973525643e-3
sigma_SB = 5.670374419e-8
sigma_T = 6.6524587051e-29

# Astronomy and cosmology (rounded; see the source records)
M_sun = 1.989e30
pc = 3.0857e16
yr = 3.156e7
H0 = 67.4e3 / 3.0857e22
Omega_L = 0.685
Omega_m = 0.315
omega_c, omega_b = 0.120, 0.0224
g_dagger = 1.20e-10
T_cmb = 2.725
v_higgs_eV = 246.22e9

ROWS = []


def row(key, value, unit, note):
    ROWS.append({"key": key, "value": "%.4g" % value, "unit": unit, "note": note})


# --- dimensionless couplings -------------------------------------------------------------------
alpha_G = G * m_p ** 2 / (hbar * c)
beta = m_e / m_p
row("alpha", alpha, "1", "fine-structure constant")
row("beta", beta, "1", "electron-to-proton mass ratio")
row("alpha_G", alpha_G, "1", "G m_p^2 / (hbar c)")

# --- bare scaling predictions (no numerical prefactors) -----------------------------------------
lam_p = hbar / (m_p * c)
row("planet_max_mass", (alpha / alpha_G) ** 1.5 * m_p, "kg", "(alpha/alpha_G)^(3/2) m_p; Jupiter 1.90e27")
row("planet_max_radius", alpha ** -0.5 * beta ** -1 * alpha_G ** -0.5 * lam_p, "m", "Jupiter 6.99e7")
row("star_mass", alpha_G ** -1.5 * m_p, "kg", "alpha_G^(-3/2) m_p")
row("white_dwarf_radius", beta ** -1 * alpha_G ** -0.5 * lam_p, "m", "Sirius B 5.85e6")
row("neutron_star_radius", alpha_G ** -0.5 * lam_p, "m", "typical 1.2e4")


# --- three-energy model of a cold sphere ------------------------------------------------------
def e_kin(n):
    """Mean kinetic energy per electron of a degenerate Fermi gas, relativistic and exact."""
    x = hbar * (3 * math.pi ** 2 * n) ** (1 / 3) / (m_e * c)
    if x < 1e-3:
        return 0.3 * x * x * m_e * c * c
    return m_e * c * c * (3 / (8 * x ** 3) * (x * (2 * x * x + 1) * math.sqrt(1 + x * x) - math.asinh(x)) - 1)


def terms(R, M, mu_e):
    """Degeneracy, Coulomb lattice (charge 1) and self-gravity energies of a uniform sphere."""
    N = M / (mu_e * m_p)
    n = N / (4 / 3 * math.pi * R ** 3)
    K = N * e_kin(n)
    C = N * 0.9 * alpha * hbar * c * (4 * math.pi * n / 3) ** (1 / 3)
    W = 0.6 * G * M * M / R
    return K, C, W


def radius(M, mu_e):
    """Radius of least energy, or None where no interior minimum exists (collapse)."""
    f = lambda lr: (lambda K, C, W: K - C - W)(*terms(10 ** lr, M, mu_e))
    grid = [-2 + 14 * i / 1499 for i in range(1500)]
    vals = [f(g) for g in grid]
    i = min(range(len(vals)), key=vals.__getitem__)
    if i in (0, len(grid) - 1):
        return None
    a, b = grid[i - 1], grid[i + 1]
    g = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        x1, x2 = b - g * (b - a), a + g * (b - a)
        if f(x1) < f(x2):
            b = x2
        else:
            a = x1
    return 10 ** ((a + b) / 2)


masses = [10 ** (10 + 21.5 * i / 299) for i in range(300)]
for mu_e in (1, 2):
    radii = [radius(M, mu_e) for M in masses]
    stable = [(M, R) for M, R in zip(masses, radii) if R]
    Mmax, Rmax = max(stable, key=lambda p: p[1])
    row("cold_rmax_mu%d" % mu_e, Rmax, "m", "largest radius of a cold sphere, mu_e=%d" % mu_e)
    row("cold_m_at_rmax_mu%d" % mu_e, Mmax, "kg", "mass at that radius, mu_e=%d" % mu_e)
    row("cold_last_stable_mu%d" % mu_e, stable[-1][0] / M_sun, "M_sun", "heaviest mass with a minimum on the grid")
for label, M in (("jupiter", 1.90e27), ("sun", M_sun)):
    R = radius(M, 1)
    K, C, W = terms(R, M, 1)
    s = K + C + W
    row("share_quantum_" + label, K / s, "1", "virial: expected 1/3 (hydrogen)")
    row("share_em_" + label, C / s, "1", "electromagnetic share")
    row("share_gravity_" + label, W / s, "1", "gravitational share")
row("wd_radius_0.6", radius(0.6 * M_sun, 2), "m", "Procyon B 8.6e6")
row("wd_radius_1.02", radius(1.02 * M_sun, 2), "m", "Sirius B 5.85e6")

# --- the radial-acceleration crossing --------------------------------------------------------------
x_eq = math.log(2) ** 2
row("rar_equal_share", x_eq * g_dagger, "m/s^2", "baryon and dark shares equal at (ln 2)^2 g_dagger")
row("rar_surface_density", g_dagger / (2 * math.pi * G) / (M_sun / pc ** 2), "M_sun/pc^2", "g_dagger/(2 pi G)")
row("g_dagger_over_cH0", g_dagger / (c * H0), "1", "seed iteration 114: not beyond chance")

# --- black holes ---------------------------------------------------------------------------------
T_H = lambda M: hbar * c ** 3 / (8 * math.pi * G * M * k_B)
t_ev = lambda M: 5120 * math.pi * G ** 2 * M ** 3 / (hbar * c ** 4) / yr
H_L = H0 * math.sqrt(Omega_L)
for label, M in (("1", 1), ("4e6", 4e6), ("1e9", 1e9), ("2.7e11", 2.7e11)):
    Mk = M * M_sun
    row("hawking_T_%s" % label, T_H(Mk), "K", "Hawking temperature, %s M_sun" % label)
    row("evaporation_%s" % label, t_ev(Mk), "yr", "Hawking lifetime, %s M_sun" % label)
    row("t_H_exceeds_cmb_%s" % label, math.log(T_cmb / T_H(Mk)) / H_L / yr / 1e9, "Gyr from now",
        "pure-Lambda future expansion")
row("efold_lambda", 1 / H_L / yr / 1e9, "Gyr", "future e-folding time of the CMB temperature")
L_edd = 4 * math.pi * G * 1e9 * M_sun * m_p * c / sigma_T
row("eddington_1e9", L_edd, "W", "Eddington luminosity, 1e9 M_sun")
row("salpeter_time", 0.1 / 0.9 * sigma_T * c / (4 * math.pi * G * m_p) / yr, "yr", "e-folding growth at efficiency 0.1")

# --- the matter clock in Planck units ----------------------------------------------------------------
l_P = math.sqrt(hbar * G / c ** 3)
t_P = l_P / c
M_P_eV = math.sqrt(hbar * c / G) * c ** 2 / e
t0 = 13.8e9 * yr
Lam = 3 * H0 ** 2 * Omega_L / c ** 2
row("lambda_lp2", Lam * l_P ** 2, "1", "cosmological constant in Planck units")
row("de_sitter_entropy", 3 * math.pi / (Lam * l_P ** 2), "1", "3 pi / (Lambda l_P^2)")
row("t0_over_tP_squared", (t0 / t_P) ** 2, "1", "age in Planck times, squared")
rho_c = 3 * H0 ** 2 / (8 * math.pi * G)
M_hubble = Omega_m * rho_c * 4 / 3 * math.pi * (c / H0) ** 3
row("matter_mass_hubble", M_hubble, "kg", "matter in the Hubble volume")
row("matter_ticks", M_hubble * c * c * t0 / hbar, "1", "M c^2 t0 / hbar")
row("dark_share_of_ticks", omega_c / (omega_c + omega_b), "1", "share of the ticks carried by dark matter")
row("v_over_MPl", v_higgs_eV / M_P_eV, "1", "Higgs vacuum value in Planck units")
rho_L = rho_c * Omega_L * c * c
E_L = (rho_L * (hbar * c) ** 3) ** 0.25 / e
row("rho_lambda_quarter", E_L * 1e3, "meV", "dark-energy scale")
row("ratio_to_v2_over_MPl", E_L / (v_higgs_eV ** 2 / M_P_eV), "1", "numerology check, full Planck mass")
row("ratio_to_v2_over_MPl_reduced", E_L / (v_higgs_eV ** 2 / (M_P_eV / math.sqrt(8 * math.pi))), "1",
    "numerology check, reduced Planck mass")
row("compton_f_electron", m_e * c * c / h, "Hz", "electron Compton frequency")
row("compton_f_proton", m_p * c * c / h, "Hz", "proton Compton frequency")


def table():
    return [dict(r) for r in ROWS]


def write(path=OUT):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["key", "value", "unit", "note"], lineterminator="\n")
        w.writeheader()
        w.writerows(ROWS)


def read(path=OUT):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def same(saved, fresh, rel=1.5e-3):
    """Two tables agree: keys, units and notes exactly, values to within one unit in the fourth significant digit.

    A value printed with four digits can sit on a rounding boundary (cold_rmax_mu1 prints as 8.844e+07 or
    8.845e+07 depending on the platform's floating point), so the values are compared as numbers."""
    if len(saved) != len(fresh):
        return False
    for a, b in zip(saved, fresh):
        if (a["key"], a["unit"], a["note"]) != (b["key"], b["unit"], b["note"]):
            return False
        x, y = float(a["value"]), float(b["value"])
        if abs(x - y) > rel * max(abs(x), abs(y)):
            return False
    return True


if __name__ == "__main__":
    if "--check" in sys.argv:
        ok = same(read(), table())
        print("scales.csv matches" if ok else "scales.csv differs from a fresh computation")
        sys.exit(0 if ok else 1)
    write()
    for r in ROWS:
        print("%-30s %-12s %-14s %s" % (r["key"], r["value"], r["unit"], r["note"]))
