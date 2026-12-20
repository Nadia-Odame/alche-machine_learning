#!/usr/bin/env python3
"""Represent and calculate a multivariate normal distribution."""

import numpy as np


class MultiNormal:
    """Represent a multivariate normal distribution."""

    def __init__(self, data):
        """Initialize the distribution using a dataset.

        Args:
            data: A 2D numpy.ndarray of shape (d, n).
        """
        if not isinstance(data, np.ndarray) or data.ndim != 2:
            raise TypeError("data must be a 2D numpy.ndarray")

        d, n = data.shape

        if n < 2:
            raise ValueError("data must contain multiple data points")

        self.mean = np.mean(data, axis=1, keepdims=True)

        centered = data - self.mean
        self.cov = np.matmul(centered, centered.T) / (n - 1)

    def pdf(self, x):
        """Calculate the probability density at a given point.

        Args:
            x: A numpy.ndarray of shape (d, 1).

        Returns:
            The probability density at x.
        """
        if not isinstance(x, np.ndarray):
            raise TypeError("x must be a numpy.ndarray")

        d = self.mean.shape[0]

        if x.shape != (d, 1):
            raise ValueError(
                "x must have the shape ({}, 1)".format(d)
            )

        diff = x - self.mean

        det = np.linalg.det(self.cov)
        inv = np.linalg.inv(self.cov)

        exponent = -0.5 * np.matmul(
            np.matmul(diff.T, inv), diff
        )[0, 0]

        denominator = np.sqrt((2 * np.pi) ** d * det)

        return np.exp(exponent) / denominator
