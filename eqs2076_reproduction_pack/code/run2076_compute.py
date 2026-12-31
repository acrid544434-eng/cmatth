#!/usr/bin/env python
"""EQS-2076 RUN - PREREGISTERED PREDICTION ON UNSEEN DATA, AT
MATTHEW'S EXPLICIT ORDER (2026-12-31 11:09 CST: 'lock the
prediction, run it on data the forms have never seen, and let it
either stand or break'). THE PREDICTION WAS LOCKED IN CHAT BEFORE
THE PULL AND IS CARRIED VERBATIM BELOW AND ON THE RECORD FACE;
NOTHING IN IT IS ADJUSTED AFTER ANY NUMBER IS SEEN.

LOCKED PREDICTION — EQS-2076, locked 2026-12-31 before the pull.
Dataset: a fresh Gaia pull the pipeline has never scored — MOD(source_id, 709) = 7, 50,000 rows, identical recipe and filters to the MOD 701 pull (TAP host gea.esac.esa.int, curl only, mass_flame IS NOT NULL AND radius_flame IS NOT NULL).
Pipeline: verbatim from EQS-2072 (~/workspace/statechip/run2072_compute.py register/band path, unmodified ecochip.py / gas_core.py).
P1 — LIFE fraction at z=0 on the unseen slice falls inside the filed cross-slice span [0.10956, 0.11518]. Outside: P1 BREAKS.
P2 — the slice's true-pairing LIFE count exceeds the maximum of its own 1,000 mass–radius pairing shuffles (seed 2076, fixed). At or below the shuffle max: P2 BREAKS.
P3 — the slice's ECO2 FLOORED count at z=0 falls inside the MOD 701 seven-partition range [26,943, 27,327] (the within-null behaviour continues). Outside: P3 BREAKS.
Each prediction reads STANDS or BREAKS on its own locked terms. No bar moves after the pull.

EXECUTION: the slice is scored through the EQS-2072 register/band
code path reproduced verbatim (gas_core.reg per seat, the filed
split bands, ecochip FLOOR/CEIL for the ECO2 band); full band
census at z=0 and over the filed z grid 0..10 under the chip's own
clock rho(z); the clock checksum Kd_U x T-dagger on the EQS-2064
FC3 grid; then the slice's own 1,000 mass-radius pairing shuffles
under seed 2076 (numpy default_rng(2076)), the vectorised harness
validated against the verbatim loop path before use (governing
counts identical, permutation-1 counts identical, edge-proximity
audit), exactly as at EQS-2073. P1, P2, P3 are then read against
the lock, each on its own terms. If a prediction breaks, it breaks
on this face - no re-band, no re-run under another residue,
modulus or seed.

FROZEN CHECKS (written before the results are read):
 FC1 slice definition: exactly 50,000 rows, every source_id
     MOD 709 = 7, asserted in-run
 FC2 band census sums to 50,000 at z=0 and at every grid z;
     ECO2 FLOORED + FLOORLESS = 50,000 at z=0
 FC3 checksum max |dev| on the FC3 grid at the float-tail class
     (<= 1e-43; prior slices 5.605193857299268e-45)
 FC4 transport parity: max |dI| over the slice at every grid z
     at float-tail class (<= 1e-12)
 FC5 shuffle harness: 1,000 permutations completed under seed
     2076; vectorised path validated against the verbatim loop
     path (governing counts identical, permutation-1 counts
     identical); the true pairing recomputed inside the harness
     equals the verbatim-path LIFE count
 FC6 readings P1, P2, P3 issued from the computed numbers by
     the locked terms, each STANDS or BREAKS

A preregistered prediction scored on unseen data by the desk that
filed the forms - internal prediction, NOT external reproduction;
VAL-001 does not move either way. UNSEALED. Census 123/216
unmoved. The chip is a software chip - NOT BUILT (door D-ECO1,
EQS-1085).
(c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER"""
import csv, json, math, sys, hashlib, statistics
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/ecochip')
sys.path.insert(0, '/home/hatch/workspace/statechip')
import ecochip
import gas_core
from collections import Counter

H = '/home/hatch'
LOCK_TEXT = """LOCKED PREDICTION — EQS-2076, locked 2026-12-31 before the pull.
Dataset: a fresh Gaia pull the pipeline has never scored — MOD(source_id, 709) = 7, 50,000 rows, identical recipe and filters to the MOD 701 pull (TAP host gea.esac.esa.int, curl only, mass_flame IS NOT NULL AND radius_flame IS NOT NULL).
Pipeline: verbatim from EQS-2072 (~/workspace/statechip/run2072_compute.py register/band path, unmodified ecochip.py / gas_core.py).
P1 — LIFE fraction at z=0 on the unseen slice falls inside the filed cross-slice span [0.10956, 0.11518]. Outside: P1 BREAKS.
P2 — the slice's true-pairing LIFE count exceeds the maximum of its own 1,000 mass–radius pairing shuffles (seed 2076, fixed). At or below the shuffle max: P2 BREAKS.
P3 — the slice's ECO2 FLOORED count at z=0 falls inside the MOD 701 seven-partition range [26,943, 27,327] (the within-null behaviour continues). Outside: P3 BREAKS.
Each prediction reads STANDS or BREAKS on its own locked terms. No bar moves after the pull."""

out = {'date': '2026-12-31',
       'run': 'EQS-2076 RUN - preregistered prediction on unseen data (MOD 709), at Matthew\'s order',
       'lock_text_verbatim': LOCK_TEXT}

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

# ---- the unseen slice ------------------------------------------------------------
PULL = json.load(open(f'{H}/workspace/statechip/run2076_pull.json'))
SLICE = f'{H}/workspace/univdyn/gaia_dr4_mod709_7.csv'
raw = open(SLICE, 'rb').read(); slice_sha = hashlib.sha256(raw).hexdigest()
assert PULL.get('landed') is True and slice_sha == PULL['sha256'], (PULL.get('landed'), slice_sha)
rows_csv = list(csv.DictReader(open(SLICE)))
n = len(rows_csv)
fc1_ok = (n == 50000) and all(int(r['source_id']) % 709 == 7 for r in rows_csv)
print('slice rows:', n, '| all MOD 709 = 7:', all(int(r['source_id']) % 709 == 7 for r in rows_csv),
      '| sha:', slice_sha)

sc = score_rows_full(rows_csv)
Es, Ss, Is = sc['E'], sc['split'], sc['I']
census0 = sc['census_z0']; life0 = sc['life_z0']; floor0 = sc['eco2_floored_z0']
print(f"z=0: LIFE {life0} ({sc['life_fraction_z0']}) | FLOORED {floor0} FLOORLESS {n - floor0} "
      f"| modal {max(census0, key=census0.get)}")

# ---- sweep over the filed z grid + transport parity (EQS-2072 path) ---------------
ZG = list(range(0, 11))
sweep = []; max_dI_all = 0.0
for z in ZG:
    lnr = math.log(ecochip.rho(z))
    cz = Counter(band_of(s + lnr) for s in Ss)
    maxdI = 0.0
    for k in range(n):
        dI = abs((Es[k] + lnr) - (Ss[k] + lnr) - Is[k])
        if dI > maxdI: maxdI = dI
    max_dI_all = max(max_dI_all, maxdI)
    fz = sum(1 for e in Es if FL <= e + lnr <= CE)
    sweep.append({'z': z, 'rho_z': ecochip.rho(z), 'ln_rho_z': lnr,
                  'census': {k: cz.get(k, 0) for k in BANDS},
                  'life': cz.get('LIFE BAND', 0), 'life_fraction': cz.get('LIFE BAND', 0) / n,
                  'modal_band': max(cz, key=cz.get),
                  'transport_parity_max_abs_dI': maxdI,
                  'eco2_floor': {'FLOORED': fz, 'FLOORLESS': n - fz}})
    print(f"  z={z:>2}: LIFE {cz.get('LIFE BAND',0):>6} ({cz.get('LIFE BAND',0)/n:.5f}) modal {max(cz, key=cz.get):<11} "
          f"ECO2 FLOORED {fz:>6} | max|dI| {maxdI:.1e}")

# ---- checksum on the FC3 grid (EQS-2064 / EQS-2072) --------------------------------
def Kd_U(z): return 10.16 * ecochip.rho(z) ** 2
def T_dag(z): return 2.65535e-30 * ecochip.rho(z) ** -2
CK_GRID = [0, 0.25, 0.5, 1, 2, 3, 5, 10, 100, 500, 1026, 1089, 1100]
ck_devs = [abs(Kd_U(z) * T_dag(z) - 2.6978356e-29) for z in CK_GRID]
ck_max = max(ck_devs)
print('checksum max |dev|:', ck_max)

out['sky_mod709'] = {
 'archive': 'Gaia DR4, TAP sync via gea.esac.esa.int (tap-server), curl only, gaiadr4.ap_xp direct (the established sky-run route; modulus advanced 701 -> 709 under the lock): SELECT TOP 50000 source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE MOD(source_id, 709) = 7 AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL. Fresh pull taken 2026-12-31 for this run, AFTER the prediction was locked; CSV preserved at ~/workspace/univdyn/gaia_dr4_mod709_7.csv; pull attempts and any archive 503 queue pages preserved beside the slice (statechip/run2076_pull.json, univdyn/gaia_dr4_mod709_7_errorpage.html)',
 'query': 'SELECT TOP 50000 source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE MOD(source_id, 709) = 7 AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL',
 'slice_sha256': slice_sha, 'rows': n, 'modulus': 709, 'residue': 7,
 'pull_attempts': PULL['attempts'],
 'slice_definition': 'asserted in-run: every source_id MOD 709 = 7',
 'register_route': 'the EQS-2072 register/band path verbatim - gas_core.reg(M, rho_bar) per seat, rho_bar the seat mean density from the slice mass/radius (MS = 1.98892e30 kg, RS = 6.957e8 m, the slice constants of the MOD-run family); bands on split exactly as filed; ecochip.py and gas_core.py unmodified',
 'census_z0': census0, 'shell_proper_z0': census0.get('SHELL', 0),
 'life_z0': life0, 'life_fraction_z0': sc['life_fraction_z0'],
 'modal_band_z0': max(census0, key=census0.get),
 'seat_spans_z0': {'E': {'min': min(Es), 'max': max(Es), 'median': statistics.median(Es)},
                   'split': {'min': min(Ss), 'max': max(Ss), 'median': statistics.median(Ss)},
                   'I': {'min': min(Is), 'max': max(Is), 'median': statistics.median(Is)}},
 'eco2_floor_census_z0': {'band': [FL, CE], 'FLOORED': floor0, 'FLOORLESS': n - floor0},
 'checksum': {'identity': 'Kd_U x T-dagger = 2.6978356e-29 K', 'grid': CK_GRID,
              'max_abs_dev': ck_max,
              'read': 'Kd_U = 10.16 rho^2, T-dagger = 2.65535e-30 rho^-2 on the chip\'s own clock rho(z) - an identity by construction (10.16 x 2.65535e-30), verified numerically on this slice run\'s grid'},
 'sweep': sweep,
 'transport_parity_max_abs_dI_all_z': max_dI_all}

# ---- the slice's own pairing shuffles, seed 2076 -----------------------------------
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

rng = np.random.default_rng(2076)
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

out['pairing_shuffle_seed2076'] = {
 'seed': 2076, 'permutations': NPERM, 'rng': 'numpy.random.default_rng(2076)',
 'operation': 'radius_flame values permuted against mass_flame on the unseen slice\'s own 50,000 rows',
 'harness_validation': {'governing': val_gov, 'permutation_1': val_p1,
                        'edge_proximity_min_split_distance_to_LIFE_edges_all_permutations': min_edge},
 'harness_true_pairing': harness_true,
 'stats': shuf,
 'true_pairing_life_margin_over_shuffle_max': p2_margin,
 'life_distribution_full': [int(x) for x in life_perm],
 'floored_distribution_full': [int(x) for x in fl_perm]}

# ---- readings against the lock ------------------------------------------------------
P1 = {'term': 'LIFE fraction at z=0 inside [0.10956, 0.11518]',
      'value': sc['life_fraction_z0'], 'life_count': life0,
      'inside': 0.10956 <= sc['life_fraction_z0'] <= 0.11518}
P1['reading'] = 'STANDS' if P1['inside'] else 'BREAKS'
P2 = {'term': 'true-pairing LIFE count strictly exceeds the maximum of its own 1,000 shuffles (seed 2076)',
      'true_pairing_life': life0, 'shuffle_max': int(np.max(life_perm)),
      'shuffle_min': int(np.min(life_perm)), 'shuffle_mean': float(np.mean(life_perm)),
      'margin_over_shuffle_max': p2_margin}
P2['reading'] = 'STANDS' if p2_margin > 0 else 'BREAKS'
P3 = {'term': 'ECO2 FLOORED count at z=0 inside the MOD 701 seven-partition range [26943, 27327]',
      'value': floor0, 'inside': 26943 <= floor0 <= 27327}
P3['reading'] = 'STANDS' if P3['inside'] else 'BREAKS'
out['readings'] = {'P1': P1, 'P2': P2, 'P3': P3}
print('READINGS: P1', P1['reading'], P1['value'], '| P2', P2['reading'], 'margin', p2_margin,
      '| P3', P3['reading'], P3['value'])

# ---- frozen checks -------------------------------------------------------------------
FC = {
 'FC1_slice_definition': {'rows': n, 'all_mod_709_residue_7': bool(fc1_ok), 'pass': bool(fc1_ok)},
 'FC2_census_sums': {'z0_sum': sum(census0.values()),
                     'sweep_sums': [sum(row['census'].values()) for row in sweep],
                     'floor_sum_z0': floor0 + (n - floor0),
                     'pass': sum(census0.values()) == n and all(sum(row['census'].values()) == n for row in sweep)},
 'FC3_checksum': {'max_abs_dev': ck_max, 'pass': ck_max <= 1e-43},
 'FC4_transport_parity': {'max_abs_dI_all_z': max_dI_all, 'pass': max_dI_all <= 1e-12},
 'FC5_shuffle_harness': {'permutations': NPERM, 'seed': 2076,
                         'governing_vec_vs_loop': val_gov, 'permutation_1_vec_vs_loop': val_p1,
                         'harness_true_pairing': harness_true,
                         'edge_proximity_min': min_edge,
                         'pass': val_gov['life_vec'] == life0 and val_gov['floored_vec'] == floor0
                                 and val_p1['life_loop'] == val_p1['life_vec']
                                 and val_p1['floored_loop'] == val_p1['floored_vec']
                                 and harness_true['life'] == life0},
 'FC6_readings_issued': {'readings': {k: v['reading'] for k, v in out['readings'].items()},
                         'pass': all(v['reading'] in ('STANDS', 'BREAKS') for v in out['readings'].values())},
}
out['frozen_checks'] = FC
npass = sum(1 for v in FC.values() if v.get('pass'))
out['frozen_check_count'] = {'passed': npass, 'total': len(FC),
 'tally': 'counted by this script from the check returns, not tallied in prose'}
for k, v in FC.items(): print(k, 'PASS' if v.get('pass') else 'FAIL')
print('FROZEN CHECKS:', npass, 'of', len(FC))
json.dump(out, open(f'{H}/workspace/statechip/run2076_results.json', 'w'), indent=1)
print('WROTE statechip/run2076_results.json')
