"""
Basic Blynk Connection Example - DEBUG VERSION

Project: Blynk MicroPython Library
Description: Debug version with verbose logging
Version: 1.0.1
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.1 (2025-11-27): Added debug output
- v1.0.0 (2025-11-27): Initial example

Features:
- WiFi connection
- Blynk connection with debug output
- Basic virtual pin handling
- Verbose error logging

Usage:
1. Replace YOUR_AUTH_TOKEN with your Blynk auth token
2. Replace YOUR_SSID and YOUR_PASSWORD with your WiFi credentials
3. Upload to your device
4. Run and check detailed output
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
print("=== Initializing Blynk ===")
blynk_client = blynk.Blynk(BLYNK_AUTH)

# Connect to WiFi and Blynk
print("=== Connecting to WiFi and Blynk ===")
print(f"Auth token: {BLYNK_AUTH[:4]}...{BLYNK_AUTH[-4:]}")  # Show partial token
print(f"WiFi SSID: {WIFI_SSID}")

connection_result = blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD)
print(f"Connection result: {connection_result}")

if connection_result:
    print("✓ Connected to Blynk successfully!")
else:
    print("✗ Connection failed!")
    print("\nTroubleshooting tips:")
    print("1. Check your auth token is correct")
    print("2. Verify WiFi credentials")
    print("3. Ensure Blynk server is accessible")
    print("4. Check if your device has internet access")
    
# Onboard LED (ESP32: GPIO2, ESP8266: GPIO2)
led = Pin(2, Pin.OUT)

# Virtual Pin V0 - Control LED from app
@blynk_client.on("V0")
def v0_handler(value):
    print(f">>> V0 received: {value}")
    if int(value[0]) == 1:
        led.on()
        print("  → LED turned ON")
    else:
        led.off()
        print("  → LED turned OFF")

# Virtual Pin V1 - Send uptime to app every 1 second
start_time = time.time()

@blynk_client.timer(1000)
def send_uptime():
    uptime = int(time.time() - start_time)
    blynk_client.virtual_write(1, uptime)
    print(f"↑ Sent uptime to V1: {uptime}s")

# Connected event
@blynk_client.on("connected")
def on_connected():
    print("=== ✓ Blynk connected event triggered! ===")
    # Request initial state of V0
    blynk_client.sync_virtual(0)
    print("  → Requested sync for V0")

# Disconnected event  
@blynk_client.on("disconnected")
def on_disconnected():
    print("=== ✗ Blynk disconnected event triggered! ===")

# Main loop
print("\n=== Starting main loop ===")
print("Press Ctrl+C to stop\n")

loop_count = 0
while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
        
        # Show periodic heartbeat
        loop_count += 1
        if loop_count % 500 == 0:  # Every 5 seconds
            print(f"♥ Loop active (count: {loop_count})")
            
    except KeyboardInterrupt:
        print("\n=== Stopped by user ===")
        break
    except Exception as e:
        print(f"✗ Error in main loop: {e}")
        import sys
        sys.print_exception(e)
        time.sleep(1)
