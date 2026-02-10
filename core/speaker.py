# core/speaker.py
import edge_tts
import pygame
import asyncio
import os
import time

# SETTINGS
VOICE = "en-GB-RyanNeural"  # British Male
RATE = "+0%"  # Speed
PITCH = "+0Hz" # Pitch

# Initialize pygame mixer once
pygame.mixer.init()

async def generate_audio(text):
    output_file = "speech.mp3"
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await communicate.save(output_file)
    return output_file

def speak(text):
    if not text: return
    
    print(f"Eon: {text}")

    try:
        # Generate File
        filename = asyncio.run(generate_audio(text))
        
        # Play audio
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        
        # Wait for playback to finish
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        
        # Unload and cleanup
        pygame.mixer.music.unload()
        time.sleep(0.1)
        
        if os.path.exists(filename):
            os.remove(filename)

    except Exception as e:
        print(f"Speaker Error: {e}")
