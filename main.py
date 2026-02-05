import sys
import time
import subprocess
import os
from core.listener import listen
from core.speaker import speak
from core.brain import process_command


def launch_shield():
    """Launch the shield in a separate background process."""
    subprocess.Popen([sys.executable, "shield.py"])


def kill_shield():
    """Force kill the window named 'GONE_SHIELD'."""
    os.system('taskkill /F /FI "WINDOWTITLE eq GONE_SHIELD" /T')


def is_shield_running():
    """Check if the GONE_SHIELD window is still running."""
    try:
        # Use tasklist to check for windows with the specific title
        result = subprocess.run(
            'tasklist /FI "WINDOWTITLE eq GONE_SHIELD"',
            shell=True,
            capture_output=True,
            text=True
        )
        # If "python" is in the output, the shield is still running
        return "python" in result.stdout.lower()
    except Exception:
        return False


def main():
    print("--- GONE SECURE SYSTEM ONLINE ---")
    
    # 1. LOCKDOWN IMMEDIATELY ON STARTUP
    launch_shield()
    speak("Identity verification required.")

    while True:
        # --- STATE 1: LOCKED (Waiting for Password) ---
        
        # Check if shield was closed manually (keyboard override)
        if not is_shield_running():
            speak("Manual Override Detected. Welcome My Lord.")
            break  # Move to Active Mode
        
        user_input = listen()

        if not user_input or user_input == "ERROR":
            continue

        # The Password
        if "hard life" in user_input:
            speak("Welcome, my lord.")
            kill_shield()  # <--- UNLOCKS THE SCREEN
            break  # Exit loop to enter Active Mode
        
        # Wrong Password
        else:
            speak("Access denied.")

    # --- STATE 2: ACTIVE MODE (Normal Assistant) ---
    speak("Systems valid. I am ready.")
    while True:
        command = listen()
        if command:
            response = process_command(command)
            
            # Check for LOCK_SYSTEM signal from brain.py
            if response == "LOCK_SYSTEM_NOW":
                speak("Locking systems, My Lord.")
                launch_shield()
                main()  # Restart the logic
                return
            
            # Check for KILL_PROGRAM signal (Self-Destruct)
            if response == "KILL_PROGRAM":
                speak("Shutting down core systems. Goodbye.")
                sys.exit()
            
            speak(response)


if __name__ == "__main__":
    main()
