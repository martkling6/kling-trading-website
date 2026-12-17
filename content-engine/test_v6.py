import unittest
from performance_v6 import score,report
class TestPerformance(unittest.TestCase):
    def test_missing(self):
        self.assertIsNone(score({"published":True,"age_hours":96},[]))
    def test_draft(self):
        self.assertIsNone(score({"published":False,"age_hours":96},[]))
    def test_cohort(self):
        peers=[{"id":str(i),"published":True,"age_hours":96,"format":"REEL","reach":100+i,"shares":2,"saves":3,"interactions":10} for i in range(5)]
        p={"id":"x","published":True,"age_hours":96,"format":"REEL","reach":200,"shares":10,"saves":10,"interactions":40}
        self.assertEqual(score(p,peers)["score"],100)
        self.assertEqual(score(p,peers)["coverage"],85)
        self.assertIsNone(score({**p,"format":"POST"},peers))
        self.assertIsNone(score({**p,"age_hours":12},peers))
    def test_empty(self):
        self.assertEqual(report([])["scored"],[])
