from pynput.mouse import Listener as MouseListener, Controller as MouseController
from pynput.keyboard import Listener as KeyboardListener, Key
from time import sleep
import random

# To store mouse clicks
clicks = []

# To control the mouse
mouse = MouseController()

# Global variables
playback_active = False
recording_active = True
shutdown = False
iterations = 0
max_iterations = 200



# Function to record mouse clicks
def on_click(x, y, button, pressed):
    global recording_active
    if pressed and recording_active:
        clicks.append((x, y, button))
        print(f"Recorded click at {(x, y)} with {button}")

def get_random(mu, sigma):
    return max(0.01, random.normalvariate(mu, sigma))

# Function to playback mouse clicks with random delay
def playback_clicks():
    global playback_active, iterations, max_iterations, shutdown
    while playback_active and not shutdown:
        if iterations >= max_iterations:
            shutdown = True
        iterations += 1
        print(playback_active)
        sleep(get_random(1.5, 0.5))
        for click in clicks:
            if not playback_active or shutdown:
                break
            x, y, button = click
            sleep(get_random(0.05, 0.01))

            variance = 14
            shift = variance * 0.5
            dx, dy = random.uniform(0, variance) - shift, random.uniform(0, variance) - shift
            mouse.position = (x + dx, y + dy)
            sleep(get_random(0.150, 0000.04))
            # Random delay between 0.2 and 0.4 seconds
            mouse.click(button)
            print(f"Clicked at {(x, y)} with {button}")
            sleep(get_random(0.9, 0.15))
              # Random delay between 0.2 and 0.4 seconds


# Function to handle keyboard input
def on_press(key):
    global playback_active, recording_active, shutdown
    try:
        if key.char == '8':  # Stop the recording when '8' is pressed
            recording_active = False
            print("Recording stopped by user.")
        if key.char == '9':  # Shut down the entire script when '9' is pressed
            playback_active = not playback_active
            print("playback stop requested by user.")
        if key.char == '0':  # Shut down the entire script when '9' is pressed
            shutdown = True
            print("Shutdown requested by user.")
    except AttributeError:
        pass


# Main function to control recording, playback, and keyboard events
def main():
    global playback_active, recording_active, shutdown, iterations, max_iterations

    print("Start clicking to record. Press '8' to stop recording. Press '-' to stop playback, or '9' to shut down.")

    # Start recording clicks
    with MouseListener(on_click=on_click) as mouse_listener, KeyboardListener(on_press=on_press) as keyboard_listener:
        while not shutdown:
            while recording_active and not shutdown:
                pass  # Keep recording until '8' is pressed or shutdown is requested
            # Start playback loop8
            playback_active = True
            while playback_active and not shutdown and iterations < max_iterations:
                playback_clicks()
            clicks = []
            recording_active = True

    print("Exiting script.")


if __name__ == "__main__":
    main()
