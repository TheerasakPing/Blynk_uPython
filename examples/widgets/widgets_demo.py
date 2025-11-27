"""
Widgets Example

Project: Blynk MicroPython Library
Description: Demonstrates all Blynk widgets
Version: 1.0.0
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Features:
- LCD Widget
- LED Widget
- Terminal Widget
- RTC Widget
- Map Widget

Blynk App Setup:
- V0: LCD Widget
- V1: LED Widget
- V2: Terminal Widget
- V3: Button (for demo)
- V4: Value Display (for demo)
"""

import blynk
import time
from machine import Pin

# Configuration
BLYNK_AUTH = 'YOUR_AUTH_TOKEN'
WIFI_SSID = 'YOUR_SSID'
WIFI_PASSWORD = 'YOUR_PASSWORD'

# Initialize
blynk_client = blynk.Blynk(BLYNK_AUTH)
blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD)

# Create widgets
lcd = blynk_client.lcd(0)
led_widget = blynk_client.led(1)
terminal = blynk_client.terminal(2)

# Hardware
button = Pin(0, Pin.IN, Pin.PULL_UP)

# Connected event
@blynk_client.on("connected")
def on_connected():
    terminal.clear()
    terminal.println("=== Device Connected ===")
    terminal.println("System initialized")
    terminal.println("")
    
    lcd.clear()
    lcd.print(0, 0, "Blynk Ready!")
    lcd.print(0, 1, "Status: Online")
    
    led_widget.off()

# Button handler from app (V3)
@blynk_client.on("V3")
def v3_button_handler(value):
    if int(value[0]) == 1:
        terminal.println("> Button pressed")
        led_widget.on()
        led_widget.set_color(0, 255, 0)  # Green
    else:
        terminal.println("> Button released")
        led_widget.off()

# Update LCD with system info every 2 seconds
@blynk_client.timer(2000)
def update_lcd():
    import gc
    gc.collect()
    
    # Line 0: Uptime
    uptime = time.ticks_ms() // 1000
    hours = uptime // 3600
    minutes = (uptime % 3600) // 60
    seconds = uptime % 60
    
    lcd.clear()
    lcd.print(0, 0, f"Up: {hours:02d}:{minutes:02d}:{seconds:02d}")
    
    # Line 1: Free RAM
    free_ram = gc.mem_free()
    ram_kb = free_ram // 1024
    lcd.print(0, 1, f"RAM: {ram_kb} KB")
    
    # Also send to value display widget
    blynk_client.virtual_write(4, free_ram)

# Blink LED widget every second
led_state = False

@blynk_client.timer(1000)
def blink_led():
    global led_state
    led_state = not led_state
    
    if led_state:
        led_widget.set_brightness(255)
        led_widget.set_color(0, 100, 255)  # Blue
    else:
        led_widget.set_brightness(64)
        led_widget.set_color(0, 50, 128)  # Dim blue

# Monitor button and log to terminal
last_button = 1

@blynk_client.timer(50)
def monitor_button():
    global last_button
    current = button.value()
    
    if current != last_button:
        if current == 0:  # Pressed
            terminal.println(f"[{time.ticks_ms()}] HW Button: PRESSED")
            led_widget.set_color(255, 0, 0)  # Red
        else:  # Released
            terminal.println(f"[{time.ticks_ms()}] HW Button: RELEASED")
            led_widget.set_color(0, 0, 255)  # Blue
        
        last_button = current

# Send temperature demo data every 3 seconds
counter = 0

@blynk_client.timer(3000)
def send_demo_data():
    global counter
    counter += 1
    
    # Simulate temperature reading
    import random
    temp = 20 + random.randint(0, 10) + random.random()
    
    terminal.write(f"Temp reading #{counter}: ")
    terminal.println(f"{temp:.1f}°C")
    
    # Send to app
    blynk_client.virtual_write(5, round(temp, 1))

# RTC sync example
@blynk_client.on("internal:rtc")
def rtc_handler(timestamp):
    terminal.println(f"Server time: {timestamp}")
    
    # Format and display
    import time
    time_tuple = time.localtime(timestamp)
    time_str = "{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(
        time_tuple[0], time_tuple[1], time_tuple[2],
        time_tuple[3], time_tuple[4], time_tuple[5]
    )
    terminal.println(f"Formatted: {time_str}")

# Request RTC sync on connect
@blynk_client.on("connected") 
def request_rtc():
    time.sleep(1)  # Wait a bit
    blynk_client.sync_rtc()
    terminal.println("RTC sync requested")

# Main loop
print("Widgets Example Started")
terminal.println("Main loop started")

while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
    except KeyboardInterrupt:
        terminal.println("Shutting down...")
        break
