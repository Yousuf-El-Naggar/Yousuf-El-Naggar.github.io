# Yousuf El-Naggar: engineering portfolio

I'm a third-year Electrical Engineering Co-op student at Dalhousie University in Halifax, Nova Scotia. My projects sit where electronics and software meet medicine: detecting blood cells in microscope images, and filtering EEG signals on a circuit board. I'm looking for a **Summer 2027 co-op**.

**[View the portfolio website](https://yousuf-el-naggar.github.io)**

[![Home page of the portfolio website](assets/screenshots/home.png)](https://yousuf-el-naggar.github.io)

## Projects

| Project | What it is | Tools | Status |
| --- | --- | --- | --- |
| [Blood cell detection and analysis](projects/blood-cell-detection/README.md) | Detects and counts blood cells in microscope images and flags unusual ones | Python, OpenCV | Working, formal evaluation not done yet |
| [Educational biosensing board](projects/surge-biosensing-board/README.md) | Analog bandpass filter for EEG signals. Third place, SURGE Innovation Hackathon | Analog design, MATLAB | Designed and analysed in theory, not tested in hardware |
| [Arduino embedded systems](projects/embedded-systems/README.md) | Sensor and input projects on the Arduino Nano | C, C++, AVR Assembly | Built, write-ups in progress |
| [Formula SAE electrical system](projects/fsae-electrical/README.md) | Part of the wiring scheme, and a check of the car's specifications against the rules | Electrical wiring, rules compliance | Team experience |
| [PyTorch imaging](projects/pytorch-imaging/README.md) | A learned detector to compare against my OpenCV program | PyTorch | Planned, not started |

## Where to start

- **Medical devices and instrumentation:** the [biosensing board](projects/surge-biosensing-board/README.md), then [Formula SAE](projects/fsae-electrical/README.md) for work against a written rule set.
- **Imaging, computer vision and machine learning:** [blood cell detection](projects/blood-cell-detection/README.md), then the [PyTorch plan](projects/pytorch-imaging/README.md).
- **Embedded systems:** the [Arduino projects](projects/embedded-systems/README.md).
- **Testing and validation:** the [evaluation plan](projects/blood-cell-detection/evaluation/README.md) for the blood cell detector, with a scoring script.

## Skills, and where I used them

| Skill | Where |
| --- | --- |
| Python, OpenCV | Blood cell detection |
| Analog filter design, circuit design | Biosensing board |
| MATLAB | Biosensing board, theoretical filter analysis |
| C, C++, AVR Assembly | Arduino projects |
| Sensors, multiplexers, keypads | Arduino projects |
| Electrical wiring, checking a design against a rule set | Formula SAE |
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

- Email: [youelnaggar@gmail.com](mailto:youelnaggar@gmail.com)
- LinkedIn: [yousuf-el-naggar](https://www.linkedin.com/in/yousuf-el-naggar/)
