# core/brain.py
import os
from actions import system, browser
import pyautogui

def clean_command(text):
    # Remove filler words that confuse the bot
    fillers = ["now", "please", "can you", "in the", "on the", "just", "hey gone"]
    for word in fillers:
        text = text.replace(word, "")
    return text.strip()

def process_command(raw_command):
    # 1. CLEAN THE INPUT (Fixes "now in the youtube")
    command = clean_command(raw_command.lower())
    print(f"DEBUG: Logic Engine processing: '{command}'")

    # --- 1. DIRECT SEARCHING (The Fix) ---
    # Instead of "Open Youtube" then "Type", just say "Play [Video]"
    if "play" in command or "watch" in command:
        query = command.replace("play", "").replace("watch", "").strip()
        return browser.search_youtube(query)

    if "search for" in command or "find" in command:
        query = command.replace("search for", "").replace("find", "").strip()
        return browser.search_google(query)

    # --- 2. TYPING & KEYBOARD ---
    # Fix: If you say "Type women cartoon", it types it AND hits Enter if you say "search"
    if "type" in command:
        text = command.replace("type", "").strip()
        system.type_text(text)
        return "Typed."

    if "press enter" in command or "hit enter" in command or "search" == command:
        pyautogui.press('enter')
        return "Enter pressed."

    # --- 3. APPS & WEBSITES ---
    if "open" in command or "start" in command or "go to" in command:
        if "youtube" in command: return browser.open_url("youtube.com")
        if "google" in command: return browser.open_url("google.com")
        if "chrome" in command: return system.open_app("chrome")
        if "notepad" in command: return system.open_app("notepad")
        
        # Universal App Launcher (Try to open whatever you said)
        app_name = command.replace("open", "").replace("start", "").strip()
        return system.open_app(app_name)

    # --- 4. SYSTEM CONTROL ---
    if "lock" in command: return "LOCK_SYSTEM_NOW"
    if "close" in command: 
        pyautogui.hotkey('alt', 'f4')
        return "Closing window."

    # --- 5. VISUAL COMMANDS (Click on screen elements) ---
    # You say: "Locate Spotify" or "Find Play Button" or "Click Settings"
    if "locate" in command or "find icon" in command:
        target = command.replace("locate", "").replace("find icon", "").strip()
        return system.find_and_click(target)
    
    if "click" in command:
        target = command.replace("click", "").strip()
        return system.find_and_click(target)

    # --- 6. SYSTEM DIAGNOSTICS ---
    if "status" in command or "report" in command or "battery" in command or "how are you" in command:
        return system.system_status()

    # --- 7. WINDOW SNAPPING (Iron Man Style) ---
    if "snap left" in command:
        pyautogui.hotkey('win', 'left')
        return "Window docked left."
        
    if "snap right" in command:
        pyautogui.hotkey('win', 'right')
        return "Window docked right."
        
    if "maximize" in command:
        pyautogui.hotkey('win', 'up')
        return "Window maximized."

    # --- 8. MEMORY & NOTES ---
    if "remind me to" in command or "note that" in command:
        # Extract the note: "Remind me to call John" -> "call John"
        note = command.replace("remind me to", "").replace("note that", "").strip()
        return system.write_memory(note)

    if "read notes" in command or "what do i have" in command:
        return system.read_memory()

    if "clear notes" in command or "forget everything" in command:
        return system.clear_memory()

    # --- 9. TIMER ---
    if "timer for" in command:
        # "Timer for 10 seconds"
        try:
            seconds = int([s for s in command.split() if s.isdigit()][0])
            return system.countdown(seconds)
        except:
            return "I did not catch the time duration."

    # --- 10. SELF-DESTRUCT (Kill Switch) ---
    if "kill protocol" in command or "terminate" in command:
        return "KILL_PROGRAM"

    return "Command not recognized."


    