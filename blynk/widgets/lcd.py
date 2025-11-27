"""
LCD Widget for Blynk

Project: Blynk MicroPython Library
Description: LCD widget implementation
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Print to LCD
  * Clear LCD
  * Position control

Features:
- Print text at specific position
- Clear display
- Multiple lines support

Functions:
- WidgetLCD(blynk, pin): Create LCD widget
- print(x, y, text): Print text at position
- clear(): Clear display
"""


class WidgetLCD:
    """
    LCD Widget
    
    Usage:
        lcd = blynk.lcd(0)
        lcd.clear()
        lcd.print(0, 0, "Hello")
        lcd.print(0, 1, "World!")
    """
    
    def __init__(self, blynk, pin):
        """
        Initialize LCD widget
        
        Args:
            blynk: Blynk instance
            pin (int): Virtual pin number
        """
        self.blynk = blynk
        self.pin = pin
        
    def print(self, x, y, text):
        """
        Print text at specific position
        
        Args:
            x (int): X position (column)
            y (int): Y position (row)
            text (str): Text to print
        """
        # Send: "p\x00x\x00y\x00text"
        command = f"p\x00{x}\x00{y}\x00{text}"
        self.blynk.virtual_write(self.pin, command)
        
    def clear(self):
        """Clear LCD display"""
        # Send: "clr"
        self.blynk.virtual_write(self.pin, "clr")
