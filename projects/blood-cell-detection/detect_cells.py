#import libraries
import os

import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
from skimage.filters import threshold_multiotsu
from skimage.feature import peak_local_max


# ---------- size settings (for ~360 px wide images, red cells ~65 px across) ----------
KERNEL_SIZE = 3          # small kernel for cleaning up masks
LOBE_JOIN = 9            # kernel size that joins the lobes of one white cell nucleus
MIN_AREA = 170           # red cells smaller than this are noise
WBC_MIN_AREA = 600       # dark blobs bigger than this = white blood cell
PLATELET_MIN_AREA = 60   # dark blobs between this and WBC_MIN_AREA = platelet
MIN_DISTANCE = 20        # ~ red cell radius: stops one cell getting two watershed peaks
PEAK_MIN = 10            # a peak must be at least this far from the cell edge
MARKER_RADIUS = 4        # size of each watershed seed
WBC_BOX_GROW = 1.1       # nucleus box -> whole white cell box
PLATELET_BOX_MIN = 30    # platelets are tiny: pad their box up to this size


def my_detect(path, show=False):
    """Return {"WBC": [(x,y,w,h)...], "RBC": [...], "Platelets": [...]}.
    show=True plots each step."""
    #Images
    img = cv.imread(path, cv.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Couldn't load {path}")
    h_img, w_img = img.shape

    # smooth noise before thresholding
    blur = cv.GaussianBlur(img, (5, 5), 0)

    #multiotsu thresholding into 3 regions
    # np.digitize labels darkest pixels 0, so:
    # 0 = darkest (white blood cell nuclei), 1 = mid (red blood cells), 2 = brightest (background)
    thresholds = threshold_multiotsu(blur)
    regions = np.digitize(blur, bins=thresholds)

    if show:
        fig, ax = plt.subplots(nrows=1, ncols=3, figsize=(10, 3.5))
        ax[0].imshow(img, cmap='gray')
        ax[0].set_title('Original')
        ax[0].axis('off')
        ax[1].hist(blur.ravel(), bins=255)
        ax[1].set_title('Histogram')
        for thresh in thresholds:
            ax[1].axvline(thresh, color='r')
        ax[2].imshow(regions, cmap='jet')
        ax[2].set_title('Multi-Otsu result')
        ax[2].axis('off')
        plt.subplots_adjust()
        plt.show()

    # one binary mask per cell type
    wbc_mask = (regions == 0).astype(np.uint8) * 255
    # a red cell is everything that isn't background
    rbc_mask = (regions <= 1).astype(np.uint8) * 255

    # clean up: open removes small specks, close fills small holes inside cells
    kernel = np.ones((KERNEL_SIZE, KERNEL_SIZE), np.uint8)
    wbc_mask = cv.morphologyEx(wbc_mask, cv.MORPH_OPEN, kernel, iterations=1)
    rbc_mask = cv.morphologyEx(rbc_mask, cv.MORPH_OPEN, kernel, iterations=2)
    rbc_mask = cv.morphologyEx(rbc_mask, cv.MORPH_CLOSE, kernel, iterations=2)

    # fill the pale centers of red cells so each cell is one solid blob
    filled, _ = cv.findContours(rbc_mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    rbc_mask = np.zeros_like(rbc_mask)
    cv.drawContours(rbc_mask, filled, -1, 255, -1)

    # white blood cell nuclei have several lobes: a big close joins the lobes of one cell
    big_kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (LOBE_JOIN, LOBE_JOIN))
    wbc_mask = cv.morphologyEx(wbc_mask, cv.MORPH_CLOSE, big_kernel, iterations=1)

    # sort the dark blobs: big = white blood cell, small = platelet
    dark_blobs, _ = cv.findContours(wbc_mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    wbc_cells = [c for c in dark_blobs if cv.contourArea(c) > WBC_MIN_AREA]
    platelets = [c for c in dark_blobs if PLATELET_MIN_AREA < cv.contourArea(c) <= WBC_MIN_AREA]

    # take the white blood cells and platelets (plus a margin) out of the red cell mask,
    # so they don't get counted as red cells or skew the watershed
    wbc_region = np.zeros_like(rbc_mask)
    for c in wbc_cells + platelets:
        hull = cv.convexHull(c)
        cv.drawContours(wbc_region, [hull], -1, 255, -1)
    wbc_region = cv.dilate(wbc_region, kernel, iterations=3)
    rbc_mask[wbc_region == 255] = 0

    # ---------- watershed: split touching red blood cells ----------
    # 1. distance transform: each pixel = distance to the nearest background pixel,
    #    so every cell's center becomes a peak
    dist = cv.distanceTransform(rbc_mask, cv.DIST_L2, 5)

    # 2. sure foreground = the peaks (cell centers). One peak per cell = one marker per cell.
    #    peak_local_max finds each local peak, so small and big cells both get one.
    peaks = peak_local_max(dist, min_distance=MIN_DISTANCE, threshold_abs=PEAK_MIN, labels=rbc_mask)
    sure_fg = np.zeros_like(rbc_mask)
    for r, c in peaks:
        cv.circle(sure_fg, (int(c), int(r)), MARKER_RADIUS, 255, -1)

    # 3. sure background = a bit beyond the cells
    sure_bg = cv.dilate(rbc_mask, kernel, iterations=3)

    # 4. unknown = the band between them, where watershed decides the borders
    unknown = cv.subtract(sure_bg, sure_fg)

    # 5. label each peak as its own marker; background = 1, unknown = 0
    n_markers, markers = cv.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0

    # 6. flood from the markers; where two cells meet, watershed draws a border (-1)
    img_color = cv.cvtColor(img, cv.COLOR_GRAY2BGR)
    markers = cv.watershed(img_color, markers)

    # each label > 1 is one separated red blood cell
    rbc_cells = []
    for label in range(2, markers.max() + 1):
        cell = (markers == label).astype(np.uint8) * 255
        cnts, _ = cv.findContours(cell, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        if cnts and cv.contourArea(cnts[0]) > MIN_AREA:
            rbc_cells.append(cnts[0])

    # ---------- boxes ----------
    def square_box(cnt, grow=1.0, min_side=0):
        """Square box around a contour, grown by `grow` and at least `min_side` wide."""
        x, y, w, h = cv.boundingRect(cnt)
        side = max(max(w, h) * grow, min_side)
        cx, cy = x + w / 2, y + h / 2
        x1, y1 = max(0, int(cx - side / 2)), max(0, int(cy - side / 2))
        x2, y2 = min(w_img, int(cx + side / 2)), min(h_img, int(cy + side / 2))
        return (x1, y1, x2 - x1, y2 - y1)

    boxes = {
        # the nucleus is the dark part; the white cell itself is a bit bigger
        "WBC": [square_box(c, grow=WBC_BOX_GROW) for c in wbc_cells],
        "RBC": [cv.boundingRect(c) for c in rbc_cells],
        "Platelets": [cv.boundingRect(c) if max(cv.boundingRect(c)[2:]) >= PLATELET_BOX_MIN
                      else square_box(c, min_side=PLATELET_BOX_MIN) for c in platelets],
    }

    if show:
        print("White blood cells:", len(boxes["WBC"]))
        print("Red blood cells:", len(boxes["RBC"]))
        print("Platelets:", len(boxes["Platelets"]))

        img_copy = cv.cvtColor(cv.imread(path), cv.COLOR_BGR2RGB)
        img_copy[markers == -1] = (255, 255, 0)   # yellow = watershed borders
        colors = {"RBC": (255, 0, 0), "WBC": (0, 0, 255), "Platelets": (0, 160, 0)}
        names = {"RBC": "R", "WBC": "W", "Platelets": "P"}
        for k, bs in boxes.items():
            for i, (x, y, w, h) in enumerate(bs):
                cv.rectangle(img_copy, (x, y), (x + w, y + h), colors[k], 2)
                cv.circle(img_copy, (x + w // 2, y + h // 2), 3, colors[k], -1)
                cv.putText(img_copy, f"{names[k]}{i}", (x, max(10, y - 3)),
                           cv.FONT_HERSHEY_SIMPLEX, 0.4, colors[k], 1)

        plt.figure(figsize=(7, 7))
        plt.imshow(img_copy)
        plt.title(f"WBC: {len(boxes['WBC'])}   RBC: {len(boxes['RBC'])}   "
                  f"Platelets: {len(boxes['Platelets'])}")
        plt.axis('off')
        plt.show()

    return boxes


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    my_detect(os.path.join(here, "txl-pbc", "images", "0b39a4d6aea6563c8db6d140f649711e.png"),
              show=True)
