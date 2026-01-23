#The purpose of this python program is to channel all market sourcing filters into one main filter 
# that produces a snapshot at time t of all markets that the mm algorithm should start/continue to engage in
#this can be extended to incorporate any number of additional filters 

#Input = dataframe (index = markets, cols = price, 24hrvol, .... , etc)
#Output = series (index = markets, col = {True if market passes filter, False if market does not pass filter})

import pandas as pd
import volatility, volume

VOLUME_THRESHOLD = 0.4

#PLACEHOLDER (loovdrish delete this once ur volatility_filter function is complete)
def volatility_filter(dataframe):
    return None 

def main_filter(dataframe):
    volatiliy_series = volatility_filter(dataframe)
    
    volume_col = dataframe.iloc[:,1]
    volume_series = volume.volume_filter(volume_col)
    
    final_list = volatiliy_series & volume_series # & ... & ... for additional filters
    return final_list 