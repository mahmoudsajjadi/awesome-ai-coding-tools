"""Offline focused controls; execute with python -m unittest discover -s ..."""
from decimal import Decimal
from fractions import Fraction
from itertools import product
import tempfile
import unittest
from pathlib import Path
import analyze as a
from audit_catalog import audit

class AnalysisTests(unittest.TestCase):
    def test_sharp_bounds_exhaustive(self):
        for s,f,m in product(range(5),repeat=3):
            if s+f+m==0: continue
            completions=[Fraction(s+sum(y),s+f+m) for y in product((0,1),repeat=m)]
            self.assertEqual(a.bounds(s,f,m),(min(completions),max(completions)))

    def test_sharp_paired_difference(self):
        left=(2,1,3); right=(3,2,1)
        completions=[Fraction(left[0]+sum(x),6)-Fraction(right[0]+sum(y),6)
                     for x in product((0,1),repeat=left[2]) for y in product((0,1),repeat=right[2])]
        self.assertEqual(a.interval_difference(a.bounds(*left),a.bounds(*right)),(min(completions),max(completions)))

    def test_mask_threshold_exhaustive(self):
        for n in range(2,20):
            for s in range(n+1):
                for other in range(s+1,n+1):
                    expected=next((h for h in range(n-s+1) if n>h and Fraction(s,n-h)>Fraction(other,n)),None)
                    self.assertEqual(a.minimal_hidden_failures(s,n,Fraction(other,n)),expected)

    def test_count_inclusive_cap(self):
        logs={"A":{"1":{"resolved":True,"cost":Decimal("0.50")},
                         "2":{"resolved":False,"cost":Decimal("0.10")},
                         "3":{"resolved":True,"cost":Decimal("0.51")}}}
        row=next(r for r in a.budget_counts(logs) if r["budget_usd"]=="0.50")
        self.assertEqual((row["scheduled"],row["within_cap"],row["success_within_cap"]),(3,2,1))

    def test_reversal_and_undefined(self):
        logs={"A":{str(i):{"resolved":i<6,"cost":Decimal("0.4")} for i in range(10)},
              "B":{str(i):{"resolved":i<5,"cost":Decimal("0.4") if i<5 else Decimal("0.6")} for i in range(10)},
              "C":{str(i):{"resolved":False,"cost":Decimal("1.0")} for i in range(10)}}
        row=next(r for r in a.rank_pairs(a.budget_counts(logs)) if r["budget_usd"]=="0.50")
        self.assertEqual((row["strict_reversals"],row["undefined_conditional"],row["all_pairs"]),(1,2,3))
        self.assertIsNone(a.conditional(0,0))

    def test_unknown_or_invalid_bounds_fail(self):
        for counts in [(0,0,0),(-1,2,0),(True,1,1),(1,2,.5)]:
            with self.assertRaises(ValueError): a.bounds(*counts)

    def test_synthetic_first_reversal(self):
        x=a.synthetic_grid()
        self.assertFalse(x[8]["strict_reversal"]);self.assertTrue(x[9]["strict_reversal"])
        self.assertAlmostEqual(x[20]["B_selective"],.6875)
        self.assertEqual(x[20]["B_hypothetical_unknown_upper"],.75)

    def test_manifest_tamper_rejected(self):
        with tempfile.TemporaryDirectory() as p:
            p=Path(p); (p/(a.EXPECTED_CONFIGS[0]+".json")).write_text("{}")
            with self.assertRaisesRegex(ValueError,"hash mismatch"):
                a.load_logs(a.HERE/"sources.json",p)

    def test_frozen_catalog_audit(self):
        x=audit(a.HERE.parent/"snapshot")
        self.assertEqual((x["catalog_rows"],x["matched_evidence_records"],x["direct_interface_rows"]),(112,5,41))
        self.assertEqual(x["missing_verification_dates"],112)
        self.assertEqual(x["unknown_inference_price"],112)
        self.assertEqual((x["model_rows"],x["model_rows_unknown_model_license"]),(8,0))

if __name__=="__main__":
    unittest.main()
