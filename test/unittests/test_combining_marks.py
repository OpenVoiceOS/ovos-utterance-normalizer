import unittest

from ovos_utterance_normalizer import UtteranceNormalizerPlugin


class TestCombiningMarks(unittest.TestCase):
    def test_first_hindi_candidate_keeps_combining_marks(self):
        plugin = UtteranceNormalizerPlugin()
        for text in ("नहीं", "मुझे हिंदी में कहानी सुनाओ"):
            with self.subTest(text=text):
                candidates, _ = plugin.transform([text], {"lang": "hi-IN"})
                self.assertEqual(candidates[0], text)
