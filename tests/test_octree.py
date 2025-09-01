import unittest
import octree
import random

class TestOctree(unittest.TestCase):

    def test_init(self):
        """Test octree initialization."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        self.assertIsNotNone(tree)
        self.assertEqual(tree.size(), 0)
        self.assertEqual(tree.depth(), 0)
        self.assertTrue(tree.empty())
        self.assertEqual(tree.query_count(), 0)
        self.assertEqual(tree.subdivision_count(), 0)

    def test_init_invalid_bounds(self):
        """Test initialization with invalid bounds."""
        with self.assertRaises(RuntimeError):
            octree.Octree(100, 100, 100, 0, 0, 0)

    def test_insert_and_size(self):
        """Test inserting points and checking the size."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        self.assertTrue(tree.insert(10, 20, 30))
        self.assertEqual(tree.size(), 1)
        self.assertFalse(tree.empty())

        # Insert a point outside the bounds
        self.assertFalse(tree.insert(200, 200, 200))
        self.assertEqual(tree.size(), 1)

    def test_insert_with_data(self):
        """Test inserting points with associated data."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        data = {"key": "value"}
        tree.insert(10, 20, 30, data)
        points = tree.query(0, 0, 0, 50, 50, 50)
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0][:3], (10.0, 20.0, 30.0))
        self.assertEqual(points[0][3], data)
        
        # Test with another data type
        data2 = "a_string"
        tree.insert(11, 21, 31, data2)
        points2 = tree.query(11, 21, 31, 11, 21, 31)
        self.assertEqual(len(points2), 1)
        self.assertEqual(points2[0][3], data2)


    def test_query(self):
        """Test querying points within a bounding box."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        tree.insert(10, 20, 30)
        tree.insert(60, 70, 80)
        
        points = tree.query(0, 0, 0, 50, 50, 50)
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0][:3], (10.0, 20.0, 30.0))

        points = tree.query(0, 0, 0, 100, 100, 100)
        self.assertEqual(len(points), 2)

        points = tree.query(101, 101, 101, 200, 200, 200)
        self.assertEqual(len(points), 0)
        
        self.assertGreater(tree.query_count(), 0)

    def test_query_radius(self):
        """Test querying points within a radius."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        tree.insert(10, 10, 10)
        tree.insert(30, 30, 30)

        points = tree.query_radius(10, 10, 10, 5)
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0][:3], (10.0, 10.0, 10.0))

        points = tree.query_radius(20, 20, 20, 18)
        # The distance between (10,10,10) and (20,20,20) is sqrt(300) ~= 17.32
        # The distance between (30,30,30) and (20,20,20) is sqrt(300) ~= 17.32
        self.assertEqual(len(points), 2)
        
        points = tree.query_radius(50, 50, 50, 5)
        self.assertEqual(len(points), 0)
        
        self.assertGreater(tree.query_count(), 0)

    def test_clear(self):
        """Test clearing the octree."""
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        tree.insert(10, 20, 30)
        self.assertEqual(tree.size(), 1)
        tree.clear()
        self.assertEqual(tree.size(), 0)
        self.assertTrue(tree.empty())
        self.assertEqual(tree.query_count(), 0)
        self.assertEqual(tree.subdivision_count(), 0)

    def test_subdivision_and_depth(self):
        """Test subdivision and depth calculation."""
        # MaxPointsPerNode is 8 by default
        tree = octree.Octree(0, 0, 0, 100, 100, 100)
        
        # Insert 9 points that are spread out to cause only one subdivision.
        points = [
            (10, 10, 10), (10, 10, 60), (10, 60, 10), (10, 60, 60),
            (60, 10, 10), (60, 10, 60), (60, 60, 10), (60, 60, 60),
            (30, 30, 30) # 9th point
        ]
        for p in points:
            tree.insert(p[0], p[1], p[2])

        self.assertEqual(tree.size(), 9)
        self.assertGreater(tree.depth(), 0)
        self.assertEqual(tree.subdivision_count(), 1)

    def test_large_number_of_points(self):
        """Test with a large number of points."""
        random.seed(0)
        tree = octree.Octree(0, 0, 0, 1000, 1000, 1000)
        num_points = 1000
        for _ in range(num_points):
            x = random.uniform(0, 1000)
            y = random.uniform(0, 1000)
            z = random.uniform(0, 1000)
            tree.insert(x, y, z)
        
        self.assertEqual(tree.size(), num_points)
        
        # Query a small box
        points = tree.query(400, 400, 400, 500, 500, 500)
        self.assertGreater(len(points), 0)
        
        # Query with radius
        points_radius = tree.query_radius(500, 500, 500, 50)
        self.assertGreater(len(points_radius), 0)
        
        self.assertGreater(tree.memory_usage(), 0)

if __name__ == '__main__':
    unittest.main()