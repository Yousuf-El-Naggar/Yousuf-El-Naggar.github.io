# BiSy: a low-cost educational biosensing board

The idea that won us **third place** in the SURGE NeuroHackathon.

## The story

### 1. Why we wanted to build our own

At the hackathon, teams were offered the [OpenBCI Cyton](https://shop.openbci.com/products/cyton-biosensing-board-8-channel), an 8-channel board that reads EEG, the electrical activity of the brain. It is really expensive: it sells for **US$1,249**.

<div class="figs n1">
<figure><img src="images/openbci-cyton.jpg" width="600" height="600" alt="Front of the OpenBCI Cyton, a white eight-sided circuit board with gold electrode pins along the top"><figcaption>The OpenBCI Cyton. Photo: <a href="https://shop.openbci.com/products/cyton-biosensing-board-8-channel">OpenBCI</a></figcaption></figure>
</div>

That is a lot of money for a student who just wants to learn. As engineering students, we thought we could make a filter ourselves that would work somewhat as effectively, using parts we already had. The filter is only one part of what a full board does, and we have not tested ours against one.

### 2. Our idea

We came up with BiSy, a board that students can use to learn about EEG. We wanted it to be:

- **Modular:** each stage can be understood or swapped on its own
- **Accessible:** built around common parts
- **Educational:** students learn how EEG works by using it
- **Expandable:** it can be scaled up

![The four planned stages: acquire with a differential amplifier, filter with low-pass and high-pass stages and gain, digitize with a high-resolution ADC, then process and send with an ESP and microprocessor. Only the filter was laid out on a breadboard.](../../assets/diagrams/bisy-stages.svg)

### 3. Building the filter

I took on the filter because it was really intriguing and I wanted the challenge. It has three main jobs:

- **High-pass:** reduces slow drift
- **Low-pass:** reduces fast noise
- **Gain:** makes the cleaned signal bigger

We laid it out on a breadboard with op-amps, resistors and capacitors.

This is the circuit we were aiming for, in theory:

![Schematic of the filter in six stages: input buffer, high-pass, buffer, low-pass, and two gain stages, using four op-amps.](../../assets/diagrams/bisy-schematic.svg)

The high-pass and low-pass are each one resistor and one capacitor. The op-amps between them stop one stage from affecting the next, and the last two make the signal bigger.

### 4. The problem

I didn't have the right peripherals to make the filter. I could only use what was in my second-year lab kit.

<div class="figs n1 wide">
<figure><img src="images/lab-kit.jpg" width="1400" height="986" alt="A box of lab kit parts: breadboards, a case of resistors and LEDs, small bags of components, jumper wires and a USB cable"><figcaption>My lab kit</figcaption></figure>
</div>

That is why I needed so many amplifiers, and why the circuit looks so confusing.

### 5. Virtual demo

With the hardware we had, a physical demo wasn't possible. We showed what the filter should do in MATLAB instead.

<div class="figs n1 wide">
<figure><img src="images/before-after.png" width="1830" height="863" alt="MATLAB plots of a signal before and after filtering. Slow drift near 0.25 Hz and hum at 60 Hz are lower afterwards, while the 4 to 30 Hz range is almost unchanged."><figcaption>A noisy test signal before and after the filter, in MATLAB</figcaption></figure>
</div>

| Part of the signal | How much is left |
| --- | --- |
| Slow drift, 0.25 Hz | 33% |
| Alpha brain waves, 10 Hz | **93%** |
| Power line hum, 60 Hz | 46% |

<div class="figs n1 wide">
<figure><img src="images/filter-response.png" width="1878" height="810" alt="MATLAB plot of filter gain against frequency, with bars showing 33 percent remaining at 0.25 Hz, 93 percent at 10 Hz and 46 percent at 60 Hz."><figcaption>The predicted response. These numbers come from software and were not measured on the circuit</figcaption></figure>
</div>

### 6. Pitching it and placing third

Each team had up to 10 minutes to present, then 5 minutes of questions. We presented BiSy to a panel of specialist judges and placed third.

The pitch went really well. The judges all really liked the idea, and we were able to answer all their questions easily.

### 7. What comes next

1. Get the filter working on the breadboard.
2. Add the electrodes and differential amplifier.
3. Add the ADC, ESP32 and microprocessor.
4. Move to a custom circuit board with a simple app, and bring the cost down.

## Final thoughts and what I learned

This was my first hackathon. I learned that solving a real problem and having a proof of concept are way more important than having some crazy, outlandish idea that isn't feasible.

I also learned that how you pitch something makes a large difference.

## References

- OpenBCI, [Cyton Biosensing Board](https://shop.openbci.com/products/cyton-biosensing-board-8-channel). Price checked December 2026. The photo of the board is credited to OpenBCI
- SURGE NeuroTech Club, [hackathon repository](https://github.com/SURGE-NeuroTech-Club/Neurohack-Fall-2026)
