import unittest
from engine import Opportunity,assess
class TestEngine(unittest.TestCase):
 def test_missing_evidence_never_compliant(self):
  x=Opportunity('Demo','Bently Nevada','3500','Compressor',5,18,'Planned',False,80,'DCS',True,0)
  r=assess(x)
  self.assertEqual(r['readiness'],'Discovery required')
  self.assertTrue(all(c['status']=='Not verified' for c in r['technical_checks']))
  self.assertGreater(r['engagement_priority'],0)
 def test_negative_rejected(self):
  x=Opportunity('Demo','Other','X','Other',-1,0,'Unknown',False,0,'None',False,0)
  with self.assertRaises(ValueError):assess(x)
if __name__=='__main__':unittest.main()
