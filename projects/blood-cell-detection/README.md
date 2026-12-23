# Blood cell detection and analysis

A Python and OpenCV program that finds and counts white blood cells, red blood cells and platelets in microscope images.

| | |
| --- | --- |
| **Status** | Working. PyTorch version next |
| **Role** | Personal project. AI use is [described below](#how-i-used-ai) |
| **Tools** | Python, OpenCV, scikit-image |

## Results

Tested on 400 labelled images that were never used for tuning. They come from the PBC part of the [TXL-PBC dataset](https://github.com/lugan113/TXL-PBC_Dataset). A detection counts as correct when its box overlaps a labelled box by at least 0.5.

| Cell type | Precision | Recall | F1 | Count error |
| --- | --- | --- | --- | --- |
| White blood cells | 0.94 | 0.97 | **0.96** | 5% |
| Red blood cells | 0.76 | 0.79 | **0.78** | 14% |
| Platelets | 0.68 | 0.69 | **0.69** | 33% |

The method does much worse on images from other sources. [Step 8](#8-measuring-accuracy) has those scores.

## How I got there

### 1. Starting point

<div class="figs n2">
<figure><img src="images/python-course.png" width="1400" height="859" alt="Screenshot of the YouTube video Learn Python - Full Course for Beginners."><figcaption><a href="https://www.youtube.com/watch?v=rfscVS0vtbw">Learn Python - Full Course for Beginners</a>, freeCodeCamp.org</figcaption></figure>
<figure><img src="images/opencv-docs.png" width="1400" height="859" alt="Screenshot of the Image Thresholding tutorial in the OpenCV documentation."><figcaption><a href="https://docs.opencv.org/5.0/py_tutorials/py_imgproc/py_thresholding/py_thresholding.html">Image Thresholding</a>, OpenCV-Python tutorials</figcaption></figure>
</div>

I learned Python from scratch with a YouTube course, then worked through the OpenCV docs.

### 2. Simple thresholding

<div class="figs n1">
<figure><img src="images/simple-thresholds.png" width="1102" height="786" alt="Six panels: the original colour smear, then BINARY, BINARY_INV, TRUNC, TOZERO and TOZERO_INV. Most are nearly blank."><figcaption>The basic threshold types on a BCCD image. Red and blue are swapped in these colours, because OpenCV and matplotlib order them differently</figcaption></figure>
</div>

I tried BINARY, TRUNC, TOZERO and the other basic types on a colour smear. Almost nothing separated cleanly, so I knew there had to be a different way.

### 3. Global threshold and Otsu, with a Gaussian blur

<div class="figs n2">
<figure><img src="images/otsu-bccd.png" width="1124" height="820" alt="Global threshold, Otsu, and Otsu after a Gaussian blur on a BCCD image, each with its histogram. The cells merge into dark patches."><figcaption>BCCD image: messy</figcaption></figure>
<figure><img src="images/otsu-pbc.png" width="1086" height="1131" alt="The same three methods on a PBC image. Otsu separates the cells from the background."><figcaption>PBC image: clean</figcaption></figure>
</div>

On the BCCD image, Otsu gives a messy result. On a cleaner image, it outlines the cells well. But Otsu only splits an image into two categories, which made it hard to tell red blood cells and platelets apart.

### 4. Local thresholds: Niblack, Sauvola and adaptive

<div class="figs n2">
<figure><img src="images/local-thresholds.png" width="1000" height="894" alt="Four panels: the original smear, a global threshold, Niblack and Sauvola. Niblack fills the image with noise and Sauvola keeps only fragments."><figcaption>Global, Niblack and Sauvola thresholds</figcaption></figure>
<figure><img src="images/adaptive.png" width="644" height="506" alt="Adaptive threshold result: a dark image with only small fragments of cell edges."><figcaption>Adaptive threshold</figcaption></figure>
</div>

After doing a lot of research into different methods, I saw on some websites that CS students used Niblack's and Sauvola's methods. I was disappointed by the results, because they pick up edges and noise instead of whole cells.

### 5. First detection: contours and centers

<div class="figs n1">
<figure><img src="images/first-detection.png" width="1080" height="1089" alt="A smear with green contours around the cells and a small marked center in each one."><figcaption>Contours in green, with a center marked on each cell</figcaption></figure>
</div>

I used Otsu, then drew contours and marked the center of each cell. To tell the cells apart, I thought I could measure the distance from the center and sort them into categories based on that. It didn't work that well either.

### 6. The breakthrough: multi-Otsu

<div class="figs n1 wide">
<figure><img src="images/multi-otsu-histogram.png" width="1550" height="546" alt="The original smear, its histogram with two threshold lines, and the multi-Otsu result with the nucleus in blue, the red cells in green and the background in dark red."><figcaption>The two thresholds (red lines) split the histogram into three classes: nuclei in blue, red cells in green and background in dark red</figcaption></figure>
</div>

Multi-Otsu was the big breakthrough. It uses a second threshold to add a third category, which separated white blood cells and platelets from red blood cells.

### 7. The final pipeline

![Pipeline: a greyscale microscope image is split into three brightness classes with multi-Otsu, cleaned up, separated with watershed, and counted by cell type. A planned PyTorch detector will be compared on the same images.](../../assets/diagrams/blood-cell-pipeline.svg)

1. **Clean up** the masks using methods from the OpenCV library, and fill the pale centers of the red cells so each one is a solid shape.
2. **Join** the lobes of each nucleus.
3. **Sort** the dark shapes by size: a large one is a white cell and a small one is a platelet.
4. **Split** touching red cells with watershed, starting from the center of each cell.

The full code is in the [detect program](detect_cells.py).

<div class="figs n1 wide">
<figure><img src="images/pipeline-steps.png" width="1791" height="1261" alt="Six panels: three classes, cleaned red cells, nuclei and platelets, distance map with centers, regions after watershed, and the labelled result."><figcaption>Each step of the final program on one image</figcaption></figure>
</div>

<div class="figs n1 wide">
<figure><img src="images/program-output.png" width="1440" height="1452" alt="Final labelled result for one image, with the white cell, red cells and platelet boxed"><figcaption>The final labelled result on a clean image. Step 8 shows typical results, with their mistakes</figcaption></figure>
</div>

### 8. Measuring accuracy

I scored the program against TXL-PBC, which has 1,260 images from four sources. The settings were chosen on 100 images, and the scores at the top come from 400 others.

**My original code only catered for the one image I was testing on.** I had to rescale all the size settings so I could see if my techniques actually worked on the full dataset. These are the F1 scores on the same 400 images:

| Cell type | Original settings | Resized settings |
| --- | --- | --- |
| White blood cells | 0.00 | 0.96 |
| Red blood cells | 0.00 | 0.78 |
| Platelets | 0.02 | 0.69 |

**The method does not carry over to every source.** These are the F1 scores with the resized settings:

| Source | Images | White cells | Red cells | Platelets |
| --- | --- | --- | --- | --- |
| PBC | 500 | 0.96 | 0.78 | 0.70 |
| Raabin-WBC | 500 | 0.31 | 0.47 | 0.00 |
| BCDD | 100 | 0.38 | 0.47 | 0.00 |
| BCCD | 160 | 0.30 | 0.38 | 0.13 |
| All of TXL-PBC | 1,260 | 0.45 | 0.57 | 0.23 |

These are typical images, picked because each has the median score for its source. The real labels are on the left and my output is on the right.

<div class="figs n4">
<figure><img src="images/example-pbc.png" width="1210" height="616" alt="Real labels beside the program output for one PBC image."><figcaption><strong>PBC:</strong> finds the white cell and nearly all red cells. Two overlapping cells share one box</figcaption></figure>
<figure><img src="images/example-raabin.png" width="1210" height="616" alt="Real labels beside the program output for one Raabin-WBC image."><figcaption><strong>Raabin-WBC:</strong> extra white cell boxes appear on dark red cells</figcaption></figure>
<figure><img src="images/example-bcdd.png" width="1210" height="616" alt="Real labels beside the program output for one BCDD image."><figcaption><strong>BCDD:</strong> crowded red cells merge into big blobs</figcaption></figure>
<figure><img src="images/example-bccd.png" width="1210" height="616" alt="Real labels beside the program output for one BCCD image."><figcaption><strong>BCCD:</strong> red cells get split into small fragments</figcaption></figure>
</div>

The sources differ in stain, and also in image size and how crowded the cells are.

### 9. Next step: PyTorch

I will train a model and score it with the same evaluation code. The plan is on the [PyTorch page](../pytorch-imaging/README.md).

## Final thoughts and what I learned

This project was really tedious and difficult. At the start, I didn't know how to get the images to threshold properly, and my results were terrible in the beginning. Through multi-Otsu, cleaning the images and watershed, I was able to figure it out.

## How I used AI

I built the thresholding steps (1 to 6) myself through trial and error. I used Claude (an AI assistant) to:

- build the evaluation that compares my detections with labelled images
- debug and refine the final pipeline, including the watershed step and how cells are sorted by size
- adapt the size settings to smaller images, adjust the boxes, and write the search that chose the final settings

## References

- Steps 2 and 4, and the first image in step 3: [BCCD dataset](https://github.com/Shenggan/BCCD_Dataset) (MIT licence). The other cell images are from TXL-PBC (MIT licence). Steps 3, 5 and 6 were redrawn on a TXL-PBC image, because my first test image was a stock photo
- Gan, Li and Wang, [A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources](https://doi.org/10.1038/s41597-025-05980-z), *Scientific Data*, 2025. This is the TXL-PBC dataset
