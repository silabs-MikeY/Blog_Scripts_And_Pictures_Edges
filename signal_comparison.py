import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# Parameters
# --------------------------------------------------

VLOW = 0.0
VHIGH = 5.0

period_us = 10.0
duty = 0.5

t_us = np.linspace(0, 50, 5000)
phase = np.mod(t_us, period_us)

trace_color = "blue"

# --------------------------------------------------
# I2C signal
# RC rise + sharp fall
# --------------------------------------------------

tau_i2c = 0.5

i2c = np.where(
    phase < duty * period_us,
    VLOW + (VHIGH - VLOW) * (1 - np.exp(-phase / tau_i2c)),
    VLOW
)

# --------------------------------------------------
# SPI slow edges
# --------------------------------------------------

rise_slow = 0.5
fall_slow = 0.5

spi_slow = np.zeros_like(t_us)

rising = phase < rise_slow
high = (phase >= rise_slow) & (phase < duty * period_us)
falling = (phase >= duty * period_us) & (phase < duty * period_us + fall_slow)

spi_slow[rising] = (
    VLOW + (VHIGH - VLOW) * phase[rising] / rise_slow
)
spi_slow[high] = VHIGH
spi_slow[falling] = (
    VHIGH
    - (VHIGH - VLOW)
    * (phase[falling] - duty * period_us)
    / fall_slow
)

# --------------------------------------------------
# SPI fast edges
# --------------------------------------------------

rise_fast = 0.05
fall_fast = 0.05

spi_fast = np.zeros_like(t_us)

rising = phase < rise_fast
high = (phase >= rise_fast) & (phase < duty * period_us)
falling = (phase >= duty * period_us) & (phase < duty * period_us + fall_fast)

spi_fast[rising] = (
    VLOW + (VHIGH - VLOW) * phase[rising] / rise_fast
)
spi_fast[high] = VHIGH
spi_fast[falling] = (
    VHIGH
    - (VHIGH - VLOW)
    * (phase[falling] - duty * period_us)
    / fall_fast
)

# --------------------------------------------------
# Plot
# --------------------------------------------------

fig, axes = plt.subplots(
    3, 1,
    figsize=(12, 7),
    sharex=True
)

signals = [
    (i2c, "I2C signal"),
    (spi_slow, "SPI Signal with slow edges"),
    (spi_fast, "SPI Signal with fast edges")
]

for ax, (sig, title) in zip(axes, signals):
    ax.plot(t_us, sig, color=trace_color, linewidth=2)

    ax.set_ylim(-0.5, 6)
    ax.set_yticks([0, 2.5, 5])
    ax.set_ylabel("Voltage (V)")
    ax.grid(True, alpha=0.3)

    ax.set_title(title, fontsize=12)

axes[-1].set_xlabel("Time (us)")

plt.tight_layout()
plt.show()