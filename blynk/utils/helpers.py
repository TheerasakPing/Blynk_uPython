"""
Helper Functions

Project: Blynk MicroPython Library
Description: Helper utilities for Blynk
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Memory management
  * Timing utilities
  * String formatting

Features:
- Memory info
- Free RAM check
- String utilities

Functions:
- get_free_ram(): Get free RAM
- format_bytes(bytes): Format bytes as human-readable
- clamp(value, min_val, max_val): Clamp value to range
"""

import gc


def get_free_ram():
    """
    Get free RAM in bytes
    
    Returns:
        int: Free RAM in bytes
    """
    gc.collect()
    try:
        import micropython
        return gc.mem_free()
    except:
        return 0


def format_bytes(bytes_count):
    """
    Format bytes as human-readable string
    
    Args:
        bytes_count (int): Number of bytes
        
    Returns:
        str: Formatted string (e.g., "1.5 KB")
    """
    if bytes_count < 1024:
        return f"{bytes_count} B"
    elif bytes_count < 1024 * 1024:
        return f"{bytes_count / 1024:.2f} KB"
    else:
        return f"{bytes_count / (1024 * 1024):.2f} MB"


def clamp(value, min_val, max_val):
    """
    Clamp value to range
    
    Args:
        value: Value to clamp
        min_val: Minimum value
        max_val: Maximum value
        
    Returns:
        Clamped value
    """
    return max(min_val, min(max_val, value))


def map_value(value, in_min, in_max, out_min, out_max):
    """
    Map value from one range to another
    
    Args:
        value: Input value
        in_min: Input minimum
        in_max: Input maximum
        out_min: Output minimum
        out_max: Output maximum
        
    Returns:
        Mapped value
    """
    return (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


def constrain(value, min_val, max_val):
    """
    Constrain value to range (alias for clamp)
    
    Args:
        value: Value to constrain
        min_val: Minimum value
        max_val: Maximum value
        
    Returns:
        Constrained value
    """
    return clamp(value, min_val, max_val)


def parse_int(value, default=0):
    """
    Safely parse integer
    
    Args:
        value: Value to parse
        default: Default value if parsing fails
        
    Returns:
        int: Parsed integer or default
    """
    try:
        return int(value)
    except:
        return default


def parse_float(value, default=0.0):
    """
    Safely parse float
    
    Args:
        value: Value to parse
        default: Default value if parsing fails
        
    Returns:
        float: Parsed float or default
    """
    try:
        return float(value)
    except:
        return default
