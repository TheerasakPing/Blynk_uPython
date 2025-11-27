"""
ESP32 Adapter

Project: Blynk MicroPython Library
Description: ESP32-specific implementations
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

ESP32-specific features and optimizations
"""

import machine
import esp32


def get_chip_id():
    """
    Get ESP32 chip ID
    
    Returns:
        str: Chip ID as hex string
    """
    import ubinascii
    chip_id = ubinascii.hexlify(machine.unique_id()).decode()
    return chip_id


def get_hall_sensor():
    """
    Read ESP32 hall effect sensor
    
    Returns:
        int: Hall sensor value
    """
    return esp32.hall_sensor()


def get_temperature():
    """
    Read ESP32 internal temperature sensor
    
    Returns:
        float: Temperature in Fahrenheit
    """
    return (esp32.raw_temperature() - 32) / 1.8


def deep_sleep(seconds):
    """
    Enter deep sleep mode
    
    Args:
        seconds (int): Sleep duration in seconds
    """
    machine.deepsleep(seconds * 1000)


def light_sleep(milliseconds):
    """
    Enter light sleep mode
    
    Args:
        milliseconds (int): Sleep duration in milliseconds
    """
    machine.lightsleep(milliseconds)
