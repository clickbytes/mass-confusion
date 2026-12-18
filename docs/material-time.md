# Material time — composition and binding controls

Proposed work · 2026-12-17 · mass-confusion

[Shared protocol and project map](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md)

## R04 and R08 · Separate the mass scale from the mechanism

Start from [C-0001](../claims/C-0001.md). Apply the same unit transformation to both clock frequencies and check cancellation in their ratio. Repeat with a change in a dimensionless parameter, such as the electron to proton mass ratio.

Build a table with isotope, charge, binding fraction, transition, sensitivity vector and uncertainty. Compare isotope substitutions at fixed transition family with different transitions in one ion. Include nuclear size, recoil, hyperfine populations and field shifts.

For each pair report the difference of logarithmic sensitivities and the rank after nuisance projection. If mass and transition family are confounded, mark the mass trend unidentifiable. Do not equate total rest energy with a measured transition energy or assign the constituent response to a bound state without a derivation.


## Material Time checkpoint MT-2026-12-18

**Status: exploratory research and handoff, not a promoted empirical claim.** Source snapshot: [STO @ 9e19539](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/9e1953938ad36d70dc777232de540513f7872fb1); [live programme index](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md).

| Shared finding | Evidence and limitation |
| --- | --- |
| Differential-clock contrast K | [40/40 synthetic checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/pilot-results.md); a physical channel offset and uncalibrated differential gain are indistinguishable. A common time factor cancels from K. |
| Branching rates | [Synthetic mixed-state example](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/branching-results.md), K≈1.0153 under the SR null due to selection/loss; single-state hazard assumptions matter. |
| Collider acceptance | [80 million generated synthetic events](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/collider-results.md); matched correction recovered injected effects in the specified toy model; real detector performance is not inferred. |
| NA62 and alternatives | [Kaon screen](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/kaon-anomaly-screen.md), [LEP/LHCb data plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/particle-scale-data.md); no event-level data acquired or new anomaly established. |
| Scale extension | [Clock design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/scale-and-clock-design.md), [moving OH− molecules](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/molecular-beams.md); internal-state rates measured, but unmatched boost/conditions and insufficient precision. |

All four STO scripts were rerun with identical JSON output in the same environment; remote CI did not execute test steps. Neither local repeatability nor reuse in this project counts as independent validation. No empirical universality bound, biological exemption from relativity, or change of accepted physics follows.

### Local implications and next action

The molecular comparison directly exposes the mass confound: at fixed kinetic energy T, gamma=1+T/(mc²), so heavier carriers have less speed leverage. For OH− the 10–60 keV difference is only 3.16e−6 in gamma (~0.61 ms for 193 s). In R08 compare equal gamma and matched isotope/charge/transition preparation, not equal accelerator voltage. Compare EC vs beta partial rates and alternative clocks on one carrier; the branching pilot shows mixture/selection alone produces K≈1.0153. Separate neutron detection/loss from a composition response. Return a sensitivity-rank table and controlled same-state likelihood. No new mass law.

### Maintenance and provenance

At each local research handoff, compare the pinned checkpoint above with the live programme index. For a changed upstream result, record its immutable revision, evidence status, shared data roots, local applicability, affected assumptions and next test in this document or the project's canonical records. Keep prior checkpoints and negative results. If no local consequence exists, explicitly record that disposition rather than importing a claim. Use reviewed PRs; do not silently change dependency pins or accepted claims. The live link is a discovery path, not evidence that local synchronization has run automatically.


## Checkpoint MT-2026-12-18-R2 — source data and independent calibration

Pinned source revision [5f8afc7c515d](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time). [Actual data audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/readout.md) · [ALICE and nuclear scan design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/followup.md) · [Molecular/nuclear/quantum bridge](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/bridge-clock-readout.md).

- Xe-124 RDDS: published summary reprofit gives one upstream flight-length scale, not two independent boost lifetimes; models with and without dilation cannot be distinguished from these data. Two-setting ideal Fisher/simulation design shows independent calibration is essential.
- Th-229: actual 2026 figure-source downloads, four clock-stability fits reproduced; fluorescence lifetime estimates depend on fit method/window; no boost contrast.
- CERN: LHCb educational ROOT has 91,583 candidates and four populated branches. Cut-sensitive diagnostics are not lifetime anomalies. ALICE V0 archive has 287 event directories and 346 V0 records, including 37 repeated fingerprints; full daughter momenta available but primary vertex and response absent. Neither file supports an unbiased boost test.
- Sr2 molecular vibration and Th nuclear clocks motivate matched-worldline tests; synthetic transport rank and quantum composite dispersion clarify differential sensitivity and coherence, not an observed deviation from SR or biological exemption.

**Local disposition:** Keep invariant mass as total rest-frame internal energy; benchmark same-canonical-momentum splitting rather than applying constituent lab-speed factors individually. Finite internal-energy correction is not a new mass law.

**Evidence status:** retrospective source/educational data checks and deterministic synthetic calculations; no accepted physical claim, release, dependency pin or canonical proof promotion. Reproduction in one environment is not independent replication. Prior checkpoint retained.


## MT-2026-12-18-R3 — calibrated geometry and selection audit

Source: [R13–R21 extended readout](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time/hour-data-audit/geometry-extended-readout.md) (immutable evidence revision `545dab93765a710af8dbdcfac20875a67e86f2d2`).

- LHCb educational record 400: 175 files / 5,250 events; full reconstructed momentum and production/decay display positions. A pooled plain joint mass/time model gives 619 fs versus 428 fs with a hypothetical logistic acceptance; PDG reference approximately 410 fs. The latter is not a calibrated detector correction. Velocity remains inferred from momentum and the relativistic mass relation.
- In 512 synthetic histograms, omitted selection caused 100% nominal rejection under the selected logistic simulation; matched logistic fit gave about 5.5%, while an unmodeled mixture still miscalibrates inference. This is a synthetic negative control, not a measured anomaly.
- Direct two-detector ion time-of-flight at moderate boost is a stronger route than high-gamma inferred speed. Require independent speed, synchronized timing, cause-labeled decay/loss or ground-state controls, calibrated efficiency, held-out checks and pre-registered null/alternative tests.
- Status: retrospective educational audit, literature and prospective synthetic design only. No accepted violation of special relativity, no biological ageing exemption and no cosmological correction established.

**Local disposition:** Distinguish invariant mass, p/E inferred beta, reconstructed projected flight length and independently timed speed; add covariance and feed-down checks.


## MT-2026-12-18-R4 — scoped work packet

[Evidence matrix]( https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/evidence-matrix.csv ) · [eligibility and dictionary](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/evidence-matrix.md) · [draft acquisition protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/two-speed-acquisition-r23-r27.md). Immutable evidence revision `2e22201cda49f7c61fa33dc80ef1825b8472cb8b`. The matrix contains 28 row-level observations in 18 lineage groups; no complete calibrated matched two-channel/two-speed design was identified. Structural validator passed locally; full project CI and independent evidence validation are not established. Only five Objectivity-family repositories may receive changes. All other labs are read-only sources. No accepted claim, paper or release change.
### R25 — orthogonalize composition, mechanism and boost

**Question:** Can a mass- or mechanism-dependent dilation parameter be identified independently of charge state, binding and detector/clock environment? Baseline: all ideal local processes use the same proper time; chemical/biological state variables require separately defined rates and conditions. An alternative must predict a measurable contrast before fitting.

Propose nested diagnostic models k=k0, k=k0+delta_mechanism, k=k0+alpha log(M/M_ref) with fixed dimensionless definition and preselected reference, not a new fundamental law. A mass effect cannot be inferred if carrier and mechanism are perfectly collinear. Within one transition family vary isotope; within the same carrier vary mechanism; within each state vary independently measured speed. Record mass/binding and sensitivity uncertainties, charge, field, temperature, recoil/line shifts, acceptance/loss and source lineage. Use nuisance-projected design rank and condition number, report missing contrasts rather than interpolate. A model that cannot predict held-out contrasts or is indistinguishable from calibration gain is rejected/blocked. Negative controls: common units rescaling, equal k, shared calibration, state-specific loss. No cosmological or ageing extrapolation. Start from C-0001 and existing composition note; reserve native question/task IDs through the local tool and version branch when the next valid iteration is opened. No new claim or release in this handoff.
