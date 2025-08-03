import sounddevice as sd
import numpy as np

duration = 2  # seconds
sample_rate = 24000
frequency = 440  # A4 tone

t = np.linspace(0, duration, int(sample_rate * duration), False)
tone = np.sin(frequency * t * 2 * np.pi) * 0.3
tone = tone.astype(np.float32)

sd.play(tone, samplerate=sample_rate)
sd.wait()
