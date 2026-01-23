import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Functions

def validate_volatility(df):
    # Collect the price at each hour over a lookback of 7 days
    num_data_points = 7 * 24
    
    # Number of data rows => Number of data points
    num_rows = df.shape[0]
    print(num_rows)

    # Number of columns => Number of markets
    num_markets = df.shape[1]
    print(num_markets)

    # Name of the columns => Idenditifer for each market
    market_names = list(df.columns)

    # Calculate the log returns for each market
    returns = df - df.shift(1)
    log_returns = np.log(df - df.shift(1))

    # Calculate standard deviation over lookback period
    #   Assumes all markets have at least 168 data points

    #   1. Compute rolling standard deviations
    volatilities = returns.rolling(num_data_points).std().dropna()

    #   2. Calculate the average volatility and the standard deviation of the volatilities

    volatilities_means = []
    volatilities_std_devs = []
    volatilities_max = []
    k = 2
    counters = []
    max_counter = 10
    validations = pd.Series([True] * num_markets)
    
    for i in range(num_markets):
      volatilities_means.append(float(np.mean(volatilities.iloc[:, i])))
      volatilities_std_devs.append(float(np.std(volatilities.iloc[:, i])))
      volatilities_max.append(volatilities_means[0] + k * volatilities_std_devs[0])
      counters.append(0)

  
    # Iterate through the rows of volatilities
    for i in range(volatilities.shape[0]):
      for j in range(num_markets):
        if volatilities.iloc[i, j] > volatilities_max[j]:
          counters[j] += 1
          if counters[j] > max_counter:
            validations.iloc[j] = False

    return validations