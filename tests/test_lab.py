import json, unittest
from pathlib import Path
from lab import *
from demo import run
DATA=json.loads(Path("examples/fictional_input.json").read_text())
class TestLab(unittest.TestCase):
    def test_job_rank(self):
        x=job_alert(DATA["jobs"],DATA["skills"],today=DATA["today"])
        self.assertEqual([j["id"] for j in x],["job-002","job-001"])
        self.assertEqual(x[1]["gaps"],["kubernetes"])
    def test_future_job(self):
        j=dict(DATA["jobs"][0],posted="2026-01-16")
        self.assertEqual(job_alert([j],[],today=DATA["today"]),[])
    def test_unknown_eligibility(self):
        self.assertIn("Verify",job_alert(DATA["jobs"],DATA["skills"],today=DATA["today"])[1]["next_action"])
    def test_demo(self):
        before=json.dumps(DATA,sort_keys=True)
        self.assertIsNotNone(run(DATA))
        self.assertEqual(json.dumps(DATA,sort_keys=True),before)
