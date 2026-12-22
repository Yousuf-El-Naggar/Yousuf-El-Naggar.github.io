# Educational biosensing board: analog EEG filter

An analog bandpass filter, designed to reduce out-of-band noise in EEG signals, for an educational biosensing board. Our team took **third place at the SURGE Innovation Hackathon**.

| | |
| --- | --- |
| **Status** | Designed and analysed in theory. Not tested in hardware |
| **My part** | The analog bandpass filter |
| **Tools** | Circuit design, MATLAB |
| **Result** | Third place at the SURGE Innovation Hackathon |

## Pictures

<img src="images/picture-1.svg" width="32%" alt="Placeholder: the circuit board">
<img src="images/picture-2.svg" width="32%" alt="Placeholder: the filter schematic">
<img src="images/picture-3.svg" width="32%" alt="Placeholder: our presentation to the judges">

## The problem

EEG electrodes on the scalp pick up signals [measured in microvolts](https://www.medicine.mcgill.ca/physio/vlab/biomed_signals/eeg_n.htm). Noise can easily be larger than the signal itself. Slow drift comes from the electrodes and from movement, and higher-frequency noise comes from muscles and nearby electronics.

Much of that noise sits at frequencies outside the range of interest. A bandpass filter keeps the wanted range and reduces what lies above and below it. Doing this in analog hardware, before the signal is digitized, matters for two reasons:

- Large out-of-band noise uses up the converter's input range and leaves less resolution for the EEG.
- Noise above half the sampling rate folds back into the EEG band during sampling. Software can't remove it afterwards.

### Goals

- Design an analog bandpass filter suited to EEG signals.
- Analyse its expected behaviour before building it.
- Fit it into a board concept that students could learn from.
- Explain the design clearly to a panel of judges.

## What I did

![Intended signal path: EEG electrodes, then the analog bandpass filter, which was my part, then an ESP or similar module, which we did not have for testing.](../../assets/diagrams/surge-signal-path.svg)

A bandpass filter is described by a few quantities, and each one is a design decision:

| Quantity | What it controls |
| --- | --- |
| Lower cutoff | How much slow drift is removed, and how much of the slowest EEG activity is lost with it |
| Upper cutoff | How much high-frequency noise is removed, and which EEG bands are kept |
| Order | How sharply the filter separates wanted from unwanted. A higher order needs more parts and is more sensitive to their tolerances |
| Passband gain | How large the output is. Too much gain lets drift or noise saturate the next stage |

![Generic second-order bandpass response on a normalized frequency axis, showing the passband and the falling response on both sides.](../../assets/diagrams/bandpass-response.svg)

*This plot shows a generic second-order bandpass response, calculated for illustration. It isn't my design's response.*

> **To be added:** the filter topology, cutoff frequencies, order, gain, component values, and the reason for each choice.

### MATLAB analysis

I used MATLAB to analyse the filter's theoretical values and efficiency.

> **To be added:** the MATLAB script and its plots, in `analysis/`. The most useful plots are gain against frequency with the cutoffs marked, and the change in cutoff when parts vary within their tolerance.

## Testing and results

| Claim | Evidence |
| --- | --- |
| Filter designed | Yes |
| Behaviour analysed in theory | Yes, in MATLAB |
| Circuit-board concept developed | Yes, by the team |
| Filter response measured on hardware | **No** |
| Real EEG signals recorded or filtered | **No** |

We didn't have an ESP or similar module during the event, so we couldn't test the complete system. The results here are theoretical.

### What I learned

> **To be added:** two or three sentences in my own words on the hardest design decision, and on working with the team under time pressure.

## What's next

This is how I would test the filter:

1. **Bench response.** Feed in a sine wave from a signal generator, step through the frequencies, and measure input and output on an oscilloscope. Compare the measured gain with the MATLAB curve.
2. **Tolerance check.** Measure the real component values and see whether they explain any difference.
3. **Noise floor.** Short the input and measure the output noise. It has to be small compared with an EEG signal at that point in the circuit.
4. **Simulated EEG.** Play a recorded, public EEG signal through a voltage divider with noise added, and compare the output with the original.
5. **People come last.** Connecting electrodes to a person needs battery power, proper isolation, current limiting and supervision.

## References

- McGill Physiology Virtual Lab, [EEG](https://www.medicine.mcgill.ca/physio/vlab/biomed_signals/eeg_n.htm)
- Texas Instruments, [Band-pass filtered amplifier circuit, SBOA228](https://ti.com/document-viewer/lit/html/sboa228), a worked example of one bandpass topology
