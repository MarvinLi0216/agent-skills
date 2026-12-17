"""Pure valuation arithmetic. Rates are decimals; forecasts/units come from research.
Does not supply multiples, probabilities, growth forecasts, or investment advice.
"""
import math

def finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(name + ' must be a finite number')
    return float(value)

def dcf(fcff, discount_rate, terminal_growth, terminal_fcff=None):
    """Year-end cash flows. terminal_fcff is next year's sustainably reinvested FCFF."""
    flows = [finite(x, 'FCFF') for x in fcff]
    r, g = finite(discount_rate, 'discount_rate'), finite(terminal_growth, 'terminal_growth')
    if not flows or not -1 < g < r or r <= 0:
        raise ValueError('need nonempty flows and 0 < discount_rate, -1 < g < rate')
    sustainable = finite(terminal_fcff, 'terminal_fcff') if terminal_fcff is not None else flows[-1]*(1+g)
    if sustainable <= 0:
        raise ValueError('positive sustainable terminal FCFF required; extend forecast if not stable')
    present = [x/(1+r)**(i+1) for i,x in enumerate(flows)]
    terminal_pv = sustainable/(r-g)/(1+r)**len(flows)
    ev = sum(present)+terminal_pv
    return {'cash_flow_pv':present,'terminal_pv':terminal_pv,'enterprise_value':ev,
            'terminal_share':terminal_pv/ev if ev > 0 else None}

def equity_per_share(ev, nonoperating_assets, debt, other_claims, shares):
    values=[finite(x,n) for x,n in zip([ev,nonoperating_assets,debt,other_claims,shares],
           ['ev','assets','debt','other_claims','shares'])]
    ev,assets,debt,claims,shares=values
    if shares<=0 or min(assets,debt,claims)<0:
        raise ValueError('positive shares and nonnegative balance-sheet adjustments required')
    residual = ev+assets-debt-claims
    if residual <= 0:
        raise ValueError("nonpositive residual equity: assess distress/limited liability separately")
    return residual/shares

def relative_value(per_share_base, multiple, bounds=None):
    base,m=finite(per_share_base,'per_share_base'),finite(multiple,'multiple')
    if base<=0 or m<=0:
        raise ValueError('positive comparable base and multiple required')
    if bounds is not None:
        lo,hi=[finite(x,'bound') for x in bounds]
        if not 0<lo<=hi:
            raise ValueError('conflicting bounds; resolve evidence, do not override cap')
        if not lo<=m<=hi:
            raise ValueError('multiple outside stated bounds; revise explicit assumptions')
    return base*m

def scenario_weighted(values, weights):
    if not values or len(values)!=len(weights):
        raise ValueError('nonempty matching scenario values and weights required')
    values=[finite(x,'scenario value') for x in values]
    weights=[finite(x,'scenario weight') for x in weights]
    if any(w<0 for w in weights) or not math.isclose(sum(weights),1,abs_tol=1e-9):
        raise ValueError('scenario weights must be nonnegative and sum to one')
    return sum(v*w for v,w in zip(values,weights))
