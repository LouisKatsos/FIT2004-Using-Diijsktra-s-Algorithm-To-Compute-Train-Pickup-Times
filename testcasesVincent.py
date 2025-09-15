from A1TrainPickup2004 import intercept
import unittest

class TestOneOne(unittest.TestCase):
    def test_up(self):
            roads = [(0, 1, 1, 2), (1, 2, 1, 3), (2, 0, 1, 5), (3, 2, 10, 5), (3, 0, 5, 1)]
            stations = [(0, 2), (1, 3), (2, 5)]
            start = 3
            friendStart = 0
            expected_output = (10, 5, [3, 2])
            result = intercept(roads, stations, start, friendStart)
            self.assertEqual(result, expected_output)
    def testa(self):
            roads = [(0, 1, 3, 1), (1, 2, 3, 1), (2, 0, 3, 1), (0, 3, 10, 5), (2, 4, 2, 1), (3, 4, 1, 1), (4, 0, 5, 2)]
            stations = [(3, 2), (4, 2)]
            start = 0
            friendStart = 3
            expected_output = (11, 6, [0, 3, 4])
            result = intercept(roads, stations, start, friendStart)
            self.assertEqual(result, expected_output) 
    def testdown(self):
            roads = [(0, 1, 3, 2), (1, 2, 3, 2), (2, 3, 3, 2), (0, 4, 6, 3), (4, 5, 1, 1), (5, 3, 1, 1), (3, 0, 10, 2)]
            stations = [(3, 2), (5, 1)]
            start = 0
            friendStart = 5
            expected_output = (26, 12, [0, 1, 2, 3, 0, 4, 5])
            result = intercept(roads, stations, start, friendStart)
            self.assertEqual(result, expected_output)

if __name__ == '__main__':
    unittest.main()