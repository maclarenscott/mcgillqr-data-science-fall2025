#Definition of Volume:
# The total dollar value of all matched trades that have occured in a given time period.

#Assumptions:
# Data is collected hourly, market filtering occurs hourly
# Input = series (index = markets, col = volume of past 24 hours (24h vol is only accessible via the polymarket API))
# Output = series (index = markets, col = {True if market vol >= min, False if market vol < min})

import pandas as pd 

def volume_filter(series, percentile):
    threshold = series.quantile(percentile)
    filtered_series = series >= threshold
    return filtered_series


#Example:
if __name__ == "__main__":
    markets = pd.Series([5000,4000,7000,8000,10000], index = ["Market1","Market2","Market3","Market4","Market5"])
    print(markets, '\n')
    print(volume_filter(markets, 0.4))

