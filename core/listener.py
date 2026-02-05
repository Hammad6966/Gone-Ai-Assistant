# core/listener.py
import speech_recognition as sr

# Microphone device indices (from check_mic.py output)
# Index 2 = INT pioneer headset (external mic) - PRIORITY 1
# Index 1 = Microphone (Realtek) laptop mic - PRIORITY 2
# None = System default - FALLBACK
MIC_HEADSET_INDEX = 2
MIC_LAPTOP_INDEX = 1

# Global recognizer
r = sr.Recognizer()

# Settings
r.energy_threshold = 300  # Lower = more sensitive
r.dynamic_energy_threshold = False  # Prevent drifting delays
r.pause_threshold = 0.6  # Responds faster when you stop talking

# Current microphone
current_mic = None
current_mic_name = "Unknown"


def _try_mic(index, name):
    """Try to initialize a microphone at the given index."""
    try:
        mic = sr.Microphone(device_index=index)
        # Actually test if it can be opened
        with mic as source:
            # Brief test - if this works, mic is available
            r.adjust_for_ambient_noise(source, duration=0.1)
        print(f"[MIC] ✓ {name} (index {index}) - Available")
        return mic
    except Exception as e:
        print(f"[MIC] ✗ {name} (index {index}) - Not available: {e}")
        return None


def _get_working_mic():
    """Get working microphone: Headset first, then Laptop, then Default."""
    global current_mic_name
    
    # Priority 1: External headset microphone
    mic = _try_mic(MIC_HEADSET_INDEX, "Headset (INT pioneer)")
    if mic:
        current_mic_name = "Headset"
        return mic
    
    # Priority 2: Laptop built-in microphone
    mic = _try_mic(MIC_LAPTOP_INDEX, "Laptop (Realtek)")
    if mic:
        current_mic_name = "Laptop"
        return mic
    
    # Fallback: System default
    print("[MIC] Using system default microphone")
    current_mic_name = "Default"
    return sr.Microphone()


def refresh_mic():
    """Refresh microphone detection (call when headset is connected/disconnected)."""
    global current_mic
    print("[MIC] Refreshing microphone...")
    current_mic = _get_working_mic()
    print(f"[MIC] Active: {current_mic_name}")


# Initialize with working mic on startup
print("[MIC] Detecting microphones...")
current_mic = _get_working_mic()
print(f"[MIC] Active: {current_mic_name}")


def listen(timeout=5, phrase_time_limit=8):
    global current_mic
    
    try:
        with current_mic as source:
            print(f"Gone: Listening... [{current_mic_name}]")
            try:
                audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                command = r.recognize_google(audio)
                print(f"Heard: {command}")
                return command.lower()

            except sr.WaitTimeoutError:
                return None
            except sr.UnknownValueError:
                return None
            except sr.RequestError:
                print("Network error.")
                return "ERROR"
    
    except OSError as e:
        # Mic disconnected - try to find another working mic
        print(f"[MIC] Device error: {e}")
        print("[MIC] Searching for another microphone...")
        current_mic = _get_working_mic()
        return None
