"""Reproduce the interactive DSCR sensitivity using published case aggregates only."""
from argparse import ArgumentParser
def evaluate(loan=500,roll=95,days=0,early=0):
    if not 0<=loan<=500 or not 75<=roll<=100 or not -2<=days<=10 or not 0<=early<=8:
        raise ValueError('Outside the case ranges')
    cfads=5644.2777069-.2*.095*(500-loan)-(days+early)*134920.37052/365
    due=29930.943*(.05+1-roll/100)+loan*1.095
    return {'CFADS':cfads,'service':due,'DSCR':cfads/due,'headroom':cfads-1.2*due,
            'collateral_pass':loan<=490,'drawable':0}
if __name__=='__main__':
    assert round(evaluate()['DSCR'],3)==1.594
    assert round(evaluate(roll=80)['DSCR'],3)==.703
    assert evaluate(days=4)['headroom']<0
    assert evaluate(490)['collateral_pass'] and not evaluate()['collateral_pass']
    p=ArgumentParser()
    for k,v in zip(['loan','roll','days','early'],[500,95,0,0]):p.add_argument('--'+k,type=float,default=v)
    print(evaluate(**vars(p.parse_args())))
