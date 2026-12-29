# Digital Signal Generator and Oscilloscope

A Python-based Digital Signal Generator and Oscilloscope designed to generate, visualize, and analyse different electrical waveforms through an interactive graphical user interface.

This project combines fundamental signal theory, mathematical equations, digital signal generation, and practical signal measurements to help students understand the behaviour of electrical signals.

## Features

1. Sine Wave Generator
2. Square Wave Generator
3. Triangle Wave Generator
4. Adjustable Signal Amplitude
5. Adjustable Signal Frequency
6. Configurable Signal Duration
7. Adjustable Sampling Rate
8. Oscilloscope Waveform Visualization
9. Time per Division Control
10. Volts per Division Control
11. Peak Voltage Measurement
12. Peak-to-Peak Voltage Measurement
13. RMS Voltage Calculation
14. Time Period Calculation
15. Interactive Graph Zooming and Panning

---

# Mathematical Foundation and Practical Calculations

## 1. Sine Wave Generator

A sine wave is a periodic electrical signal that varies smoothly with time. It is commonly found in AC electrical systems and signal-processing applications.

### Waveform Representation

```text
 Voltage (V)

   +A       /‾‾\          /‾‾\
           /    \        /    \
    0  ___/      \______/      \____ Time
                 \    /
   -A             \__/

        <---- One Cycle ---->
```

### Mathematical Foundation

The general sine wave equation is:

```text
v(t) = A × sin(2πft)
```

Where:

- v(t) = Instantaneous voltage (Volts)
- A = Peak amplitude (Volts)
- f = Signal frequency (Hertz)
- t = Time (Seconds)
- π = Mathematical constant (approximately 3.14159)

Angular frequency:

```text
ω = 2πf
```

Therefore, the sine wave equation can also be written as:

```text
v(t) = A × sin(ωt)
```

### Practical Calculation

Given:

- Amplitude (A) = 5 V
- Frequency (f) = 2 Hz
- Time (t) = 0.125 seconds

Required: Instantaneous voltage.

Step 1: Write the sine wave equation.

```text
v(t) = A × sin(2πft)
```

Step 2: Substitute the given values.

```text
v(t) = 5 × sin(2 × 3.14159 × 2 × 0.125)
```

Step 3: Simplify.

```text
v(t) = 5 × sin(1.5708)
```

Step 4: Calculate the sine value.

```text
sin(1.5708) ≈ 1
```

Therefore:

```text
v(t) = 5 × 1

v(t) = 5 V
```

Final Result: 5 Volts

### Python Implementation

```python
voltage = amplitude * np.sin(2 * np.pi * frequency * time)
```

The equation is evaluated for every generated time sample to produce the complete waveform.

---

## 2. Square Wave Generator

A square wave is a periodic signal that switches between two voltage levels.

Unlike a sine wave, it changes its voltage level abruptly. Square waves are commonly used in digital electronics, clock circuits, and switching applications.

### Waveform Representation

```text
 Voltage (V)

  +A    ┌──────┐        ┌──────┐
        │      │        │      │
   0 ───┘      └────────┘      └──── Time

  -A

       <--- One Cycle --->
```

### Mathematical Foundation

For a symmetrical square wave:

```text
             +A    when sin(2πft) ≥ 0

v(t) =

             -A    when sin(2πft) < 0
```

Where:

- v(t) = Instantaneous voltage
- A = Peak amplitude
- f = Frequency
- t = Time

The output switches between positive and negative amplitude.

### Practical Calculation

Given:

- Amplitude (A) = 5 V
- Frequency (f) = 2 Hz

Required: Voltage levels of the generated square wave.

Step 1: Identify the positive voltage level.

```text
Positive Voltage = +A

Positive Voltage = +5 V
```

Step 2: Identify the negative voltage level.

```text
Negative Voltage = -A

Negative Voltage = -5 V
```

Step 3: Determine the total voltage range.

```text
Vpp = Vmax - Vmin

Vpp = 5 - (-5)

Vpp = 10 V
```

Final Results:

- Positive Voltage = +5 V
- Negative Voltage = -5 V
- Peak-to-Peak Voltage = 10 V

### Python Implementation

```python
voltage = amplitude * np.where(
    np.sin(2 * np.pi * frequency * time) >= 0,
    1,
    -1
)
```

The `np.where()` function checks the sine value at every sample.

- If the sine value is greater than or equal to zero, the output becomes +A.
- Otherwise, the output becomes -A.

This produces a symmetrical square waveform.

---

## 3. Triangle Wave Generator

A triangle wave is a periodic signal that increases and decreases linearly with time.

It consists of straight rising and falling sections and is commonly used in waveform generation, modulation, and electronic testing.

### Waveform Representation

```text
 Voltage (V)

  +A          /\              /\
             /  \            /  \
            /    \          /    \
   0 ──────/──────\────────/──────\──── Time
                  \      /
                   \    /
  -A                \  /
                     \/

        <--- One Cycle --->
```

### Mathematical Foundation

The triangle wave is generated using the inverse sine of a sine function.

```text
v(t) = (2A / π) × sin⁻¹(sin(2πft))
```

Where:

- v(t) = Instantaneous voltage
- A = Peak amplitude
- f = Frequency
- t = Time
- π = Mathematical constant
- sin⁻¹ = Inverse sine function

The output varies between +A and -A.

### Practical Calculation

Given:

- Amplitude (A) = 5 V
- Frequency (f) = 2 Hz
- Time (t) = 0.125 seconds

Required: Instantaneous voltage.

Step 1: Write the triangle wave equation.

```text
v(t) = (2A / π) × sin⁻¹(sin(2πft))
```

Step 2: Substitute the values.

```text
v(t) = (2 × 5 / 3.14159)
       × sin⁻¹(sin(2 × 3.14159 × 2 × 0.125))
```

Step 3: Simplify the inner sine expression.

```text
v(t) = (10 / 3.14159) × sin⁻¹(sin(1.5708))
```

Step 4: Calculate the sine value.

```text
sin(1.5708) ≈ 1
```

Therefore:

```text
v(t) = (10 / 3.14159) × sin⁻¹(1)
```

Step 5: Calculate the inverse sine.

```text
sin⁻¹(1) = π/2
```

Therefore:

```text
v(t) = (10 / π) × (π/2)

v(t) = 5 V
```

Final Result: 5 Volts

### Python Implementation

```python
voltage = (2 * amplitude / np.pi) * np.arcsin(
    np.sin(2 * np.pi * frequency * time)
)
```

The inverse sine operation transforms the sine function into a triangular waveform.

---

## 4. Digital Signal Generation and Sampling

A computer cannot represent a continuous-time signal at every possible instant.

Instead, it represents the signal using a sequence of discrete samples taken at regular time intervals.

This process is called sampling.

### Sampling Representation

```text
 Continuous Signal

 Voltage
    |
    |       /‾‾\       /‾‾\
    |      /    \     /    \
    |_____/______\___/______\_____ Time
         •   •   •   •   •
         •   •   •   •   •

         Discrete Samples
```

### Mathematical Foundation

Total Number of Samples:

```text
N = fs × T
```

Where:

- N = Total number of samples
- fs = Sampling frequency (Samples/Second)
- T = Signal duration (Seconds)

Time Interval Between Samples:

```text
Δt = 1 / fs
```

Individual Time Sample:

```text
tn = n / fs
```

Where:

- tn = Time corresponding to a sample
- n = Sample index (0, 1, 2, ..., N-1)
- fs = Sampling frequency

### Practical Calculation

Given:

- Sampling Frequency (fs) = 1000 Hz
- Signal Duration (T) = 3 seconds

Required: Total number of samples and time interval.

Step 1: Calculate the total number of samples.

```text
N = fs × T

N = 1000 × 3

N = 3000 samples
```

Step 2: Calculate the time interval between samples.

```text
Δt = 1 / fs

Δt = 1 / 1000

Δt = 0.001 seconds
```

Convert into milliseconds:

```text
Δt = 1 ms
```

Final Results:

- Total Samples = 3000
- Time Interval = 0.001 seconds
- Sampling Rate = 1000 samples/second

### Nyquist Sampling Theorem

The Nyquist theorem states that the sampling frequency should be at least twice the highest frequency present in the signal to avoid aliasing under ideal band-limited sampling conditions.

```text
fs ≥ 2fmax
```

Where:

- fs = Sampling frequency
- fmax = Highest signal frequency

For practical waveform visualization, a higher sampling rate is generally preferred.

This project uses a validation requirement of:

```text
fs ≥ 10 × f
```

This provides at least ten samples per cycle for the generated signal.

### Python Implementation

```python
total_samples = int(sampling_rate * duration)

time = np.arange(total_samples) / sampling_rate
```

The `np.arange()` function generates the sample indices, and dividing them by the sampling rate converts them into time values.

---

## 5. Peak Voltage Calculation

Peak voltage is the maximum absolute voltage reached by a signal.

It represents the highest magnitude of the waveform measured from the zero-voltage reference.

### Waveform Representation

```text
 Voltage (V)

  +A       /‾‾\
          /    \
   0 ────/──────\──────── Time
                 \
  -A               \__/
```

### Mathematical Foundation

For a sampled signal:

```text
Vpeak = max(|v[n]|)
```

Where:

- Vpeak = Peak voltage
- v[n] = Voltage at each sample
- max() = Maximum value
- | | = Absolute value

### Practical Calculation

Given the following sampled voltage values:

```text
Voltage = [-5, -3, 0, 2, 4, 5, 3]
```

Required: Peak voltage.

Step 1: Calculate the absolute values.

```text
|Voltage| = [5, 3, 0, 2, 4, 5, 3]
```

Step 2: Find the maximum value.

```text
Vpeak = max(5, 3, 0, 2, 4, 5, 3)

Vpeak = 5 V
```

Final Result: 5 Volts

### Python Implementation

```python
peak_voltage = np.max(np.abs(voltage))
```

The program first calculates the absolute values and then identifies the maximum voltage magnitude.

---

## 6. Peak-to-Peak Voltage Calculation

Peak-to-peak voltage is the total voltage difference between the highest positive voltage and the lowest negative voltage of a signal.

It represents the complete vertical range of a waveform.

### Waveform Representation

```text
 Voltage (V)

  +5 V  ───────── Positive Peak
           /‾‾\
          /    \
   0 V ──/──────\──────── Time
                 \
  -5 V  ───────── Negative Peak

         <------->
          10 Volts
```

### Mathematical Foundation

```text
Vpp = Vmax - Vmin
```

Where:

- Vpp = Peak-to-peak voltage
- Vmax = Maximum voltage
- Vmin = Minimum voltage

### Practical Calculation

Given:

- Maximum Voltage = +5 V
- Minimum Voltage = -5 V

Required: Peak-to-peak voltage.

Step 1: Write the formula.

```text
Vpp = Vmax - Vmin
```

Step 2: Substitute the values.

```text
Vpp = 5 - (-5)
```

Step 3: Simplify.

```text
Vpp = 5 + 5

Vpp = 10 V
```

Final Result: 10 Volts

### Python Implementation

```python
peak_to_peak = np.max(voltage) - np.min(voltage)
```

The program calculates the difference between the maximum and minimum sampled voltage values.

---

## 7. RMS Voltage Calculation

RMS stands for Root Mean Square.

RMS voltage represents the equivalent DC voltage that would produce the same heating effect in a resistive load as the AC signal.

It is an important parameter used in electrical power calculations.

### Mathematical Foundation

For a sampled signal:

```text
             ______________________
            /  1       N-1
VRMS =     /   ──  ×   Σ    v[n]²
          √    N       n=0
```

A simpler representation is:

```text
VRMS = √(Mean of Squared Voltage Values)
```

Where:

- VRMS = RMS voltage
- N = Total number of samples
- v[n] = Voltage at each sample
- Σ = Summation

### Practical Calculation

Given the following sampled voltage values:

```text
Voltage = [2, 4, 6]
```

Required: RMS voltage.

Step 1: Square each voltage value.

```text
2² = 4

4² = 16

6² = 36
```

Step 2: Calculate the mean of the squared values.

```text
Mean = (4 + 16 + 36) / 3

Mean = 56 / 3

Mean = 18.6667
```

Step 3: Calculate the square root.

```text
VRMS = √18.6667

VRMS ≈ 4.3205 V
```

Final Result: Approximately 4.3205 Volts

### RMS Values of Ideal Waveforms

For an ideal sine wave:

```text
VRMS = A / √2

VRMS = 0.7071 × A
```

For an ideal symmetrical square wave:

```text
VRMS = A
```

For an ideal symmetrical triangle wave:

```text
VRMS = A / √3

VRMS = 0.5774 × A
```

### Practical Calculation

Given:

- Amplitude (A) = 5 V

Sine Wave:

```text
VRMS = 5 / √2

VRMS ≈ 3.5355 V
```

Square Wave:

```text
VRMS = 5 V
```

Triangle Wave:

```text
VRMS = 5 / √3

VRMS ≈ 2.8868 V
```

Final Results:

- Sine RMS = Approximately 3.5355 V
- Square RMS = 5 V
- Triangle RMS = Approximately 2.8868 V

### Python Implementation

```python
rms_voltage = np.sqrt(np.mean(np.square(voltage)))
```

The program performs three operations:

1. `np.square()` squares every voltage sample.
2. `np.mean()` calculates the average of the squared values.
3. `np.sqrt()` calculates the square root of that average.

---

## 8. Time Period Calculation

Time period is the time required for a periodic signal to complete one full cycle.

It is inversely proportional to frequency.

### Waveform Representation

```text
 Voltage (V)

          /‾‾\          /‾‾\
         /    \        /    \
   0 ───/──────\──────/──────\──── Time

         <------ T ------>

             One Cycle
```

### Mathematical Foundation

```text
T = 1 / f
```

Where:

- T = Time period (Seconds)
- f = Frequency (Hertz)

### Practical Calculation

Given:

- Frequency (f) = 2 Hz

Required: Time period.

Step 1: Write the formula.

```text
T = 1 / f
```

Step 2: Substitute the frequency.

```text
T = 1 / 2
```

Step 3: Calculate.

```text
T = 0.5 seconds
```

Final Result: 0.5 Seconds

### Python Implementation

```python
time_period = 1 / frequency
```

The program calculates the time required for one complete waveform cycle.

---

## 9. Oscilloscope and Waveform Visualization

An oscilloscope is an electronic measuring instrument used to observe how voltage changes with time.

In this project, Matplotlib is used to simulate the oscilloscope display inside the Tkinter graphical interface.

### Oscilloscope Representation

```text
             OSCILLOSCOPE
       ┌─────────────────────────┐
       │                         │
       │       /‾‾\       /‾‾\    │
       │      /    \     /    \   │
       │ ────/──────\───/──────\  │
       │    /        \ /        \ │
       │                         │
       └─────────────────────────┘
             Voltage vs Time
```

### Mathematical Foundation

The oscilloscope plots voltage against time.

```text
X-axis = Time (Seconds)

Y-axis = Voltage (Volts)
```

Each generated sample is represented as a coordinate:

```text
(t[n], v[n])
```

Where:

- t[n] = Time at sample n
- v[n] = Voltage at sample n

The collection of these coordinates forms the displayed waveform.

### Time per Division

Time per division controls the horizontal time scale of the oscilloscope.

```text
Total Display Time = Number of Divisions × Time per Division
```

This project displays a maximum of eight horizontal divisions.

### Practical Calculation

Given:

- Time per Division = 0.1 seconds
- Horizontal Divisions = 8

Required: Total displayed time.

Step 1: Write the formula.

```text
Total Display Time = Divisions × Time per Division
```

Step 2: Substitute the values.

```text
Total Display Time = 8 × 0.1
```

Step 3: Calculate.

```text
Total Display Time = 0.8 seconds
```

Final Result: 0.8 Seconds

### Volts per Division

Volts per division controls the vertical voltage scale of the oscilloscope.

This project displays four divisions above and four divisions below zero voltage.

```text
Total Vertical Range = 8 × Volts per Division
```

### Practical Calculation

Given:

- Volts per Division = 2 V
- Total Vertical Divisions = 8

Required: Total displayed voltage range.

Step 1: Write the formula.

```text
Total Voltage Range = 8 × Volts per Division
```

Step 2: Substitute the value.

```text
Total Voltage Range = 8 × 2
```

Step 3: Calculate.

```text
Total Voltage Range = 16 V
```

The displayed voltage range is:

```text
Maximum Voltage = +8 V

Minimum Voltage = -8 V
```

Final Result: -8 V to +8 V

### Oscilloscope Reference Lines

The graph also displays:

- Zero-voltage reference line.
- Positive peak-voltage reference line.
- Negative peak-voltage reference line.

These lines help identify the important voltage levels of the generated signal.

---

# Complete Practical Test

The following configuration can be used to test all three waveform generators.

### Input Parameters

| Parameter | Symbol | Value |
|:---|:---:|---:|
| Amplitude | A | 5 V |
| Frequency | f | 2 Hz |
| Duration | T | 3 seconds |
| Sampling Rate | fs | 1000 Hz |
| Sampling Interval | Δt | 0.001 seconds |

### Step 1: Calculate Total Samples

```text
N = fs × T

N = 1000 × 3

N = 3000 samples
```

### Step 2: Calculate Time Period

```text
T = 1 / f

T = 1 / 2

T = 0.5 seconds
```

### Step 3: Calculate Peak-to-Peak Voltage

```text
Vpp = Vmax - Vmin

Vpp = 5 - (-5)

Vpp = 10 V
```

### Step 4: Calculate RMS Voltage

Sine Wave:

```text
VRMS = 5 / √2

VRMS ≈ 3.5355 V
```

Square Wave:

```text
VRMS = 5 V
```

Triangle Wave:

```text
VRMS = 5 / √3

VRMS ≈ 2.8868 V
```

### Expected Results

| Parameter | Sine Wave | Square Wave | Triangle Wave |
|:---|---:|---:|---:|
| Peak Voltage | 5 V | 5 V | 5 V |
| Minimum Voltage | -5 V | -5 V | -5 V |
| Peak-to-Peak Voltage | 10 V | 10 V | 10 V |
| RMS Voltage | 3.5355 V | 5 V | 2.8868 V |
| Frequency | 2 Hz | 2 Hz | 2 Hz |
| Time Period | 0.5 s | 0.5 s | 0.5 s |
| Total Samples | 3000 | 3000 | 3000 |

*The displayed RMS values may have small numerical differences because the program calculates them using discrete samples.*

---

# Technologies Used

| Technology | Purpose |
|:---|:---|
| Python | Main programming language |
| NumPy | Numerical calculations and waveform generation |
| Matplotlib | Signal plotting and visualization |
| Tkinter | Graphical user interface |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Project hosting and documentation |

# Project Structure

```text
Digital Signal Generator and Oscilloscope/
│
├── main.py
├── signal_generator.py
├── signal_analysis.py
├── oscilloscope.py
├── requirements.txt
├── README.md
└── .gitignore
```

# File Description

| File Name | Description |
|:---|:---|
| `main.py` | Main application window and integration of all components |
| `signal_generator.py` | Generates sine, square, and triangle waveforms |
| `signal_analysis.py` | Performs peak, peak-to-peak, RMS, and time-period calculations |
| `oscilloscope.py` | Creates and updates the graphical oscilloscope display |
| `requirements.txt` | Contains the required Python dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Excludes unnecessary files from Git tracking |

# How to Run the Project

### Prerequisites

- Python 3
- NumPy
- Matplotlib
- Tkinter

### Step 1: Clone the Repository

```bash
git clone https://github.com/iamsouhardyadas-del/Digital-Signal-Generator-and-Oscilloscope.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Digital-Signal-Generator-and-Oscilloscope
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python main.py
```

---

# Learning Objectives

| No. | Learning Area | Concepts Covered |
|:---:|:---|:---|
| 1 | Signal Generation | Sine, square, and triangle waves |
| 2 | Signal Sampling | Discrete-time signal representation |
| 3 | Signal Theory | Frequency, amplitude, and time period |
| 4 | Voltage Measurement | Peak and peak-to-peak voltage |
| 5 | Signal Analysis | RMS voltage |
| 6 | Sampling Theory | Nyquist sampling theorem |
| 7 | Oscilloscope | Time/division and volts/division |
| 8 | Python Programming | Modular programming and NumPy |
| 9 | Visualization | Matplotlib |
| 10 | GUI Development | Tkinter |

---

# Future Improvements

- Adjustable square-wave duty cycle.
- Phase-shift control.
- DC offset adjustment.
- Noise signal generation.
- Multiple waveform comparison.
- CSV signal data export.
- Waveform image export.
- Cursor-based voltage and time measurements.

---

# Author

Souhardya Das

B.Tech - Electronics and Communication Engineering

Institute of Engineering and Management, Kolkata

---

This project is developed as an educational application to connect theoretical concepts of electrical signals and systems with practical Python programming and graphical visualization.
[Note] This is a software-based signal simulation and does not produce physical electrical output.
