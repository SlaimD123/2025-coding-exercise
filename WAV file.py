# -*- coding: utf-8 -*-
"""
Created on Thu Jun 19 16:03:59 2025

@author: XSY
"""

import numpy as np
from scipy.io import wavfile
import sounddevice as sd
from scipy.signal import lfilter

def play_wav_file(file_path):
    sample_rate, audio_data = wavfile.read(file_path)
    if audio_data.dtype == np.int16:
        audio_data = audio_data.astype(np.float32)/32768.0
    elif audio_data.dtype == np.int32:
        audio_data =  audio_data.astype(np.float32)/2147483648.0
        
    print({sample_rate})
    print({audio_data.shape})
    
    sd.play(audio_data, sample_rate)
    sd.wait()
    
play_wav_file("C:/Users/XSY/.spyder-py3/Python/audio.wav")

def apply_fir_filter(file_path, coefficients):
    sample_rate, audio_data = wavfile.read(file_path)
    if audio_data.dtype == np.int16:
        audio_data = audio_data.astype(np.float32)/32768.0
    elif audio_data.dtype == np.int32:
        audio_data =  audio_data.astype(np.float32)/2147483648.0
    
    filtered_audio = lfilter(coefficients, 1.0, audio_data)
    print("播放原始音频:")
    sd.play(audio_data, sample_rate)
    sd.wait()
    
    print("播放滤波后音频:")
    sd.play(filtered_audio, sample_rate)
    sd.wait()
    
    wavfile.write("filtered.wav", sample_rate, (filtered_audio * 32768).astype(np.int16))
    

coefficients = [0.25, 0.25, 0.25, 0.25]
apply_fir_filter("C:/Users/XSY/.spyder-py3/Python/audio.wav", coefficients)
