import wave
import struct
import math

# Create a 1-second silent WAV file
sample_rate = 16000
duration = 1.0
n_frames = int(duration * sample_rate)

with wave.open('test.wav', 'w') as obj:
    obj.setnchannels(1) # mono
    obj.setsampwidth(2) # 16-bit
    obj.setframerate(sample_rate)
    # Write frames of silence
    for _ in range(n_frames):
        data = struct.pack('<h', 0)
        obj.writeframesraw(data)

print("Created test.wav")
