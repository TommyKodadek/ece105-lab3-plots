"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
python generate_plots.py
"""

import numpy as np
import matplotlib.pyplot as plt

def generate_data(seed):
    """Generate synthetic temperature sensor data.

    Parameters
    ----------
    seed : int
        Random seed for NumPy generator.

    Returns
    -------
    sensor_a : numpy.ndarray
        Sensor A temperature readings, shape (200,), float64.
    sensor_b : numpy.ndarray
        Sensor B temperature readings, shape (200,), float64.
    timestamps : numpy.ndarray
        Timestamps uniformly spaced in the interval [0, 10], shape (200,), float64.
    """
    rng = np.random.default_rng(seed)
    timestamps = rng.uniform(0, 10, 200)
    sensor_a = rng.normal(25, 3, 200)
    sensor_b = rng.normal(27, 4.5, 200)
    return sensor_a, sensor_b, timestamps
# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws`
# a scatter plot of sensor_a vs. sensor_b with points colored by timestamps.
# Include a colorbar, axis labels, and title. NumPy-style docstring.
# Modifies ax in place, returns None.
def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """
    Plot scatter of sensor readings versus time.
    """
    ax.scatter(timestamps, sensor_a, color='blue', label='Sensor A')
    ax.scatter(timestamps, sensor_b, color='orange', label='Sensor B')

    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Readings Over Time')
    ax.legend()
# Create plot_histogram(sensor_a, sensor_b, ax) that draws
# overlaid histograms with 30 bins and alpha=0.5.
# Add vertical dashed lines at each sensor's mean.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_histogram(sensor_a, sensor_b, ax):
    """
    Plot histogram of sensor data.

    Parameters
    ----------
    sensor_a : ndarray
    sensor_b : ndarray
    ax : matplotlib.axes.Axes

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label='Sensor A')
    ax.hist(sensor_b, bins=30, alpha=0.5, label='Sensor B')

    ax.axvline(sensor_a.mean(), linestyle='--', label='Sensor A Mean')
    ax.axvline(sensor_b.mean(), linestyle='--', label='Sensor B Mean')

    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Frequency')
    ax.set_title('Histogram of Sensor Temperatures')
    ax.legend()
# Create plot_box(sensor_a, sensor_b, ax) that draws
# side-by-side box plots and a horizontal dashed line
# at the overall mean of both sensors.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_box(sensor_a, sensor_b, ax):
    """
    Plot box plot of sensor data.

    Parameters
    ----------
    sensor_a : ndarray
    sensor_b : ndarray
    ax : matplotlib.axes.Axes

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], labels=['Sensor A', 'Sensor B'])

    overall_mean = (sensor_a.mean() + sensor_b.mean()) / 2
    ax.axhline(overall_mean, linestyle='--', color='red', label='Overall Mean')

    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Box Plot of Sensor Temperatures')
    ax.legend()
# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.  
import matplotlib.pyplot as plt

def main():
    """
    Main function to generate data and create plots.
    """
    sensor_a, sensor_b, timestamps = generate_data(seed=5356)

    fig, axs = plt.subplots(2, 2, figsize=(10, 8))
    axs = axs.flatten()

    plot_scatter(sensor_a, sensor_b, timestamps, axs[0])
    plot_histogram(sensor_a, sensor_b, axs[1])
    plot_box(sensor_a, sensor_b, axs[2])
    axs[3].axis('off')
    plt.tight_layout()
    plt.savefig('sensor_analysis.png', dpi=150, bbox_inches='tight')
    plt.show()


if __name__ == "__main__":
    main()