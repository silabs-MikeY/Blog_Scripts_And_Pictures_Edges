#!/usr/bin/env python3
"""
Matplotlib script to display a 1kHz square wave of 5V
"""

import numpy as np
import matplotlib.pyplot as plt

# Signal parameters
frequency = 1000  # Hz (1kHz)
amplitude = 5  # Volts
sampling_rate = 100000  # Hz (sample at 100kHz for clean square wave)
duration = 0.005  # seconds (5ms to see several cycles)

# Generate time array
t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)

# Generate square wave using numpy
# Square wave: +5V when sin is positive, -5V when sin is negative... but we want 0-5V
# So we create: 5V when sin(2*pi*f*t) >= 0, 0V when sin(2*pi*f*t) < 0
square_wave = amplitude * (np.sin(2 * np.pi * frequency * t) >= 0).astype(float)

# Create figure with 1 subplot
fig, ax = plt.subplots(1, 1, figsize=(14, 5))

# Plot: Square Wave in Time Domain
ax.plot(t * 1000, square_wave, 'b-', linewidth=2)
ax.set_title('1kHz Square Wave (5V)', fontsize=14, fontweight='bold')
ax.set_xlabel('Time (ms)')
ax.set_ylabel('Voltage (V)')
ax.grid(True, alpha=0.3)
ax.set_ylim([-1, 6])
ax.axhline(y=5, color='r', linestyle='--', alpha=0.5, label='5V')
ax.axhline(y=0, color='k', linestyle='-', alpha=0.3, linewidth=0.5)
ax.legend()

# Adjust layout and display
plt.tight_layout()
plt.savefig('/Users/miyablon/Python/1Khz_Square_Wave.png', dpi=150, bbox_inches='tight')
plt.show()

# Calculate and display frequency spectrum in a separate window
fft = np.fft.fft(square_wave)
frequencies = np.fft.fftfreq(len(square_wave), 1/sampling_rate)
magnitude = np.abs(fft) / len(fft)

# Only keep positive frequencies
positive_freq_idx = frequencies > 0
frequencies_positive = frequencies[positive_freq_idx]
magnitude_positive = magnitude[positive_freq_idx]

# Limit to first 10kHz
max_freq_display = 10000  # Hz
idx_max = np.argmax(frequencies_positive >= max_freq_display)
if idx_max == 0:
    idx_max = len(frequencies_positive)

# Create separate figure for frequency spectrum
fig2, ax2 = plt.subplots(1, 1, figsize=(14, 5))
ax2.plot(frequencies_positive[:idx_max], magnitude_positive[:idx_max], 'g-', linewidth=2)
ax2.set_title('Actual Frequency Spectrum of a 1KHz Square Wave', fontsize=14, fontweight='bold')
ax2.set_xlabel('Frequency (Hz)')
ax2.set_ylabel('Magnitude')
ax2.grid(True, alpha=0.3)
ax2.axvline(x=1000, color='b', linestyle='--', alpha=0.7, label='1kHz fundamental')
ax2.legend()

# Set x-axis ticks at 1kHz increments
ax2.set_xticks(np.arange(0, 11000, 1000))
ax2.set_xticklabels([f'{i//1000}kHz' for i in range(0, 11000, 1000)])

plt.tight_layout()
plt.savefig('/Users/miyablon/Python/1Khz_Square_Wave_Freq.png', dpi=150, bbox_inches='tight')
plt.show()

# Generate a pure 1kHz sine wave for comparison
sine_wave = amplitude * np.sin(2 * np.pi * frequency * t)

# Calculate frequency spectrum for sine wave
fft_sine = np.fft.fft(sine_wave)
frequencies_sine = np.fft.fftfreq(len(sine_wave), 1/sampling_rate)
magnitude_sine = np.abs(fft_sine) / len(fft_sine)

# Only keep positive frequencies
positive_freq_idx_sine = frequencies_sine > 0
frequencies_positive_sine = frequencies_sine[positive_freq_idx_sine]
magnitude_positive_sine = magnitude_sine[positive_freq_idx_sine]

# Limit to first 10kHz
idx_max_sine = np.argmax(frequencies_positive_sine >= max_freq_display)
if idx_max_sine == 0:
    idx_max_sine = len(frequencies_positive_sine)

# Create separate figure for sine wave frequency spectrum
fig3, ax3 = plt.subplots(1, 1, figsize=(14, 5))
ax3.plot(frequencies_positive_sine[:idx_max_sine], magnitude_positive_sine[:idx_max_sine], 'g-', linewidth=2)
ax3.set_title('Suspected Frequency Spectrum of a 1KHz Square Wave', fontsize=14, fontweight='bold')
ax3.set_xlabel('Frequency (Hz)')
ax3.set_ylabel('Magnitude')
ax3.grid(True, alpha=0.3)
ax3.axvline(x=1000, color='b', linestyle='--', alpha=0.7, label='1kHz fundamental')
ax3.legend()

# Set x-axis ticks at 1kHz increments
ax3.set_xticks(np.arange(0, 11000, 1000))
ax3.set_xticklabels([f'{i//1000}kHz' for i in range(0, 11000, 1000)])

plt.tight_layout()
plt.savefig('/Users/miyablon/Python/1Khz_Square_Wave_Freq_Sine.png', dpi=150, bbox_inches='tight')
plt.show()

# Create separate figure for sine wave in time domain
fig4, ax4 = plt.subplots(1, 1, figsize=(14, 5))
ax4.plot(t * 1000, sine_wave, 'b-', linewidth=2)
ax4.set_title('1kHz Sine Wave (5V)', fontsize=14, fontweight='bold')
ax4.set_xlabel('Time (ms)')
ax4.set_ylabel('Voltage (V)')
ax4.grid(True, alpha=0.3)
ax4.set_ylim([-6, 6])
ax4.axhline(y=0, color='k', linestyle='-', alpha=0.3, linewidth=0.5)

plt.tight_layout()
plt.savefig('/Users/miyablon/Python/1Khz_Square_Wave_Sine.png', dpi=150, bbox_inches='tight')
plt.show()
