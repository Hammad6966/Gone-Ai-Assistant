import sys
import time
import subprocess
import os
from core import listener, speaker, brain


def launch_shield():
    """Launch the shield in a separate background process."""
    subprocess.Popen([sys.executable, "shield.py"])


def kill_shield():
    """Force kill the window named 'EON_SHIELD'."""
    os.system('taskkill /F /FI "WINDOWTITLE eq EON_SHIELD" /T')


def is_shield_running():
    """Check if the EON_SHIELD window is still running."""
    try:
        # Use tasklist to check for windows with the specific title
        result = subprocess.run(
            'tasklist /FI "WINDOWTITLE eq EON_SHIELD"',
            shell=True,
            capture_output=True,
            text=True
        )
        # If "python" is in the output, the shield is still running
        return "python" in result.stdout.lower()
    except Exception:
        return False


def main():
    print("--- EON SECURE SYSTEM ONLINE ---")
    
    # 1. LOCKDOWN IMMEDIATELY ON STARTUP
    launch_shield()
    speaker.speak("Identity verification required.")

    while True:
        # --- STATE 1: LOCKED (Waiting for Password) ---
        
        # Check if shield was closed manually (keyboard override)
        if not is_shield_running():
            speaker.speak("Manual Override Detected. Welcome My Lord.")
            break  # Move to Active Mode
        
        user_input = listener.listen()

        if user_input is None or user_input == "ERROR":
            continue

        # The Password
        if "open it" in user_input:
            speaker.speak("Welcome, my lord.")
            kill_shield()  # <--- UNLOCKS THE SCREEN
            break  # Exit loop to enter Active Mode
        
        # Wrong Password
        else:
            speaker.speak("Access denied.")

    # --- STATE 2: ACTIVE MODE (Normal Assistant) ---
    speaker.speak("Systems valid. I am ready.")
    while True:
        user_input = listener.listen()
        
        if user_input is None:
            continue
        
        # Exit commands
        if user_input in ["exit", "sleep"] or "goodbye" in user_input:
            speaker.speak("Goodbye.")
            break
        
        # Process command through the brain
        response = brain.process_command(user_input)
        
        # Check if it is a "Fast Lane" response (app already opened in brain.py)
        if "Opening" in response:
            speaker.speak(response)
        
        # Check for LOCK_SYSTEM signal from brain.py
        elif response == "LOCK_SYSTEM_NOW":
            speaker.speak("Locking systems, My Lord.")
            launch_shield()
            main()  # Restart the logic
            return
        
        else:
            # It's a normal AI conversation response
            speaker.speak(response)


if __name__ == "__main__":
    main()
