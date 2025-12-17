#!/usr/bin/env python3
"""
Breathing circle animation - a floating window to guide breathing while waiting.
"""

import tkinter as tk
import math
import os
import sys

# Configuration
MIN_RADIUS = 80
MAX_RADIUS = 240
BREATH_CYCLE_MS = 5000  # 5 seconds per breath cycle (inhale + exhale)
WINDOW_SIZE = 600
BG_COLOR = "#1a1a2e"
CIRCLE_COLOR = "#4a90d9"

class BreathingCircle:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Breathe")

        # Make window float on top, remove decorations for cleaner look
        self.root.attributes('-topmost', True)
        self.root.configure(bg=BG_COLOR)

        # Set window size and position (center of screen)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - WINDOW_SIZE) // 2
        y = (screen_height - WINDOW_SIZE) // 2
        self.root.geometry(f"{WINDOW_SIZE}x{WINDOW_SIZE}+{x}+{y}")

        # Create canvas for drawing
        self.canvas = tk.Canvas(
            self.root,
            width=WINDOW_SIZE,
            height=WINDOW_SIZE,
            bg=BG_COLOR,
            highlightthickness=0
        )
        self.canvas.pack()

        # Center point
        self.center_x = WINDOW_SIZE // 2
        self.center_y = WINDOW_SIZE // 2

        # Animation state
        self.time = 0

        # Allow clicking anywhere to close
        self.canvas.bind('<Button-1>', lambda e: self.root.destroy())
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        # Write PID file for cleanup
        pid_file = os.path.expanduser("~/.claude/hooks/breathing-circle.pid")
        with open(pid_file, 'w') as f:
            f.write(str(os.getpid()))

        # Start animation
        self.animate()

    def animate(self):
        # Calculate radius using sine wave for smooth breathing
        # Phase: 0 to 1 over the cycle
        phase = (self.time % BREATH_CYCLE_MS) / BREATH_CYCLE_MS

        # Sine wave for smooth breathing motion
        sine_value = math.sin(phase * 2 * math.pi)

        # Map sine (-1 to 1) to radius (MIN to MAX)
        radius = MIN_RADIUS + (MAX_RADIUS - MIN_RADIUS) * (sine_value + 1) / 2

        # Clear and redraw
        self.canvas.delete("all")

        # Draw the circle
        self.canvas.create_oval(
            self.center_x - radius,
            self.center_y - radius,
            self.center_x + radius,
            self.center_y + radius,
            fill=CIRCLE_COLOR,
            outline=""
        )

        # Update time and schedule next frame
        self.time += 16  # ~60fps
        self.root.after(16, self.animate)

    def run(self):
        self.root.mainloop()

        # Cleanup PID file on exit
        pid_file = os.path.expanduser("~/.claude/hooks/breathing-circle.pid")
        try:
            os.remove(pid_file)
        except:
            pass

if __name__ == "__main__":
    app = BreathingCircle()
    app.run()
