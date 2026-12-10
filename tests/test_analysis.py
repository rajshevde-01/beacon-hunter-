import unittest
from beacon_hunter import calculate_stats

class TestBeaconLogic(unittest.TestCase):
    def test_perfect_beacon(self):
        deltas = [60, 60, 60, 60]
        mean, std_dev = calculate_stats(deltas)
        self.assertEqual(mean, 60)
        self.assertEqual(std_dev, 0)

    def test_random_traffic(self):
        deltas = [1, 500, 2, 900]
        mean, std_dev = calculate_stats(deltas)
        self.assertGreater(std_dev, 100)

if __name__ == '__main__':
    unittest.main()