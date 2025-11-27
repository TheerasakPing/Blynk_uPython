"""
Quick Start Guide - Blynk MicroPython

Get started with Blynk in 5 minutes!
"""

import blynk
import time
from machine import Pin

# ========================================
# CONFIGURATION - Update these values!
# ========================================

BLYNK_AUTH = 'YOUR_AUTH_TOKEN_HERE'  # Get from Blynk app
WIFI_SSID = 'YOUR_WIFI_NAME'         # Your WiFi network name
WIFI_PASSWORD = 'YOUR_WIFI_PASSWORD' # Your WiFi password

# ========================================
# SETUP
# ========================================

# Create Blynk client
blynk_client = blynk.Blynk(BLYNK_AUTH)

# Connect to WiFi and Blynk
print("Connecting...")
if blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD):
    print("✓ Connected to Blynk!")
else:
    print("✗ Connection failed!")
    print("Check your credentials and try again")

# ========================================
# BLYNK APP WIDGETS
# ========================================

# In Blynk app, create these widgets:
# - V0: Switch (to control LED)
# - V1: Value Display (to see uptime)
# - V2: Button (to test button press)

# ========================================
# HARDWARE SETUP
# ========================================

# Onboard LED (GPIO2 for ESP32/ESP8266)
led = Pin(2, Pin.OUT)

# ========================================
# BLYNK HANDLERS
# ========================================

# V0: Control LED from app
@blynk_client.on("V0")
def v0_switch(value):
    """When switch in app changes, this runs"""
    if int(value[0]) == 1:
        led.on()
        print("💡 LED ON")
    else:
        led.off()
        print("💡 LED OFF")

# V2: Button press
@blynk_client.on("V2")
def v2_button(value):
    """When button in app is pressed"""
    if int(value[0]) == 1:
        print("🔘 Button pressed!")

# Connected event
@blynk_client.on("connected")
def on_connected():
    """Runs when Blynk connects"""
    print("🎉 Blynk connected!")
    # Get current state of switch
    blynk_client.sync_virtual(0)

# ========================================
# TIMERS
# ========================================

# Send uptime every second
start_time = time.time()

@blynk_client.timer(1000)  # 1000ms = 1 second
def send_uptime():
    """Send uptime to V1 every second"""
    uptime = int(time.time() - start_time)
    blynk_client.virtual_write(1, uptime)
    
    # Print every 10 seconds
    if uptime % 10 == 0:
        print(f"⏱️  Uptime: {uptime}s")

# ========================================
# MAIN LOOP
# ========================================

print("🚀 Starting main loop...")
print("📱 Open Blynk app and test the widgets!")
print("Press Ctrl+C to stop")
print("")

try:
    while True:
        # Process Blynk events
        blynk_client.run()
        
        # Small delay
        time.sleep(0.01)
        
except KeyboardInterrupt:
    print("\n👋 Goodbye!")
