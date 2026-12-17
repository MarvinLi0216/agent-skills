import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from valuation_math import dcf,equity_per_share,relative_value,scenario_weighted
class ValuationTests(unittest.TestCase):
 def test_constant_cashflow_perpetuity(self):
  self.assertAlmostEqual(dcf([100]*5,.1,0)['enterprise_value'],1000)
 def test_negative_initial_cashflow_permitted(self):
  x=dcf([-50,100],.1,0)
  self.assertAlmostEqual(x['enterprise_value'],-50/1.1+100/1.1**2+1000/1.1**2)
 def test_invalid_terminal(self):
  for r,g in [(.02,.03),(.03,.03),(0,0)]:
   with self.assertRaises(ValueError):dcf([100],r,g)
  with self.assertRaises(ValueError):dcf([-20],.1,.02)
 def test_bridge_no_total_liabilities(self):
  self.assertEqual(equity_per_share(1000,100,200,50,10),85)
 def test_nonpositive_residual_is_not_negative_share_price(self):
  for debt in [100,200]:
   with self.assertRaises(ValueError):equity_per_share(100,0,debt,0,10)
 def test_bounds_conflict(self):
  with self.assertRaises(ValueError):relative_value(10,25,(25,18))
  with self.assertRaises(ValueError):relative_value(10,25,(10,18))
  self.assertEqual(relative_value(10,15,(10,18)),150)
 def test_nonfinite(self):
  for v in [float('nan'),float('inf'),True]:
   with self.assertRaises(ValueError):dcf([v],.1,0)
 def test_no_loss_to_ps_automatic(self):
  with self.assertRaises(ValueError):relative_value(-1,20)
 def test_weights(self):
  self.assertEqual(scenario_weighted([100,200,300],[.3,.5,.2]),190)
  with self.assertRaises(ValueError):scenario_weighted([100,200],[.3,.3])
  with self.assertRaises(ValueError):scenario_weighted([],[])
 def test_sensitivity(self):
  self.assertGreater(dcf([100]*5,.08,.02)['enterprise_value'],dcf([100]*5,.1,.02)['enterprise_value'])
if __name__=='__main__':unittest.main(verbosity=2)
