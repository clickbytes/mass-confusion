# Context: where Mass Confusion came from

A record of the working conversation of 2026-12-07 between the owner and Claude that produced this repository. It is history, not evidence: every result that the project relies on is a claim in [`claims/`](../claims/README.md), and every outside statement is a source in [`sources/`](../sources/) with its reading level. Where this page and a record disagree, the record holds. Numbers quoted here come from [`analysis/results/scales.csv`](../analysis/results/scales.csv) unless marked otherwise.

## 1. The starting document

The owner brought a summary titled "DNA of the Universe": the idea that a minimal code generates the laws of physics, an eight-dimensional state vector of matter (Z, N, T, ρ, Y_e, I₁, I₂, τ), a multi-scale "fractal" electromagnetism, a prototype function that adds a power law, a sine, a parabola, an exponential and a Weierstrass function with scale-dependent coefficients, and seven hypotheses H1–H7. SEED checked the same document independently in its iteration 157 (S-0010) and reached the same verdicts as this conversation:

- the scale-dependent law of electromagnetism (H3) is excluded where tested (Coulomb's exponent is 2 to 3·10⁻¹⁶; the photon mass is below 10⁻¹⁸ eV); the only scale dependence is the logarithmic running of α;
- the prototype function fits any curve, because each term has a free function of scale;
- four of the shapes (oscillation, 1/r decay, screening) are one function, e^{ikr}/r with complex k; the parabola is the Taylor expansion at any minimum; power laws come from the absence of a scale;
- reduction of many parameters to a few (H5) holds where computed: in nuclear statistical equilibrium (T, ρ, Y_e) fix the composition;
- the eight-dimensional vector mixes one nucleus with its medium.

## 2. From the document to an atlas of boundaries

The conversation reframed the search from one hypothesis to a direction: **structures form where two competing effects are of similar size**, where a dimensionless ratio η of two energies, lengths or times crosses 1. Four figures were drawn (kept in the conversation, not in this repository): a mass-radius atlas of objects from the proton to the observable universe, a density-temperature map of hydrogen with the boundaries Γ = 1, degeneracy, 50 percent Saha ionisation, radiation pressure and relativistic electrons, the change of functional form at kr ≈ 1 and r ≈ λ_D, and a ladder of energies from kT at room temperature to the Planck energy, with two freeze-outs (recombination and the neutron-proton freeze-out) marked as the moments the universe "remembers".

Every scale of the atlas is a product of α, β = m_e/m_p and α_G = G m_p²/(ħc) in powers that are multiples of one half (Tegmark et al. 2006, S-0013, through SEED). Recomputed here without prefactors: the largest planet 2.30e27 kg (Jupiter 1.90e27), its radius 5.88e7 m (6.99e7), a star 3.69e30 kg, a white dwarf 5.02e6 m (Sirius B 5.85e6), a neutron star 2.74e3 m (about 1.2e4). The Coulomb barrier α m_p c² overshoots by a factor of twelve: the strong force is the missing input, which is α_s of SEED's core of five.

## 3. One model with three energies

A cold sphere with electron degeneracy, a Coulomb lattice and self-gravity, minimised in radius at each mass, reproduces with no fitted parameter the largest radius of a hydrogen body near Jupiter's mass and the collapse of a carbon-like body at 1.57 M☉ (C-0003). In equilibrium the quantum share of the energy is always one third (the virial theorem), so all cold matter lies on one straight line of a ternary diagram: from asteroids (all electromagnetism) through Jupiter (comparable shares) to white dwarfs (all gravity).

## 4. Dark matter

Dark matter feels only gravity, so in that diagram it lives on the quantum-gravity edge and cannot cool into planets or stars. In galaxies the two kinds of matter trade dominance at one acceleration: the radial acceleration relation (C-0005) gives equal shares at (ln 2)² g† = 5.8e-11 m/s² and g† corresponds to 137 M☉/pc² (C-0004); the Sun sits at 1.74 g† with a baryon share of 0.66. SEED had already found the coincidences Ω_c/Ω_b = 5.36 and g†/(cH0) = 0.183 not beyond chance (iteration 114). The owner proposed a symmetry where the two meet; asymmetric and mirror dark matter (Kaplan, Luty and Zurek 2009, not read) are the existing forms of that idea.

## 5. Quasars and the limits of black holes

A quasar is a black hole while it is fed: its light comes from gas outside the horizon, and it doubles its mass in about 5e7 years at the Eddington rate (1.26e40 W for 1e9 M☉). The owner's idea that lone ("rogue") black holes are starved quasars holds quantitatively: Bondi-Hoyle feeding gives Eddington ratios from about 1e-14 (a stellar hole in the warm interstellar medium) to 2e-4 (a supermassive hole crossing a gas disc, bright enough to show as an off-nuclear AGN). Above King's limit, about 5e10 M☉ and at most 2.7e11 M☉, no disc can form and a hole can never shine again (C-0006). A black hole cannot give back what it swallowed on any relevant time: Hawking lifetimes run from 2.1e67 years (1 M☉) to 4.1e101 years, and the CMB cools below the Hawking temperature only after 309 to 770 Gyr (C-0007).

## 6. The conjectured seed equation

Assembled in the conversation from the owner's SEED λ (the Higgs quartic, λ(M_Pl) = 0 predicting a top pole mass of 170.97 ± 0.48 GeV, SEED row E1), a CPT mirror at the Big Bang (S-0011), the atlas and a matter clock. It is a construction, not a derivation; SEED scored a similar combined candidate at −8.15 bits (iteration 155).

```
UNITS:       c = ħ = G = 1   (mass ≡ energy ≡ frequency ≡ length)
SEED:        𝔖 = { S[g, Φ; θ*],  Φ(−τ) = CPT·Φ(τ),  λ(M_Pl) = β_λ(M_Pl) = 0,  Λ = ε }
MASS:        m_i = y_i · v(λ) / √2
CLOCK:       dN = Σ_i m_i c²/ħ · dt          (ticks are the sum of masses)
DECODER:     θ_i(μ) = θ_i* + ∫ β_i(θ) d ln μ
STRUCTURE:   η_k = Π_i θ_i^{n_ki},  n_ki ∈ ½ℤ;  phase boundary η_k = 1
EVOLUTION:   dX/dN = Σ_k Γ_k(X) · Θ(η_k − 1)
CLOSURE:     dN/dt → 0 at both ends  ⇒  beginning ≅ end      (C-0008)
```

Two extreme numbers become the two ends of one clock: v/M_Pl = 2.0e-17 switches the clock on (no mass, no ticks, before the electroweak transition), and Λ l_P² = 2.85e-122 bounds how often it can tick (de Sitter count 3.3e122). Matter has ticked about 1.1e121 times, 84 percent of them in dark matter (C-0002). The closeness of the two counts restates the known "why now" coincidence. A relation between v and Λ by numerology fails (C-0009); vacuum-energy sequestering gives one through the history of matter, at the price of a future collapse (C-0010, Q-0006).

## 7. The turn to two scales

time-matters (S-0009) had already settled the founding question of the owner's HRCM programme: clock rates can be carried by matter, causal structure cannot, and the assignment is a convention unless kinds of matter differ in scale (C-0001). The matter clock of section 6 is therefore a valid redescription, not a new law, and the only places where it can gain content are differences of scale between kinds of matter. The paradoxes that time-matters marks *out-of-reach* were read with that in mind, and four of them turned out to be candidate cases: the Hubble tension (a heavier electron at recombination, C-0011), dark matter, the neutron lifetime (C-0012), and the arrow of time with black-hole information through the closure of the timeline. That is the hypothesis of this repository.

## 8. The executor prompt for the quasars repository

Kept for T-0004. In short: build `clickbytes/quasars` from the boilerplate; a catalogue of object classes with mass, radius, luminosity, Eddington ratio, age and read level; a timeline from the Planck time to 1e100 years with every event tagged measured, derived or hypothesis; registered tests T1 (quasar black-hole masses cut off at or below King's limit, with a flux-limit null) and T2 (cold bodies on the three-energy curve); a described T3 (one axis of Eddington ratio from quasars to lone stellar holes); literature nodes on deriving g† from gas cooling and on asymmetric and mirror dark matter; all starting numbers above as controls to be recomputed.

## 9. What the conversation left out

The catalogue analysis of about one million known quasars (S-0014) was blocked by network access (T-0002). No figure from the conversation is committed here; each can be regenerated from the formulas in this page and the script.
