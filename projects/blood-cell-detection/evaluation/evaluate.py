"""Score cell detections against labelled boxes.

Usage: python evaluate.py labels.csv detections.csv [--iou 0.5]
CSV columns: image,x1,y1,x2,y2. Leave the coordinates empty for an image with no cells.
"""
import argparse
import csv
import random


def read_boxes(path):
    images = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            boxes = images.setdefault(row["image"], [])
            if row["x1"].strip():
                box = tuple(float(row[k]) for k in ("x1", "y1", "x2", "y2"))
                if box[2] <= box[0] or box[3] <= box[1]:
                    raise ValueError(f"Box has no area in {row['image']}: {box}")
                boxes.append(box)
    return images


def iou(a, b):
    width = min(a[2], b[2]) - max(a[0], b[0])
    height = min(a[3], b[3]) - max(a[1], b[1])
    if width <= 0 or height <= 0:
        return 0.0
    overlap = width * height
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return overlap / (area(a) + area(b) - overlap)


def count_matches(labels, detections, threshold):
    """Largest number of one-to-one pairs whose IoU reaches the threshold."""
    options = [[j for j, d in enumerate(detections) if iou(l, d) >= threshold] for l in labels]
    owner = {}

    def assign(i, seen):
        for j in options[i]:
            if j not in seen:
                seen.add(j)
                if j not in owner or assign(owner[j], seen):
                    owner[j] = i
                    return True
        return False

    return sum(assign(i, set()) for i in range(len(labels)))


def score_images(labels, detections, threshold=0.5):
    """One (true positives, false positives, missed cells) entry per labelled image."""
    unknown = set(detections) - set(labels)
    if unknown:
        raise ValueError(f"Detections for images with no labels: {sorted(unknown)}")
    rows = []
    for image, truth in labels.items():
        found = detections.get(image, [])
        tp = count_matches(truth, found, threshold)
        rows.append((tp, len(found) - tp, len(truth) - tp))
    return rows


def summarize(rows):
    tp, fp, fn = (sum(r[k] for r in rows) for k in range(3))
    count_errors = [r[1] - r[2] for r in rows]  # detected minus labelled
    ratio = lambda a, b: a / b if b else float("nan")
    return {
        "precision": ratio(tp, tp + fp),
        "recall": ratio(tp, tp + fn),
        "f1": ratio(2 * tp, 2 * tp + fp + fn),
        "mean absolute count error": ratio(sum(map(abs, count_errors)), len(rows)),
        "mean count bias": ratio(sum(count_errors), len(rows)),
        "false positives per image": ratio(fp, len(rows)),
    }


def intervals(rows, repeats=2000, seed=0):
    """95% intervals from resampling whole images."""
    rng = random.Random(seed)
    runs = [summarize(rng.choices(rows, k=len(rows))) for _ in range(repeats)]
    result = {}
    for name in runs[0]:
        values = sorted(r[name] for r in runs if r[name] == r[name])
        if values:
            result[name] = (values[int(0.025 * len(values))], values[int(0.975 * (len(values) - 1))])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("labels")
    parser.add_argument("detections")
    parser.add_argument("--iou", type=float, default=0.5)
    args = parser.parse_args()
    if not 0 < args.iou <= 1:
        parser.error("--iou must be above 0 and at most 1")
    rows = score_images(read_boxes(args.labels), read_boxes(args.detections), args.iou)
    if not rows:
        parser.error("the labels file has no images")
    ranges = intervals(rows)
    print(f"{len(rows)} images, IoU threshold {args.iou}")
    for name, value in summarize(rows).items():
        low, high = ranges.get(name, (float("nan"),) * 2)
        print(f"{name:<28}{value:8.3f}   95% interval {low:.3f} to {high:.3f}")


if __name__ == "__main__":
    main()
