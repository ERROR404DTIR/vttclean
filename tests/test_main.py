import unittest, main
class SmokeTest(unittest.TestCase):
 def test_sample(self):
  self.assertTrue(main.process("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\n<c.green>Hello</c>\n"))
if __name__=='__main__': unittest.main()
