# Yousuf El-Naggar: engineering portfolio

I am a third-year Electrical Engineering Co-op student at Dalhousie University in Halifax, Nova Scotia. I design circuits and write software for biomedical applications, including blood cell detection in microscope images and analog filtering for EEG signals. I am seeking a **Summer 2027 co-op**.

**[View the portfolio website](https://yousuf-el-naggar.github.io)**

[![Home page of the portfolio website](assets/screenshots/home.png)](https://yousuf-el-naggar.github.io)

## Projects

| Project | What it is | Tools | Status |
| --- | --- | --- | --- |
| [Blood cell detection and analysis](projects/blood-cell-detection/README.md) | Detects and counts white blood cells, red blood cells and platelets in microscope images | Python, OpenCV | Working, tested on labelled images |
| [BiSy: a low-cost educational biosensing board](projects/surge-biosensing-board/README.md) | Board for learning about EEG. I took on the analog filter. Third place, SURGE NeuroHackathon | Analog design, MATLAB | Designed and analysed in theory, not tested in hardware |
| [Tremor measurement with a gyroscope](projects/tremor-measurement/README.md) | A wrist sensor that measures the frequency and strength of hand tremor | Arduino Nano, gyroscope, Python | Planned, not built yet |
| [ECG front end with on-chip heartbeat detection](projects/ecg-front-end/README.md) | A circuit for small heart signals, with heartbeat detection on an Arduino Nano | Analog design, PCB layout, C++ | Planned, not built yet |
| [PyTorch imaging](projects/pytorch-imaging/README.md) | A learned detector to compare against my OpenCV program | PyTorch | Planned, not started |

## Projects by area

- **Medical devices and instrumentation:** the [biosensing board](projects/surge-biosensing-board/README.md), then the [ECG front end](projects/ecg-front-end/README.md) I am planning.
- **Imaging, computer vision and machine learning:** [blood cell detection](projects/blood-cell-detection/README.md), then the [PyTorch plan](projects/pytorch-imaging/README.md).
- **Embedded systems:** the plans for the [tremor sensor](projects/tremor-measurement/README.md) and the [ECG front end](projects/ecg-front-end/README.md).
- **Testing and validation:** the [evaluation plan](projects/blood-cell-detection/evaluation/README.md) for the blood cell detector, with a scoring script, and the [ECG test targets](projects/ecg-front-end/README.md#testing-and-results).

## Technical skills

| Skill | Where |
| --- | --- |
| Python, OpenCV | Blood cell detection |
| Analog filter design, circuit design | Biosensing board |
| MATLAB | Biosensing board, theoretical filter analysis |
| C, C++, AVR Assembly | Earlier Arduino Nano work |
| Gyroscopes, ultrasonic sensors, multiplexers, keypads | Earlier Arduino Nano work |
| PyTorch | Learning now |

## How this repository is organized

```
index.html                 website home page
assets/                    styles, drawings, diagrams and screenshots
projects/<name>/README.md  full write-up for each project
projects/<name>/index.html the same write-up as a web page, built from the README
projects/_template/        starting point for a new project
tools/build.py             turns the READMEs into web pages
```

To add a project, copy `projects/_template`, fill in its README, add the project to the tables above and to `index.html`, then run:

```
pip install markdown
python tools/build.py
```

## Contact

- Resume: [PDF](assets/Yousuf-El-Naggar-Resume.pdf)
- Email: [youelnaggar@gmail.com](mailto:youelnaggar@gmail.com)
- LinkedIn: [yousuf-el-naggar](https://www.linkedin.com/in/yousuf-el-naggar/)
