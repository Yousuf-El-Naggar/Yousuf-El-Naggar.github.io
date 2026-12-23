# ECG front end with on‑chip heartbeat detection

**Planned. Nothing has been built or measured yet.** A circuit that amplifies and cleans up a heart signal, and an Arduino Nano that finds each heartbeat by itself, without a computer.

| | |
| --- | --- |
| **Status** | Planned for winter break |
| **My part** | Everything. It's a personal project |
| **Tools** | LTspice, KiCad, Arduino Nano, C++, Python |
| **Result** | None yet |

## Pictures

<img src="images/picture-1.svg" width="32%" alt="Placeholder: the circuit schematic">
<img src="images/picture-2.svg" width="32%" alt="Placeholder: the breadboard build">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: heartbeats on the oscilloscope">

## The problem

An ECG signal is only about 1 mV. Interference from 60 Hz mains wiring can be much larger, and the electrodes add a slow offset of their own. The circuit has to bring out the small signal and hold back the rest. Then the software has to find every heartbeat on a chip with little memory and no floating-point hardware.

### Goals

- Design an amplifier and filters for a 1 mV signal.
- Detect heartbeats on the Arduino Nano in real time.
- Set targets first, then test against each one.
- Lay out a circuit board once the breadboard version works.

## What I'll do

![Planned signal path: a test signal of about 1 mV, an amplifier that rejects 60 Hz pickup, filters that keep 0.5 to 40 Hz, and an Arduino Nano that finds each heartbeat.](../../assets/diagrams/ecg-signal-path.svg)

1. **Amplify.** An instrumentation amplifier boosts the difference between its two inputs and rejects what they share, which is where most 60 Hz pickup appears.
2. **Filter.** Analog filters keep roughly 0.5 to 40 Hz. That removes slow drift below and noise above.
3. **Sample.** The Nano reads the signal at a steady rate. Uneven timing would distort the beat intervals.
4. **Detect.** The program looks for the sharp spike in each heartbeat, using whole-number arithmetic to stay fast.

I'll simulate the circuit in LTspice before building it, so I have a prediction to compare with each measurement.

### Safety

Every test uses simulated or recorded signals, so nobody needs to be connected to the circuit. This is a learning prototype and not a medical device.

## Testing and results

These are targets, set before the design. None has been measured yet.

| Requirement | Target | How I'll test it | Result |
| --- | --- | --- | --- |
| Gain | Within 5% of the design | 1 mV sine wave | Not yet |
| Bandwidth | 0.5 to 40 Hz, corners within 10% | Frequency sweep | Not yet |
| Rejection of 60 Hz common to both inputs | At least 80 dB | Same signal on both inputs | Not yet |
| Noise, referred to the input | At most 30 µV peak to peak | Inputs shorted | Not yet |
| Sampling timing | Jitter below 1% | Oscilloscope on an output pin | Not yet |
| Heartbeat detection | At least 99% sensitivity and positive predictivity | Recorded ECGs replayed to the Nano | Not yet |

Sensitivity is the share of real heartbeats that are found. Positive predictivity is the share of detections that are real heartbeats. The recordings will come from the [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/), where the beats are already labelled.

## What's next

- [ ] Gather the parts and simulate the circuit
- [ ] Build it on a breadboard and record the analog tests
- [ ] Write the heartbeat detection and score it on recorded ECGs
- [ ] Repeat the scoring with [added noise](https://physionet.org/content/nstdb/1.0.0/), to see where it starts to fail
- [ ] Lay out the circuit board
- [ ] Publish the test report, including anything that misses its target

## References

- PhysioNet, [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/)
- PhysioNet, [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/1.0.0/)
- Analog Devices, [AD8232 heart rate monitor front end](https://www.analog.com/en/products/ad8232.html), a single-chip version to compare against
