"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
python generate_plots.py
"""

import numpy as np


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
