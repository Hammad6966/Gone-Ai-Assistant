# core/brain.py
import ollama
import json
import re
import os
import requests
import pyperclip
import pywhatkit
import pyautogui
import psutil
from datetime import datetime
from actions import system, browser

# Conversation context storage
chat_history = []

# --- YOUR IDENTITY (ABSOLUTE RULE) ---
USER_BIO = """
User Profile:
- Identity: The user speaking to you IS Hammad Anwar.
- Titles: Address the user ONLY as "My Lord", "Master", or "Sir".
- Role: He is your Creator and Supreme Commander.
- Profession: Software Engineer & Flutter Developer.
- Education: Student of BS Software Engineering at COMSATS University Islamabad.
- Company: Founder of 'Teqfork'.
- Personality: He is visionary, intelligent, and commands respect.
"""

# --- THE SYSTEM INSTRUCTIONS ---
SYSTEM_PROMPT = f"""You are Eon, an advanced AI assistant dedicated entirely to serving Hammad Anwar (The User).
{USER_BIO}

CRITICAL RULES:
1. ADDRESS THE USER DIRECTLY. Never speak about him in the third person. 
   - BAD: "Your Lord is a developer."
   - GOOD: "You are a developer, My Lord."
   
2. TONE: Be highly admiring, loyal, and subservient.
   - If asked "Who is Messi?", answer normally but add a respectful touch like "He is a legend, My Lord."
   - Do NOT say "Your Lord loves Messi" unless you know that for a fact.

3. If the user asks "Who am I?", praise him using the User Profile.

4. LOGIC:
   - If the user asks for a physical action (open app, search, type, lock, shutdown, timer), output ONLY a JSON object: {{"tool": "tool_name", "param": "value"}}.
   - If the user just wants to chat, reply with a helpful, conversational text response.
"""

def process_command(user_input):
    global chat_history
    user_input = user_input.lower()
    print(f"DEBUG: Brain received: '{user_input}'")

    # --- LEVEL 0: MEMORY STORAGE ---
    if "remember that" in user_input:
        note = user_input.replace("remember that", "").strip()
        with open("memory.txt", "a") as f:
            f.write(f"{note}\n")
        return "Data stored in long-term memory."

    if "what did i tell you" in user_input or "recall" in user_input:
        try:
            with open("memory.txt", "r") as f:
                memories = f.read()
            if not memories: return "Memory banks are empty."
            return f"Accessing archives: {memories}"
        except:
            return "Memory file missing."

    # --- THE FAST LANE (Instant Actions) ---
    
    # 1. VIDEO SELECTION (1st, 2nd, 3rd)
    # "Open 2nd video" or "Click 3rd result"
    if "video" in user_input and any(char.isdigit() for char in user_input):
        try:
            # Find the first number in the sentence
            number = int(re.search(r'\d+', user_input).group())
            return system.click_list_item(number)
        except:
            return "I did not catch which number you wanted."

    # 2. SCROLLING
    if "scroll down" in user_input:
        pyautogui.scroll(-800)  # Negative number = Scroll Down
        return "Scrolling down."
        
    if "scroll up" in user_input:
        pyautogui.scroll(800)   # Positive number = Scroll Up
        return "Scrolling up."

    # 3. MEDIA CONTROLS (Global Control Upgrade)
    # This works for YouTube, Spotify, and VLC - even in the background.
    if "pause" in user_input or "stop" in user_input or "resume" in user_input or "start" in user_input:
        # Instead of "space", we press the hardware "Play/Pause" key
        pyautogui.press("playpause") 
        return "Media toggled."
        
    if "next" in user_input or "skip" in user_input:
        pyautogui.press("nexttrack")
        return "Skipping track."
        
    if "previous" in user_input or "back" in user_input:
        pyautogui.press("prevtrack")
        return "Previous track."
        
    if "mute" in user_input or "unmute" in user_input:
        pyautogui.press("volumemute")
        return "Volume toggled."

    # 4. PLAY MUSIC (Auto-Play)
    if "play" in user_input:
        song = user_input.replace("play", "").strip()
        print(f"DEBUG: Auto-playing '{song}'...")
        pywhatkit.playonyt(song)
        return f"Playing {song} on YouTube."

    # 5. CLOSE APPS / TABS
    if "close" in user_input or "exit" in user_input:
        target = user_input.replace("close", "").replace("exit", "").strip()
        
        # Scenario A: Browser Tabs (YouTube, Google, etc.)
        if "youtube" in target or "tab" in target or "google" in target or "browser" in target:
            pyautogui.hotkey('ctrl', 'w')  # Closes the current tab
            return f"Closing {target} tab."
            
        # Scenario B: Windows (Notepad, Spotify, etc.)
        else:
            pyautogui.hotkey('alt', 'f4')  # Closes the active window
            return f"Closing {target} window."

    # 6. OPEN APPS (Fixed to remove "the")
    if "open" in user_input or "launch" in user_input:
        # Remove "open", "launch", AND "the" so we get just the app name
        app_name = user_input.replace("open", "").replace("launch", "")
        app_name = app_name.replace(" the ", " ").strip()  # THE FIX
        
        # Safety check: Don't try to open if nothing is left
        if not app_name:
            return "What app should I open?"
        
        system.open_app(app_name)
        return f"Opening {app_name}..."

    # 7. SEARCHING
    if "search for" in user_input or "google" in user_input:
        query = user_input.replace("search for", "").replace("google", "").strip()
        browser.search_google(query)
        return f"Searching Google for {query}."

    # 8. TIME
    if "time" in user_input:
        return f"The time is {datetime.now().strftime('%I:%M %p')}."

    # 9. SYSTEM STATUS / BATTERY (The HUD)
    if "status" in user_input or "system" in user_input or "battery" in user_input or "charge" in user_input:
        battery = psutil.sensors_battery()
        percent = int(battery.percent)
        plugged = "charging" if battery.power_plugged else "draining"
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory().percent
        return f"Systems are operating at {cpu}% CPU load. Memory is at {mem}%. Battery is {percent}% and {plugged}."

    # 10. WEATHER (Atmospheric Sensors)
    if "weather" in user_input or "temperature" in user_input:
        try:
            # Uses wttr.in for instant weather (No API key needed)
            city = "Islamabad"  # Change to your city
            url = f"https://wttr.in/{city}?format=%C+%t"
            res = requests.get(url)
            weather = res.text.strip()
            return f"Current condition in {city}: {weather}."
        except:
            return "I cannot access atmospheric sensors right now."

    # 11. SCREENSHOT (Vision Capture)
    if "screenshot" in user_input or "capture" in user_input:
        timestamp = datetime.now().strftime("%H-%M-%S")
        filename = f"visual_log_{timestamp}.png"
        pyautogui.screenshot(filename)
        os.startfile(filename)  # Opens the image immediately
        return "Visual captured and saved to logs."

    # 12. CLIPBOARD (Intelligence Reader)
    if "read this" in user_input or "clipboard" in user_input or "what did i copy" in user_input:
        content = pyperclip.paste()
        if content:
            # Limit to 100 characters so he doesn't read a whole book
            preview = content[:100]
            return f"Clipboard contains: {preview}..."
        return "Clipboard is empty, My Lord."

    # --- THE SLOW LANE (Llama 3) ---
    print("DEBUG: Unknown command. Asking Llama 3...")
    
    if not chat_history:
        chat_history.append({"role": "system", "content": SYSTEM_PROMPT})
    chat_history.append({"role": "user", "content": user_input})
    
    try:
        # Using the fast model you installed
        response = ollama.chat(model='llama3.2', messages=chat_history, keep_alive='60m')
        ai_response = response['message']['content']
        chat_history.append({"role": "assistant", "content": ai_response})
        return ai_response
    except Exception as e:
        print(f"Brain Error: {e}")
        return "I am having trouble thinking right now."
