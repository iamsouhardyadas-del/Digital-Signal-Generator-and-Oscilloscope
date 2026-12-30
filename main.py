
import tkinter as tk
from tkinter import ttk, messagebox
import math
import traceback

from signal_generator import (
    generate_sine_wave,
    generate_square_wave,
    generate_triangle_wave
)

from signal_analysis import (
    calculate_peak_voltage,
    calculate_peak_to_peak,
    calculate_rms_voltage,
    calculate_time_period
)

from oscilloscope import (
    create_oscilloscope,
    update_oscilloscope
)


# ==========================================
#              MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("Digital Signal Generator and Oscilloscope")
root.geometry("1450x900")
root.minsize(1100, 750)
root.configure(bg="#e9edf2")


# ==========================================
#                  TITLE
# ==========================================

title = tk.Label(
    root,
    text="DIGITAL SIGNAL GENERATOR & OSCILLOSCOPE",
    font=("Arial", 20, "bold"),
    bg="#172b4d",
    fg="white",
    pady=15
)

title.pack(fill=tk.X)


# ==========================================
#              MAIN CONTAINER
# ==========================================

main_frame = tk.Frame(
    root,
    bg="#e9edf2"
)

main_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=15,
    pady=15
)


# ==========================================
#               CONTROL PANEL
# ==========================================

control_frame = tk.LabelFrame(
    main_frame,
    text=" SIGNAL CONTROLS ",
    font=("Arial", 12, "bold"),
    bg="white",
    padx=15,
    pady=10,
    width=270
)

control_frame.pack(
    side=tk.LEFT,
    fill=tk.Y,
    padx=(0, 15)
)

control_frame.pack_propagate(False)


# ==========================================
#              INPUT FUNCTION
# ==========================================

def create_input(label_text, default_value):

    tk.Label(
        control_frame,
        text=label_text,
        font=("Arial", 10),
        bg="white"
    ).pack(
        anchor="w",
        pady=(9, 3)
    )

    entry = tk.Entry(
        control_frame,
        font=("Arial", 11),
        width=24
    )

    entry.insert(0, str(default_value))

    entry.pack(anchor="w")

    return entry


# ==========================================
#             WAVEFORM SELECTION
# ==========================================

tk.Label(
    control_frame,
    text="Waveform",
    font=("Arial", 10, "bold"),
    bg="white"
).pack(
    anchor="w",
    pady=(5, 3)
)


waveform_box = ttk.Combobox(
    control_frame,
    values=[
        "Sine Wave",
        "Square Wave",
        "Triangle Wave"
    ],
    state="readonly",
    width=21,
    font=("Arial", 10)
)

waveform_box.current(0)

waveform_box.pack(anchor="w")


# ==========================================
#             SIGNAL PARAMETERS
# ==========================================

amplitude_entry = create_input(
    "Amplitude (V)",
    5
)

frequency_entry = create_input(
    "Frequency (Hz)",
    2
)

duration_entry = create_input(
    "Duration (seconds)",
    3
)

sampling_entry = create_input(
    "Sampling Rate (Hz)",
    1000
)


# ==========================================
#           OSCILLOSCOPE SETTINGS
# ==========================================

tk.Label(
    control_frame,
    text="OSCILLOSCOPE SETTINGS",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w",
    pady=(18, 5)
)


time_div_entry = create_input(
    "Time / Division (seconds)",
    0.375
)

volt_div_entry = create_input(
    "Volts / Division (V)",
    1.5
)


# ==========================================
#             MEASUREMENTS
# ==========================================

info_frame = tk.LabelFrame(
    control_frame,
    text=" SIGNAL MEASUREMENTS ",
    font=("Arial", 10, "bold"),
    bg="white",
    padx=8,
    pady=8
)

info_frame.pack(
    fill=tk.X,
    pady=15
)


info_label = tk.Label(
    info_frame,
    text="Generate a signal to view measurements.",
    font=("Arial", 9),
    bg="white",
    justify=tk.LEFT,
    anchor="w",
    wraplength=225
)

info_label.pack(fill=tk.X)


# ==========================================
#               GRAPH AREA
# ==========================================

graph_frame = tk.LabelFrame(
    main_frame,
    text=" DIGITAL OSCILLOSCOPE ",
    font=("Arial", 12, "bold"),
    bg="white"
)

graph_frame.pack(
    side=tk.RIGHT,
    fill=tk.BOTH,
    expand=True
)


# ==========================================
#          CREATE OSCILLOSCOPE
# ==========================================

figure, axis, canvas = create_oscilloscope(
    graph_frame
)


# ==========================================
#              STATUS BAR
# ==========================================

status_label = tk.Label(
    root,
    text="Ready - Configure your signal and click Generate Signal.",
    font=("Arial", 9),
    bg="#d5dce5",
    fg="#172b4d",
    anchor="w",
    padx=10,
    pady=6
)

status_label.pack(
    side=tk.BOTTOM,
    fill=tk.X
)


# ==========================================
#             GENERATE SIGNAL
# ==========================================

def generate_signal():

    try:

        print("Generate Signal button clicked.")

        # ----------------------------------
        # READ INPUTS
        # ----------------------------------

        amplitude = float(amplitude_entry.get())

        frequency = float(frequency_entry.get())

        duration = float(duration_entry.get())

        sampling_rate = int(sampling_entry.get())

        time_per_division = float(time_div_entry.get())

        volts_per_division = float(volt_div_entry.get())


        # ----------------------------------
        # CHECK NUMERIC VALUES
        # ----------------------------------

        values = [
            amplitude,
            frequency,
            duration,
            time_per_division,
            volts_per_division
        ]

        if not all(math.isfinite(value) for value in values):

            raise ValueError(
                "Please enter finite numeric values."
            )


        # ----------------------------------
        # INPUT VALIDATION
        # ----------------------------------

        if amplitude <= 0:

            raise ValueError(
                "Amplitude must be greater than zero."
            )

        if frequency <= 0:

            raise ValueError(
                "Frequency must be greater than zero."
            )

        if duration <= 0:

            raise ValueError(
                "Duration must be greater than zero."
            )

        if sampling_rate <= 0:

            raise ValueError(
                "Sampling rate must be greater than zero."
            )

        if sampling_rate < 10 * frequency:

            raise ValueError(
                "Sampling rate must be at least 10 times the frequency."
            )

        if time_per_division <= 0:

            raise ValueError(
                "Time per division must be greater than zero."
            )

        if volts_per_division <= 0:

            raise ValueError(
                "Volts per division must be greater than zero."
            )

        total_samples = int(sampling_rate * duration)

        if total_samples < 2:

            raise ValueError(
                "At least two samples are required."
            )

        if total_samples > 2000000:

            raise ValueError(
                "Too many samples. Reduce duration or sampling rate."
            )


        # ----------------------------------
        # SELECT WAVEFORM
        # ----------------------------------

        waveform = waveform_box.get()

        if waveform == "Sine Wave":

            time, voltage = generate_sine_wave(
                amplitude,
                frequency,
                duration,
                sampling_rate
            )

        elif waveform == "Square Wave":

            time, voltage = generate_square_wave(
                amplitude,
                frequency,
                duration,
                sampling_rate
            )

        elif waveform == "Triangle Wave":

            time, voltage = generate_triangle_wave(
                amplitude,
                frequency,
                duration,
                sampling_rate
            )

        else:

            raise ValueError(
                "Please select a valid waveform."
            )


        # ----------------------------------
        # SIGNAL ANALYSIS
        # ----------------------------------

        peak = calculate_peak_voltage(voltage)

        peak_to_peak = calculate_peak_to_peak(voltage)

        rms = calculate_rms_voltage(voltage)

        period = calculate_time_period(frequency)

        maximum = float(max(voltage))

        minimum = float(min(voltage))

        actual_samples = len(voltage)


        # ----------------------------------
        # UPDATE MEASUREMENTS
        # ----------------------------------

        info_label.config(
            text=(
                f"Waveform: {waveform}\n\n"

                f"Amplitude: {amplitude} V\n"
                f"Frequency: {frequency} Hz\n"
                f"Time Period: {period:.4f} s\n"
                f"Duration: {duration} s\n"
                f"Sampling Rate: {sampling_rate} Hz\n"
                f"Total Samples: {actual_samples}\n\n"

                f"Peak Voltage: {peak:.4f} V\n"
                f"Maximum Voltage: {maximum:.4f} V\n"
                f"Minimum Voltage: {minimum:.4f} V\n"
                f"Peak-to-Peak: {peak_to_peak:.4f} V\n"
                f"RMS Voltage: {rms:.4f} V"
            )
        )


        # ----------------------------------
        # UPDATE OSCILLOSCOPE
        # ----------------------------------

        update_oscilloscope(
            figure,
            axis,
            canvas,
            time,
            voltage,
            waveform,
            amplitude,
            duration,
            time_per_division,
            volts_per_division
        )


        # ----------------------------------
        # SUCCESS
        # ----------------------------------

        status_label.config(
            text=f"Signal generated successfully! | {waveform} | {actual_samples} samples",
            fg="#176b35"
        )

        print("Signal generated successfully!")

    except ValueError as error:

        status_label.config(
            text="Error: Please check your input values.",
            fg="#c0392b"
        )

        messagebox.showerror(
            "Invalid Input",
            str(error)
        )

    except Exception as error:

        status_label.config(
            text="An unexpected error occurred.",
            fg="#c0392b"
        )

        print("\nUNEXPECTED ERROR:")

        traceback.print_exc()

        messagebox.showerror(
            "Unexpected Error",
            str(error)
        )


# ==========================================
#             GENERATE BUTTON
# ==========================================

generate_button = tk.Button(
    control_frame,
    text="GENERATE SIGNAL",
    font=("Arial", 11, "bold"),
    bg="#1769aa",
    fg="white",
    activebackground="#0d4775",
    activeforeground="white",
    width=23,
    pady=10,
    cursor="hand2",
    command=generate_signal
)

generate_button.pack(
    pady=(5, 8)
)


# ==========================================
#                RESET BUTTON
# ==========================================

def reset_inputs():

    amplitude_entry.delete(0, tk.END)
    amplitude_entry.insert(0, "5")

    frequency_entry.delete(0, tk.END)
    frequency_entry.insert(0, "2")

    duration_entry.delete(0, tk.END)
    duration_entry.insert(0, "3")

    sampling_entry.delete(0, tk.END)
    sampling_entry.insert(0, "1000")

    time_div_entry.delete(0, tk.END)
    time_div_entry.insert(0, "0.375")

    volt_div_entry.delete(0, tk.END)
    volt_div_entry.insert(0, "1.5")

    waveform_box.current(0)

    info_label.config(
        text="Generate a signal to view measurements."
    )

    axis.clear()

    axis.set_title("DIGITAL OSCILLOSCOPE")

    axis.set_xlabel("Time (Seconds)")
    axis.set_ylabel("Voltage (Volts)")

    axis.grid(
        True,
        linestyle="--",
        alpha=0.7
    )

    figure.tight_layout()

    canvas.draw()

    status_label.config(
        text="Inputs reset successfully.",
        fg="#172b4d"
    )


reset_button = tk.Button(
    control_frame,
    text="RESET",
    font=("Arial", 10, "bold"),
    bg="#7f8c8d",
    fg="white",
    width=23,
    pady=7,
    cursor="hand2",
    command=reset_inputs
)

reset_button.pack(pady=5)


# ==========================================
#                EXIT BUTTON
# ==========================================

exit_button = tk.Button(
    control_frame,
    text="EXIT",
    font=("Arial", 10, "bold"),
    bg="#c0392b",
    fg="white",
    width=23,
    pady=7,
    cursor="hand2",
    command=root.destroy
)

exit_button.pack(pady=5)


# ==========================================
#             START APPLICATION
# ==========================================

root.mainloop()
