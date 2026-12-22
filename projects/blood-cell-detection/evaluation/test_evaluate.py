import unittest

from evaluate import count_matches, iou, score_images, summarize


class EvaluateTest(unittest.TestCase):
    def test_iou(self):
        self.assertEqual(iou((0, 0, 10, 10), (0, 0, 10, 10)), 1)
        self.assertEqual(iou((0, 0, 10, 10), (10, 0, 20, 10)), 0)
        self.assertAlmostEqual(iou((0, 0, 10, 10), (5, 0, 15, 10)), 1 / 3)

    def test_one_detection_cannot_match_two_cells(self):
        self.assertEqual(count_matches([(0, 0, 10, 10), (1, 0, 11, 10)], [(0, 0, 10, 10)], 0.5), 1)

    def test_matching_reassigns_when_needed(self):
        labels = [(0, 0, 10, 10), (3, 0, 13, 10)]
        detections = [(1, 0, 11, 10), (-3, 0, 7, 10)]
        self.assertEqual(count_matches(labels, detections, 0.5), 2)

    def test_perfect_count_can_hide_errors(self):
        rows = score_images({"a": [(0, 0, 10, 10)]}, {"a": [(50, 50, 60, 60)]})
        result = summarize(rows)
        self.assertEqual(result["mean absolute count error"], 0)
        self.assertEqual(result["f1"], 0)

    def test_empty_image_counts_false_positives(self):
        result = summarize(score_images({"a": [], "b": [(0, 0, 9, 9)]}, {"a": [(0, 0, 5, 5)], "b": [(0, 0, 9, 9)]}))
        self.assertEqual(result["precision"], 0.5)
        self.assertEqual(result["recall"], 1)
        self.assertEqual(result["false positives per image"], 0.5)

    def test_unlabelled_image_is_rejected(self):
        with self.assertRaises(ValueError):
            score_images({}, {"a": [(0, 0, 5, 5)]})


if __name__ == "__main__":
    unittest.main()
