# Related projects

Mass Confusion imports results from three sibling repositories of the same author and does not repeat them (decision D-0002). Each is pinned to the commit that was read; a later commit of a sibling enters only when a source record is re-read against it.

| Project | Commit read | Date | What this project takes from it | Source record |
| --- | --- | --- | --- | --- |
| [clickbytes/time-matters](https://github.com/clickbytes/time-matters) (HRCM) | `7dbacb507d43f68610b8cdb52d71c147759b1d9d` | 2026-12-04 | the convention theorem (D3-001, D3-003, D3-008): clock rates belong to matter only through differences of scale; the paradox catalogue and its verdicts new / known / out-of-reach | S-0009 |
| [clickbytes/seed](https://github.com/clickbytes/seed) | `cfc5f1e96af7c6c1601f859f87b85ad290c626ae` | 2026-12-07 | numerical coincidences at dark matter and Λ found not beyond chance (iteration 114); the "DNA of the Universe" concept checked (iteration 157); the core of five inputs (lead 44); m_e/m_p as a candidate coordinate (`research/electron-proton-seed/`); λ(M_Pl) = 0 and the top mass (row E1) | S-0010 |
| [clickbytes/research-boilerplate](https://github.com/clickbytes/research-boilerplate) | `46b32b1e66b7038e2e21b73ff17499fa5d5053d6` | 2026-12-05 | the form of this repository: records, validator, generated views, branch model | D-0001 |
| `clickbytes/quasars` | not created | | planned home of the atlas of objects and the cosmic timeline | T-0004 |

## Getting them

`python related/fetch.py` clones each into `related/<name>/` (ignored by git) and checks out the pinned commit. Standard library and a `git` executable only. T-0003 replaces this with git submodules.
