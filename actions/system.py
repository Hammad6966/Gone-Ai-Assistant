# actions/system.py
import os
import pyautogui
import time

def open_app(app_name):
    app_mapping = {
        "chrome": "start chrome",
        "notepad": "notepad",
        "calculator": "calc",
        "cmd": "start cmd",
        "explorer": "explorer",
        "settings": "start ms-settings:",
        "spotify": "start spotify",
        "discord": "start discord",
        "code": "code",
        "vscode": "code",
        "vs code": "code",
        "paint": "mspaint",
        "word": "start winword",
        "excel": "start excel",
        "powershell": "powershell",
        "edge": "start msedge",
        "firefox": "start firefox"
    }
    
    cmd = app_mapping.get(app_name.lower())
    if cmd:
        os.system(cmd)
        return f"Launching {app_name}."
    else:
        # Try generic launch
        os.system(f"start {app_name}")
        return f"Attempting to launch {app_name}."

def type_text(text):
    # Small delay to ensure the window is focused
    time.sleep(0.5) 
    # Type with a tiny delay between keys to look "hacker-like"
    pyautogui.write(text, interval=0.05)
    return "Typing finished."

def get_time():
    import datetime
    return datetime.datetime.now().strftime("It is %I:%M %p.")

def get_date():
    import datetime
    return datetime.datetime.now().strftime("Today is %A, %B %d, %Y.")

def take_screenshot():
    import datetime
    try:
        screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'screenshots')
        os.makedirs(screenshots_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(screenshots_dir, f"screenshot_{timestamp}.png")
        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)
        return filepath
    except Exception:
        return None


def smart_click(text):
    """Find text on screen using Ctrl+F and click it."""
    import time
    
    # 1. Open "Find" box
    pyautogui.hotkey('ctrl', 'f')
    time.sleep(0.2)
    
    # 2. Type the link name
    pyautogui.write(text, interval=0.05)
    time.sleep(0.5)  # Wait for Chrome to highlight it
    
    # 3. Close the "Find" box (The selection stays highlighted!)
    pyautogui.press('esc')
    time.sleep(0.1)
    
    # 4. Press Enter to click the highlighted link
    pyautogui.press('enter')
    
    return f"Attempting to click '{text}'."


def scroll_up(clicks=3):
    """Scroll up on the current page."""
    pyautogui.scroll(clicks)
    return "Scrolling up."


def scroll_down(clicks=3):
    """Scroll down on the current page."""
    pyautogui.scroll(-clicks)
    return "Scrolling down."


def next_field():
    """Move to next option/field using Tab."""
    pyautogui.press('tab')
    return "Next option."


def previous_field():
    """Move to previous option/field using Shift+Tab."""
    pyautogui.hotkey('shift', 'tab')
    return "Previous option."


def find_and_click(image_name):
    """Scan the screen for an image and click it."""
    # 1. Define where you keep your button images
    image_path = os.path.join("images", f"{image_name}.png")
    
    if not os.path.exists(image_path):
        return f"Error: I do not have a memory of '{image_name}'."
    
    try:
        # 2. Scan the screen for the image (Confidence 0.8 means 80% match required)
        location = pyautogui.locateCenterOnScreen(image_path, confidence=0.8)
        
        if location:
            pyautogui.click(location)
            return f"Visual match found. Clicking {image_name}."
        else:
            return f"I cannot see {image_name} on the screen."
            
    except Exception as e:
        return "Visual system malfunction. Install opencv-python."


def system_status():
    """Get system vitals: CPU, RAM, Battery."""
    import psutil
    battery = psutil.sensors_battery()
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    
    status = f"CPU is at {cpu}%. RAM is at {memory}%."
    
    if battery:
        status += f" Battery is at {battery.percent}%."
        if battery.power_plugged:
            status += " Charging."
        else:
            status += " Draining."
            
    return status


def write_memory(text):
    """Appends text to a 'memory.txt' file."""
    with open("memory.txt", "a") as f:
        f.write(f"- {text}\n")
    return "Note saved to memory bank."


def read_memory():
    """Reads the memory file back to you."""
    if not os.path.exists("memory.txt"):
        return "My memory banks are empty."
    
    with open("memory.txt", "r") as f:
        content = f.read()
    
    if not content:
        return "Memory is blank."
        
    return f"Here is what I have saved:\n{content}"


def clear_memory():
    """Wipes the memory file."""
    open("memory.txt", "w").close()
    return "Memory banks wiped clean."


def countdown(seconds):
    """Simple countdown timer."""
    import time
    # This freezes the bot for the duration (simple version)
    # Ideally, you'd run this in a thread, but for now:
    if seconds > 60:
        return "I cannot set a timer longer than 60 seconds in this mode."
    
    time.sleep(seconds)
    return "Time is up, My Lord."


def click_list_item(index):
    """
    Finds all occurrences of 'ytdots.png', sorts them top-to-bottom,
    and clicks the N-th one (with an offset to hit the video).
    """
    try:
        # 1. Find ALL matches on screen
        # We use a list() to convert the generator to a countable list
        locations = list(pyautogui.locateAllOnScreen('images/ytdots.png', confidence=0.8))
        
        if not locations:
            return "I cannot see any video lists on this screen."

        # 2. Sort them by Y-coordinate (Top to Bottom)
        # x[1] is the Y-coordinate (Height)
        locations.sort(key=lambda x: x.top)

        # 3. Check if the index exists (e.g., if you ask for 5th but there are only 3)
        if index > len(locations) or index < 1:
            return f"I only see {len(locations)} videos here."

        # 4. Select the target (Index is 1-based, list is 0-based)
        target = locations[index - 1]

        # 5. Calculate Click Point (THE OFFSET)
        # The dots are on the right. We want to click the Video Title (Left).
        # Move 300 pixels to the LEFT of the dots.
        click_x = target.left - 300
        click_y = target.top + 10  # Slightly down to hit the center of the line

        pyautogui.click(click_x, click_y)
        return f"Clicking video number {index}."

    except Exception as e:
        return f"Visual Error: {e}"
