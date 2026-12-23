# Blood cell detection and analysis

A Python and OpenCV program that finds and counts blood cells in microscope images, and alerts the user when a cell looks unusual.

| | |
| --- | --- |
| **Status** | Working |
| **Role** | All work (personal project) |
| **Tools** | Python, OpenCV |
| **Result** | Finds and counts cells. Accuracy not measured yet |

## Images

<img src="images/picture-1.svg" width="32%" alt="Placeholder: a microscope image">
<img src="images/program-output.png" width="32%" alt="Program output for one image, with the counts: 1 white blood cell, 32 red blood cells and 1 platelet">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: an unusual cell being flagged">

## Problem

Counting cells on a blood smear by eye is slow and repetitive, and two people can count the same image differently. The images also present practical difficulties. Cells touch and overlap, staining and lighting vary between images, and cells at the edge are cut off. A useful program must handle these conditions and still produce a count that can be verified.

### Objectives

- Detect individual blood cells in a microscope image.
- Count them.
- Flag cells that differ in appearance from the rest for manual review.
- Build a baseline that a machine learning model can later be compared against.

## Approach

![Pipeline: a microscope image goes to OpenCV cell detection, then counting, then a check for unusual cells, then an alert. A PyTorch detector is a planned addition.](../../assets/diagrams/blood-cell-pipeline.svg)

The program uses traditional computer vision. Its rules are written by hand, and nothing is learned from data.

1. **Load** a blood cell image from a public dataset.
2. **Detect** the cells with OpenCV.
3. **Count** the detected white blood cells, red blood cells and platelets.
4. **Check** each cell for features that look unusual.
5. **Alert** the user when a cell is flagged.

> **To be added:** the exact OpenCV operations in steps 2 and 4, their settings, and why I chose them over the alternatives.

### Rationale for a rule-based baseline

A rule-based version needs no training data, runs on any computer, and can be inspected when it makes a mistake. It also provides a fair baseline. If a trained model cannot outperform it on the same images, the added complexity is not justified.

### Dataset

> **To be added:** the dataset's name, source link, licence, number of images, image size, stain and magnification, and what its labels cover.

## Testing and results

Accuracy has not been measured, and no claim about it is made here. I have written an [evaluation plan](evaluation/README.md) covering which metrics suit this task, which do not, and how the OpenCV version will be compared with a PyTorch model.

| Measure | OpenCV version |
| --- | --- |
| Precision, recall and F1 score | Not measured yet |
| Counting error per image | Not measured yet |
| Unusual cell flags: sensitivity and specificity | Not measured yet |

### Unusual is not the same as abnormal

The program compares image patterns. It can say that a cell's appearance is different from the others. It cannot say why, and there are many harmless reasons: overlapping cells, uneven stain, poor focus, or a damaged smear.

A medical finding needs much more: expert-labelled data, testing on images from different labs and patients, a defined intended use, and regulatory review where it applies. Health Canada's guidance treats software intended to analyse medical images for a medical purpose as a [medical device](https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/software-medical-device-guidance-document.html).

**This is a student project. It is not a diagnostic tool and should not be used to make health decisions.**

### Limitations

- Accuracy has not been measured.
- Hand-set rules may not carry over to images with a different stain, lighting or magnification.
- Touching and overlapping cells are a known difficulty for this kind of method. In the [example output](images/program-output.png), some overlapping cells share one box, and some cells at the edges are not counted.
- What counts as "unusual" has not been checked against expert labels.

## Next steps

1. Document the current pipeline and its settings.
2. Run the evaluation plan and publish the results, including failures.
3. Start the [PyTorch version](../pytorch-imaging/README.md) and compare the two on the same images.

## References

- Health Canada, [Software as a Medical Device: definition and classification](https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/software-medical-device-guidance-document.html)
- OpenCV, [Image segmentation with the watershed algorithm](https://docs.opencv.org/3.4/d3/db4/tutorial_py_watershed.html), one common method for separating touching objects
