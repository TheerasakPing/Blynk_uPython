"""
TimeInput Widget for Blynk

Project: Blynk MicroPython Library
Description: TimeInput widget implementation
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Parse time input from app
  * Start/stop time
  * Timezone support

Features:
- Parse time input from Blynk app
- Get start/stop times
- Timezone offset
- Weekday selection

Functions:
- WidgetTimeInput(blynk, pin): Create TimeInput widget
- parse(value): Parse time input value
"""

import time


class WidgetTimeInput:
    """
    TimeInput Widget
    
    Usage:
        @blynk.on("V4")
        def time_input_handler(value):
            time_input = WidgetTimeInput(blynk, 4)
            data = time_input.parse(value)
            print(f"Start: {data['start_hour']}:{data['start_minute']}")
            print(f"Stop: {data['stop_hour']}:{data['stop_minute']}")
            print(f"Timezone: {data['timezone']}")
    """
    
    def __init__(self, blynk, pin):
        """
        Initialize TimeInput widget
        
        Args:
            blynk: Blynk instance
            pin (int): Virtual pin number
        """
        self.blynk = blynk
        self.pin = pin
        
    def parse(self, value):
        """
        Parse time input value from app
        
        Args:
            value (list): Value list from Blynk
            
        Returns:
            dict: Parsed time input data
                {
                    'start_hour': int,
                    'start_minute': int,
                    'start_second': int,
                    'stop_hour': int,
                    'stop_minute': int,
                    'stop_second': int,
                    'timezone': str,
                    'weekdays': list
                }
        """
        result = {
            'start_hour': 0,
            'start_minute': 0,
            'start_second': 0,
            'stop_hour': 0,
            'stop_minute': 0,
            'stop_second': 0,
            'timezone': 'UTC',
            'weekdays': []
        }
        
        if not value or len(value) == 0:
            return result
            
        try:
            # Parse start time (timestamp)
            if len(value) > 0:
                start_ts = int(value[0])
                start_time = time.localtime(start_ts)
                result['start_hour'] = start_time[3]
                result['start_minute'] = start_time[4]
                result['start_second'] = start_time[5]
                
            # Parse stop time (timestamp)
            if len(value) > 1:
                stop_ts = int(value[1])
                stop_time = time.localtime(stop_ts)
                result['stop_hour'] = stop_time[3]
                result['stop_minute'] = stop_time[4]
                result['stop_second'] = stop_time[5]
                
            # Parse timezone
            if len(value) > 2:
                result['timezone'] = str(value[2])
                
            # Parse weekdays (if available)
            if len(value) > 3:
                weekdays_str = str(value[3])
                # Weekdays: "1,2,3,4,5" = Mon-Fri
                if weekdays_str:
                    result['weekdays'] = [int(d) for d in weekdays_str.split(',')]
                    
        except Exception as e:
            print(f"TimeInput parse error: {e}")
            
        return result
        
    def is_now_active(self, time_data, current_time=None):
        """
        Check if current time is within active period
        
        Args:
            time_data (dict): Parsed time input data
            current_time (int): Current timestamp (uses time.time() if None)
            
        Returns:
            bool: True if currently active
        """
        if current_time is None:
            current_time = time.time()
            
        current = time.localtime(current_time)
        current_hour = current[3]
        current_minute = current[4]
        current_weekday = current[6] + 1  # MicroPython: 0=Monday, adjust to 1=Monday
        
        # Check weekday
        if time_data['weekdays']:
            if current_weekday not in time_data['weekdays']:
                return False
                
        # Check time range
        start_minutes = time_data['start_hour'] * 60 + time_data['start_minute']
        stop_minutes = time_data['stop_hour'] * 60 + time_data['stop_minute']
        current_minutes = current_hour * 60 + current_minute
        
        if start_minutes <= stop_minutes:
            # Normal case: 08:00 - 17:00
            return start_minutes <= current_minutes <= stop_minutes
        else:
            # Overnight case: 22:00 - 06:00
            return current_minutes >= start_minutes or current_minutes <= stop_minutes
