#!/usr/bin/env python3
"""
Signal visualization script to display:
- 60Hz signal with its frequency spectrum
- 1kHz signal with its frequency spectrum
- Combined signal (60Hz + 1kHz) with its frequency spectrum
"""

import numpy as np
import matplotlib.pyplot as plt

# Signal parameters
sampling_rate = 10000  # Hz (sample at 10kHz to capture both frequencies well)
duration = 0.05  # seconds (shorter timebase to see the signals clearly)
t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)

# Generate signals
signal_60Hz = np.sin(2 * np.pi * 60 * t)
signal_1kHz = np.sin(2 * np.pi * 1000 * t)
combined_signal = signal_60Hz + signal_1kHz

# Calculate frequency spectra (FFT) for all signals
def get_fft_spectrum(signal, sampling_rate):
    fft = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(len(signal), 1/sampling_rate)
    magnitude = np.abs(fft) / len(fft)  # Normalize
    positive_freq_idx = frequencies > 0
    return frequencies[positive_freq_idx], magnitude[positive_freq_idx]

freq_60Hz, mag_60Hz = get_fft_spectrum(signal_60Hz, sampling_rate)
freq_1kHz, mag_1kHz = get_fft_spectrum(signal_1kHz, sampling_rate)
freq_combined, mag_combined = get_fft_spectrum(combined_signal, sampling_rate)

# Limit frequency display to first 3kHz for clearer visualization
max_freq_display = 3000  # Hz
idx_60Hz = np.argmax(freq_60Hz >= max_freq_display)
idx_1kHz = np.argmax(freq_1kHz >= max_freq_display)
idx_combined = np.argmax(freq_combined >= max_freq_display)
if idx_60Hz == 0:
    idx_60Hz = len(freq_60Hz)
if idx_1kHz == 0:
    idx_1kHz = len(freq_1kHz)
if idx_combined == 0:
    idx_combined = len(freq_combined)

# Create figure with 3x2 grid (signals on left, spectra on right)
fig, axes = plt.subplots(3, 2, figsize=(16, 12))

# Row 1: 60Hz Signal and its Spectrum
axes[0, 0].plot(t, signal_60Hz, 'b-', linewidth=2)
axes[0, 0].set_title('60Hz Signal', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Voltage (V)')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].set_ylim([-1.5, 1.5])
axes[0, 0].set_xlabel('Time (s)')

axes[0, 1].plot(freq_60Hz[:idx_60Hz], mag_60Hz[:idx_60Hz], 'g-', linewidth=2)
axes[0, 1].set_title('60Hz Signal - Frequency Spectrum', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Magnitude')
axes[0, 1].set_xlabel('Frequency (Hz)')
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].axvline(x=60, color='blue', linestyle='--', alpha=0.7, label='60Hz peak')
axes[0, 1].legend()

# Row 2: 1kHz Signal and its Spectrum
axes[1, 0].plot(t, signal_1kHz, 'b-', linewidth=2)
axes[1, 0].set_title('1kHz Signal', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel(' Voltage (V)')
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].set_ylim([-1.5, 1.5])
axes[1, 0].set_xlabel('Time (s)')

axes[1, 1].plot(freq_1kHz[:idx_1kHz], mag_1kHz[:idx_1kHz], 'g-', linewidth=2)
axes[1, 1].set_title('1kHz Signal - Frequency Spectrum', fontsize=12, fontweight='bold')
axes[1, 1].set_ylabel('Magnitude')
axes[1, 1].set_xlabel('Frequency (Hz)')
axes[1, 1].grid(True, alpha=0.3)
axes[1, 1].axvline(x=1000, color='green', linestyle='--', alpha=0.7, label='1kHz peak')
axes[1, 1].legend()

# Row 3: Combined Signal and its Spectrum
axes[2, 0].plot(t, combined_signal, 'r-', linewidth=2)
axes[2, 0].set_title('Combined Signal (60Hz + 1kHz)', fontsize=12, fontweight='bold')
axes[2, 0].set_ylabel('Voltage (V)')
axes[2, 0].grid(True, alpha=0.3)
axes[2, 0].set_ylim([-2.5, 2.5])
axes[2, 0].set_xlabel('Time (s)')

axes[2, 1].plot(freq_combined[:idx_combined], mag_combined[:idx_combined], 'g-', linewidth=2)
axes[2, 1].set_title('Combined Signal - Frequency Spectrum', fontsize=12, fontweight='bold')
axes[2, 1].set_ylabel('Magnitude')
axes[2, 1].set_xlabel('Frequency (Hz)')
axes[2, 1].grid(True, alpha=0.3)
axes[2, 1].axvline(x=60, color='blue', linestyle='--', alpha=0.7, label='60Hz peak')
axes[2, 1].axvline(x=1000, color='green', linestyle='--', alpha=0.7, label='1kHz peak')
axes[2, 1].legend()

# Adjust layout and display
plt.tight_layout()
plt.show()

print("All plots displayed successfully!")
