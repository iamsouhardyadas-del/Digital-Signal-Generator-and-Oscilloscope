
import numpy as np


def calculate_peak_voltage(voltage):

    if len(voltage) == 0:
        raise ValueError("Voltage data is empty.")

    return float(np.max(np.abs(voltage)))


def calculate_peak_to_peak(voltage):

    if len(voltage) == 0:
        raise ValueError("Voltage data is empty.")

    return float(np.max(voltage) - np.min(voltage))


def calculate_rms_voltage(voltage):

    if len(voltage) == 0:
        raise ValueError("Voltage data is empty.")

    return float(np.sqrt(np.mean(np.square(voltage))))


def calculate_time_period(frequency):

    if frequency <= 0:
        raise ValueError("Frequency must be greater than zero.")

    return 1 / frequency
