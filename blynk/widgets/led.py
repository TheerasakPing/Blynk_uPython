"""
LED Widget for Blynk

Project: Blynk MicroPython Library
Description: LED widget implementation
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * On/Off control
  * Brightness control (0-255)
  * Color control (RGB)

Features:
- Turn LED on/off
- Set brightness
- Set RGB color

Functions:
- WidgetLED(blynk, pin): Create LED widget
- on(): Turn LED on
- off(): Turn LED off
- set_brightness(value): Set brightness (0-255)
- set_color(r, g, b): Set RGB color
"""


class WidgetLED:
    """
    LED Widget
    
    Usage:
        led = blynk.led(1)
        led.on()
        led.set_brightness(128)
        led.set_color(255, 0, 0)  # Red
    """
    
    def __init__(self, blynk, pin):
        """
        Initialize LED widget
        
        Args:
            blynk: Blynk instance
            pin (int): Virtual pin number
        """
        self.blynk = blynk
        self.pin = pin
        self._brightness = 255
        self._r = 255
        self._g = 255
        self._b = 255
        
    def on(self):
        """Turn LED on (full brightness)"""
        self.blynk.virtual_write(self.pin, 255)
        self._brightness = 255
        
    def off(self):
        """Turn LED off"""
        self.blynk.virtual_write(self.pin, 0)
        self._brightness = 0
        
    def set_brightness(self, value):
        """
        Set LED brightness
        
        Args:
            value (int): Brightness (0-255)
        """
        value = max(0, min(255, int(value)))
        self.blynk.virtual_write(self.pin, value)
        self._brightness = value
        
    def set_color(self, r, g, b):
        """
        Set LED RGB color
        
        Args:
            r (int): Red (0-255)
            g (int): Green (0-255)
            b (int): Blue (0-255)
        """
        r = max(0, min(255, int(r)))
        g = max(0, min(255, int(g)))
        b = max(0, min(255, int(b)))
        
        # Convert RGB to hex color string
        color = f"#{r:02X}{g:02X}{b:02X}"
        
        self.blynk.virtual_write(self.pin, color)
        self._r = r
        self._g = g
        self._b = b
        
    @property
    def brightness(self):
        """Get current brightness"""
        return self._brightness
        
    @property
    def color(self):
        """Get current color as (r, g, b) tuple"""
        return (self._r, self._g, self._b)
