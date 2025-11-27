"""
RTC Widget for Blynk

Project: Blynk MicroPython Library
Description: Real-Time Clock widget
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Get server time
  * Timestamp conversion
  * Time formatting

Features:
- Get server timestamp
- Convert to local time
- Format time

Functions:
- WidgetRTC(blynk): Create RTC widget
- sync(): Request time from server
- get_timestamp(): Get current timestamp
- format_time(timestamp, fmt): Format time
"""

import time


class WidgetRTC:
    """
    RTC (Real-Time Clock) Widget
    
    Usage:
        rtc = WidgetRTC(blynk)
        
        @blynk.on("internal:rtc")
        def rtc_handler(timestamp):
            print(f"Server time: {timestamp}")
            print(f"Formatted: {rtc.format_time(timestamp)}")
    """
    
    def __init__(self, blynk):
        """
        Initialize RTC widget
        
        Args:
            blynk: Blynk instance
        """
        self.blynk = blynk
        self._timestamp = 0
        
    def sync(self):
        """Request time sync from server"""
        self.blynk.sync_rtc()
        
    def set_timestamp(self, timestamp):
        """
        Set current timestamp
        
        Args:
            timestamp (int): Unix timestamp
        """
        self._timestamp = timestamp
        
    def get_timestamp(self):
        """
        Get current timestamp
        
        Returns:
            int: Unix timestamp
        """
        return self._timestamp
        
    def format_time(self, timestamp=None, fmt="%Y-%m-%d %H:%M:%S"):
        """
        Format timestamp as string
        
        Args:
            timestamp (int): Unix timestamp (uses current if None)
            fmt (str): Format string
            
        Returns:
            str: Formatted time string
        """
        if timestamp is None:
            timestamp = self._timestamp
            
        try:
            # Convert to time tuple
            time_tuple = time.localtime(timestamp)
            
            # Basic formatting (MicroPython has limited strftime)
            year = time_tuple[0]
            month = time_tuple[1]
            day = time_tuple[2]
            hour = time_tuple[3]
            minute = time_tuple[4]
            second = time_tuple[5]
            
            # Simple format replacements
            result = fmt
            result = result.replace("%Y", f"{year:04d}")
            result = result.replace("%m", f"{month:02d}")
            result = result.replace("%d", f"{day:02d}")
            result = result.replace("%H", f"{hour:02d}")
            result = result.replace("%M", f"{minute:02d}")
            result = result.replace("%S", f"{second:02d}")
            
            return result
        except:
            return str(timestamp)
            
    def get_time_tuple(self, timestamp=None):
        """
        Get time as tuple
        
        Args:
            timestamp (int): Unix timestamp (uses current if None)
            
        Returns:
            tuple: (year, month, day, hour, minute, second, weekday, yearday)
        """
        if timestamp is None:
            timestamp = self._timestamp
            
        return time.localtime(timestamp)
