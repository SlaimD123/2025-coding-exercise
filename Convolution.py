# -*- coding: utf-8 -*-
"""
Created on Fri Jun 27 12:39:13 2025

@author: XSY
"""

import numpy as np
from scipy.io import wavfile



sample_rate, audio_data = wavfile.read("C:/Users/XSY/.spyder-py3/Python/audio.wav")
   
def my_convolution(signal, kernal):
    flipped_kernal = kernal[::-1]
    kernal_len = len(flipped_kernal)
    signal_len = len(signal)
    output_len = signal_len - kernal_len + 1
    result = np.zeros(output_len)
    
    for i in range(output_len):
        result[i] = np.sum(signal[i:i+kernal_len] * flipped_kernal)
        
    return result

filter_kernel = [0.25, 0.25, 0.25, 0.25]
a_result = my_convolution(audio_data, filter_kernel)
print(a_result)