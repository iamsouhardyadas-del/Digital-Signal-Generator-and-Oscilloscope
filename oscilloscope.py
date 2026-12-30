
import tkinter as tk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)


def create_oscilloscope(parent):

    # CREATE FIGURE

    figure = Figure(
        figsize=(9, 7),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.set_title(
        "DIGITAL OSCILLOSCOPE",
        fontsize=15,
        fontweight="bold"
    )

    axis.set_xlabel("Time (Seconds)")
    axis.set_ylabel("Voltage (Volts)")

    axis.grid(
        True,
        linestyle="--",
        alpha=0.7
    )

    # CREATE CANVAS

    canvas = FigureCanvasTkAgg(
        figure,
        master=parent
    )

    canvas_widget = canvas.get_tk_widget()

    # CREATE SEPARATE TOOLBAR FRAME

    toolbar_frame = tk.Frame(parent)

    toolbar_frame.pack(
        side=tk.BOTTOM,
        fill=tk.X
    )

    canvas_widget.pack(
        side=tk.TOP,
        fill=tk.BOTH,
        expand=True
    )

    toolbar = NavigationToolbar2Tk(
        canvas,
        toolbar_frame,
        pack_toolbar=False
    )

    toolbar.update()

    toolbar.pack(
        side=tk.BOTTOM,
        fill=tk.X
    )

    canvas.draw()

    return figure, axis, canvas


def update_oscilloscope(
    figure,
    axis,
    canvas,
    time,
    voltage,
    waveform_name,
    amplitude,
    duration,
    time_per_division,
    volts_per_division
):

    # CLEAR PREVIOUS GRAPH

    axis.clear()

    # PLOT SIGNAL

    axis.plot(
        time,
        voltage,
        color="blue",
        linewidth=1.8,
        label=waveform_name
    )

    # GRAPH TITLE

    axis.set_title(
        "DIGITAL OSCILLOSCOPE - " + waveform_name.upper(),
        fontsize=14,
        fontweight="bold"
    )

    axis.set_xlabel("Time (Seconds)")
    axis.set_ylabel("Voltage (Volts)")

    # TIME SCALE

    display_duration = min(
        duration,
        8 * time_per_division
    )

    axis.set_xlim(
        0,
        display_duration
    )

    # VOLTAGE SCALE

    voltage_range = 4 * volts_per_division

    axis.set_ylim(
        -voltage_range,
        voltage_range
    )

    # HORIZONTAL DIVISIONS

    axis.set_xticks([
        i * display_duration / 8
        for i in range(9)
    ])

    # VERTICAL DIVISIONS

    axis.set_yticks([
        i * volts_per_division
        for i in range(-4, 5)
    ])

    # REFERENCE LINES

    axis.axhline(
        y=0,
        color="black",
        linewidth=1
    )

    axis.axhline(
        y=amplitude,
        color="red",
        linestyle=":",
        label="Positive Peak"
    )

    axis.axhline(
        y=-amplitude,
        color="green",
        linestyle=":",
        label="Negative Peak"
    )

    # GRID AND LEGEND

    axis.grid(
        True,
        linestyle="--",
        alpha=0.7
    )

    axis.legend(loc="upper right")

    # UPDATE DISPLAY

    figure.tight_layout()

    canvas.draw()
