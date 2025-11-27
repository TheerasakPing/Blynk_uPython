"""
Terminal Widget for Blynk

Project: Blynk MicroPython Library
Description: Terminal widget implementation
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Write text to terminal
  * Print with newline
  * Clear terminal

Features:
- Write text to terminal
- Auto newline support
- Clear terminal

Functions:
- WidgetTerminal(blynk, pin): Create Terminal widget
- write(text): Write text
- println(text): Write text with newline
- clear(): Clear terminal
"""


class WidgetTerminal:
    """
    Terminal Widget
    
    Usage:
        term = blynk.terminal(2)
        term.println("System started")
        term.write("Temperature: ")
        term.println("25.5C")
        term.clear()
    """
    
    def __init__(self, blynk, pin):
        """
        Initialize Terminal widget
        
        Args:
            blynk: Blynk instance
            pin (int): Virtual pin number
        """
        self.blynk = blynk
        self.pin = pin
        
    def write(self, text):
        """
        Write text to terminal
        
        Args:
            text (str): Text to write
        """
        self.blynk.virtual_write(self.pin, str(text))
        
    def println(self, text=""):
        """
        Write text with newline
        
        Args:
            text (str): Text to write
        """
        self.blynk.virtual_write(self.pin, str(text) + "\n")
        
    def clear(self):
        """Clear terminal"""
        self.blynk.virtual_write(self.pin, "clr")
