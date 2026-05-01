import wave
import struct

sample_rate = 44100

def generate_square_wave(frequency, duration_ms, volume=0.8):
    num_samples = int(sample_rate * (duration_ms / 1000.0))
    period = sample_rate / frequency
    data = bytearray()
    for i in range(num_samples):
        # Generate 8-bit style square wave
        val = 1 if (i % period) < (period / 2) else -1
        sample = int(volume * 32767.0 * val)
        data.extend(struct.pack('<h', sample))
    return data

def main():
    # C Minor 7 arpeggio loop for retro game vibe
    notes = [261.63, 311.13, 392.00, 466.16, 523.25, 466.16, 392.00, 311.13]
    duration_per_note_ms = 150
    
    with wave.open('menu_music.wav', 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        
        # Write loop a few times (pygame can natively loop the file continuously)
        # We write 4 loops worth so it's a couple of seconds long
        for _ in range(4):
            for note in notes:
                wav_file.writeframesraw(generate_square_wave(note, duration_per_note_ms))
    print("Retro menu music generated.")

if __name__ == "__main__":
    main()
