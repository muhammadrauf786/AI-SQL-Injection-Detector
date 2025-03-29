import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from ai_sqli_detector import check_heuristic

class TestSQLIDetector(unittest.TestCase):
    def test_benign_query(self):
        self.assertFalse(check_heuristic("SELECT * FROM users WHERE id = 1"))
        self.assertFalse(check_heuristic("john_doe"))

    def test_malicious_query(self):
        self.assertTrue(check_heuristic("admin' OR 1=1--"))
        self.assertTrue(check_heuristic("admin' UNION SELECT username, password FROM users--"))
        self.assertTrue(check_heuristic("DROP TABLE customers;"))

if __name__ == '__main__':
    unittest.main()
