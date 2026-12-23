# Tremor measurement with a gyroscope

**Planned. Nothing has been built or measured yet.** A small sensor worn on the wrist that measures how fast and how strongly a hand shakes.

| | |
| --- | --- |
| **Status** | Planned |
| **My part** | Everything. It's a personal project |
| **Tools** | Arduino Nano, gyroscope, C++, Python |
| **Result** | None yet |

## Pictures

<img src="images/picture-1.svg" width="32%" alt="Placeholder: the wrist sensor">
<img src="images/picture-2.svg" width="32%" alt="Placeholder: the motor test rig">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: the frequency plot">

## The problem

Tremor is a rhythmic shaking that a person doesn't control. Two numbers describe it well: its frequency and its strength. Most tremors fall in a fairly narrow band. One [review of tremor sensing](https://pmc.ncbi.nlm.nih.gov/articles/PMC3244020) gives 3 to 6 Hz for tremor at rest and 4 to 12 Hz for tremor while holding a position.

A wrist also moves for ordinary reasons, like reaching for a cup. The hard part is telling the shaking apart from everything else with a low-cost sensor.

### Goals

- Measure the frequency and strength of a shaking motion.
- Separate it from slower, deliberate movement.
- Check the sensor against a motion I already know, so the error can be stated as a number.

## What I'll do

![Planned measurement path: a motor rig moves at a known rate, a gyroscope measures turning speed, an Arduino Nano samples it at a steady rate, and Python finds the frequency.](../../assets/diagrams/tremor-signal-path.svg)

1. **Calibrate.** Measure what the gyroscope reads when it's still, and subtract that offset.
2. **Sample.** Read the sensor at a fixed rate, well above twice the fastest tremor.
3. **Filter.** Keep the tremor band and reduce slower movement.
4. **Find the peak.** Convert the signal to a frequency spectrum. A tremor should appear as one clear peak, whose position gives the frequency and whose size gives the strength.

### Why a gyroscope

An accelerometer also picks up gravity, so tilting the hand looks like movement. A gyroscope measures turning speed directly, which suits a wrist that shakes by rotating. Its angle estimate drifts over time, but this measurement doesn't need the angle.

### Safety

Every test uses a motor rig that moves at a known rate. Testing with volunteers would need research ethics approval first. This is a learning prototype. It isn't a medical device and can't diagnose anything.

## Testing and results

These are targets, set before the design. None has been measured yet.

| Requirement | Target | How I'll test it | Result |
| --- | --- | --- | --- |
| Frequency error | Below 0.2 Hz, from 3 to 12 Hz or as far as the rig can reach | Motor rig at known rates | Not yet |
| Strength error | To be set once the rig is built | Compare with the rig's known angle | Not yet |
| Ordinary movement | To be set once the rig is built | Add slow movement and check that the peak stays correct | Not yet |

## What's next

- [ ] Read the gyroscope and measure its offset and noise
- [ ] Build the motor rig and check its true speed
- [ ] Record motion at several known frequencies
- [ ] Write the analysis in Python and measure the error
- [ ] Make a version that can be worn on the wrist
- [ ] Publish the accuracy report

## References

- Grimaldi and Manto, [Neurological Tremor: Sensors, Signal Processing and Emerging Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC3244020), *Sensors*, 2010
- [Wearable Devices for Assessment of Tremor](https://pmc.ncbi.nlm.nih.gov/articles/PMC8226078), *Frontiers in Neurology*, 2021
