"""
Basic Blynk Connection Example

Project: Blynk MicroPython Library
Description: Simple connection example for ESP32/ESP8266
Version: 1.0.0
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial example

Features:
- WiFi connection
- Blynk connection
- Basic virtual pin handling

Usage:
1. Replace YOUR_AUTH_TOKEN with your Blynk auth token
2. Replace YOUR_SSID and YOUR_PASSWORD with your WiFi credentials
3. Upload to your device
4. Run and check output
"""

import blynk
import time
from machine import Pin

# Blynk credentials
BLYNK_AUTH = 'YOUR_AUTH_TOKEN'

# WiFi credentials
WIFI_SSID = 'YOUR_SSID'
WIFI_PASSWORD = 'YOUR_PASSWORD'

# Initialize Blynk
blynk_client = blynk.Blynk(BLYNK_AUTH)

# Connect to WiFi and Blynk
print("Connecting to WiFi and Blynk...")
if blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD):
    print("Connected to Blynk!")
else:
    print("Connection failed!")
    
# Onboard LED (ESP32: GPIO2, ESP8266: GPIO2)
led = Pin(2, Pin.OUT)

# Virtual Pin V0 - Control LED from app
@blynk_client.on("V0")
def v0_handler(value):
    print(f"V0 value: {value}")
    if int(value[0]) == 1:
        led.on()
        print("LED ON")
    else:
        led.off()
        print("LED OFF")

# Virtual Pin V1 - Send uptime to app every 1 second
start_time = time.time()

@blynk_client.timer(1000)
def send_uptime():
    uptime = int(time.time() - start_time)
    blynk_client.virtual_write(1, uptime)
    print(f"Uptime: {uptime}s")

# Connected event
@blynk_client.on("connected")
def on_connected():
    print("Blynk connected event!")
    # Request initial state of V0
    blynk_client.sync_virtual(0)

# Disconnected event  
@blynk_client.on("disconnected")
def on_disconnected():
    print("Blynk disconnected event!")

# Main loop
print("Starting main loop...")
while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
    except KeyboardInterrupt:
        print("Stopped by user")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(1)
