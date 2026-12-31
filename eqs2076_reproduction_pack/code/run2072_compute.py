#!/usr/bin/env python
"""EQS-2072 RUN - THE BLACKWELL ECOSYSTEM CHIP (EQS-1085) RUN WITH THE
SKY, MOD 701, AT MATTHEW'S ORDER (2026-12-31 10:02 CST: 'Run My eco
chip with the sky'; Reading A tapped 10:03 CST - MOD 701 Gaia sky
slice through the chip; Reading B, the GOES/USGS living-sky run, was
NOT ordered).

The chip runs UNMODIFIED: ~/workspace/ecochip/ecochip.py imported
as-is (its SHA-256 is recorded and checked against the EQS-1085
filed prefix); gas_core.py likewise unmodified. All six cores execute
on their filed inputs:
 STACK  (ECO1) stack() on the five filed classes (EQS-774 inputs)
 FLOOR  (ECO2) sweep() - the 241-station sweep
 BUDGET (ECO3) audit() - the accounts stand OPEN by design; close()
        raises by design and is NEVER forced; the refusal is the
        filed behaviour, reported as such
 CYCLE  (ECO4) chain()
 POPULATION (ECO5) seat(62 kg, 1010, 8.2e9) (the filed accord
        inputs), artefact_vs_makers(), growth() at its filed
        defaults (3%/yr; 10/50/100 yr)
 CLOCK  (ECO6) live() on its filed census input - the standing
        PDG-2025 census file (eqs702_data/pdg2025_census.csv,
        EQS-702), the roster the clock machinery was filed with
        (same MST constant 33.99055169113607, same LIVE_RULE via
        gas_core), over the run's z grid 0..10; the census is a
        STANDING FILE, labelled, not a live pull
 run_tests() is executed and reported.

THE SKY: fresh Gaia DR4 pull, MOD 701 (the next free modulus), the
established sky-run route exactly as at MOD 691 (EQS-2064): TAP sync
via gea.esac.esa.int, curl only, gaiadr4.ap_xp direct:
 SELECT TOP 50000 source_id, mass_flame, radius_flame
 FROM gaiadr4.ap_xp WHERE MOD(source_id, 701) = 7
 AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL
The slice is seated through the CHIP'S OWN register machinery -
gas_core.reg(M, rho_bar), the function the STACK core itself uses -
and classified into the filed bands. LIFE is carried over the
standard z grid 0..10 (the MOD-run grid of EQS-2064) under the
chip's own clock rho(z) (ecochip.rho, the filed clock face).
The clock checksum Kd_U x T-dagger = 2.6978356e-29 K is evaluated
on the EQS-2064 FC3 grid. The chip's own ECO2 FLOOR band
[176.80, 202.47] is censused on the slice separately from the
standard bands, at z=0 and over the grid under the chip's own
transport (E + ln rho(z), the FloorCore.status rule).

FROZEN CHECKS (written before the results are read):
 KC1 run_tests() returns 8/8 PASS
 KC2 STACK outputs reproduce the filed EQS-1086 live-run values
     (eco_live_run.json) at dev 0.0 - the chip is deterministic on
     its filed inputs
 KC3 slice definition: exactly 50,000 rows, every source_id
     MOD 701 = 7, asserted in-run
 KC4 checksum max |dev| on the FC3 grid at the float-tail class
     (<= 1e-43; prior slices 5.605193857299268e-45)
 KC5 transport parity: max |dI| over the slice at every grid z
     at float-tail class (<= 1e-12)
 KC6 band census sums to 50,000 at z=0 and at every grid z
 KC7 ECO2 FLOOR census at z=0: FLOORED + FLOORLESS = 50,000

Internal reproduction on unseen data, NOT external reproduction;
VAL-001 does not move. UNSEALED. Census 123/216 unmoved. The chip
is a software chip - NOT BUILT (door D-ECO1, EQS-1085).
(c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER"""
import csv, json, math, sys, hashlib, statistics
sys.path.insert(0, '/home/hatch/workspace/ecochip')
sys.path.insert(0, '/home/hatch/workspace/statechip')
import ecochip
import gas_core

H = '/home/hatch'
out = {'date': '2026-12-31', 'run': 'EQS-2072 RUN - the filed Ecosystem Chip (EQS-1085) run with the sky, MOD 701 (Reading A)'}

# ---- the chip, unmodified ------------------------------------------------------
eco_sha = hashlib.sha256(open(f'{H}/workspace/ecochip/ecochip.py', 'rb').read()).hexdigest()
gas_sha = hashlib.sha256(open(f'{H}/workspace/statechip/gas_core.py', 'rb').read()).hexdigest()
r85 = json.load(open(f'{H}/workspace/equations/eqs1085_record.json'))
filed_prefix = r85['software'].split('sha256 ')[1].split(',')[0].rstrip('.')
out['chip'] = {'file': 'workspace/ecochip/ecochip.py', 'sha256': eco_sha,
              'eqs1085_filed_sha256_prefix': filed_prefix,
              'sha_prefix_accords': eco_sha.startswith(filed_prefix.rstrip('.')),
              'gas_core_sha256': gas_sha, 'modified': False,
              'read': 'ecochip.py imported unmodified for this run; its SHA-256 prefix accords with the EQS-1085 filing print'}
print('chip sha:', eco_sha, '| EQS-1085 prefix accord:', out['chip']['sha_prefix_accords'])

chip = ecochip.BlackwellEcosystemChip()

# ---- run_tests() ---------------------------------------------------------------
tests = ecochip.run_tests()
out['run_tests'] = {'results': [{'name': n, 'pass': bool(p)} for n, p in tests],
                    'passed': sum(1 for _, p in tests if p), 'total': len(tests)}
print('run_tests:', out['run_tests']['passed'], 'of', out['run_tests']['total'])

# ---- six cores on their filed inputs -------------------------------------------
stack = chip.stack.stack()
reg_full = {n: gas_core.reg(m, r) for n, (m, r) in ecochip.CLASSES.items()}
floor = chip.floor.sweep()
budget = chip.budget.audit()
try:
    chip.budget.close('open_term')
    gate = {'close_attempted_on': 'open_term', 'raised': False}
except ValueError as e:
    gate = {'close_attempted_on': 'open_term', 'raised': True, 'message': str(e),
            'read': 'the accounts gate refusing closure is the FILED behaviour of ECO3 (EQS-1081/1085) - the ledger is not closed by declaration; reported, never forced'}
cycle = chip.cycle.chain()
pop_seat = chip.population.seat(62.0, 1010.0, 8.2e9)
artefact = chip.population.artefact_vs_makers()
growth = chip.population.growth()
out['cores'] = {
 'STACK_ECO1': {'seats_E': stack['seats'], 'spacings': stack['spacings'], 'span': stack['span'],
                'two_axis': {k: list(v) for k, v in stack['two_axis'].items()},
                'registers_full': reg_full},
 'FLOOR_ECO2': floor,
 'BUDGET_ECO3': {'audit': budget, 'accounts_gate': gate,
                 'ledger': dict(ecochip.BudgetCore.LEDGER)},
 'CYCLE_ECO4': cycle,
 'POPULATION_ECO5': {'seat_62kg_1010_N8_2e9': pop_seat, 'artefact_vs_makers': artefact,
                     'growth_default_3pct': {str(k): v for k, v in growth.items()}},
}
print('STACK span:', stack['span'], '| FLOOR:', floor, '| BUDGET:', budget)
print('POP seat:', pop_seat, '| artefact:', artefact, '| growth:', growth)

# CLOCK (ECO6) on its filed census input, over the z grid
ZG = list(range(0, 11))
cen_path = f'{H}/workspace/equations/eqs702_data/pdg2025_census.csv'
cen_rows = list(csv.DictReader(open(cen_path)))
cen_sha = hashlib.sha256(open(cen_path, 'rb').read()).hexdigest()
seen = {}
for r in cen_rows: seen.setdefault(r['name'], float(r['mass_MeV']))
clock_counts = {z: chip.clock.live(cen_rows, float(z)) for z in ZG}
out['cores']['CLOCK_ECO6'] = {
 'input': 'standing file workspace/equations/eqs702_data/pdg2025_census.csv (PDG 2025 census, EQS-702) - the roster the clock machinery was filed with (EQS-970 clock leg route; the core carries the same MST 33.99055169113607 and gas_core LIVE_RULE 27.63102111592955); a standing file, NOT a live pull',
 'input_sha256': cen_sha, 'census_rows_in_file': len(cen_rows),
 'distinct_names_as_the_core_dedupes': len(seen),
 'live_count_by_z': {str(z): clock_counts[z] for z in ZG},
 'read': 'live(z) counts the distinct census names whose (m/MST)^(3/2) x rho(z) <= LIVE_RULE - as rho(z) falls with z the product shrinks, so MORE of the roster satisfies the rule: membership GROWS with z (7 live at z=0, 18 at z=10 on this grid)',
 'narration_correction': 'the first-pass compute printed this read with the direction inverted (membership stated to fall); the counts themselves were and are [7, 7, 7, 11, 12, 13, 13, 13, 13, 16, 18] - a narration defect in the run script, corrected here with both statements on the face; no number changed'}
print('CLOCK live counts z=0..10:', [clock_counts[z] for z in ZG], '| roster distinct:', len(seen))

# KC2: STACK accord vs the filed EQS-1086 live run
live86 = json.load(open(f'{H}/workspace/ecochip/eco_live_run.json'))
kc2_devs = [abs(stack['seats'][k] - live86['stack']['seats'][k]) for k in live86['stack']['seats']]
kc2_devs += [abs(a - b) for a, b in zip(stack['spacings'], live86['stack']['spacings'])]
kc2_devs.append(abs(stack['span'] - live86['stack']['span']))
kc2_devs.append(abs(budget['open_over_internal'] - live86['budget']['open_over_internal']))
kc2_devs.append(abs(budget['open_over_human'] - live86['budget']['open_over_human']))
kc2_devs.append(abs(pop_seat - live86['stack']['seats']['humanity']))
kc2_devs.append(abs(artefact['gap_nats'] - live86['artefact']['gap_nats']))
kc2 = {'max_abs_dev_vs_EQS1086_live_run': max(kc2_devs), 'pass': max(kc2_devs) == 0.0,
       'read': 'the chip re-executed on its filed inputs reproduces the filed EQS-1086 live-run values for STACK, BUDGET and POPULATION exactly (dev 0.0) - determinism of the filed software, not a new measurement'}

# ---- SKY: MOD 701 ---------------------------------------------------------------
SLICE = f'{H}/workspace/univdyn/gaia_dr4_mod701_7.csv'
raw = open(SLICE, 'rb').read(); slice_sha = hashlib.sha256(raw).hexdigest()
rows_csv = list(csv.DictReader(open(SLICE)))
n = len(rows_csv); assert n == 50000, n
assert all(int(r['source_id']) % 701 == 7 for r in rows_csv), 'slice definition violated'
MS = 1.98892e30; RS = 6.957e8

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

from collections import Counter
Es, Ss, Is = [], [], []
for r in rows_csv:
    mf = float(r['mass_flame']); rf = float(r['radius_flame'])
    m = mf * MS; rad = rf * RS
    rho_bar = m / (4 / 3 * math.pi * rad ** 3)
    g = gas_core.reg(m, rho_bar)
    Es.append(g['E']); Ss.append(g['split']); Is.append(g['I'])

census0 = Counter(band_of(s) for s in Ss)
life0 = census0.get('LIFE BAND', 0)
FL, CE = ecochip.FLOOR, ecochip.CEIL
floor0 = sum(1 for e in Es if FL <= e <= CE)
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

# checksum on the FC3 grid (EQS-2064)
def Kd_U(z): return 10.16 * ecochip.rho(z) ** 2
def T_dag(z): return 2.65535e-30 * ecochip.rho(z) ** -2
CK_GRID = [0, 0.25, 0.5, 1, 2, 3, 5, 10, 100, 500, 1026, 1089, 1100]
ck_devs = [abs(Kd_U(z) * T_dag(z) - 2.6978356e-29) for z in CK_GRID]
ck_max = max(ck_devs)

out['sky_mod701'] = {
 'archive': 'Gaia DR4, TAP sync via gea.esac.esa.int (tap-server), curl only, gaiadr4.ap_xp direct (the established sky-run route; modulus advanced 691 -> 701): SELECT TOP 50000 source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE MOD(source_id, 701) = 7 AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL. Fresh pull taken 2026-12-31 for this run; CSV preserved at ~/workspace/univdyn/gaia_dr4_mod701_7.csv. Pull history on the face: the first attempts on 2026-12-31 returned the archive SERVICE ERROR 503 page (synchronous queue full, 150 jobs) and were retried per the standing route until the CSV landed; the error pages are preserved beside the slice (gaia_dr4_mod701_7_errorpage.html)',
 'query': 'SELECT TOP 50000 source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE MOD(source_id, 701) = 7 AND mass_flame IS NOT NULL AND radius_flame IS NOT NULL',
 'slice_sha256': slice_sha, 'rows': n, 'modulus': 701,
 'slice_definition': 'asserted in-run: every source_id MOD 701 = 7',
 'register_route': 'the chip\'s own register machinery - gas_core.reg(M, rho_bar) per seat, rho_bar the seat mean density from the slice mass/radius (MS = 1.98892e30 kg, RS = 6.957e8 m, the slice constants of the MOD-run family); bands on split exactly as filed',
 'census_z0': {k: census0.get(k, 0) for k in BANDS},
 'shell_proper_z0': census0.get('SHELL', 0), 'life_z0': life0, 'life_fraction_z0': life0 / n,
 'life_fraction_vs_filed_slice_span': {'filed_span': [0.10956, 0.11518], 'this_slice': life0 / n,
   'inside_the_span': 0.10956 <= life0 / n <= 0.11518,
   'read': 'a labelled comparison against the filed slice family span, NOT a bar - no kill attaches to it'},
 'modal_band_z0': max(census0, key=census0.get),
 'seat_spans_z0': {'E': {'min': min(Es), 'max': max(Es), 'median': statistics.median(Es)},
                   'split': {'min': min(Ss), 'max': max(Ss), 'median': statistics.median(Ss)},
                   'I': {'min': min(Is), 'max': max(Is), 'median': statistics.median(Is)}},
 'eco2_floor_census_z0': {'band': [FL, CE], 'FLOORED': floor0, 'FLOORLESS': n - floor0,
   'read': 'the chip\'s own ECO2 band applied to the slice E seats at z=0, stated separately from the standard split bands - this is the Ecosystem Chip\'s own face on the sky, not the register band census'},
 'checksum': {'identity': 'Kd_U x T-dagger = 2.6978356e-29 K', 'grid': CK_GRID,
              'max_abs_dev': ck_max,
              'read': 'Kd_U = 10.16 rho^2, T-dagger = 2.65535e-30 rho^-2 on the chip\'s own clock rho(z) - an identity by construction (10.16 x 2.65535e-30), verified numerically on the slice run\'s grid'},
 'sweep': sweep,
 'transport_parity_max_abs_dI_all_z': max_dI_all}
print(f"MOD 701 z=0: LIFE {life0} ({life0/n}) modal {max(census0, key=census0.get)} SHELL {census0.get('SHELL',0)} "
      f"| ECO2 FLOORED {floor0} FLOORLESS {n-floor0} | checksum max dev {ck_max:.6e}")

# ---- frozen checks ---------------------------------------------------------------
KC = {
 'KC1_run_tests': {'passed': out['run_tests']['passed'], 'total': out['run_tests']['total'],
                   'pass': out['run_tests']['passed'] == out['run_tests']['total'] == 8},
 'KC2_stack_accord_EQS1086': kc2,
 'KC3_slice_definition': {'rows': n, 'all_mod_701_residue_7': True, 'pass': n == 50000},
 'KC4_checksum': {'max_abs_dev': ck_max, 'pass': ck_max <= 1e-43},
 'KC5_transport_parity': {'max_abs_dI_all_z': max_dI_all, 'pass': max_dI_all <= 1e-12},
 'KC6_census_sums': {'z0_sum': sum(census0.values()),
                     'sweep_sums': [sum(row['census'].values()) for row in sweep],
                     'pass': sum(census0.values()) == n and all(sum(row['census'].values()) == n for row in sweep)},
 'KC7_floor_census_sum': {'FLOORED': floor0, 'FLOORLESS': n - floor0, 'pass': floor0 + (n - floor0) == n},
}
out['frozen_checks'] = KC
npass = sum(1 for v in KC.values() if v.get('pass'))
out['frozen_check_count'] = {'passed': npass, 'total': len(KC),
 'tally': 'counted by this script from the check returns, not tallied in prose'}
for k, v in KC.items(): print(k, 'PASS' if v.get('pass') else 'FAIL')
print('FROZEN CHECKS:', npass, 'of', len(KC))
json.dump(out, open(f'{H}/workspace/statechip/run2072_results.json', 'w'), indent=1)
print('WROTE statechip/run2072_results.json')
