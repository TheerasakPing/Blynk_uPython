"""
SSL Connection Example

Project: Blynk MicroPython Library
Description: Secure SSL/TLS connection to Blynk
Version: 1.0.0
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Features:
- Encrypted SSL/TLS connection
- Secure data transmission
- Same API as non-SSL

Note: SSL uses more memory and is slower than regular connection
"""

import blynk
import time
from machine import Pin

# Configuration
BLYNK_AUTH = 'YOUR_AUTH_TOKEN'
WIFI_SSID = 'YOUR_SSID'
WIFI_PASSWORD = 'YOUR_PASSWORD'

# Initialize with SSL=True
blynk_client = blynk.Blynk(BLYNK_AUTH, ssl=True)

print("Connecting to WiFi...")
if blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD):
    print("Connected securely via SSL!")
else:
    print("Connection failed!")

# LED
led = Pin(2, Pin.OUT)

# Virtual pin handler
@blynk_client.on("V0")
def v0_handler(value):
    led.value(int(value[0]))
    print(f"LED: {value[0]} (via SSL)")

# Send data securely
@blynk_client.timer(1000)
def send_secure_data():
    import time
    timestamp = time.time()
    blynk_client.virtual_write(1, timestamp)
    print(f"Sent secure data: {timestamp}")

@blynk_client.on("connected")
def on_connected():
    print("SSL connection established!")
    blynk_client.sync_virtual(0)

# Main loop
print("SSL Example Started")
while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
    except KeyboardInterrupt:
        break
