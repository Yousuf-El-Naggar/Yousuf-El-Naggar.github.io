# Evaluation plan: blood cell detection

This plan sets out how I will measure the OpenCV program, and later compare it with a PyTorch model. No results exist yet.

![Evaluation flow: labelled images are split into tuning and held-out sets. Both detectors run on the same held-out images, detections are matched to labels, and metrics are calculated.](../../../assets/diagrams/evaluation-flow.svg)

## Three separate questions

| Question | How it is measured |
| --- | --- |
| Does it find each cell? | Precision, recall and F1 score, after matching detections to labels |
| Is the count right? | Mean absolute counting error and average bias per image |
| Are the unusual cell flags right? | Sensitivity, specificity and a confusion matrix, per cell |

They need separate answers because one can hide another. A program that misses ten cells and falsely detects ten others still reports a perfect count.

## Which metrics apply

| Metric | Use it? | Reason |
| --- | --- | --- |
| Precision, recall, F1 | Yes, main result | They show false detections and missed cells directly |
| Intersection over Union (IoU) | Yes, as the matching rule | A detection counts as correct when its box overlaps a labelled box by at least 0.5 |
| Counting error | Yes, main result | Counting is the program's purpose |
| False positives per image | Yes | More useful than a false-positive rate, because "background correctly ignored" cannot be counted in detection |
| False-negative rate | Covered by recall | It equals 1 minus recall |
| Confusion matrix | Only for flags or cell types | Needs a true label for every cell |
| Mean Average Precision (mAP) | PyTorch model only | It needs a confidence score for each detection, which rule-based methods usually do not give |

## Method for the OpenCV version

1. **Choose labelled images.** They need a box around every cell. Record the source, licence and image count.
2. **Check the labels.** Public labels can have gaps. A [2024 study](https://arxiv.org/html/2407.13214v1) of the widely used BCCD dataset reports that many red blood cells are unlabelled. A correct detection of an unlabelled cell would then be scored as an error, so I will review and correct the test labels before scoring.
3. **Split the images.** Use one set for adjusting settings and keep the other untouched. If images come from the same patient or slide, keep them in the same set.
4. **Freeze the program.** Record the commit and settings, then run it once on the held-out set.
5. **Match detections to labels** one to one at an IoU of 0.5 or more. Leftover detections are false positives and leftover labels are missed cells.
6. **Report uncertainty.** Resample the images to get a 95% interval for each metric. Cells in one image are not independent, so resample whole images and not cells.
7. **Study the failures.** Group errors by cause: touching cells, edge cells, stain, focus.

## Comparing OpenCV with PyTorch

- Use the same held-out images, the same labels and the same matching rule for both.
- Choose the PyTorch confidence threshold on the tuning set, never on the held-out set.
- Compare F1 and counting error directly. Report mAP for the PyTorch model as extra information.
- Compare image by image, and give an interval for the difference.
- Record time per image on the same computer, since speed is part of the trade-off.

| Measure | OpenCV | PyTorch |
| --- | --- | --- |
| Precision | Not measured yet | Not built yet |
| Recall | Not measured yet | Not built yet |
| F1 score | Not measured yet | Not built yet |
| Mean absolute counting error | Not measured yet | Not built yet |
| False positives per image | Not measured yet | Not built yet |
| Time per image | Not measured yet | Not built yet |

## Evaluating the unusual cell flags

This needs a reliable label, normal or abnormal, for each cell. Without one, the honest options are to report how often the program raises a flag and to show examples. Abnormal cells are likely to be rare, so plain accuracy would be misleading: a program that never flags anything would still score well.

## Running the scoring script

`evaluate.py` uses only the Python standard library. It reads two CSV files, one with the labels and one with the detections. Both need the columns `image,x1,y1,x2,y2`. Images with no cells need a row with the image name and empty coordinates, so they still count.

```
python evaluate.py labels.csv detections.csv
python -m unittest test_evaluate.py
```

## References

- [TXL-PBC: a freely accessible labeled peripheral blood cell dataset](https://arxiv.org/html/2407.13214v1), including its review of label errors in BCCD
