"""
Raspberry Pi Pico W Adapter

Project: Blynk MicroPython Library
Description: Pico W-specific implementations
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Raspberry Pi Pico W-specific features
"""

import machine
import rp2


def get_chip_id():
    """
    Get Pico chip ID
    
    Returns:
        str: Chip ID as hex string
    """
    import ubinascii
    chip_id = ubinascii.hexlify(machine.unique_id()).decode()
    return chip_id


def get_temperature():
    """
    Read Pico internal temperature sensor
    
    Returns:
        float: Temperature in Celsius
    """
    sensor = machine.ADC(4)
    voltage = sensor.read_u16() * (3.3 / 65535)
    temperature = 27 - (voltage - 0.706) / 0.001721
    return temperature


def set_led(state):
    """
    Control onboard LED
    
    Args:
        state (bool): LED state (True=ON, False=OFF)
    """
    led = machine.Pin("LED", machine.Pin.OUT)
    led.value(state)
