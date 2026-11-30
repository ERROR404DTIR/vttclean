import unittest
from main import process
class TestProcess(unittest.TestCase):
 def test_sample(self):
  self.assertTrue(process("WEBVTT\\n\\n00:00:01.000 --> 00:00:02.000\\n<c>Hi</c>"))
if __name__=='__main__': unittest.main()
