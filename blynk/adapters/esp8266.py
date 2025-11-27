"""
ESP8266 Adapter

Project: Blynk MicroPython Library
Description: ESP8266-specific implementations
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

ESP8266-specific features and optimizations
"""

import machine
import esp


def get_chip_id():
    """
    Get ESP8266 chip ID
    
    Returns:
        str: Chip ID as hex string
    """
    import ubinascii
    chip_id = ubinascii.hexlify(machine.unique_id()).decode()
    return chip_id


def get_flash_id():
    """
    Get flash chip ID
    
    Returns:
        int: Flash chip ID
    """
    return esp.flash_id()


def deep_sleep(seconds):
    """
    Enter deep sleep mode
    
    Args:
        seconds (int): Sleep duration in seconds
    """
    # ESP8266 deep sleep in microseconds
    machine.deepsleep(seconds * 1000000)


def disable_debug():
    """Disable debugging output"""
    esp.osdebug(None)


def enable_debug():
    """Enable debugging output"""
    esp.osdebug(0)
