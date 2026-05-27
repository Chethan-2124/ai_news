import os
import sys
import unittest

# Append parent dir to path so we can import app
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.model import generator

class TestHeadlineGenerator(unittest.TestCase):
    def setUp(self):
        self.sample_text = (
            "Tech giant QuantumCorp has officially unveiled its latest quantum computing chip, "
            "boasting a record-breaking 1000 qubits. The announcement was made at the annual "
            "Quantum Computing Summit in San Francisco. According to the company's chief scientific "
            "officer, Dr. Helena Vance, this processor can perform calculations 100 times faster "
            "than their previous generation. Researchers expect this to accelerate breakthroughs."
        )

    def test_headline_generation(self):
        print("\nRunning ML model generation test...")
        headline, model_used = generator.generate(self.sample_text)
        
        print(f"Generated Headline: \"{headline}\"")
        print(f"Model Engine Used: {model_used}")
        
        self.assertIsNotNone(headline)
        self.assertIsInstance(headline, str)
        self.assertTrue(len(headline) > 5)
        self.assertIsNotNone(model_used)
        print("ML model generation test passed!")

    def test_fallback_mechanism(self):
        print("\nRunning fallback extraction logic test...")
        fallback_headline = generator._fallback_generate(self.sample_text)
        
        print(f"Fallback Headline: \"{fallback_headline}\"")
        
        self.assertIsNotNone(fallback_headline)
        self.assertTrue(len(fallback_headline) > 5)
        self.assertTrue(fallback_headline.endswith("..."))
        print("Fallback extraction test passed!")

if __name__ == "__main__":
    unittest.main()
