import wave
import struct

sample_rate = 44100

def generate_triangle_wave(frequency, duration_ms, volume=0.4):
    num_samples = int(sample_rate * (duration_ms / 1000.0))
    period = sample_rate / frequency
    data = bytearray()
    for i in range(num_samples):
        # Triangle wave logic for a softer tone
        pos = (i % period) / period
        if pos < 0.5:
            val = 4 * pos - 1
        else:
            val = 3 - 4 * pos
        sample = int(volume * 32767.0 * val)
        data.extend(struct.pack('<h', sample))
    return data

def build_silence(duration_ms):
    num_samples = int(sample_rate * (duration_ms / 1000.0))
    data = bytearray()
    for _ in range(num_samples):
        data.extend(struct.pack('<h', 0))
    return data

def main():
    # Ambient deep retro bassline (E2, G2, A2) -> minimal distraction
    notes = [82.41, 0, 98.00, 0, 110.00, 0, 98.00, 0] 
    duration_per_note_ms = 300 # Slower pacing
    
    with wave.open('play_music.wav', 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        
        # Loop enough to be a few seconds
        for _ in range(4):
            for note in notes:
                if note == 0:
                    wav_file.writeframesraw(build_silence(duration_per_note_ms))
                else:
                    wav_file.writeframesraw(generate_triangle_wave(note, duration_per_note_ms))
    print("In-game background music generated.")

if __name__ == "__main__":
    main()
