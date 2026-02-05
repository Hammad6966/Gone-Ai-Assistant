import cv2
import numpy as np
import pyautogui
import os
import sys

# Ensure images folder exists
if not os.path.exists("images"):
    os.makedirs("images")

def take_snapshot():
    # 1. Get the name first
    name = input("Enter name for this button (e.g., 'play'): ").strip()
    if not name:
        print("Operation cancelled.")
        return

    print("Taking screenshot in 3 seconds... GO TO THE WINDOW NOW!")
    import time
    time.sleep(3)

    # 2. Capture full screen
    screenshot = pyautogui.screenshot()
    img = np.array(screenshot)
    
    # Convert RGB (Pil) to BGR (OpenCV)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    # 3. Open Selector (Draw a box with mouse, press ENTER to confirm)
    print(f"DRAW A BOX around the '{name}' icon. Press ENTER/SPACE to save. Press C to cancel.")
    r = cv2.selectROI("Gone Snapshot Tool", img, showCrosshair=True, fromCenter=False)
    
    # Check if user cancelled (width or height is 0)
    if r[2] == 0 or r[3] == 0:
        print("Cancelled.")
        cv2.destroyAllWindows()
        return

    # 4. Crop and Save
    imCrop = img[int(r[1]):int(r[1]+r[3]), int(r[0]):int(r[0]+r[2])]
    
    filename = f"images/{name}.png"
    cv2.imwrite(filename, imCrop)
    
    print(f"SUCCESS: Saved as {filename}")
    cv2.destroyAllWindows()

if __name__ == "__main__":
    take_snapshot()
