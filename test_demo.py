import unittest
from demo import explain

class PolicyExplainerTests(unittest.TestCase):
    def test_supported_question_cites_source(self):
        answer = explain("Where do I register for OPD?")
        self.assertIn("registration counter", answer)
        self.assertIn("Source:", answer)
    def test_unsupported_question_abstains(self):
        self.assertIn("cannot find support", explain("What is the cafeteria menu?"))

if __name__ == "__main__": unittest.main()
