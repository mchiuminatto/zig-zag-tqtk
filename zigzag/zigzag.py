import numpy as np
import pandas as pd

def generate_zigzag_indicator(time_series, num_periods, change_threshold):
    # Calculate the differences between consecutive values
    diff = np.diff(time_series)
    
    # Find the local extrema (peaks and troughs)
    peaks = np.where((diff[:-1] > 0) & (diff[1:] < 0))[0] + 1
    troughs = np.where((diff[:-1] < 0) & (diff[1:] > 0))[0] + 1
    
    # Initialize the zig zag indicator
    zigzag = np.zeros_like(time_series)
    
    # Set the initial extrema
    if len(peaks) > 0:
        zigzag[peaks[0]] = time_series[peaks[0]]
    if len(troughs) > 0:
        zigzag[troughs[0]] = time_series[troughs[0]]
    
    # Iterate over the extrema and update the zig zag indicator
    for i in range(1, len(peaks)):
        if (time_series[peaks[i]] - zigzag[peaks[i-1]]) / zigzag[peaks[i-1]] >= change_threshold:
            zigzag[peaks[i]] = time_series[peaks[i]]
        else:
            zigzag[peaks[i]] = zigzag[peaks[i-1]]
    
    for i in range(1, len(troughs)):
        if (time_series[troughs[i]] - zigzag[troughs[i-1]]) / zigzag[troughs[i-1]] <= -change_threshold:
            zigzag[troughs[i]] = time_series[troughs[i]]
        else:
            zigzag[troughs[i]] = zigzag[troughs[i-1]]
            
    # convert to a pandas Series
    zigzag = pd.Series(zigzag, index=time_series.index, name='zigzag')
    
    return zigzag

