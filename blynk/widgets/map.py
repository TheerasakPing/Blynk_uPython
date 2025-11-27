"""
Map Widget for Blynk

Project: Blynk MicroPython Library
Description: Map widget implementation
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Set location
  * Clear map

Features:
- Set marker location with latitude/longitude
- Clear all markers

Functions:
- WidgetMap(blynk, pin): Create Map widget
- location(index, lat, lon, label): Set marker location
- clear(): Clear all markers
"""


class WidgetMap:
    """
    Map Widget
    
    Usage:
        map_widget = blynk.map(3)
        map_widget.location(0, 13.7563, 100.5018, "Bangkok")
    """
    
    def __init__(self, blynk, pin):
        """
        Initialize Map widget
        
        Args:
            blynk: Blynk instance
            pin (int): Virtual pin number
        """
        self.blynk = blynk
        self.pin = pin
        
    def location(self, index, latitude, longitude, label=""):
        """
        Set marker location
        
        Args:
            index (int): Marker index
            latitude (float): Latitude
            longitude (float): Longitude
            label (str): Marker label (optional)
        """
        # Format: "index\x00latitude\x00longitude\x00label"
        self.blynk.virtual_write(self.pin, index, latitude, longitude, label)
        
    def clear(self):
        """Clear all markers"""
        self.blynk.virtual_write(self.pin, "clr")
