from A1TrainPickup2004 import intercept
import unittest

class TestOneOne(unittest.TestCase):
    def test_long_chase(self):
        import sys
        rec_lim = sys.getrecursionlimit()
        sys.setrecursionlimit(2020)
        roads = [(i, i+1, 3, 5) for i in range(19)] + [(19, 0, 3, 4)]
        stations = [(i, 5) for i in range(20)]
        start = 0
        friend_start = 19

        #1900 edges traversed/95 cycles
        self.assertEqual(intercept(roads, stations, start, friend_start), (5700, 9405, [i for i in range(20)]*95+[0]))
        sys.setrecursionlimit(rec_lim)

if __name__ == '__main__':
    unittest.main()