import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DELTA = 0.01 / 24
ROLLING_WINDOW = 12
LOOKBACK_PERIOD = 7 * 24

"""
Assumptions:
- df contains at least  180 rows
"""
def validate_volatility(df):
    changes = df - df.shift(1)
    abs_changes = changes.abs()

    average_changes = abs_changes.rolling(ROLLING_WINDOW).mean()
    average_changes = average_changes.dropna()

    average_changes = average_changes.tail(LOOKBACK_PERIOD)
    validations = (average_changes <= DELTA).all()

    return validations
