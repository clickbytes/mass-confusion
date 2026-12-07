# Draft plan for the first iteration (version 0.1)

**Status: a draft on a research branch.** It is not the iteration record: that is made by `python tools/release.py --open 0.1 --question Q-NNNN` once the author has chosen the question (T-0007) and adopted a formulation (T-0001). The prediction below becomes binding only when it is copied into the iteration record and committed on its own, before any table is filled. Nothing here has been computed, and no number below comes from memory: every figure is quoted from a record.

## Question

Q-0002, with the method of Q-0007 (option (a) of T-0007): is the heavier electron that several analyses prefer before recombination (C-0011) a difference of scale between kinds of matter that the existing bounds leave open?

## Why this one first

- It is the only paradox of the hypothesis with recent data and a stated size ("a few percent", C-0011).
- It is the case that would give Q-0001 its refutable statement: a ratio of scales, m_e/m_p, with bounds at several epochs.
- It can be decided by reading and one table, with no new instrument.

## Step 1: reading (closes T-0005 on the way)

| Source | Now | Needed | What to take |
| --- | --- | --- | --- |
| S-0004, S-0005, S-0006 | abstract | fulltext | the required change of m_e, with its sign, its redshift range and what is held fixed (the proton? every other mass? Newton's constant?) |
| S-0019 | abstract | fulltext | the difference of free fall between two compositions per unit coupling of a scalar to the quark-mass, gluonic and electromagnetic parts of mass |
| S-0020 | abstract | fulltext | the bound on the Eötvös parameter and the composition of the two test masses |
| not yet recorded | | abstract at least | the best laboratory bound on the drift of m_e/m_p; the quasar-absorption bounds on m_e/m_p with their redshifts; the nucleosynthesis bound. Starting list: SEED's `research/electron-proton-seed/README.md` (S-0010) |

Each bound is written into Q-0002 with its epoch and what it holds fixed **before** the reading that applies it, as the hypothesis requires.

## Step 2: the prediction (draft; to be fixed before step 3)

The statement to test: *a field that makes the electron heavier relative to the proton by the amount C-0011 needs before recombination, and that still exists today, is excluded by the free-fall bound of S-0020 or by the clock bounds, unless its value today is separated from its value at recombination by a mechanism the analyses do not state.*

| Outcome | Meaning | Verdict for paradox 1 |
| --- | --- | --- |
| Every epoch at which the change is required is an epoch at which it is excluded | the preference is not a physical difference of scale | *known, excluded* |
| The change is allowed at recombination and excluded later, and the sources name the mechanism that switches it off | the literature already holds the answer | *known* |
| The change is allowed at recombination, and nothing read says what switches it off or what it does to free fall | a window, with a named observation that closes it | *new* (the window and its closing observation are recorded as a claim) |
| The analyses vary the electron mass with every other scale fixed in a way that C-0001 shows to be a choice of units | no observable was claimed | *out-of-reach as stated*; the claim is re-read |

The project's expectation, written now so that it can be wrong: the second row. A cut for the hypothesis is only the third row.

Eligibility rule: a bound enters the table only if its source was read at `fulltext` or `extract` with the passage located; a bound known from an abstract is listed as a pointer and does not decide a row.

## Step 3: the table

One row per epoch (today; quasar absorption; nucleosynthesis; recombination), columns: change required (from step 1), change allowed (bound, source, what is held fixed), the free-fall consequence for a field of that size (S-0019), verdict. It goes to `analysis/` as a script that reads the figures from one data file, so that no number is typed twice; the test of the script is the evidence of the claims.

## What this plan does not cover

- Q-0008 (the desert): it waits for the sibling repository `clickbytes/dessert`.
- The proposal called "Theory of Objectivity" in the conversation of 2026-12-07: it would change the formulation of time-matters and is the author's to raise there.
- T-0006: the one failing test of the saved scales table must be resolved before version 0.1 can close (`python build.py --test` is part of closing).

## The fork after this iteration

| If the verdict is | Next question | Why |
| --- | --- | --- |
| *new* | Q-0007 in full: the same field in the laboratory and in free fall | the window needs its closing observation specified |
| *known* or *known, excluded* | Q-0004 (the neutron in a beam and in a trap), as D-0002 orders | paradox 1 leaves the programme; the next one with data is the neutron |
| *out-of-reach as stated* | Q-0001 again | the formulation needs the definition of "scale of a kind of matter" sharpened before any other paradox is read |
