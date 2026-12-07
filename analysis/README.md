# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| Claim | Script | Inputs | Command | What a run verifies |
| --- | --- | --- | --- | --- |
| C-0002 | `analysis/scales.py` | CODATA 2022; Planck 2018 H0, Ω_m, Ω_Λ, ω_c, ω_b (typed in the script) | `python analysis/scales.py` | the tick count of matter, its dark share and the de Sitter count (rows `matter_*`, `dark_share_of_ticks`, `de_sitter_entropy`) |
| C-0003 | `analysis/scales.py` | CODATA 2022 | same | the three-energy cold sphere: largest radius, last stable mass, energy shares (rows `cold_*`, `share_*`, `wd_radius_*`) |
| C-0004 | `analysis/scales.py` | g† = 1.20e-10 m/s² (S-0001), H0 | same | the equal-share point, the surface density at g† and g†/(cH0) (rows `rar_*`, `g_dagger_over_cH0`) |
| C-0007 | `analysis/scales.py` | CODATA 2022, T_CMB = 2.725 K, Planck 2018 H0 and Ω_Λ | same | Hawking temperatures, lifetimes and the time at which each exceeds the CMB (rows `hawking_*`, `evaporation_*`, `t_H_exceeds_cmb_*`) |
| C-0009 | `analysis/scales.py` | CODATA 2022, v = 246.22 GeV, Planck 2018 | same | ρ_Λ^(1/4), its ratio to v²/M_Pl and Λ l_P² (rows `rho_lambda_quarter`, `ratio_*`, `lambda_lp2`, `v_over_MPl`) |

The whole table is `analysis/results/scales.csv`; `python analysis/scales.py --check` regenerates it and compares, and `tests/test_scales.py` does the same with physical cross-checks. Nothing in it is random.


## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.
