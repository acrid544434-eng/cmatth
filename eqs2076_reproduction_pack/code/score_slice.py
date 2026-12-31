#!/usr/bin/env python3
"""PACK RUNNER - score one Gaia slice through THE BLACKWELL ECOSYSTEM CHIP
sky pipeline and read the locked EQS-2076 prediction (P1 / P2 / P3).

(c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER

WHAT THIS FILE IS: the executable route of the EQS-2076 reproduction
pack. The scoring body below - band_of, score_rows_full, the FC3
checksum grid, the vectorised register vec_reg, the pairing-shuffle
harness and the P1/P2/P3 readings - is extracted VERBATIM from the
filed run scripts shipped in this pack (run2076_compute.py, which
carries the EQS-2072 register/band path of run2072_compute.py
verbatim; gas_core.reg per seat). The filed scripts themselves carry
the desk's absolute paths and desk-side standing inputs, so they are
shipped byte-exact for inspection and audit; this runner differs from
them ONLY in plumbing: the slice path, modulus, residue and shuffle
seed come from the command line, and ecochip.py / gas_core.py are
imported from this file's own directory (the pack's copies).

USAGE:
  python3 score_slice.py YOUR_SLICE.csv --modulus M --residue R \
      --seed SEED --out results.json

The slice CSV must have the columns source_id, mass_flame,
radius_flame and exactly 50,000 rows, every source_id with
MOD(source_id, M) = R (asserted in-run, as in the filed runs).
Requires: Python 3 and numpy. Nothing else.
"""
import argparse, csv, json, math, os, platform, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import gas_core          # imported first: ecochip's own `import gas_core`
import ecochip           # then resolves to this pack's copy via sys.modules
import numpy as np

MS = 1.98892e30; RS = 6.957e8
FL, CE = ecochip.FLOOR, ecochip.CEIL

def band_of(s):
    if s >= 18.671974: return 'ABOVE SHELL'
    if 17.8033 <= s < 17.9380: return 'LIFE BAND'
    if 17.7192 <= s < 18.671974: return 'SHELL'
    if 17.6978 <= s < 17.7192: return 'SEAM'
    if 17.4343 <= s < 17.6978: return 'TECH GAP'
    if 16.2162 <= s < 17.4343: return 'UNNAMED'
    if 5.2282 <= s < 16.2162: return 'GAS GAP'
    return 'BELOW FLOOR'
BANDS = ['ABOVE SHELL', 'LIFE BAND', 'SHELL', 'SEAM', 'TECH GAP', 'UNNAMED', 'GAS GAP', 'BELOW FLOOR']

def score_rows_full(rows_csv):
    """The EQS-2072 code path, verbatim: gas_core.reg per seat."""
    Es, Ss, Is = [], [], []
    for r in rows_csv:
        mf = float(r['mass_flame']); rf = float(r['radius_flame'])
        m = mf * MS; rad = rf * RS
        rho_bar = m / (4 / 3 * math.pi * rad ** 3)
        g = gas_core.reg(m, rho_bar)
        Es.append(g['E']); Ss.append(g['split']); Is.append(g['I'])
    census = Counter(band_of(s) for s in Ss)
    life = census.get('LIFE BAND', 0)
    floored = sum(1 for e in Es if FL <= e <= CE)
    return {'rows': len(rows_csv), 'census_z0': {k: census.get(k, 0) for k in BANDS},
            'life_z0': life, 'life_fraction_z0': life / len(rows_csv),
            'eco2_floored_z0': floored, 'eco2_floorless_z0': len(rows_csv) - floored,
            'E': Es, 'split': Ss, 'I': Is}

# ---- checksum on the FC3 grid (EQS-2064 / EQS-2072) --------------------------------
def Kd_U(z): return 10.16 * ecochip.rho(z) ** 2
def T_dag(z): return 2.65535e-30 * ecochip.rho(z) ** -2
CK_GRID = [0, 0.25, 0.5, 1, 2, 3, 5, 10, 100, 500, 1026, 1089, 1100]

def main():
    ap = argparse.ArgumentParser(description='Score a Gaia slice through the Ecosystem Chip sky pipeline and read P1/P2/P3.')
    ap.add_argument('slice_csv')
    ap.add_argument('--modulus', type=int, required=True)
    ap.add_argument('--residue', type=int, required=True)
    ap.add_argument('--seed', type=int, required=True,
                    help='shuffle seed (numpy.random.default_rng(seed)); disclose it with your results')
    ap.add_argument('--out', default='results.json')
    a = ap.parse_args()

    import hashlib
    raw = open(a.slice_csv, 'rb').read(); slice_sha = hashlib.sha256(raw).hexdigest()
    rows_csv = list(csv.DictReader(open(a.slice_csv)))
    n = len(rows_csv)
    definition_ok = (n == 50000) and all(int(r['source_id']) % a.modulus == a.residue for r in rows_csv)
    assert definition_ok, f'slice definition violated: rows={n}, MOD {a.modulus} = {a.residue} not satisfied by every row'
    print(f'slice rows: {n} | all MOD {a.modulus} = {a.residue}: True | sha256: {slice_sha}')

    sc = score_rows_full(rows_csv)
    Es, Ss = sc['E'], sc['split']
    census0 = sc['census_z0']; life0 = sc['life_z0']; floor0 = sc['eco2_floored_z0']
    print(f"z=0: LIFE {life0} ({sc['life_fraction_z0']}) | FLOORED {floor0} FLOORLESS {n - floor0} "
          f"| modal {max(census0, key=census0.get)}")

    ck_devs = [abs(Kd_U(z) * T_dag(z) - 2.6978356e-29) for z in CK_GRID]
    ck_max = max(ck_devs)
    print('checksum max |dev|:', ck_max)

    # ---- the slice's own pairing shuffles (filed harness, verbatim) ----------------
    mf = np.array([float(r['mass_flame']) for r in rows_csv], dtype=np.float64)
    rf = np.array([float(r['radius_flame']) for r in rows_csv], dtype=np.float64)
    assert len(mf) == 50000
    EE, ME, KD_E = gas_core.EE, gas_core.ME, gas_core.KD_E

    def vec_reg(mass_f, rad_f):
        m = mass_f * MS; rad = rad_f * RS
        rho_bar = m / (4 / 3 * np.pi * rad ** 3)
        E = EE + 1.5 * np.log(m / ME)
        Kd = KD_E * np.sqrt(rho_bar / 5514.0)
        split = 0.5 * np.log(Kd)
        return E, split

    def life_count(split):
        return int(np.sum((split >= 17.8033) & (split < 17.9380)))
    def floored_count(E):
        return int(np.sum((E >= FL) & (E <= CE)))

    E_v, S_v = vec_reg(mf, rf)
    dev_E = float(np.max(np.abs(E_v - np.array(Es))))
    dev_S = float(np.max(np.abs(S_v - np.array(Ss))))
    val_gov = {'life_vec': life_count(S_v), 'floored_vec': floored_count(E_v),
               'max_abs_dev_E_vs_loop': dev_E, 'max_abs_dev_split_vs_loop': dev_S}
    assert val_gov['life_vec'] == life0 and val_gov['floored_vec'] == floor0

    rng = np.random.default_rng(a.seed)
    NPERM = 1000
    perms = [rng.permutation(n) for _ in range(NPERM)]
    p1_rows = [{'mass_flame': repr(float(mf[i])), 'radius_flame': repr(float(rf[perms[0][i]]))} for i in range(n)]
    p1_loop_Es, p1_loop_Ss = [], []
    for r in p1_rows:
        mf1 = float(r['mass_flame']); rf1 = float(r['radius_flame'])
        m1 = mf1 * MS; rad1 = rf1 * RS
        rho1 = m1 / (4 / 3 * math.pi * rad1 ** 3)
        g1 = gas_core.reg(m1, rho1)
        p1_loop_Es.append(g1['E']); p1_loop_Ss.append(g1['split'])
    p1_loop = {'life': sum(1 for s in p1_loop_Ss if 17.8033 <= s < 17.9380),
               'floored': sum(1 for e in p1_loop_Es if FL <= e <= CE)}
    E1, S1 = vec_reg(mf, rf[perms[0]])
    val_p1 = {'life_loop': p1_loop['life'], 'life_vec': life_count(S1),
              'floored_loop': p1_loop['floored'], 'floored_vec': floored_count(E1),
              'max_abs_dev_split_vs_loop': float(np.max(np.abs(S1 - np.array(p1_loop_Ss))))}
    print('harness validation: gov dev_E', dev_E, 'dev_split', dev_S,
          '| perm1 loop/vec LIFE', val_p1['life_loop'], val_p1['life_vec'],
          'FLOORED', val_p1['floored_loop'], val_p1['floored_vec'])

    life_perm = np.empty(NPERM, dtype=np.int64); fl_perm = np.empty(NPERM, dtype=np.int64)
    min_edge = float('inf')
    for k in range(NPERM):
        Ek, Sk = vec_reg(mf, rf[perms[k]])
        life_perm[k] = life_count(Sk); fl_perm[k] = floored_count(Ek)
        d = np.minimum(np.abs(Sk - 17.8033), np.abs(Sk - 17.9380))
        mk = float(np.min(d))
        if mk < min_edge: min_edge = mk
    E_t, S_t = vec_reg(mf, rf)
    harness_true = {'life': life_count(S_t), 'floored': floored_count(E_t)}

    def dist_stats(arr, governing):
        below = int(np.sum(arr < governing)); equal = int(np.sum(arr == governing)); above = int(np.sum(arr > governing))
        return {'min': int(np.min(arr)), 'max': int(np.max(arr)), 'mean': float(np.mean(arr)),
                'p0_5': float(np.percentile(arr, 0.5)), 'p99_5': float(np.percentile(arr, 99.5)),
                'percentile_method': 'numpy.percentile, linear interpolation',
                'governing': governing, 'permutations_below': below, 'permutations_equal': equal,
                'permutations_above': above,
                'governing_percentile': 100.0 * (below + 0.5 * equal) / len(arr)}
    shuf = {'life': dist_stats(life_perm, life0), 'floored': dist_stats(fl_perm, floor0),
            'floored_distribution_is_degenerate': len(set(int(x) for x in fl_perm)) == 1}
    p2_margin = life0 - int(np.max(life_perm))
    print('shuffle LIFE:', shuf['life'])
    print('true-pairing LIFE', life0, '| shuffle max', int(np.max(life_perm)), '| P2 margin', p2_margin)

    # ---- readings against the lock ---------------------------------------------------
    P1 = {'term': 'LIFE fraction at z=0 inside [0.10956, 0.11518]',
          'value': sc['life_fraction_z0'], 'life_count': life0,
          'inside': 0.10956 <= sc['life_fraction_z0'] <= 0.11518}
    P1['reading'] = 'STANDS' if P1['inside'] else 'BREAKS'
    P2 = {'term': 'true-pairing LIFE count strictly exceeds the maximum of its own 1,000 shuffles',
          'true_pairing_life': life0, 'shuffle_max': int(np.max(life_perm)),
          'shuffle_min': int(np.min(life_perm)), 'shuffle_mean': float(np.mean(life_perm)),
          'margin_over_shuffle_max': p2_margin}
    P2['reading'] = 'STANDS' if p2_margin > 0 else 'BREAKS'
    P3 = {'term': 'ECO2 FLOORED count at z=0 inside the MOD 701 seven-partition range [26943, 27327]',
          'value': floor0, 'inside': 26943 <= floor0 <= 27327}
    P3['reading'] = 'STANDS' if P3['inside'] else 'BREAKS'
    print('READINGS: P1', P1['reading'], P1['value'], '| P2', P2['reading'], 'margin', p2_margin,
          '| P3', P3['reading'], P3['value'])

    out = {
     'pack': 'EQS-2076 reproduction pack - external run',
     'designer': 'C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER',
     'slice': {'file': os.path.basename(a.slice_csv), 'sha256': slice_sha, 'rows': n,
               'modulus': a.modulus, 'residue': a.residue,
               'definition_asserted_in_run': definition_ok},
     'environment': {'python': sys.version, 'platform': platform.platform(),
                     'numpy': np.__version__},
     'sky': {'census_z0': census0, 'life_z0': life0, 'life_fraction_z0': sc['life_fraction_z0'],
             'eco2_floor_census_z0': {'band': [FL, CE], 'FLOORED': floor0, 'FLOORLESS': n - floor0},
             'checksum': {'identity': 'Kd_U x T-dagger = 2.6978356e-29 K', 'grid': CK_GRID,
                          'max_abs_dev': ck_max}},
     'pairing_shuffle': {'seed': a.seed, 'permutations': NPERM,
                         'rng': f'numpy.random.default_rng({a.seed})',
                         'operation': "radius_flame values permuted against mass_flame on the slice's own 50,000 rows",
                         'harness_validation': {'governing': val_gov, 'permutation_1': val_p1,
                                                'edge_proximity_min_split_distance_to_LIFE_edges_all_permutations': min_edge},
                         'harness_true_pairing': harness_true,
                         'stats': shuf,
                         'true_pairing_life_margin_over_shuffle_max': p2_margin},
     'readings': {'P1': P1, 'P2': P2, 'P3': P3},
    }
    json.dump(out, open(a.out, 'w'), indent=1)
    print('WROTE', a.out)

if __name__ == '__main__':
    main()
