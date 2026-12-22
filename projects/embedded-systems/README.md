# Arduino embedded systems

Projects built on the Arduino Nano that read sensors and user input, written in C, C++ and AVR Assembly.

| | |
| --- | --- |
| **Status** | Built. Individual write-ups in progress |
| **Board** | Arduino Nano |
| **Languages** | C, C++, AVR Assembly |
| **Parts** | Gyroscopes, ultrasonic sensors, multiplexers, keypads |

![Parts used across my Arduino projects: gyroscope, ultrasonic sensor, multiplexer and keypad, around an Arduino Nano.](../../assets/diagrams/embedded-parts.svg)

## The engineering in each part

| Part | The problem it poses |
| --- | --- |
| Gyroscope | It measures how fast something turns, not its angle. Adding up the readings gives an angle, but small errors add up too, so it drifts |
| Ultrasonic sensor | Distance comes from timing an echo. The program has to measure microseconds and cope with an echo that never returns |
| Multiplexer | Several signals share one pin. The program has to select a channel, let it settle, then read |
| Keypad | Keys are wired as a grid to save pins. The program scans the rows and columns, and has to ignore contact bounce |

## Why Assembly as well as C and C++

C and C++ are faster to write and easier to maintain. AVR Assembly shows what the processor actually does: which registers are used, and how many clock cycles each step takes.

## Projects

> **To be added:** one folder per project, each with a wiring diagram, commented code, a photo or short video, and one measurement, such as measured distance against true distance.

## Link to medical devices

Reading a sensor on time, handling bad readings and sharing limited pins are everyday problems in embedded medical devices too.
