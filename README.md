# PPE Detection with YOLO

A Python desktop demo that runs a trained **YOLO object detection model** on a webcam feed. A **PyQt6** interface displays annotated frames and highlights labels associated with missing personal protective equipment.

## Features

- Webcam capture and inference in a `QThread`, separate from the GUI thread.
- Annotated video frames displayed through Qt signals.
- A visual status panel and in-memory event list.
- A supplied model at `models/best.pt` and a training notebook.

## Architecture

```text
Webcam -> OpenCV frame capture -> YOLO inference
                                   |
                          Qt signals from worker
                                   |
                          PyQt6 video and status UI
```

`src/detector.py` loads the model, opens camera index `0`, runs inference with a confidence threshold of `0.4`, and emits frames and status information. `src/ui_main.py` manages the window, starts and stops the worker, and displays its output.

## Run locally

Use Python 3.10 or newer, a desktop environment, and an available webcam. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requierments.txt
python src/ui_main.py
```

The dependency filename is intentionally shown as it exists in the repository: `requierments.txt`. Start from the repository root so `models/best.pt` resolves correctly. Use the interface's start and stop controls to manage capture.

## Training

[`notebooks/ppe-model-train.ipynb`](notebooks/ppe-model-train.ipynb) contains the training workflow. Its dataset paths refer to a Kaggle environment and must be adapted for another environment. The training dataset is not included in this repository.

## Limitations and validation

The current status rule looks for missing-equipment keywords in detected class names. It does not associate each item of equipment with an individual person or establish that a workplace is safe. Detection quality depends on the supplied model, lighting, camera position, and dataset coverage.

Event messages are shown in memory; they are not a persistent audit log. No measured accuracy or frame-rate claim is made here. The source and entry points were reviewed for this documentation update; the webcam application and training notebook were not rerun.
