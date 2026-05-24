# 4-Hour Applied YOLO Lab: Detection with a Ready Dataset

## Goal

Train a YOLO object detector to recognize three simple object classes:

- `circle`
- `square`
- `triangle`

The dataset is synthetic, already labeled, and designed to train quickly during a 4-hour practical class.

---

## Folder Structure

```text
yolo_4h_lab_ready/
├── data/
│   ├── images/
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   ├── labels/
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   └── dataset.yaml
├── train.py
├── infer.py
├── evaluate.py
├── requirements.txt
└── README.md
```

---

## Setup

Create an environment, then install the packages:

```bash
pip install -r requirements.txt
```

Check that YOLO can run:

```bash
yolo checks
```

---

## Step 1: Train

```bash
python train.py
```

Expected output:

```text
runs/shape_detector/weights/best.pt
```

For slow PCs, reduce the number of epochs in `train.py` from `20` to `10`.

---

## Step 2: Run Inference

```bash
python infer.py
```

Predicted images will be saved to:

```text
runs/predictions/
```

---

## Step 3: Evaluate

```bash
python evaluate.py
```

Students should record:

- Precision
- Recall
- mAP50
- mAP50-95

---

## Student Tasks

### Required

1. Train the YOLO model.
2. Run inference on the test images.
3. Save three successful detection examples.
4. Save one failure case and explain why it may have failed.
5. Report precision, recall, and mAP.

### Extension A: Threshold Experiment

Change the confidence threshold in `infer.py`:

```python
conf=0.25
```

Try:

```python
conf=0.10
conf=0.50
conf=0.75
```

Discuss how the output changes.

### Extension B: Training Experiment

Change the number of epochs in `train.py`:

```python
epochs=10
epochs=20
epochs=40
```

Compare the results.

### Extension C: Application Thinking

Answer briefly:

> If this were a real application, what would the objects be, and what practical problem would this detector solve?

Examples:

- Detecting balls and players in sports videos
- Detecting traffic signs
- Detecting defects in manufacturing
- Detecting cells or lesions in medical images

---

## Suggested 4-Hour Schedule

| Time | Activity |
|---|---|
| 0:00–0:30 | Explain dataset, labels, and YOLO pipeline |
| 0:30–1:30 | Training |
| 1:30–2:15 | Inference and visualization |
| 2:15–3:00 | Evaluation |
| 3:00–3:45 | Threshold / epoch experiment |
| 3:45–4:00 | Short presentation or report |

---

## Deliverables

Each group submits:

1. `best.pt`
2. Three successful prediction images
3. One failure case
4. A short report, maximum 1 page
5. Metrics table

---

## Instructor Notes

This lab intentionally uses a simple synthetic dataset. The aim is not to produce a publishable detector, but to let students experience the complete applied pipeline:

```text
dataset → training → inference → evaluation → interpretation
```

After this lab, the instructor can show how the same workflow transfers to real datasets such as sports videos, autonomous driving, medical imaging, or robot vision.
