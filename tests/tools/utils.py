#!/usr/bin/env python

import pandas as pd
import numpy as np



def generate_eurusd_time_series(num_values):
    # Set the initial value
    initial_value = 1.2

    # Generate random steps
    steps = np.random.normal(0, 0.01, num_values)

    # Calculate the cumulative sum of the steps
    cumulative_sum = np.cumsum(steps)

    # Add the initial value to the cumulative sum
    eurusd_values = initial_value + cumulative_sum
    
    
    # generate time index
    start_date = pd.Timestamp('2022-01-01') 
    end_date = start_date + pd.DateOffset(days=num_values - 1)
    dates = pd.date_range(start_date, end_date, freq='D')
    
    # assamble the time series
    eurusd_series = pd.Series(eurusd_values.round(4), name="close", index=dates)    

    return eurusd_series

# Example usage
num_values = 100
eurusd_series = generate_eurusd_time_series(num_values)
eurusd_series.to_csv("../data/eurusd.csv", index=True, header=True)