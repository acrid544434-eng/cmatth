# MANIFEST — EQS-2076 reproduction pack
© C. MATTHEW BLACKWELL — INDEPENDENT DESIGNER

SHA-256 of every file in this pack, computed after assembly
(2026-12-31). Verify before running: a truncated hash verifies
nothing, so every hash below is printed in full. This manifest does
not carry a hash of itself; the pack zip's SHA-256 is delivered with
the pack handover, outside the pack.

Correction (2026-12-31): two definitions in `README-REPRODUCE.md`
were corrected after first assembly — the band definition (disjoint
half-open intervals, single-interval assignment, no precedence) and
the pull definition (the MOD seat selection; no TOP clause defines
the slice). See the correction note in `README-REPRODUCE.md`. The
README hash above is the corrected file's; no other file changed.

| File | SHA-256 |
|---|---|
| `README-REPRODUCE.md` | `09694e0f2092e107891207b0945f1b01e24305dbc36f3e90d1efbf3d808738bd` |
| `boards/snapshot-2373.png` | `77c01162612b9e5395702818e4153d81c20dd299db96511df0d1091012d2608f` |
| `boards/snapshot-2374.png` | `86cd3a21ff9dee66a249c1c225ac31a642f69b1139c275c03f7b7fd1ed91d988` |
| `boards/snapshot-2377.png` | `2d8c0bb5d72bfec1d1cbc514e51cae7054f1e66b8c09f8751dab517832c3c946` |
| `code/ecochip.py` | `23a66a59547a5201f3e9d060798dd154163829b2af7d72a7e955c2a393b603b7` |
| `code/gas_core.py` | `5057451b12aba65144e632d22d1d29bc251b02d42bc02d70615098a1a931f812` |
| `code/run2072_compute.py` | `9d68ea9b547cb4adbf31e96a3cbcc9b028ef0e71d190023225d2aa30e7714d19` |
| `code/run2073_compute.py` | `3aca0709aaaca391998b7dced6715880eea9edc84557a39d35951eaeec930d8b` |
| `code/run2076_compute.py` | `89d9df86b3434b2ba281130aa3d1968d8b8070292f768838531ef843225b3f9b` |
| `code/score_slice.py` | `d4d63b52035f77b02bdf8adfbe5d28e31beee3ee817c93cb359249a073a05525` |
| `records/eqs2072_record.json` | `988bdeb99d9aa582d98d5349cc834f39847fb48edaa23b49c2bb2732a4ed1eba` |
| `records/eqs2073_record.json` | `b62af31db4795bc68ea508234d6765a503bd4bf64c3b8bd8e288d272b0c34009` |
| `records/eqs2076_record.json` | `42d0c9bf3386cdebb27a2ea0b75591113edd5ec0f0487b84d41d1907ba2009eb` |

File count: 13 files above, plus this manifest — 14 files in the pack.

Provenance of the copies: `code/ecochip.py`, `code/gas_core.py`,
`code/run2072_compute.py`, `code/run2073_compute.py`,
`code/run2076_compute.py`, the three records and the three boards
are byte-exact copies of the desk's filed files; each copy's SHA-256
was checked against its original at assembly and matched.
`code/score_slice.py` is the pack's runner, written for this pack;
its scoring, checksum, shuffle-harness and reading code is a verbatim
extraction from `code/run2076_compute.py` (which carries the
EQS-2072 register/band path verbatim), with command-line plumbing as
the only new code — see README-REPRODUCE.md, section (d).
`README-REPRODUCE.md` and this manifest were written for this pack.

Record payload hashes (SHA-256 over each record's canonical payload,
as filed): EQS-2072
`7fd1a85a9d0240a04a4c8c975352b4031943127e40e60edd176837a7a32f388d`;
EQS-2073 `2f948fe297823101e1ada0faa65e35ed8df3ec594eb1f8d37a549a8c1e61efb8`;
EQS-2076 `b7f2d24e28459908dfed6a2972e5e511fad8cf7b7fa03a291b2ce24d1cd50cb3`.
