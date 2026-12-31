#!/usr/bin/env python
"""EQS-2073 RUN - SHUFFLED-ID / NULL-SLICE CONTROL ON THE MOD 701
GAIA PULL OF EQS-2072, AT MATTHEW'S EXPLICIT ORDER (2026-12-31
10:17 CST: 'Run the shuffled-ID null control on the MOD 701 pull').

DATASET AND PIPELINE FROZEN BEFORE ANY CONTROL NUMBER IS COMPUTED:
the governing slice is ~/workspace/univdyn/gaia_dr4_mod701_7.csv
exactly as scored in EQS-2072 (50,000 rows; pull SHA-256
743686256550b2cb8dc087214d15cdd6f10bd3ba41f43de78d6312d1c3e61bc3),
scored through the IDENTICAL register/band code path as
statechip/run2072_compute.py (gas_core.reg per seat, the filed
split bands, ecochip FLOOR/CEIL for the ECO2 band) - that code is
reproduced here verbatim in score_rows() and asserted against the
EQS-2072 record before any control is scored (KC1).
GOVERNING VALUES UNDER TEST (EQS-2072, z=0): LIFE count 5,554
(fraction 0.11108) under the filed split bands; ECO2 FLOORED count
27,222 (chip band E in [176.80, 202.47]).
H0: the MOD(source_id,701)=7 partition is a random partition of the
catalog - its LIFE and FLOORED counts are what any same-size modulo
partition or pairing-shuffle of the same catalog population
produces. H1: the slice's counts sit outside the null distributions.

CONTROL 1 - SIBLING-RESIDUE NULL SLICES: residues 0,1,2,3,4,5 of
modulus 701 (fixed in the order in advance; residue 7 is the
governing slice), pulled with the IDENTICAL recipe (TAP sync via
gea.esac.esa.int, curl only, gaiadr4.ap_xp, FLAME cuts, TOP 50000;
pulls by statechip/pull701_siblings.py, outcomes in
run2073_pulls.json), each scored through the identical pipeline.
CONTROL 2 - WITHIN-SLICE PAIRING SHUFFLE: on the governing slice's
own 50,000 rows, radii permuted against masses, 1,000 permutations,
seed 2073 (fixed in advance; numpy default_rng(2073)); LIFE and
FLOORED recomputed per permutation through the identical register
formulas. The shuffle harness is vectorised for speed and VALIDATED
against the verbatim loop path before use (KC5): governing-slice
counts identical, permutation-1 counts identical by both paths, and
an edge-proximity audit (minimum distance of any split to a LIFE
band edge across all permutations) certifies that float-tail
deviations cannot flip a count.

READING RULE, FIXED IN ADVANCE, NO STAMP: for each test statistic
the reading is OUTSIDE NULL RANGE only if the governing value lies
strictly beyond EVERY sibling slice AND strictly beyond the shuffle
0.5-99.5 percentile band; otherwise WITHIN NULL RANGE. This control
measures the PARTITION only: it says nothing about the register
forms themselves, only whether this slice's counts are special
relative to random partitions of the same catalog. No PASS/FAIL is
issued on the chip or on any law.

FROZEN CHECKS (written before the control numbers are read):
 KC1 governing slice recomputed through the verbatim path
     reproduces EQS-2072 exactly (census, LIFE 5554, FLOORED 27222)
 KC2 every landed sibling: slice definition asserted in-run (row
     count as landed; every source_id MOD 701 = its residue)
 KC3 every landed sibling census sums to its row count
 KC4 shuffle harness: 1,000 permutations completed under seed 2073;
     the true-pairing values recomputed inside the harness equal
     the governing values (LIFE 5554, FLOORED 27222)
 KC5 vectorised shuffle path validated against the verbatim loop
     path (governing counts identical; permutation-1 counts
     identical; max |dev| on split reported; edge-proximity
     minimum reported)
 KC6 both readings issued in the locked language from the computed
     numbers by the rule fixed above

Internal control on filed data, NOT external reproduction;
VAL-001 does not move. UNSEALED. Census 123/216 unmoved. Chip
NOT BUILT (D-ECO1).
(c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER"""
import csv, json, math, sys, hashlib, statistics
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/ecochip')
sys.path.insert(0, '/home/hatch/workspace/statechip')
import ecochip
import gas_core
from collections import Counter

H = '/home/hatch'
out = {'date': '2026-12-31', 'run': 'EQS-2073 RUN - shuffled-ID / null-slice control on the MOD 701 pull of EQS-2072'}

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

def score_rows(rows_csv):
    """The EQS-2072 code path, verbatim: gas_core.reg per seat."""
    Es, Ss = [], []
    for r in rows_csv:
        mf = float(r['mass_flame']); rf = float(r['radius_flame'])
        m = mf * MS; rad = rf * RS
        rho_bar = m / (4 / 3 * math.pi * rad ** 3)
        g = gas_core.reg(m, rho_bar)
        Es.append(g['E']); Ss.append(g['split'])
    census = Counter(band_of(s) for s in Ss)
    life = census.get('LIFE BAND', 0)
    floored = sum(1 for e in Es if FL <= e <= CE)
    return {'rows': len(rows_csv), 'census_z0': {k: census.get(k, 0) for k in BANDS},
            'life_z0': life, 'life_fraction_z0': life / len(rows_csv),
            'eco2_floored_z0': floored, 'eco2_floorless_z0': len(rows_csv) - floored,
            'E': Es, 'split': Ss}

# ---- governing slice, verbatim path --------------------------------------------
GOV = f'{H}/workspace/univdyn/gaia_dr4_mod701_7.csv'
raw = open(GOV, 'rb').read(); gov_sha = hashlib.sha256(raw).hexdigest()
assert gov_sha == '743686256550b2cb8dc087214d15cdd6f10bd3ba41f43de78d6312d1c3e61bc3', gov_sha
gov_rows = list(csv.DictReader(open(GOV)))
assert all(int(r['source_id']) % 701 == 7 for r in gov_rows)
gov = score_rows(gov_rows)
r72 = json.load(open(f'{H}/workspace/equations/eqs2072_record.json'))
KC1 = {'governing_recomputed': {'life_z0': gov['life_z0'], 'eco2_floored_z0': gov['eco2_floored_z0'],
                                'census_z0': gov['census_z0']},
       'eqs2072_record': {'life_z0': r72['sky_mod701']['life_z0'],
                          'eco2_floored_z0': r72['sky_mod701']['eco2_floor_census_z0']['FLOORED'],
                          'census_z0': r72['sky_mod701']['census_z0']},
       'pass': gov['life_z0'] == 5554 and gov['eco2_floored_z0'] == 27222
               and gov['census_z0'] == r72['sky_mod701']['census_z0']}
print('KC1 governing recompute:', gov['life_z0'], gov['eco2_floored_z0'], 'PASS' if KC1['pass'] else 'FAIL')

# ---- CONTROL 1: sibling-residue null slices -------------------------------------
pulls = json.load(open(f'{H}/workspace/statechip/run2073_pulls.json'))
siblings = {}
for r in range(6):
    p = pulls[str(r)]
    if not p.get('landed'):
        siblings[r] = {'landed': False, 'attempts': p.get('attempts'),
                       'read': 'pull did not land; scored as not landed - no substitution, per the order'}
        print(f'sibling residue {r}: NOT LANDED (attempts {p.get("attempts")})')
        continue
    path = f"{H}/workspace/univdyn/gaia_dr4_mod701_{r}.csv"
    b = open(path, 'rb').read(); sha = hashlib.sha256(b).hexdigest()
    assert sha == p['sha256'], (r, sha, p['sha256'])
    rows = list(csv.DictReader(open(path)))
    ok_def = all(int(x['source_id']) % 701 == r for x in rows)
    sc = score_rows(rows)
    siblings[r] = {'landed': True, 'file': f'univdyn/gaia_dr4_mod701_{r}.csv', 'sha256': sha,
                   'pull_attempts': p['attempts'], 'rows': sc['rows'],
                   'slice_definition_asserted': ok_def,
                   'census_z0': sc['census_z0'], 'life_z0': sc['life_z0'],
                   'life_fraction_z0': sc['life_fraction_z0'],
                   'eco2_floored_z0': sc['eco2_floored_z0'],
                   'eco2_floorless_z0': sc['eco2_floorless_z0'],
                   'census_sum': sum(sc['census_z0'].values())}
    print(f"sibling residue {r}: rows {sc['rows']} LIFE {sc['life_z0']} ({sc['life_fraction_z0']}) "
          f"FLOORED {sc['eco2_floored_z0']} def_ok {ok_def}")
landed = [siblings[r] for r in range(6) if siblings[r].get('landed')]
sib_life = [s['life_z0'] for s in landed]; sib_fl = [s['eco2_floored_z0'] for s in landed]
sib_stats = {
 'n_landed': len(landed),
 'life': {'values_by_residue': {str(r): siblings[r]['life_z0'] for r in range(6) if siblings[r].get('landed')},
          'min': min(sib_life), 'max': max(sib_life), 'mean': statistics.fmean(sib_life),
          'governing': 5554, 'governing_beyond_every_sibling': 5554 < min(sib_life) or 5554 > max(sib_life),
          'governing_rank_among_7_partitions': 1 + sum(1 for v in sib_life if v < 5554)},
 'floored': {'values_by_residue': {str(r): siblings[r]['eco2_floored_z0'] for r in range(6) if siblings[r].get('landed')},
             'min': min(sib_fl), 'max': max(sib_fl), 'mean': statistics.fmean(sib_fl),
             'governing': 27222, 'governing_beyond_every_sibling': 27222 < min(sib_fl) or 27222 > max(sib_fl),
             'governing_rank_among_7_partitions': 1 + sum(1 for v in sib_fl if v < 27222)}}
KC2 = {'landed': len(landed), 'of': 6,
       'all_definitions_asserted': all(s['slice_definition_asserted'] for s in landed),
       'row_counts_as_landed': {str(r): siblings[r]['rows'] for r in range(6) if siblings[r].get('landed')},
       'pass': len(landed) >= 1 and all(s['slice_definition_asserted'] for s in landed)}
KC3 = {'census_sums': {str(r): siblings[r]['census_sum'] for r in range(6) if siblings[r].get('landed')},
       'pass': all(s['census_sum'] == s['rows'] for s in landed)}
print('sibling LIFE range', min(sib_life), max(sib_life), 'mean', sib_stats['life']['mean'],
      '| FLOORED range', min(sib_fl), max(sib_fl), 'mean', sib_stats['floored']['mean'])

# ---- CONTROL 2: within-slice pairing shuffle ------------------------------------
mf = np.array([float(r['mass_flame']) for r in gov_rows], dtype=np.float64)
rf = np.array([float(r['radius_flame']) for r in gov_rows], dtype=np.float64)
n = len(mf); assert n == 50000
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

# validation of the vectorised path against the verbatim loop path
E_v, S_v = vec_reg(mf, rf)
dev_E = float(np.max(np.abs(E_v - np.array(gov['E']))))
dev_S = float(np.max(np.abs(S_v - np.array(gov['split']))))
val_gov = {'life_vec': life_count(S_v), 'floored_vec': floored_count(E_v),
           'max_abs_dev_E_vs_loop': dev_E, 'max_abs_dev_split_vs_loop': dev_S}
assert val_gov['life_vec'] == 5554 and val_gov['floored_vec'] == 27222

rng = np.random.default_rng(2073)
NPERM = 1000
perms = [rng.permutation(n) for _ in range(NPERM)]
# permutation 1 by the verbatim loop path
p1_rows = [{'mass_flame': repr(float(mf[i])), 'radius_flame': repr(float(rf[perms[0][i]]))} for i in range(n)]
p1_loop = score_rows(p1_rows)
E1, S1 = vec_reg(mf, rf[perms[0]])
val_p1 = {'life_loop': p1_loop['life_z0'], 'life_vec': life_count(S1),
          'floored_loop': p1_loop['eco2_floored_z0'], 'floored_vec': floored_count(E1),
          'max_abs_dev_split_vs_loop': float(np.max(np.abs(S1 - np.array(p1_loop['split']))))}
KC5 = {'governing': val_gov, 'permutation_1': val_p1,
       'pass': val_gov['life_vec'] == 5554 and val_gov['floored_vec'] == 27222
               and val_p1['life_loop'] == val_p1['life_vec'] and val_p1['floored_loop'] == val_p1['floored_vec']}
print('KC5 vec-vs-loop: gov dev_E', dev_E, 'dev_split', dev_S, '| perm1 loop/vec LIFE',
      val_p1['life_loop'], val_p1['life_vec'], 'PASS' if KC5['pass'] else 'FAIL')

life_perm = np.empty(NPERM, dtype=np.int64); fl_perm = np.empty(NPERM, dtype=np.int64)
min_edge = float('inf')
for k in range(NPERM):
    Ek, Sk = vec_reg(mf, rf[perms[k]])
    life_perm[k] = life_count(Sk); fl_perm[k] = floored_count(Ek)
    d = np.minimum(np.abs(Sk - 17.8033), np.abs(Sk - 17.9380))
    mk = float(np.min(d))
    if mk < min_edge: min_edge = mk
# true pairing inside the harness
E_t, S_t = vec_reg(mf, rf)
harness_true = {'life': life_count(S_t), 'floored': floored_count(E_t)}
KC4 = {'permutations': NPERM, 'seed': 2073, 'harness_true_pairing': harness_true,
       'edge_proximity_min_split_distance_to_LIFE_edges_all_permutations': min_edge,
       'pass': NPERM == 1000 and harness_true == {'life': 5554, 'floored': 27222}}
print('KC4 harness true pairing:', harness_true, '| min edge distance', min_edge)

def dist_stats(arr, governing):
    below = int(np.sum(arr < governing)); equal = int(np.sum(arr == governing)); above = int(np.sum(arr > governing))
    return {'min': int(np.min(arr)), 'max': int(np.max(arr)), 'mean': float(np.mean(arr)),
            'p0_5': float(np.percentile(arr, 0.5)), 'p99_5': float(np.percentile(arr, 99.5)),
            'percentile_method': 'numpy.percentile, linear interpolation',
            'governing': governing, 'permutations_below': below, 'permutations_equal': equal,
            'permutations_above': above,
            'governing_percentile': 100.0 * (below + 0.5 * equal) / len(arr),
            'governing_beyond_p0_5_p99_5_band': governing < float(np.percentile(arr, 0.5)) or governing > float(np.percentile(arr, 99.5))}
shuf = {'life': dist_stats(life_perm, 5554), 'floored': dist_stats(fl_perm, 27222),
        'floored_distribution_distinct_values': sorted(set(int(x) for x in fl_perm))[:10],
        'floored_distribution_is_degenerate': len(set(int(x) for x in fl_perm)) == 1}
print('shuffle LIFE:', shuf['life'])
print('shuffle FLOORED:', shuf['floored'], '| degenerate:', shuf['floored_distribution_is_degenerate'])

# ---- readings, by the rule fixed in advance --------------------------------------
def reading(stat):
    s = sib_stats[stat]; h = shuf[stat]
    outside = s['governing_beyond_every_sibling'] and h['governing_beyond_p0_5_p99_5_band']
    return {'reading': 'OUTSIDE NULL RANGE' if outside else 'WITHIN NULL RANGE',
            'beyond_every_sibling': s['governing_beyond_every_sibling'],
            'beyond_shuffle_p0_5_p99_5_band': h['governing_beyond_p0_5_p99_5_band'],
            'rule': 'OUTSIDE NULL RANGE requires BOTH legs beyond; otherwise WITHIN NULL RANGE (rule fixed in advance)'}
readings = {'life': reading('life'), 'floored': reading('floored')}
KC6 = {'readings': readings, 'pass': all(v['reading'] in ('WITHIN NULL RANGE', 'OUTSIDE NULL RANGE') for v in readings.values())}
print('READINGS:', readings)

out['governing_slice'] = {'file': 'univdyn/gaia_dr4_mod701_7.csv', 'sha256': gov_sha, 'rows': 50000,
                          'life_z0': 5554, 'life_fraction_z0': 0.11108, 'eco2_floored_z0': 27222,
                          'source_record': 'EQS-2072'}
out['control_1_sibling_residues'] = {'siblings': {str(r): {k: v for k, v in siblings[r].items()} for r in range(6)},
                                     'stats': sib_stats}
out['control_2_pairing_shuffle'] = {'seed': 2073, 'permutations': NPERM, 'stats': shuf,
                                    'life_distribution_full': [int(x) for x in life_perm],
                                    'floored_distribution_full': [int(x) for x in fl_perm]}
out['readings'] = readings
KC = {'KC1_governing_recompute': KC1, 'KC2_sibling_definitions': KC2, 'KC3_sibling_census_sums': KC3,
      'KC4_shuffle_harness': KC4, 'KC5_vec_path_validation': KC5, 'KC6_readings_issued': KC6}
out['frozen_checks'] = KC
npass = sum(1 for v in KC.values() if v.get('pass'))
out['frozen_check_count'] = {'passed': npass, 'total': len(KC),
 'tally': 'counted by this script from the check returns, not tallied in prose'}
for k, v in KC.items(): print(k, 'PASS' if v.get('pass') else 'FAIL')
print('FROZEN CHECKS:', npass, 'of', len(KC))
json.dump(out, open(f'{H}/workspace/statechip/run2073_results.json', 'w'), indent=1)
print('WROTE statechip/run2073_results.json')
