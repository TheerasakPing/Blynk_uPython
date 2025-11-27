"""
Virtual Pins Example

Project: Blynk MicroPython Library
Description: Demonstrates virtual pin read/write operations
Version: 1.0.0
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Features:
- Read from virtual pins (app → device)
- Write to virtual pins (device → app)
- Multiple value handling
- Data types demonstration
"""

import blynk
import time
from machine import Pin, ADC

# Configuration
BLYNK_AUTH = 'YOUR_AUTH_TOKEN'
WIFI_SSID = 'YOUR_SSID'
WIFI_PASSWORD = 'YOUR_PASSWORD'

# Initialize
blynk_client = blynk.Blynk(BLYNK_AUTH)
blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD)

# Setup hardware
led = Pin(2, Pin.OUT)
button = Pin(0, Pin.IN, Pin.PULL_UP)

# ADC for reading analog value (ESP32 only)
try:
    adc = ADC(Pin(34))
    adc.atten(ADC.ATTN_11DB)  # Full range: 0-3.3V
    HAS_ADC = True
except:
    HAS_ADC = False
    print("ADC not available on this board")

# Virtual Pin V0 - Slider (0-100)
@blynk_client.on("V0")
def v0_handler(value):
    brightness = int(value[0])
    print(f"Brightness: {brightness}%")
    # You can use this to control PWM, for example

# Virtual Pin V1 - Switch
@blynk_client.on("V1")
def v1_handler(value):
    state = int(value[0])
    led.value(state)
    print(f"LED: {'ON' if state else 'OFF'}")

# Virtual Pin V2 - Text input
@blynk_client.on("V2")
def v2_handler(value):
    text = value[0] if value else ""
    print(f"Received text: {text}")

# Virtual Pin V3 - Multiple values
@blynk_client.on("V3")
def v3_handler(value):
    if len(value) >= 2:
        x = float(value[0])
        y = float(value[1])
        print(f"Coordinates: X={x}, Y={y}")

# Send button state every 100ms
last_button_state = button.value()

@blynk_client.timer(100)
def send_button_state():
    global last_button_state
    current_state = button.value()
    
    if current_state != last_button_state:
        # Button state changed (0 = pressed, 1 = released)
        blynk_client.virtual_write(10, 1 if current_state == 0 else 0)
        last_button_state = current_state

# Send sensor data every 1 second
@blynk_client.timer(1000)
def send_sensor_data():
    if HAS_ADC:
        # Read analog value
        raw_value = adc.read()
        voltage = (raw_value / 4095.0) * 3.3
        
        # Send to app
        blynk_client.virtual_write(20, raw_value)
        blynk_client.virtual_write(21, round(voltage, 2))
        
        print(f"ADC: {raw_value}, Voltage: {voltage:.2f}V")

# Send system info every 5 seconds
@blynk_client.timer(5000)
def send_system_info():
    import gc
    
    # Free memory
    gc.collect()
    free_ram = gc.mem_free()
    
    # Uptime
    uptime = time.ticks_ms() // 1000
    
    # Send multiple values at once
    blynk_client.virtual_write(30, free_ram, uptime)
    
    print(f"RAM: {free_ram} bytes, Uptime: {uptime}s")

@blynk_client.on("connected")
def on_connected():
    print("Connected! Syncing initial states...")
    blynk_client.sync_virtual(0, 1, 2, 3)

# Main loop
print("Virtual Pins Example Started")
while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
    except KeyboardInterrupt:
        break
