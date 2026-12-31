# THE BLACKWELL ECOSYSTEM CHIP - (c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER
# Software implementation of EQ-ECO1..ECO6 + ECO-U1 (EQS-1081).
# Six cores: STACK / FLOOR / BUDGET / CYCLE / POPULATION / CLOCK.
# Identity verification baked in. Author: C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER.
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/workspace/statechip'))
import gas_core

DESIGN_AUTHORITY = 'C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER'
FLOOR = 176.80; CEIL = 202.47
CLASSES = {  # filed canon classes (EQS-774 inputs)
    'geosphere': (5.972e24, 5514.0), 'ocean': (1.4e21, 1025.0),
    'atmosphere': (5.15e18, 1.225), 'technosphere': (1.1e15, 2000.0),
    'humanity': (8.2e9 * 62.0, 1010.0)}

def rho(z): return (0.315 * (1 + z) ** 3 + 0.685) ** -0.25

class StackCore:  # ECO1
    def stack(self):
        out = {n: gas_core.reg(m, r) for n, (m, r) in CLASSES.items()}
        names = list(CLASSES); sp = [out[names[i]]['E'] - out[names[i + 1]]['E'] for i in range(4)]
        return {'seats': {n: out[n]['E'] for n in names}, 'spacings': sp,
                'span': out['geosphere']['E'] - out['humanity']['E'],
                'two_axis': {n: ('IN SHELL' if 17.7192 <= out[n]['split'] <= 18.672 else 'OTHER', 'FLOORED' if FLOOR <= out[n]['E'] <= CEIL else 'EMPTY BAND') for n in names}}

class FloorCore:  # ECO2
    def status(self, name, z):
        M, r = CLASSES[name]; E = gas_core.reg(M, r)['E'] + math.log(rho(z))
        return 'FLOORED' if FLOOR <= E <= CEIL else 'FLOORLESS'
    def sweep(self, stations=241):
        host = all(self.status('geosphere', 1100.0 * (i / (stations - 1)) ** 3) == 'FLOORED' for i in range(stations))
        rungs = all(self.status(n, 1100.0 * (i / (stations - 1)) ** 3) == 'FLOORLESS'
                    for n in ['ocean', 'atmosphere', 'technosphere', 'humanity'] for i in range(stations))
        return {'host_floored_all_epochs': host, 'rungs_floorless_all_epochs': rungs}

class BudgetCore:  # ECO3 + the accounts gate
    LEDGER = {'intercepted_W': 1.73429533468971e17, 'absorbed_W': 1.232e17, 'reflected_W': 5.1009e16,
              'emitted_W': 1.2247e17, 'internal_W': 4.7e13, 'human_W': 1.966e13, 'open_term_W': 4.591e14}
    def close(self, account):
        raise ValueError('account %s stands OPEN/UNRESOLVED - an ecosystem ledger is not closed by declaration' % account)
    def audit(self):
        return {'open_over_internal': self.LEDGER['open_term_W'] / self.LEDGER['internal_W'],
                'open_over_human': self.LEDGER['open_term_W'] / self.LEDGER['human_W'],
                'two_lights': 'EMITTED' if self.LEDGER['emitted_W'] > self.LEDGER['reflected_W'] else 'REFLECTED'}

class CycleCore:  # ECO4
    OPEN = {'interior_direct': 'UNRESOLVED - direct in-place measurement, no instrument reads the deep interior'}
    def chain(self):
        return {'interior_priced_log10_Xi': 79.49, 'interior_direct': self.OPEN['interior_direct'],
                'spheres_from_interior_output': ['atmosphere', 'ocean'], 'species_from_spheres': 'humanity'}

class PopulationCore:  # ECO5
    def seat(self, person_M, person_rho, N):
        return gas_core.reg(person_M, person_rho)['E'] + 1.5 * math.log(N)
    def artefact_vs_makers(self):
        s = StackCore().stack()['seats']
        return {'gap_nats': s['technosphere'] - s['humanity'], 'artefact_above_makers': s['technosphere'] > s['humanity']}
    def growth(self, rate_per_yr=0.03, years=(10, 50, 100)):
        s0 = StackCore().stack()['seats']['technosphere']
        return {y: s0 + 1.5 * rate_per_yr * y for y in years}

class ClockCore:  # ECO6 - raw-distinct basis (filed roster stands beside, labelled)
    def live(self, census_rows, z):
        seen = {}
        for r in census_rows: seen.setdefault(r['name'], float(r['mass_MeV']))
        MST = 33.99055169113607
        return sum(1 for m in seen.values() if (m / MST) ** 1.5 * rho(z) <= gas_core.LIVE_RULE)

class BlackwellEcosystemChip:
    def __init__(self):
        self.stack = StackCore(); self.floor = FloorCore(); self.budget = BudgetCore()
        self.cycle = CycleCore(); self.population = PopulationCore(); self.clock = ClockCore()

def run_tests():
    c = BlackwellEcosystemChip(); ok = []
    s = c.stack.stack()
    ok.append(('stack seats accord', abs(s['seats']['geosphere'] - 183.4003) < 5e-5 and abs(s['seats']['humanity'] - 138.2584) < 5e-5))
    ok.append(('span 45.1419', abs(s['span'] - 45.1419) < 1e-3))
    ok.append(('two-axis: humanity shell/empty', s['two_axis']['humanity'] == ('IN SHELL', 'EMPTY BAND')))
    f = c.floor.sweep(); ok.append(('floor rule 241 stations', f['host_floored_all_epochs'] and f['rungs_floorless_all_epochs']))
    b = c.budget.audit(); ok.append(('budget ratios + EMITTED', abs(b['open_over_internal'] - 9.7681) < 1e-3 and b['two_lights'] == 'EMITTED'))
    try:
        c.budget.close('open_term'); ok.append(('accounts gate refuses', False))
    except ValueError: ok.append(('accounts gate refuses', True))
    ok.append(('population accord', abs(c.population.seat(62.0, 1010.0, 8.2e9) - 138.2584) < 5e-5))
    ok.append(('artefact above makers', c.population.artefact_vs_makers()['artefact_above_makers']))
    return ok

if __name__ == '__main__':
    for n, p in run_tests(): print(('PASS' if p else 'FAIL'), n)
