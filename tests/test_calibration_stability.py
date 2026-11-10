"""Analytic references and change-of-origin/unit invariants for calibration."""
import math
import unittest
import numpy as np
from nexum.core.data_analysis import calibration


class CalibrationStabilityTests(unittest.TestCase):
    def test_large_offset_does_not_change_slope_or_inverse_prediction(self):
        # y=2(x-offset)+1, constructed independently of the fitting routine.
        for offset in [0, 1e6, 1e12]:
            with self.subTest(offset=offset):
                result=calibration(np.arange(6.)+offset, [1,3,5,7,9,11], 6)
                self.assertAlmostEqual(result['slope'], 2, delta=1e-12)
                self.assertAlmostEqual(result['estimate']-offset, 2.5, delta=1e-4)
                np.testing.assert_allclose(result['fitted'], [1,3,5,7,9,11], atol=1e-12)

    def test_noise_uncertainty_matches_hand_calculation(self):
        # Residual vector [1,-1,-1,1] is orthogonal to both 1 and x.
        # Therefore slope=2, intercept=1, SSE=4, s²=2, Sxx=5.
        r=calibration([0,1,2,3], [2,2,4,8], 4)
        self.assertAlmostEqual(r['slope'], 2, delta=1e-12)
        self.assertAlmostEqual(r['intercept'], 1, delta=1e-12)
        self.assertAlmostEqual(r['estimate'], 1.5, delta=1e-12)
        self.assertAlmostEqual(r['slope_u'], math.sqrt(2/5), delta=1e-12)
        self.assertAlmostEqual(r['u'], math.sqrt(2/4*(1+1/4)), delta=1e-12)

    def test_unit_conversion_preserves_fit_and_transforms_uncertainty(self):
        base=calibration([0,1,2,3], [2,2,4,8], 4)
        scaled=calibration(np.arange(4.)*1e15, [2,2,4,8], 4)
        self.assertAlmostEqual(scaled['slope']*1e15, base['slope'], delta=1e-12)
        self.assertAlmostEqual(scaled['estimate']/1e15, base['estimate'], delta=1e-12)
        self.assertAlmostEqual(scaled['u']/1e15, base['u'], delta=1e-12)

    def test_flat_response_is_not_a_calibration(self):
        with self.assertRaises(ValueError): calibration([0,1,2,3], [2,2,2,2], 2)
