
import numpy as np


def generate_sine_wave(amplitude, frequency, duration, sampling_rate):

    total_samples = int(sampling_rate * duration)

    time = np.arange(total_samples) / sampling_rate

    voltage = amplitude * np.sin(
        2 * np.pi * frequency * time
    )

    return time, voltage


def generate_square_wave(amplitude, frequency, duration, sampling_rate):

    total_samples = int(sampling_rate * duration)

    time = np.arange(total_samples) / sampling_rate

    voltage = amplitude * np.where(
        np.sin(2 * np.pi * frequency * time) >= 0,
        1,
        -1
    )

    return time, voltage


def generate_triangle_wave(amplitude, frequency, duration, sampling_rate):

    total_samples = int(sampling_rate * duration)

    time = np.arange(total_samples) / sampling_rate

    voltage = (2 * amplitude / np.pi) * np.arcsin(
        np.sin(2 * np.pi * frequency * time)
    )

    return time, voltage
