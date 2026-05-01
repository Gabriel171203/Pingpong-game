import wave
import struct
import math

def generate_tone(filename, frequency, duration_ms, volume=0.5):
    sample_rate = 44100
    num_samples = int(sample_rate * (duration_ms / 1000.0))
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        
        for i in range(num_samples):
            # Generate sine wave
            value = int(volume * 32767.0 * math.sin(2.0 * math.pi * frequency * i / sample_rate))
            data = struct.pack('<h', value)
            wav_file.writeframesraw(data)

# High pitch for paddle hit
generate_tone('paddle_hit.wav', 600, 100, 0.4)
# Low pitch for scoring / wall bounce
generate_tone('score.wav', 300, 200, 0.4)
# Wall bounce
generate_tone('wall_hit.wav', 450, 100, 0.4)

print("Sounds generated.")
