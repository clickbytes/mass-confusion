# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased


- [neutral] Draft formulation for the author's approval (T-0001): the paradoxes of physics read as possible differences of scale between kinds of matter, on the assumption C-0001 imported from time-matters. Scope and order fixed against the sibling projects (D-0002): Q-0002 first, then Q-0004, Q-0003, Q-0005, Q-0006.
- [against] Two readings that looked promising in conversation are recorded as carrying no evidence: the closeness of the matter tick count (1.08e121) to the de Sitter count (3.3e122) restates the known coincidence problem (C-0002), and the Higgs scale misses the dark-energy scale by a factor 90 to 451 by numerology (C-0009).
- [neutral] First computed claims, all known physics recomputed by `analysis/scales.py`: a three-energy cold sphere that peaks near Jupiter and collapses at 1.57 M☉ (C-0003), the equal-share point of ordinary and dark matter (C-0004), and the epochs at which black holes begin to evaporate (C-0007). Observations recorded at their reading level: C-0005, C-0006, C-0010, C-0011, C-0012; conjecture C-0008 open.
- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.
