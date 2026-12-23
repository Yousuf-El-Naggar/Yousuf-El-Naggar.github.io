# PyTorch blood cell detection

**Planned. Development has not started, and there are no results yet.**

A machine learning detector that extends my [OpenCV blood cell program](../blood-cell-detection/README.md). The aim is to determine whether a trained model detects cells more reliably, and whether it can help pick out unusual ones.

| | |
| --- | --- |
| **Status** | Planned. Not started |
| **Role** | All work (personal project) |
| **Tools** | PyTorch, torchvision, Python |
| **Result** | None yet |

## Images

<img src="images/picture-1.svg" width="32%" alt="Placeholder: labelled training data">
<img src="images/picture-2.svg" width="32%" alt="Placeholder: the model diagram">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: the comparison with OpenCV">

## Problem

On the same images, does a trained detector make fewer errors than hand-written rules, and on which kinds of image is the difference greatest?

### Objectives

- Train a detector for blood cells on public, labelled images.
- Compare it fairly with the OpenCV version.
- Study whether it can separate usual from unusual cells, if suitable labels exist.

## Planned approach

![Planned flow: labelled images, then training, then a tested detector, then a comparison with the OpenCV version. Every stage is marked as planned.](../../assets/diagrams/pytorch-plan.svg)

1. **Start from a pretrained model.** Labelled blood cell sets are small, so fine-tuning is more realistic than training from scratch. The [torchvision detection tutorial](https://docs.pytorch.org/tutorials/intermediate/torchvision_tutorial.html) is my starting point.
2. **Keep the first version simple.** One model, one class ("cell") and the default settings, so there is a working result to improve.
3. **Use augmentation that matches reality.** Flips, rotations, and small brightness and colour changes, because smears have no fixed orientation and staining varies.
4. **Treat unusual cells as a separate step.** It is a different problem with different labels, and it depends on a working detector.

### Model architecture

> **To be added:** the architecture diagram, once a model has been chosen and trained.

## Testing and results

The metrics, matching rule and comparison method are fixed in advance in the [evaluation plan](../blood-cell-detection/evaluation/README.md). This model will also report mean Average Precision, because it gives a confidence score for each detection.

The OpenCV scores are for white cells, red cells and platelets, in that order, on 400 held-out images.

| Measure | OpenCV | PyTorch |
| --- | --- | --- |
| F1 score | 0.96, 0.78, 0.69 | Not built yet |
| Mean absolute counting error (cells per image) | 0.06, 1.69, 0.36 | Not built yet |
| Mean Average Precision | Not applicable | Not built yet |
| Time per image | Not measured yet | Not built yet |

### Risks

| Risk | Plan |
| --- | --- |
| Labels are incomplete | Review the test labels by hand before scoring |
| The model memorizes a small dataset | Watch the validation loss, use augmentation, and stop early |
| It only works on one dataset | Test on images from a second source |
| No reliable labels for abnormal cells | Report detection only, and make no claim about abnormality |

## Next steps

- [ ] Finish the PyTorch basics: tensors, datasets, training loops
- [ ] Evaluate the OpenCV version, so there is a baseline
- [ ] Choose a dataset, check its labels and licence, and fix the split
- [ ] Overfit a handful of images, to prove the training code works
- [ ] Train the first full model
- [ ] Compare both versions on the held-out images
- [ ] Study the failures and write up the results
- [ ] Investigate the classification of unusual cells

## References

- PyTorch, [Object detection fine-tuning tutorial](https://docs.pytorch.org/tutorials/intermediate/torchvision_tutorial.html)
