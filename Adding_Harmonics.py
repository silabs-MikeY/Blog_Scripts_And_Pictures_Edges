import numpy as np
import matplotlib
matplotlib.use('MacOSX')  # Use macOS native backend
import matplotlib.pyplot as plt

# Parameters
sampling_rate = 100000  # Hz (increased for smooth curves)
duration = 0.01  # 10 ms to see a few cycles
t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)

# Generate waveforms
f1 = 1000  # Fundamental frequency (1 kHz)
A1 = 1.0   # Amplitude of fundamental

# Fundamental frequency (1 kHz, 1V)
wave1 = A1 * np.sin(2 * np.pi * f1 * t)

# Third harmonic (3 kHz, 1/3V amplitude)
f3 = 3 * f1  # 3 kHz
A3 = A1 / 3  # 1/3 amplitude
wave3 = A3 * np.sin(2 * np.pi * f3 * t)

# Combined waveform
combined = wave1 + wave3

# Function to compute frequency spectrum using FFT
def compute_spectrum(signal_data, fs):
    N = len(signal_data)
    freqs = np.fft.fftfreq(N, 1/fs)[:N//2]
    magnitude = 2.0/N * np.abs(np.fft.fft(signal_data))[:N//2]
    return freqs, magnitude

# Compute spectra
freqs1, mag1 = compute_spectrum(wave1, sampling_rate)
freqs3, mag3 = compute_spectrum(wave3, sampling_rate)
freqs_combined, mag_combined = compute_spectrum(combined, sampling_rate)

# Find max magnitude across all spectra for uniform scaling
max_magnitude = max(np.max(mag1), np.max(mag3), np.max(mag_combined))

# Find max amplitude across all waveforms for uniform scaling
max_amplitude = max(np.max(np.abs(wave1)), np.max(np.abs(wave3)), np.max(np.abs(combined)))

# Create figure with 3 rows and 2 columns
fig, axes = plt.subplots(3, 2, figsize=(14, 10))

# Row 1: 1 kHz fundamental
axes[0, 0].plot(t * 1000, wave1, 'b-', linewidth=2)
axes[0, 0].set_ylabel('Voltage (V)', fontsize=10)
axes[0, 0].set_title('1 kHz Sine Wave (Fundamental)', fontsize=12, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].set_xlim([0, 5])  # Show first 5 ms
axes[0, 0].set_ylim([-max_amplitude * 1.2, max_amplitude * 1.2])

axes[0, 1].plot(freqs1, mag1, 'g-', linewidth=2)
axes[0, 1].set_ylabel('Voltage (V)', fontsize=10)
axes[0, 1].set_title('Frequency Spectrum - 1 kHz', fontsize=12, fontweight='bold')
axes[0, 1].set_xlim([0, 15000])
axes[0, 1].set_ylim([0, max_magnitude * 1.1])
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].set_yscale('linear')

# Row 2: Third harmonic (3 kHz)
axes[1, 0].plot(t * 1000, wave3, 'b-', linewidth=2)
axes[1, 0].set_ylabel('Voltage (V)', fontsize=10)
axes[1, 0].set_title('3 kHz Sine Wave (3rd Harmonic, 1/3 Amplitude)', fontsize=12, fontweight='bold')
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].set_xlim([0, 5])  # Show first 5 ms
axes[1, 0].set_ylim([-max_amplitude * 1.2, max_amplitude * 1.2])

axes[1, 1].plot(freqs3, mag3, 'g-', linewidth=2)
axes[1, 1].set_ylabel('Voltage (V)', fontsize=10)
axes[1, 1].set_title('Frequency Spectrum - 3 kHz', fontsize=12, fontweight='bold')
axes[1, 1].set_xlim([0, 15000])
axes[1, 1].set_ylim([0, max_magnitude * 1.1])
axes[1, 1].grid(True, alpha=0.3)
axes[1, 1].set_yscale('linear')

# Row 3: Combined waveform
axes[2, 0].plot(t * 1000, combined, 'r-', linewidth=2)
axes[2, 0].set_xlabel('Time (ms)', fontsize=10)
axes[2, 0].set_ylabel('Voltage (V)', fontsize=10)
axes[2, 0].set_title('Combined Waveform (1 kHz + 3 kHz)', fontsize=12, fontweight='bold')
axes[2, 0].grid(True, alpha=0.3)
axes[2, 0].set_xlim([0, 5])  # Show first 5 ms
axes[2, 0].set_ylim([-max_amplitude * 1.2, max_amplitude * 1.2])

axes[2, 1].plot(freqs_combined, mag_combined, 'g-', linewidth=2)
axes[2, 1].set_xlabel('Frequency (Hz)', fontsize=10)
axes[2, 1].set_ylabel('Voltage (V)', fontsize=10)
axes[2, 1].set_title('Frequency Spectrum - Combined', fontsize=12, fontweight='bold')
axes[2, 1].set_xlim([0, 15000])
axes[2, 1].set_ylim([0, max_magnitude * 1.1])
axes[2, 1].grid(True, alpha=0.3)
axes[2, 1].set_yscale('linear')

plt.tight_layout()
plt.savefig('/Users/miyablon/Python/Adding_Harmonics.png', dpi=150, bbox_inches='tight')
plt.show()

print("Graph saved as 'Adding_Harmonics.png'")
print(f"\nWaveform Summary:")
print(f"Row 1: 1 kHz fundamental sine wave (1V amplitude)")
print(f"Row 2: 3 kHz sine wave (1/3V amplitude) - 3rd harmonic")
print(f"Row 3: Combined waveform showing how harmonics add together")
print(f"\nThis demonstrates the beginning of square wave synthesis!")
print(f"(More odd harmonics would make it closer to a perfect square wave)")

# ===== SECOND WINDOW: Adding 5th Harmonic =====

# Fifth harmonic (5 kHz, 1/5V amplitude)
f5 = 5 * f1  # 5 kHz
A5 = A1 / 5  # 1/5 amplitude
wave5 = A5 * np.sin(2 * np.pi * f5 * t)

# Combined waveform (1 kHz + 3 kHz)
combined_prev = wave1 + wave3

# Combined waveform (1 kHz + 3 kHz + 5 kHz)
combined_with_5 = wave1 + wave3 + wave5

# Compute spectra for second window
freqs_prev, mag_prev = compute_spectrum(combined_prev, sampling_rate)
freqs5, mag5 = compute_spectrum(wave5, sampling_rate)
freqs_with_5, mag_with_5 = compute_spectrum(combined_with_5, sampling_rate)

# Find max magnitude across all spectra for uniform scaling
max_magnitude_2 = max(np.max(mag_prev), np.max(mag5), np.max(mag_with_5))

# Find max amplitude across all waveforms for uniform scaling
max_amplitude_2 = max(np.max(np.abs(combined_prev)), np.max(np.abs(wave5)), np.max(np.abs(combined_with_5)))

# Create second figure with 3 rows and 2 columns
fig2, axes2 = plt.subplots(3, 2, figsize=(14, 10))

# Row 1: Previous combined waveform (1 kHz + 3 kHz)
axes2[0, 0].plot(t * 1000, combined_prev, 'b-', linewidth=2)
axes2[0, 0].set_ylabel('Voltage (V)', fontsize=10)
axes2[0, 0].set_title('Combined: 1 kHz + 3 kHz', fontsize=12, fontweight='bold')
axes2[0, 0].grid(True, alpha=0.3)
axes2[0, 0].set_xlim([0, 5])  # Show first 5 ms
axes2[0, 0].set_ylim([-max_amplitude_2 * 1.2, max_amplitude_2 * 1.2])

axes2[0, 1].plot(freqs_prev, mag_prev, 'g-', linewidth=2)
axes2[0, 1].set_ylabel('Voltage (V)', fontsize=10)
axes2[0, 1].set_title('Frequency Spectrum - 1 kHz + 3 kHz', fontsize=12, fontweight='bold')
axes2[0, 1].set_xlim([0, 15000])
axes2[0, 1].set_ylim([0, max_magnitude_2 * 1.1])
axes2[0, 1].grid(True, alpha=0.3)
axes2[0, 1].set_yscale('linear')

# Row 2: Fifth harmonic (5 kHz)
axes2[1, 0].plot(t * 1000, wave5, 'b-', linewidth=2)
axes2[1, 0].set_ylabel('Voltage (V)', fontsize=10)
axes2[1, 0].set_title('5 kHz Sine Wave (5th Harmonic, 1/5 Amplitude)', fontsize=12, fontweight='bold')
axes2[1, 0].grid(True, alpha=0.3)
axes2[1, 0].set_xlim([0, 5])  # Show first 5 ms
axes2[1, 0].set_ylim([-max_amplitude_2 * 1.2, max_amplitude_2 * 1.2])

axes2[1, 1].plot(freqs5, mag5, 'g-', linewidth=2)
axes2[1, 1].set_ylabel('Voltage (V)', fontsize=10)
axes2[1, 1].set_title('Frequency Spectrum - 5 kHz', fontsize=12, fontweight='bold')
axes2[1, 1].set_xlim([0, 15000])
axes2[1, 1].set_ylim([0, max_magnitude_2 * 1.1])
axes2[1, 1].grid(True, alpha=0.3)
axes2[1, 1].set_yscale('linear')

# Row 3: Combined waveform (1 kHz + 3 kHz + 5 kHz)
axes2[2, 0].plot(t * 1000, combined_with_5, 'r-', linewidth=2)
axes2[2, 0].set_xlabel('Time (ms)', fontsize=10)
axes2[2, 0].set_ylabel('Voltage (V)', fontsize=10)
axes2[2, 0].set_title('Combined Waveform (1 kHz + 3 kHz + 5 kHz)', fontsize=12, fontweight='bold')
axes2[2, 0].grid(True, alpha=0.3)
axes2[2, 0].set_xlim([0, 5])  # Show first 5 ms
axes2[2, 0].set_ylim([-max_amplitude_2 * 1.2, max_amplitude_2 * 1.2])

axes2[2, 1].plot(freqs_with_5, mag_with_5, 'g-', linewidth=2)
axes2[2, 1].set_xlabel('Frequency (Hz)', fontsize=10)
axes2[2, 1].set_ylabel('Voltage (V)', fontsize=10)
axes2[2, 1].set_title('Frequency Spectrum - Combined (1 kHz + 3 kHz + 5 kHz)', fontsize=12, fontweight='bold')
axes2[2, 1].set_xlim([0, 15000])
axes2[2, 1].set_ylim([0, max_magnitude_2 * 1.1])
axes2[2, 1].grid(True, alpha=0.3)
axes2[2, 1].set_yscale('linear')

plt.figure(fig2.number)
plt.tight_layout()
plt.savefig('/Users/miyablon/Python/Adding_Harmonics_5th.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\nSecond Graph saved as 'Adding_Harmonics_5th.png'")
print(f"\nSecond Window Waveform Summary:")
print(f"Row 1: Combined waveform of 1 kHz + 3 kHz")
print(f"Row 2: 5 kHz sine wave (1/5V amplitude) - 5th harmonic")
print(f"Row 3: Combined waveform showing 1 kHz + 3 kHz + 5 kHz")
print(f"\nAs more odd harmonics are added, the waveform gets closer to a square wave!")

# ===== THIRD WINDOW: Adding 7th, 9th, and 11th Harmonics =====

# Seventh harmonic (7 kHz, 1/7V amplitude)
f7 = 7 * f1  # 7 kHz
A7 = A1 / 7  # 1/7 amplitude
wave7 = A7 * np.sin(2 * np.pi * f7 * t)

# Ninth harmonic (9 kHz, 1/9V amplitude)
f9 = 9 * f1  # 9 kHz
A9 = A1 / 9  # 1/9 amplitude
wave9 = A9 * np.sin(2 * np.pi * f9 * t)

# Eleventh harmonic (11 kHz, 1/11V amplitude)
f11 = 11 * f1  # 11 kHz
A11 = A1 / 11  # 1/11 amplitude
wave11 = A11 * np.sin(2 * np.pi * f11 * t)

# Combined waveform (1 kHz + 3 kHz + 5 kHz)
combined_prev_2 = wave1 + wave3 + wave5

# Combined waveform (1 kHz + 3 kHz + 5 kHz + 7 kHz)
combined_with_7 = wave1 + wave3 + wave5 + wave7

# Combined waveform (1 kHz + 3 kHz + 5 kHz + 7 kHz + 9 kHz)
combined_with_9 = wave1 + wave3 + wave5 + wave7 + wave9

# Combined waveform (1 kHz + 3 kHz + 5 kHz + 7 kHz + 9 kHz + 11 kHz)
combined_with_11 = wave1 + wave3 + wave5 + wave7 + wave9 + wave11

# Compute spectra for third window
freqs_prev_2, mag_prev_2 = compute_spectrum(combined_prev_2, sampling_rate)
freqs7, mag7 = compute_spectrum(wave7, sampling_rate)
freqs9, mag9 = compute_spectrum(wave9, sampling_rate)
freqs11, mag11 = compute_spectrum(wave11, sampling_rate)
freqs_with_11, mag_with_11 = compute_spectrum(combined_with_11, sampling_rate)

# Find max magnitude across all spectra for uniform scaling
max_magnitude_3 = max(np.max(mag_prev_2), np.max(mag7), np.max(mag9), np.max(mag11), np.max(mag_with_11))

# Find max amplitude across all waveforms for uniform scaling
max_amplitude_3 = max(np.max(np.abs(combined_prev_2)), np.max(np.abs(wave7)), np.max(np.abs(wave9)), 
                      np.max(np.abs(wave11)), np.max(np.abs(combined_with_11)))

# Create third figure with 5 rows and 2 columns
fig3, axes3 = plt.subplots(5, 2, figsize=(14, 15))

# Row 1: Previous combined waveform (1 kHz + 3 kHz + 5 kHz)
axes3[0, 0].plot(t * 1000, combined_prev_2, 'b-', linewidth=2)
axes3[0, 0].set_ylabel('Voltage (V)', fontsize=10)
axes3[0, 0].set_title('Combined: 1 kHz + 3 kHz + 5 kHz', fontsize=12, fontweight='bold')
axes3[0, 0].grid(True, alpha=0.3)
axes3[0, 0].set_xlim([0, 5])  # Show first 5 ms
axes3[0, 0].set_ylim([-max_amplitude_3 * 1.2, max_amplitude_3 * 1.2])

axes3[0, 1].plot(freqs_prev_2, mag_prev_2, 'g-', linewidth=2)
axes3[0, 1].set_ylabel('Voltage (V)', fontsize=10)
axes3[0, 1].set_title('Frequency Spectrum - 1 kHz + 3 kHz + 5 kHz', fontsize=12, fontweight='bold')
axes3[0, 1].set_xlim([0, 15000])
axes3[0, 1].set_ylim([0, max_magnitude_3 * 1.1])
axes3[0, 1].grid(True, alpha=0.3)
axes3[0, 1].set_yscale('linear')

# Row 2: Seventh harmonic (7 kHz)
axes3[1, 0].plot(t * 1000, wave7, 'b-', linewidth=2)
axes3[1, 0].set_ylabel('Voltage (V)', fontsize=10)
axes3[1, 0].set_title('7 kHz Sine Wave (7th Harmonic, 1/7 Amplitude)', fontsize=12, fontweight='bold')
axes3[1, 0].grid(True, alpha=0.3)
axes3[1, 0].set_xlim([0, 5])  # Show first 5 ms
axes3[1, 0].set_ylim([-max_amplitude_3 * 1.2, max_amplitude_3 * 1.2])

axes3[1, 1].plot(freqs7, mag7, 'g-', linewidth=2)
axes3[1, 1].set_ylabel('Voltage (V)', fontsize=10)
axes3[1, 1].set_title('Frequency Spectrum - 7 kHz', fontsize=12, fontweight='bold')
axes3[1, 1].set_xlim([0, 15000])
axes3[1, 1].set_ylim([0, max_magnitude_3 * 1.1])
axes3[1, 1].grid(True, alpha=0.3)
axes3[1, 1].set_yscale('linear')

# Row 3: Ninth harmonic (9 kHz)
axes3[2, 0].plot(t * 1000, wave9, 'b-', linewidth=2)
axes3[2, 0].set_ylabel('Voltage (V)', fontsize=10)
axes3[2, 0].set_title('9 kHz Sine Wave (9th Harmonic, 1/9 Amplitude)', fontsize=12, fontweight='bold')
axes3[2, 0].grid(True, alpha=0.3)
axes3[2, 0].set_xlim([0, 5])  # Show first 5 ms
axes3[2, 0].set_ylim([-max_amplitude_3 * 1.2, max_amplitude_3 * 1.2])

axes3[2, 1].plot(freqs9, mag9, 'g-', linewidth=2)
axes3[2, 1].set_ylabel('Voltage (V)', fontsize=10)
axes3[2, 1].set_title('Frequency Spectrum - 9 kHz', fontsize=12, fontweight='bold')
axes3[2, 1].set_xlim([0, 15000])
axes3[2, 1].set_ylim([0, max_magnitude_3 * 1.1])
axes3[2, 1].grid(True, alpha=0.3)
axes3[2, 1].set_yscale('linear')

# Row 4: Eleventh harmonic (11 kHz)
axes3[3, 0].plot(t * 1000, wave11, 'b-', linewidth=2)
axes3[3, 0].set_ylabel('Voltage (V)', fontsize=10)
axes3[3, 0].set_title('11 kHz Sine Wave (11th Harmonic, 1/11 Amplitude)', fontsize=12, fontweight='bold')
axes3[3, 0].grid(True, alpha=0.3)
axes3[3, 0].set_xlim([0, 5])  # Show first 5 ms
axes3[3, 0].set_ylim([-max_amplitude_3 * 1.2, max_amplitude_3 * 1.2])

axes3[3, 1].plot(freqs11, mag11, 'g-', linewidth=2)
axes3[3, 1].set_ylabel('Voltage (V)', fontsize=10)
axes3[3, 1].set_title('Frequency Spectrum - 11 kHz', fontsize=12, fontweight='bold')
axes3[3, 1].set_xlim([0, 15000])
axes3[3, 1].set_ylim([0, max_magnitude_3 * 1.1])
axes3[3, 1].grid(True, alpha=0.3)
axes3[3, 1].set_yscale('linear')

# Row 5: Combined waveform (1 kHz + 3 kHz + 5 kHz + 7 kHz + 9 kHz + 11 kHz)
axes3[4, 0].plot(t * 1000, combined_with_11, 'r-', linewidth=2)
axes3[4, 0].set_xlabel('Time (ms)', fontsize=10)
axes3[4, 0].set_ylabel('Voltage (V)', fontsize=10)
axes3[4, 0].set_title('Combined Waveform (1 kHz + 3 kHz + 5 kHz + 7 kHz + 9 kHz + 11 kHz)', fontsize=12, fontweight='bold')
axes3[4, 0].grid(True, alpha=0.3)
axes3[4, 0].set_xlim([0, 5])  # Show first 5 ms
axes3[4, 0].set_ylim([-max_amplitude_3 * 1.2, max_amplitude_3 * 1.2])

axes3[4, 1].plot(freqs_with_11, mag_with_11, 'g-', linewidth=2)
axes3[4, 1].set_xlabel('Frequency (Hz)', fontsize=10)
axes3[4, 1].set_ylabel('Voltage (V)', fontsize=10)
axes3[4, 1].set_title('Frequency Spectrum - Combined (up to 11 kHz)', fontsize=12, fontweight='bold')
axes3[4, 1].set_xlim([0, 15000])
axes3[4, 1].set_ylim([0, max_magnitude_3 * 1.1])
axes3[4, 1].grid(True, alpha=0.3)
axes3[4, 1].set_yscale('linear')

plt.figure(fig3.number)
plt.tight_layout(pad=1.5, h_pad=1.8)
plt.savefig('/Users/miyablon/Python/Adding_Harmonics_7th_9th_11th.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\nThird Graph saved as 'Adding_Harmonics_7th_9th_11th.png'")
print(f"\nThird Window Waveform Summary:")
print(f"Row 1: Combined waveform of 1 kHz + 3 kHz + 5 kHz")
print(f"Row 2: 7 kHz sine wave (1/7V amplitude) - 7th harmonic")
print(f"Row 3: 9 kHz sine wave (1/9V amplitude) - 9th harmonic")
print(f"Row 4: 11 kHz sine wave (1/11V amplitude) - 11th harmonic")
print(f"Row 5: Combined waveform showing 1 kHz + 3 kHz + 5 kHz + 7 kHz + 9 kHz + 11 kHz")
print(f"\nWith 6 harmonics, the waveform is nearly a perfect square wave!")
