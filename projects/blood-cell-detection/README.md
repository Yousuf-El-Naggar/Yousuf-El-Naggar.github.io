# Blood cell detection and analysis

A Python and OpenCV program that finds and counts blood cells in microscope images, and alerts the user when a cell looks unusual.

| | |
| --- | --- |
| **Status** | Working |
| **My part** | Everything. It's a personal project |
| **Tools** | Python, OpenCV |
| **Result** | Finds and counts cells. Accuracy not measured yet |

## Pictures

<img src="images/picture-1.svg" width="32%" alt="Placeholder: a microscope image">
<img src="images/picture-2.svg" width="32%" alt="Placeholder: the program's output">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: an unusual cell being flagged">

## The problem

Counting cells on a blood smear by eye is slow and repetitive, and two people can count the same image differently. The images are also harder than they look. Cells touch and overlap, staining and lighting vary between images, and cells at the edge are cut off. A useful program has to cope with all of that and still give a count that can be checked.

### Goals

- Detect individual blood cells in a microscope image.
- Count them.
- Point out cells that look different from the rest, so a person can check them.
- Build a baseline that a machine learning model can later be compared against.

## What I did

![Pipeline: a microscope image goes to OpenCV cell detection, then counting, then a check for unusual cells, then an alert. A PyTorch detector is a planned addition.](../../assets/diagrams/blood-cell-pipeline.svg)

The program uses traditional computer vision, so its rules are written by hand and nothing is learned from data.

1. **Load** a blood cell image from a public dataset.
2. **Detect** the cells with OpenCV.
3. **Count** the detected cells.
4. **Check** each cell for features that look unusual.
5. **Alert** the user when a cell is flagged.

> **To be added:** the exact OpenCV operations in steps 2 and 4, their settings, and why I chose them over the alternatives.

### Why start without machine learning

A rule-based version needs no training data, runs on any computer, and can be inspected when it makes a mistake. It also gives a fair starting point. If a trained model can't beat it on the same images, the extra complexity isn't worth it.

### Dataset

> **To be added:** the dataset's name, source link, licence, number of images, image size, stain and magnification, and what its labels cover.

## Testing and results

I haven't measured accuracy yet, so I make no claim about it here. I've written an [evaluation plan](evaluation/README.md) covering which metrics fit this task, which don't, and how the OpenCV version will be compared with a PyTorch model.

| Measure | OpenCV version |
| --- | --- |
| Precision, recall and F1 score | Not measured yet |
| Counting error per image | Not measured yet |
| Unusual cell flags: sensitivity and specificity | Not measured yet |

### Unusual is not the same as abnormal

The program compares image patterns. It can say that a cell's appearance is different from the others. It can't say why, and there are many harmless reasons: overlapping cells, uneven stain, poor focus, or a damaged smear.

A medical finding needs much more: expert-labelled data, testing on images from different labs and patients, a defined intended use, and regulatory review where it applies. Health Canada's guidance treats software intended to analyse medical images for a medical purpose as a [medical device](https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/software-medical-device-guidance-document.html).

**This is a student project. It isn't a diagnostic tool and shouldn't be used to make health decisions.**

### Limits

- Accuracy hasn't been measured.
- Hand-set rules may not carry over to images with a different stain, lighting or magnification.
- Touching and overlapping cells are a known difficulty for this kind of method.
- What counts as "unusual" hasn't been checked against expert labels.

## What's next

1. Document the current pipeline and its settings.
2. Run the evaluation plan and publish the results, including failures.
3. Start the [PyTorch version](../pytorch-imaging/README.md) and compare the two on the same images.

## References

- Health Canada, [Software as a Medical Device: definition and classification](https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/software-medical-device-guidance-document.html)
- OpenCV, [Image segmentation with the watershed algorithm](https://docs.opencv.org/3.4/d3/db4/tutorial_py_watershed.html), one common method for separating touching objects
