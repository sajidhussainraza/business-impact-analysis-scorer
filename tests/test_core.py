import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
import importlib.util
_spec=importlib.util.spec_from_file_location('core', Path(__file__).resolve().parents[1]/'src'/'business_impact_analysis_scorer'/'core.py')
core=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(core)
sys.modules['core']=core
from core import analyze, score_system
import unittest
class T(unittest.TestCase):
    def test_tier1(self):
        r=score_system({"system":"core","rto_hours":1,"rpo_hours":0.25,"revenue_impact_per_hour":50000,"regulatory_exposure":"high"})
        self.assertEqual(r["tier"],1); self.assertEqual(r["impact_score"],100)
    def test_tier3(self):
        r=score_system({"system":"blog","rto_hours":168,"rpo_hours":72,"revenue_impact_per_hour":10,"regulatory_exposure":"low"})
        self.assertEqual(r["tier"],3)
    def test_rto_matters(self):
        base={"system":"x","rpo_hours":24,"revenue_impact_per_hour":0}
        self.assertGreater(score_system({**base,"rto_hours":2})["impact_score"],score_system({**base,"rto_hours":100})["impact_score"])
    def test_negative_rto(self):
        with self.assertRaises(ValueError): score_system({"rto_hours":-1})
    def test_sorted(self):
        r=analyze([{"system":"low","rto_hours":200,"rpo_hours":100},{"system":"high","rto_hours":1,"rpo_hours":0,"revenue_impact_per_hour":99999,"regulatory_exposure":"high"}])
        self.assertEqual(r["systems"][0]["system"],"high")
    def test_tier_counts(self):
        r=analyze([{"system":"a","rto_hours":1,"rpo_hours":0,"revenue_impact_per_hour":99999,"regulatory_exposure":"high"}])
        self.assertEqual(r["tiers"]["tier1"],1)
    def test_strategy_text(self): self.assertIn("hot standby",score_system({"rto_hours":1,"rpo_hours":0,"revenue_impact_per_hour":99999,"regulatory_exposure":"high"})["dr_strategy"])
    def test_empty(self): self.assertEqual(analyze([])["total"],0)

if __name__=='__main__': unittest.main()
