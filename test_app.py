#!/usr/bin/env python
# Test file for app.py

import unittest
from app import hello

class TestApp(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(hello(), "Hello, OpenShift Pipeline!")

if __name__ == "__main__":
    unittest.main()