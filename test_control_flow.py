import unittest
# Giả sử hàm get_aespa_discount nằm trong file discount_calculator.py
from discount_calculator import get_aespa_discount

class TestControlFlowCoverage(unittest.TestCase):

    def test_c2_coverage_cases(self):
        # C2_01: Tuổi không hợp lệ
        self.assertEqual(get_aespa_discount(150, "10:00"), "Invalid Input")
        
        # C2_02: Thời gian không hợp lệ
        self.assertEqual(get_aespa_discount(25, "invalid_time"), "Invalid Input")
        
        # C2_03: Hợp lệ, trong giờ trưa
        self.assertEqual(get_aespa_discount(30, "11:30"), "10% Discount")
        
        # C2_04: Hợp lệ, ngoài giờ trưa, trẻ em
        self.assertEqual(get_aespa_discount(8, "14:00"), "5% Discount")
        
        # C2_05: Hợp lệ, ngoài giờ trưa, không phải trẻ em
        self.assertEqual(get_aespa_discount(25, "14:00"), "No Discount")

if __name__ == '__main__':
    unittest.main(verbosity=2)