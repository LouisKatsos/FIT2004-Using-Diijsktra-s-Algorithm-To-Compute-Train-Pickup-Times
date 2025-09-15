from A1TrainPickup2004 import intercept
import unittest

class TestOneOne(unittest.TestCase):
    def test_case_set2(self):
        a = [1,2,3,4,5,6,7,8,9,10,11,12]
        stations = [(4,3), (5,3), (6,3)]
        start = 1
        friendStart = 6
        roads = [None] * len(a)
        for number in a:
            roads[number - 1] = [(1,2,1,3), (2,3,1,3), (3,1,1,3), (1,4,1,number), (4,5,1,3), (5,6,1,3), (6,4,1,3)]

        self.assertIsNone(intercept(roads[0], stations, start, friendStart))
        self.assertIsNone(intercept(roads[1], stations, start, friendStart))
        self.assertEqual(intercept(roads[2], stations, start, friendStart), (1, 3, [1,4]))
        self.assertIsNone(intercept(roads[3], stations, start, friendStart))
        self.assertIsNone(intercept(roads[4], stations, start, friendStart))
        self.assertIsNone(intercept(roads[5], stations, start, friendStart))
        self.assertIsNone(intercept(roads[6], stations, start, friendStart))
        self.assertIsNone(intercept(roads[7], stations, start, friendStart))
        self.assertIsNone(intercept(roads[8], stations, start, friendStart))
        self.assertIsNone(intercept(roads[9], stations, start, friendStart))
        self.assertIsNone(intercept(roads[10], stations, start, friendStart))
        self.assertEqual(intercept(roads[11], stations, start, friendStart), (1, 12, [1,4]))
        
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