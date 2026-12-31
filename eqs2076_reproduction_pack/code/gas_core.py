"""STC-001 GAS EXTRACTION - the universe's equations for gases, through the state chip.
Filed lineage: EQ-GAS1..GAS6 (EQS-707, his direction 'extract the universe equations for
gasses - that is where you will find new energy'); species ladder EQS-102/148; giants'
excess EQS-562. (c) C. MATTHEW BLACKWELL - INDEPENDENT DESIGNER."""
import math
EE, ME, KD_E = 183.40029306350823, 5.972e24, 8.164101435697802e15
def reg(M, rho):
    E = EE + 1.5 * math.log(M / ME); Kd = KD_E * math.sqrt(rho / 5514.0)
    return {'E': E, 'Kd': Kd, 'split': 0.5 * math.log(Kd), 'I': E - 0.5 * math.log(Kd)}
LADDER = {'H2': 410.63, 'He': 1148.85, 'CH4': 9218.0, 'NH3': 10082.0, 'H2O': 10969.0,
          'proton (split world)': 145.04, 'electron': 0.0018432859038562402}
LIVE_RULE = 27.63102111592955
def settled(xi): return xi > LIVE_RULE
