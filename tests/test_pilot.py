import copy,json,sys,unittest
from pathlib import Path
from datetime import datetime,timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from pilot import summarize,validate
MANIFEST=json.loads((Path(__file__).resolve().parents[1]/'community/pilot/manifest.json').read_text())
ACTIVATION={'starts_at':'2026-01-01T00:00:00Z','ends_at':'2026-01-31T00:00:00Z','review_ends_at':'2026-02-07T00:00:00Z'}
NOW=datetime(2026,2,8,tzinfo=timezone.utc)
def event(**kwargs):
    row=dict(event_id='test-only-1',submission_url='https://github.com/copyleftdev/phobos/pull/999999',challenge_id='C01',submitted_at='2026-01-02T00:00:00Z',reviewed_at='2026-01-03T00:00:00Z',verdict='useful',review_minutes=30,origin='unknown',discovery='unknown',internal=False,evidence='Test-only verified artifact https://example.org/fixture',reviewer='test-only')
    return row|kwargs
class PilotTests(unittest.TestCase):
    def report(self,events):return summarize(MANIFEST,events,ACTIVATION,NOW)['arms']['all']
    def test_no_review_means_unavailable(self):self.assertIsNone(self.report([])['useful_per_review_hour'])
    def test_rejected_work_counts_in_denominator(self):
        result=self.report([event(),event(event_id='two',submission_url='https://github.com/copyleftdev/phobos/pull/999998',verdict='rejected',review_minutes=30)])
        self.assertEqual(result['useful_per_review_hour'],1)
    def test_latest_verdict_retains_all_review_cost(self):
        r=self.report([event(),event(event_id='two',reviewed_at='2026-01-04T00:00:00Z',verdict='duplicate',review_minutes=15)])
        self.assertEqual(r['recorded_submissions'],1);self.assertEqual(r['recorded_review_minutes'],45);self.assertEqual(r['verdicts']['useful'],0)
    def test_missing_minutes_never_becomes_zero(self):
        r=self.report([event(verdict='rejected',review_minutes=None)]);self.assertIsNone(r['useful_per_review_hour'])
    def test_internal_and_late_submissions_excluded(self):
        r=self.report([event(internal=True),event(event_id='two',submission_url='https://github.com/copyleftdev/phobos/issues/999998',submitted_at='2026-01-31T00:00:00Z',reviewed_at='2026-02-01T00:00:00Z')]);self.assertEqual(r['recorded_submissions'],0)
    def test_late_review_is_censored(self):
        r=self.report([event(verdict='pending'),event(event_id='two',reviewed_at='2026-02-08T00:00:00Z')]);self.assertEqual(r['verdicts']['pending'],1)
    def test_allocation_drift_rejected(self):
        m=copy.deepcopy(MANIFEST);m['tasks'][0]['arm']='invalid'
        with self.assertRaises(ValueError):validate(m,[])
    def test_identity_rewrite_rejected(self):
        with self.assertRaises(ValueError):self.report([event(),event(event_id='two',internal=True)])
    def test_useful_without_evidence_or_time_rejected(self):
        for change in [dict(review_minutes=0),dict(evidence='Trust me')]:
            with self.assertRaises(ValueError):self.report([event(**change)])
if __name__=='__main__':unittest.main()
