"""
Temperature and Humidity Monitor

Project: Blynk MicroPython Library
Description: Complete IoT temperature/humidity monitoring system
Version: 1.0.0
Author: Blynk MicroPython Team
License: MIT
Date: 2025-11-27

Hardware:
- ESP32/ESP8266
- DHT22 temperature/humidity sensor on GPIO4

Blynk App Widgets:
- V0: Temperature gauge
- V1: Humidity gauge
- V2: LCD display
- V3: Terminal for logs
- V4: LED indicator
- V5: History graph (temperature)
- V6: History graph (humidity)
"""

import blynk
import time
from machine import Pin

# Try to import DHT library
try:
    import dht
    DHT_AVAILABLE = True
except:
    DHT_AVAILABLE = False
    print("WARNING: DHT module not available, using simulated data")

# Configuration
BLYNK_AUTH = 'YOUR_AUTH_TOKEN'
WIFI_SSID = 'YOUR_SSID'
WIFI_PASSWORD = 'YOUR_PASSWORD'

DHT_PIN = 4  # GPIO4

# Initialize Blynk
blynk_client = blynk.Blynk(BLYNK_AUTH)
blynk_client.connect_wifi(WIFI_SSID, WIFI_PASSWORD)

# Initialize DHT sensor
if DHT_AVAILABLE:
    sensor = dht.DHT22(Pin(DHT_PIN))
else:
    sensor = None

# Create widgets
lcd = blynk_client.lcd(2)
terminal = blynk_client.terminal(3)
led = blynk_client.led(4)

# Temperature thresholds
TEMP_HIGH = 30.0  # Celsius
TEMP_LOW = 15.0

# Humidity thresholds
HUMIDITY_HIGH = 80.0
HUMIDITY_LOW = 30.0

def read_sensor():
    """Read temperature and humidity from sensor"""
    if DHT_AVAILABLE and sensor:
        try:
            sensor.measure()
            temp = sensor.temperature()
            humidity = sensor.humidity()
            return temp, humidity, True
        except Exception as e:
            terminal.println(f"Sensor error: {e}")
            return 0, 0, False
    else:
        # Simulated data
        import random
        temp = 20 + random.random() * 10
        humidity = 50 + random.random() * 20
        return temp, humidity, True

def check_alerts(temp, humidity):
    """Check for temperature/humidity alerts"""
    alerts = []
    
    if temp > TEMP_HIGH:
        alerts.append(f"HIGH TEMP: {temp:.1f}°C")
        led.set_color(255, 0, 0)  # Red
        led.on()
    elif temp < TEMP_LOW:
        alerts.append(f"LOW TEMP: {temp:.1f}°C")
        led.set_color(0, 0, 255)  # Blue
        led.on()
    elif humidity > HUMIDITY_HIGH:
        alerts.append(f"HIGH HUMIDITY: {humidity:.1f}%")
        led.set_color(255, 165, 0)  # Orange
        led.on()
    elif humidity < HUMIDITY_LOW:
        alerts.append(f"LOW HUMIDITY: {humidity:.1f}%")
        led.set_color(255, 255, 0)  # Yellow
        led.on()
    else:
        led.set_color(0, 255, 0)  # Green
        led.on()
    
    return alerts

# Read and send data every 2 seconds
@blynk_client.timer(2000)
def send_sensor_data():
    temp, humidity, success = read_sensor()
    
    if not success:
        return
    
    # Send to virtual pins
    blynk_client.virtual_write(0, round(temp, 1))
    blynk_client.virtual_write(1, round(humidity, 1))
    
    # Update LCD
    lcd.clear()
    lcd.print(0, 0, f"Temp: {temp:.1f}C")
    lcd.print(0, 1, f"Humi: {humidity:.1f}%")
    
    # Check alerts
    alerts = check_alerts(temp, humidity)
    for alert in alerts:
        terminal.println(f"[ALERT] {alert}")
        blynk_client.log_event("sensor_alert", alert)

# Log system status every 10 seconds
@blynk_client.timer(10000)
def log_status():
    import gc
    gc.collect()
    
    uptime = time.ticks_ms() // 1000
    free_ram = gc.mem_free()
    
    terminal.write(f"[{uptime}s] ")
    terminal.println(f"RAM: {free_ram // 1024}KB")

# Manual refresh button (V10)
@blynk_client.on("V10")
def manual_refresh(value):
    if int(value[0]) == 1:
        terminal.println("Manual refresh requested")
        send_sensor_data()

# Set thresholds from app (V11, V12)
@blynk_client.on("V11")
def set_temp_threshold(value):
    global TEMP_HIGH, TEMP_LOW
    if len(value) >= 2:
        TEMP_LOW = float(value[0])
        TEMP_HIGH = float(value[1])
        terminal.println(f"Temp thresholds: {TEMP_LOW}-{TEMP_HIGH}°C")

@blynk_client.on("V12")
def set_humidity_threshold(value):
    global HUMIDITY_LOW, HUMIDITY_HIGH
    if len(value) >= 2:
        HUMIDITY_LOW = float(value[0])
        HUMIDITY_HIGH = float(value[1])
        terminal.println(f"Humidity thresholds: {HUMIDITY_LOW}-{HUMIDITY_HIGH}%")

@blynk_client.on("connected")
def on_connected():
    terminal.clear()
    terminal.println("======================")
    terminal.println("  Temp/Humidity Monitor")
    terminal.println("======================")
    terminal.println("")
    
    if DHT_AVAILABLE and sensor:
        terminal.println("Sensor: DHT22")
    else:
        terminal.println("Sensor: SIMULATED")
    
    terminal.println(f"Pin: GPIO{DHT_PIN}")
    terminal.println("")
    terminal.println("System ready!")
    
    lcd.clear()
    lcd.print(0, 0, "System Ready")
    lcd.print(0, 1, "Reading...")

# Main loop
print("Temperature Monitor Started")
while True:
    try:
        blynk_client.run()
        time.sleep(0.01)
    except KeyboardInterrupt:
        terminal.println("System shutdown")
        break
