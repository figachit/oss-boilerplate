"""Tests for app.greet."""
import unittest

from app.greet import greet


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("World"), "Hi, World!")

    def test_empty_name(self):
        self.assertEqual(greet(""), "Hi, World!")
