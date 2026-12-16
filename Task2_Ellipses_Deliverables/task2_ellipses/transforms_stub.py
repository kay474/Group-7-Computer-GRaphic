"""
transforms_stub.py
3x3 homogeneous transformation utilities matching Task 4's matrix API.
Used to rotate plotted ellipse points around an arbitrary center (xc, yc).
"""

import math
import numpy as np


def translation_matrix(tx, ty):
    return np.array([
        [1.0, 0.0, float(tx)],
        [0.0, 1.0, float(ty)],
        [0.0, 0.0, 1.0]
    ], dtype=float)


def rotation_matrix(angle_deg):
    rad = math.radians(angle_deg)
    c, s = math.cos(rad), math.sin(rad)
    return np.array([
        [c, -s, 0.0],
        [s,  c, 0.0],
        [0.0, 0.0, 1.0]
    ], dtype=float)


def rotation_about_point_matrix(angle_deg, xc, yc):
    """Composite matrix: T(xc, yc) * R(theta) * T(-xc, -yc)."""
    t_to_origin = translation_matrix(-xc, -yc)
    rot = rotation_matrix(angle_deg)
    t_back = translation_matrix(xc, yc)
    return t_back @ rot @ t_to_origin


def transform_points(points, matrix):
    """Applies a 3x3 homogeneous transformation matrix to a list of (x, y) points."""
    transformed = []
    for x, y in points:
        vec = np.array([x, y, 1.0], dtype=float)
        res = matrix @ vec
        transformed.append((int(round(res[0])), int(round(res[1]))))
    return transformed
