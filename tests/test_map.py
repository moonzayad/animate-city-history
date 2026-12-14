import unittest
import mapcheck
def sample():
 return dict(plan='https://example.org/synthetic',units='m',valid_from=1700,valid_to=1701,scene_year=1700,tolerance=.15,anchors=[dict(name=str(i),pixel=[x,y],world=[2*x+3,4-2*y],role='fit' if i<3 else 'holdout') for i,(x,y) in enumerate([(0,0),(0,1),(1,1),(1,0),(.5,.5)])])
class MapTest(unittest.TestCase):
 def test_transform(self):
  self.assertAlmostEqual(mapcheck.check(sample())['holdout_rms'],0)
 def test_drift(self):
  data=sample();data['anchors'][-1]['world'][1]+=5
  self.assertFalse(mapcheck.check(data)['within_tolerance'])
 def test_mismatch(self):
  data=sample();data['scene_year']=1900
  with self.assertRaises(ValueError):mapcheck.check(data)
 def test_control_reuse(self):
  data=sample();data['anchors'][-1]['pixel']=[0,0]
  with self.assertRaises(ValueError):mapcheck.check(data)

