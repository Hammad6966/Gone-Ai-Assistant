# shield.py
import tkinter as tk
import time

# Configuration
PASSWORD = "hard life"
ESC_COUNT_REQUIRED = 5
ESC_TIMEOUT = 2.0  # seconds - ESC presses must be within this time

# Track ESC presses for emergency exit
esc_presses = []


def check_password(event=None):
    """Check if entered password is correct."""
    entered = entry.get().lower().strip()
    if entered == PASSWORD:
        root.destroy()


def track_esc(event):
    """Track ESC key presses for emergency exit."""
    global esc_presses
    current_time = time.time()
    
    # Remove old presses (outside timeout window)
    esc_presses = [t for t in esc_presses if current_time - t < ESC_TIMEOUT]
    
    # Add current press
    esc_presses.append(current_time)
    
    # Check if enough rapid presses
    if len(esc_presses) >= ESC_COUNT_REQUIRED:
        root.destroy()


def block_input():
    global root, entry
    
    # Create the main window
    root = tk.Tk()
    root.title("GONE_SHIELD")
    
    # Visual Style - Full screen black
    root.configure(background='black')
    root.attributes('-fullscreen', True)
    root.attributes('-topmost', True)
    
    # The "Lock" Text
    label = tk.Label(
        root, 
        text="G O N E   S Y S T E M   L O C K E D\n\nVERBAL AUTHENTICATION REQUIRED", 
        font=("Courier New", 20, "bold"), 
        fg="#00FF00",
        bg="black"
    )
    label.place(relx=0.5, rely=0.4, anchor="center")
    
    # Subtle hint text
    hint_label = tk.Label(
        root,
        text="[ Manual Override Available ]",
        font=("Courier New", 10),
        fg="#333333",  # Very dark gray - barely visible
        bg="black"
    )
    hint_label.place(relx=0.5, rely=0.92, anchor="center")
    
    # Hidden password entry (subtle dark styling)
    entry = tk.Entry(
        root,
        font=("Courier New", 14),
        fg="#00FF00",
        bg="#0a0a0a",  # Very dark background
        insertbackground="#00FF00",  # Green cursor
        borderwidth=0,
        width=20,
        justify="center",
        show="*"  # Hide password characters
    )
    entry.place(relx=0.5, rely=0.95, anchor="center")
    
    # Auto-focus the entry widget
    entry.focus_set()
    
    # Bind ENTER key to check password
    entry.bind('<Return>', check_password)
    
    # Bind ESC key for emergency exit (5 rapid presses)
    root.bind('<Escape>', track_esc)
    
    # Trap Alt+F4 (prevent closing)
    root.protocol("WM_DELETE_WINDOW", lambda: None)
    
    # Keep focus on entry even if user clicks elsewhere
    def refocus(event):
        entry.focus_set()
    root.bind('<Button-1>', refocus)
    
    root.mainloop()


if __name__ == "__main__":
    block_input()
