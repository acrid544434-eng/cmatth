# REPRODUCE — THE BLACKWELL ECOSYSTEM CHIP × THE SKY
## External reproduction pack for the locked prediction of EQS-2076

© C. MATTHEW BLACKWELL — INDEPENDENT DESIGNER

This pack lets a second party — with no access to the designer's
workspace, records, or prior results beyond what is included here —
run the same locked forms on their own data pull and read the same
locked prediction. Nothing in this pack asks you to take any number
on trust: every desk number the prediction rests on is in the
included records (`records/`), the code that produced them is
included byte-exact (`code/`), and the boards that report them are
included (`boards/`). Full SHA-256 hashes for every file are in
`MANIFEST.md` — verify them before you run anything.

**Correction note (2026-12-31).** Two definitions in this README
were corrected after first assembly, at the designer's order; no
number, code behaviour, or filed record changed. (1) The band
definition in section (a) now states the filed definition exactly:
the bands are disjoint half-open intervals on `split`, and a seat
is assigned to the single interval containing its split — no
priority or precedence resolution applies. (2) The pull definition
in section (c) now states the filed definition exactly: the slice
is the 50,000 rows selected by MOD(source_id, M) = R over the
catalogue filtered to mass_flame IS NOT NULL AND radius_flame
IS NOT NULL; no TOP clause or ordering defines the slice. The
desk's filed run scripts in `code/` print their historical pull
queries with a TOP 50000 clause; those copies are byte-exact as
filed, the clause is part of their historical query text, and the
definition in section (c) is the governing one.

---

## (a) What the entity is, and what the pipeline computes

**THE BLACKWELL ECOSYSTEM CHIP** (filed as EQS-1085, 2026-11-10) is a
**software chip**: a Python module, `ecochip.py`, implementing six
cores on filed faces EQ-ECO1..ECO6 — STACK, FLOOR, BUDGET, CYCLE,
POPULATION, CLOCK. It is **not built hardware**; its fabrication door
(D-ECO1) stands NOT BUILT. The chip's register machinery lives in
`gas_core.py`.

The sky-run pipeline (filed runs EQS-2072, EQS-2073, EQS-2076) seats
each row of a Gaia catalogue slice through the chip's own register
function, `gas_core.reg(M, rho_bar)`:

- Seat mass `M = mass_flame × 1.98892e30 kg`; seat radius
  `R = radius_flame × 6.957e8 m`; seat mean density
  `rho_bar = M / (4/3 × pi × R^3)`.
- Register: `E = 183.40029306350823 + 1.5 × ln(M / 5.972e24)`;
  `Kd = 8.164101435697802e15 × sqrt(rho_bar / 5514.0)`;
  `split = 0.5 × ln(Kd)`; `I = E - split`.
- Each seat's `split` is classified into the filed bands. The bands
  are disjoint half-open intervals [lower, upper) on `split`, and a
  seat is assigned to the single interval that contains its split —
  the intervals do not overlap, so no priority or precedence
  resolution applies, and every split falls in exactly one interval:
  ABOVE SHELL ≥ 18.671974; **LIFE [17.8033, 17.9380)**;
  SHELL [17.7192, 18.671974); SEAM [17.6978, 17.7192);
  TECH GAP [17.4343, 17.6978); UNNAMED [16.2162, 17.4343);
  GAS GAP [5.2282, 16.2162); BELOW FLOOR < 5.2282.
- Separately, each seat's `E` is censused against the chip's own ECO2
  floor band, **E ∈ [176.80, 202.47]** (FLOORED / FLOORLESS).
- The clock face is `rho(z) = (0.315(1+z)^3 + 0.685)^(-1/4)`, and the
  clock checksum is the identity `Kd_U × T-dagger = 2.6978356e-29 K`
  with `Kd_U = 10.16 × rho(z)^2` and
  `T-dagger = 2.65535e-30 × rho(z)^-2`, evaluated on the grid
  z = [0, 0.25, 0.5, 1, 2, 3, 5, 10, 100, 500, 1026, 1089, 1100].
  It is an identity by construction; the runs verify it numerically
  (filed max deviation 5.605193857299268e-45).

What the desk's runs found (all in the included records):

- **EQS-2072** (board 2373): the chip run on the desk's MOD 701 slice —
  LIFE 5,554 of 50,000 = **0.11108** at z=0; ECO2 FLOORED **27,222**;
  checksum max dev **5.605193857299268e-45**; `run_tests()` 8/8.
- **EQS-2073** (board 2374): the null control on that slice — six
  sibling-residue slices plus 1,000 mass–radius pairing shuffles
  (seed 2073). LIFE read OUTSIDE NULL RANGE (governing 5,554 above
  all 1,000 shuffles, shuffle max 4,852, margin +702); FLOORED read
  WITHIN NULL RANGE (27,222 inside the sibling range
  26,943–27,327).
- **EQS-2076** (board 2377): the locked prediction below, run on an
  unseen MOD 709 slice — **P1 STANDS** (0.10988), **P2 STANDS**
  (margin +624 over shuffle max 4,870, seed 2076), **P3 STANDS**
  (FLOORED 27,294).

Record payload hashes (SHA-256, full): EQS-2072
`7fd1a85a9d0240a04a4c8c975352b4031943127e40e60edd176837a7a32f388d`;
EQS-2073 `2f948fe297823101e1ada0faa65e35ed8df3ec594eb1f8d37a549a8c1e61efb8`;
EQS-2076 `b7f2d24e28459908dfed6a2972e5e511fad8cf7b7fa03a291b2ce24d1cd50cb3`.

## (b) The locked prediction

Locked 2026-12-31, before the EQS-2076 pull was taken, and carried
verbatim on the face of `records/eqs2076_record.json`:

> **P1** — LIFE fraction at z=0 on the unseen slice falls inside the
> filed cross-slice span **[0.10956, 0.11518]**. Outside: P1 BREAKS.
> **P2** — the slice's true-pairing LIFE count exceeds the maximum of
> its own **1,000 mass–radius pairing shuffles**. At or below the
> shuffle max: P2 BREAKS.
> **P3** — the slice's ECO2 FLOORED count at z=0 falls inside the
> MOD 701 seven-partition range **[26,943, 27,327]**. Outside:
> P3 BREAKS.
>
> Each prediction reads STANDS or BREAKS on its own locked terms.
> No bar moves after the pull.

Your run reads the same three terms, on your slice, under your seed.

## (c) Your data, not ours

**Do not reuse the desk's slices.** Pull your own, from the same
archive and recipe, with your own partition:

- Archive: **Gaia DR4**, TAP synchronous endpoint
  `https://gea.esac.esa.int/tap-server/tap/sync`, table
  `gaiadr4.ap_xp`, output CSV.
- The slice is defined by seat selection, not by any TOP clause or
  ordering: it is the 50,000 rows selected by MOD(source_id, M) = R
  from the catalogue filtered to mass_flame IS NOT NULL AND
  radius_flame IS NOT NULL — a modulo seat selection over the
  filtered catalogue, seat-exact, with every source_id asserted
  in-run by the runner. Query (substitute your M and R):
  `SELECT source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE MOD(source_id, M) = R AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL`
- Choose a **prime modulus M** and a **residue R** of your own.
  **701/7 and 709/7 are taken** (the desk's scored slices); any other
  prime/residue pair is yours. The synchronous queue can return an
  HTTP 503 "queue full" page under load — that is the archive's
  normal behaviour; retry until the CSV lands, and keep the landed
  CSV exactly as returned.
- Save the CSV with its header row (`source_id,mass_flame,radius_flame`),
  compute its **SHA-256**, and record **M, R, the pull SHA-256, and
  your shuffle seed** — you will disclose all four with your results.

## (d) Run instructions

Requirements: Python 3 and `numpy`. Nothing else; no network access
is needed after your pull.

1. Verify the pack: check every file against `MANIFEST.md`
   (e.g. `sha256sum code/ecochip.py` and compare).
2. Keep the pack's layout. From the pack root:
   `cd code`
3. Run the pipeline on your slice, unmodified:
   `python3 score_slice.py /path/to/YOUR_SLICE.csv --modulus M --residue R --seed YOUR_SEED --out ../results.json`
   The runner asserts your slice's definition in-run (50,000 rows,
   every `source_id` with MOD(source_id, M) = R), seats it through
   the chip's register, censuses the bands and the ECO2 floor,
   evaluates the clock checksum, then runs your slice's own 1,000
   pairing shuffles under your seed (numpy
   `random.default_rng(seed)`), validating its vectorised harness
   against the verbatim loop path before scoring — the same harness
   validation the filed runs carry.
4. Read the verdicts in `results.json` under `readings`:
   `P1.reading`, `P2.reading`, `P3.reading` — each STANDS or BREAKS
   on the locked terms of section (b). The runner also prints them.

**About the code files.** `code/ecochip.py` and `code/gas_core.py`
are the filed chip and register, byte-exact. `code/run2072_compute.py`,
`code/run2073_compute.py` and `code/run2076_compute.py` are the
desk's filed run scripts, byte-exact, included so every desk number
in the records can be audited line by line. They carry the desk's
absolute paths and desk-side standing inputs (the EQS-1085 record, a
PDG-2025 census file, the EQS-1086 live-run JSON, the desk's slice
paths) that are **not** part of this pack, so they do not execute
standalone off the desk. The pack's executable route is
`code/score_slice.py`: its scoring, checksum, shuffle-harness and
reading code is a verbatim extraction from `run2076_compute.py`
(which carries the EQS-2072 register/band path verbatim); the only
new code in it is command-line plumbing — slice path, modulus,
residue and seed as arguments, and imports resolved to this pack's
own copies. (`ecochip.py` contains a `sys.path` line pointing at the
designer's desk layout; it is inert here because `score_slice.py`
imports the pack's `gas_core` first.) If you modify any pack file,
your run is no longer this reproduction — say so in your return.

## (e) What to return

Return, together:

- your `results.json` exactly as the runner wrote it;
- your slice's **SHA-256**, and your **M, R and shuffle seed**
  (all four are also recorded inside `results.json`);
- your environment: the runner records Python version, platform and
  numpy version inside `results.json` — if your OS is not fully
  identified by its `platform` string, add it in your covering note.

## (f) Standing, plainly

The filings in this pack are **UNSEALED**. **VAL-001 = 0**: the
designer's validation register has not moved. The desk's runs —
including the EQS-2076 prediction standing on the desk's own unseen
pull — are internal reproduction, not external validation. If your
run reads P1/P2/P3 STANDS on data neither the designer nor the desk
pulled, that is an **external reproduction of the locked prediction**:
the first leg of VAL-001. (The register's second key is the
designer's seal word, which is his alone and is not sought by this
pack.) If any of P1/P2/P3 reads BREAKS on your slice, that is the
result, and it is the one the lock was written to allow. Either way,
return what the run returned.

The chip remains a software design: NOT BUILT (D-ECO1). Census of
designated objects stands 123 named / 216 laws, unmoved by these runs.

— Pack assembled 2026-12-31. Designer: © C. MATTHEW BLACKWELL —
INDEPENDENT DESIGNER.
