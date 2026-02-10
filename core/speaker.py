# core/speaker.py
import edge_tts
import pygame
import asyncio
import os
import pyaudio
import numpy as np

# SETTINGS
VOICE = "en-US-AriaNeural"  # Or "en-GB-RyanNeural"
RATE = "+0%"  # Speed
PITCH = "+0Hz" # Pitch

# AUDIO SENSITIVITY (For Interruption)
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE_AUDIO = 44100
THRESHOLD = 1500  # <--- ADJUST THIS! (Higher = You have to yell to interrupt)

def play_audio_with_interruption(filename):
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    
    # Setup Mic for "Barge-In" detection
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE_AUDIO,
                    input=True,
                    frames_per_buffer=CHUNK)

    print("Eon: (Speaking...) [Say something to interrupt me]")
    
    interrupted = False
    
    while pygame.mixer.music.get_busy():
        try:
            # Read a chunk of audio from the mic
            data = stream.read(CHUNK, exception_on_overflow=False)
            # Convert to number to check volume
            audio_data = np.frombuffer(data, dtype=np.int16)
            volume = np.linalg.norm(audio_data)
            
            # If volume is LOUD, stop speaking
            if volume > THRESHOLD:
                print("Eon: [Interrupted by User]")
                pygame.mixer.music.stop()
                interrupted = True
                break
                
            pygame.time.Clock().tick(10)
            
        except Exception as e:
            print(f"Mic Error: {e}")
            break

    # Cleanup
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    return interrupted

async def generate_audio(text):
    output_file = "speech.mp3"
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await communicate.save(output_file)
    return output_file

def speak(text):
    if not text: return
    
    # Remove emojis/clean text
    clean_text = text
    print(f"Eon: {clean_text}")

    try:
        # Generate File
        filename = asyncio.run(generate_audio(clean_text))
        
        # Play with Interruption Logic
        was_interrupted = play_audio_with_interruption(filename)
        
        # Cleanup file
        if os.path.exists(filename):
            try:
                os.remove(filename)
            except:
                pass
                
        return was_interrupted

    except Exception as e:
        print(f"Speaker Error: {e}")
