"""
Timer Implementation

Project: Blynk MicroPython Library
Description: Timer functionality for Blynk
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Interval timers
  * Timeout timers
  * Timer management

Features:
- Interval-based execution
- One-shot timers
- Multiple timer support

Functions:
- Timer(): Create timer manager
- set_interval(interval_ms, callback): Add interval timer
- set_timeout(timeout_ms, callback): Add timeout timer
- run(): Process timers
"""

import time

# MicroPython compatibility
try:
    time.ticks_ms
except AttributeError:
    # Add ticks_ms for regular Python (testing)
    time.ticks_ms = lambda: int(time.time() * 1000)
    time.ticks_diff = lambda a, b: a - b



class Timer:
    """
    Timer Manager
    
    Usage:
        timer = Timer()
        
        def on_timer():
            print("Timer fired!")
            
        timer.set_interval(1000, on_timer)  # Every 1 second
        
        while True:
            timer.run()
            time.sleep(0.01)
    """
    
    def __init__(self):
        """Initialize timer manager"""
        self._timers = []
        
    def set_interval(self, interval_ms, callback):
        """
        Add interval timer
        
        Args:
            interval_ms (int): Interval in milliseconds
            callback (function): Function to call
            
        Returns:
            int: Timer ID
        """
        timer_id = len(self._timers)
        timer_obj = {
            'id': timer_id,
            'interval': interval_ms,
            'callback': callback,
            'last_run': time.ticks_ms(),
            'one_shot': False,
            'enabled': True
        }
        self._timers.append(timer_obj)
        return timer_id
        
    def set_timeout(self, timeout_ms, callback):
        """
        Add one-shot timeout timer
        
        Args:
            timeout_ms (int): Timeout in milliseconds
            callback (function): Function to call
            
        Returns:
            int: Timer ID
        """
        timer_id = len(self._timers)
        timer_obj = {
            'id': timer_id,
            'interval': timeout_ms,
            'callback': callback,
            'last_run': time.ticks_ms(),
            'one_shot': True,
            'enabled': True
        }
        self._timers.append(timer_obj)
        return timer_id
        
    def disable(self, timer_id):
        """
        Disable timer
        
        Args:
            timer_id (int): Timer ID
        """
        for timer in self._timers:
            if timer['id'] == timer_id:
                timer['enabled'] = False
                break
                
    def enable(self, timer_id):
        """
        Enable timer
        
        Args:
            timer_id (int): Timer ID
        """
        for timer in self._timers:
            if timer['id'] == timer_id:
                timer['enabled'] = True
                timer['last_run'] = time.ticks_ms()
                break
                
    def delete(self, timer_id):
        """
        Delete timer
        
        Args:
            timer_id (int): Timer ID
        """
        self._timers = [t for t in self._timers if t['id'] != timer_id]
        
    def run(self):
        """Process all timers"""
        current_time = time.ticks_ms()
        
        for timer in self._timers[:]:  # Copy list to allow modifications
            if not timer['enabled']:
                continue
                
            # Check if timer should fire
            if time.ticks_diff(current_time, timer['last_run']) >= timer['interval']:
                try:
                    timer['callback']()
                    
                    if timer['one_shot']:
                        # Remove one-shot timer
                        self._timers.remove(timer)
                    else:
                        # Reset interval timer
                        timer['last_run'] = current_time
                        
                except Exception as e:
                    print(f"Timer callback error: {e}")
                    
    def clear(self):
        """Clear all timers"""
        self._timers = []
