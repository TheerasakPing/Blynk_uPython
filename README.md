# Blynk MicroPython Library

**Project**: Blynk IoT Platform for MicroPython  
**Description**: A complete MicroPython library for connecting IoT devices to Blynk Cloud  
**Author**: Converted from Blynk C++ Library  
**License**: MIT License  
**Version**: 1.0.0  
**Date**: 2025-11-27

## Changelog

- **v1.0.0** (2025-11-27): Initial MicroPython conversion from C++ library

---

## Features

✅ **Core Features**:

- Full Blynk protocol implementation
- Virtual pin support (read/write)
- Hardware pin support (digital/analog/PWM)
- Widget support (LCD, LED, Terminal, RTC, Map, TimeInput)
- Event handling system
- Timer functionality
- Auto-reconnection
- Heartbeat mechanism

✅ **Supported Hardware**:

- ESP32 (WiFi, BLE, SSL)
- ESP8266 (WiFi, SSL)
- Raspberry Pi Pico W
- Any MicroPython board with network capability

✅ **Connection Types**:

- WiFi (WPA/WPA2)
- SSL/TLS secure connections
- Bluetooth Low Energy (BLE)

---

## Installation

### Method 1: Manual Installation

1. Copy the `blynk` folder to your MicroPython device
2. Import in your code: `import blynk`

### Method 2: Upload via ampy

```bash
ampy --port /dev/ttyUSB0 put blynk
```

### Method 3: Upload via Thonny

1. Open Thonny IDE
2. Connect to your device
3. Upload the entire `blynk` folder

---

## Quick Start

### ESP32/ESP8266 Basic Example

```python
import blynk
from machine import Pin
import time

# Initialize Blynk
blynk_client = blynk.Blynk('YOUR_AUTH_TOKEN')

# Connect to WiFi and Blynk
blynk_client.connect_wifi('YOUR_SSID', 'YOUR_PASSWORD')

# Virtual Pin V0 - Read from app
@blynk_client.on("V0")
def v0_write_handler(value):
    print(f"V0 value from app: {value}")

# Virtual Pin V1 - Write to app
led = Pin(2, Pin.OUT)

@blynk_client.on("V1")
def v1_write_handler(value):
    led.value(int(value[0]))
    print(f"LED: {value[0]}")

# Main loop
while True:
    blynk_client.run()
    time.sleep(0.01)
```

---

## API Reference

### Core Functions

#### `Blynk(auth_token, server='blynk.cloud', port=80, ssl=False)`

Initialize Blynk client with authentication token.

**Parameters**:

- `auth_token` (str): Your Blynk auth token from the app
- `server` (str): Blynk server address (default: 'blynk.cloud')
- `port` (int): Server port (default: 80 for non-SSL, 443 for SSL)
- `ssl` (bool): Use SSL/TLS connection

**Example**:

```python
blynk_client = blynk.Blynk('YourAuthToken')
blynk_client_ssl = blynk.Blynk('YourAuthToken', ssl=True)
```

#### `connect_wifi(ssid, password)`

Connect to WiFi network.

**Parameters**:

- `ssid` (str): WiFi network name
- `password` (str): WiFi password

**Returns**: `bool` - True if connected successfully

**Example**:

```python
if blynk_client.connect_wifi('MyWiFi', 'MyPassword'):
    print("WiFi Connected!")
```

#### `run()`

Process Blynk events. Must be called continuously in main loop.

**Example**:

```python
while True:
    blynk_client.run()
    time.sleep(0.01)
```

#### `virtual_write(vpin, *values)`

Write value(s) to virtual pin.

**Parameters**:

- `vpin` (int): Virtual pin number
- `*values`: One or more values to write

**Example**:

```python
blynk_client.virtual_write(0, 100)  # Single value
blynk_client.virtual_write(1, 25.5, 60.2)  # Multiple values
```

#### `sync_virtual(vpin)`

Request current value of virtual pin from server.

**Parameters**:

- `vpin` (int): Virtual pin number

**Example**:

```python
blynk_client.sync_virtual(5)
```

---

### Event Handlers

#### `@blynk_client.on(pin)`

Decorator to register handler for virtual pin writes from app.

**Parameters**:

- `pin` (str): Virtual pin identifier (e.g., "V0", "V1")

**Example**:

```python
@blynk_client.on("V0")
def handle_v0(value):
    print(f"Received on V0: {value}")
```

#### `@blynk_client.on("connected")`

Handler called when connected to Blynk server.

**Example**:

```python
@blynk_client.on("connected")
def on_connected():
    print("Blynk connected!")
    blynk_client.sync_virtual(0)  # Request initial state
```

#### `@blynk_client.on("disconnected")`

Handler called when disconnected from Blynk server.

**Example**:

```python
@blynk_client.on("disconnected")
def on_disconnected():
    print("Blynk disconnected!")
```

---

### Widgets

#### LCD Widget

```python
# Get LCD widget on virtual pin V1
lcd = blynk_client.lcd(1)

# Print to LCD
lcd.print(0, 0, "Hello")   # x=0, y=0
lcd.print(0, 1, "World!")  # x=0, y=1

# Clear LCD
lcd.clear()
```

#### LED Widget

```python
# Get LED widget on virtual pin V2
led = blynk_client.led(2)

# Turn on/off
led.on()
led.off()

# Set brightness (0-255)
led.set_brightness(128)

# Set color (RGB)
led.set_color(255, 0, 0)  # Red
```

#### Terminal Widget

```python
# Get Terminal widget on virtual pin V3
terminal = blynk_client.terminal(3)

# Write text
terminal.write("System started\n")
terminal.println("Temperature: 25.5°C")

# Clear terminal
terminal.clear()
```

#### RTC Widget

```python
# Get RTC time
@blynk_client.on("internal:rtc")
def rtc_handler(timestamp):
    print(f"Server time: {timestamp}")

# Request RTC sync
blynk_client.sync_rtc()
```

---

## Advanced Examples

### Timer Example

```python
import blynk
import time
from machine import Pin, ADC

blynk_client = blynk.Blynk('YourAuthToken')
blynk_client.connect_wifi('WiFi-SSID', 'WiFi-Pass')

# Setup sensor
sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)

# Timer function - runs every 1 second
@blynk_client.timer(1000)
def send_sensor_data():
    value = sensor.read()
    blynk_client.virtual_write(0, value)
    print(f"Sensor: {value}")

while True:
    blynk_client.run()
    time.sleep(0.01)
```

### Multiple Widgets Example

```python
import blynk
from machine import Pin, ADC
import time

blynk_client = blynk.Blynk('YourAuthToken')
blynk_client.connect_wifi('WiFi-SSID', 'WiFi-Pass')

# Widgets
lcd = blynk_client.lcd(0)
led_widget = blynk_client.led(1)
terminal = blynk_client.terminal(2)

# Hardware
led_pin = Pin(2, Pin.OUT)
temp_sensor = ADC(Pin(34))

@blynk_client.on("connected")
def on_connect():
    lcd.clear()
    lcd.print(0, 0, "Device Ready")
    terminal.println("System Online")

@blynk_client.on("V3")
def v3_handler(value):
    if int(value[0]) == 1:
        led_pin.on()
        led_widget.on()
        terminal.println("LED: ON")
    else:
        led_pin.off()
        led_widget.off()
        terminal.println("LED: OFF")

@blynk_client.timer(2000)
def read_temperature():
    # Simulate temperature reading
    temp = temp_sensor.read() / 40.96  # Convert to celsius
    lcd.clear()
    lcd.print(0, 0, "Temp: {:.1f}C".format(temp))
    blynk_client.virtual_write(4, temp)

while True:
    blynk_client.run()
    time.sleep(0.01)
```

---

## Migration from Arduino/C++

| Arduino/C++                     | MicroPython                                       |
| ------------------------------- | ------------------------------------------------- |
| `#include <BlynkSimpleEsp32.h>` | `import blynk`                                    |
| `Blynk.begin(auth, ssid, pass)` | `blynk.Blynk(auth).connect_wifi(ssid, pass)`      |
| `BLYNK_WRITE(V0) { ... }`       | `@blynk_client.on("V0")\ndef handler(value): ...` |
| `Blynk.virtualWrite(V0, value)` | `blynk_client.virtual_write(0, value)`            |
| `Blynk.run()`                   | `blynk_client.run()`                              |
| `BlynkTimer timer`              | `@blynk_client.timer(ms)`                         |

---

## Troubleshooting

### Cannot connect to WiFi

- Check SSID and password
- Verify WiFi network is 2.4GHz (ESP8266/ESP32 don't support 5GHz)
- Check signal strength

### Blynk connection fails

- Verify auth token is correct
- Check internet connection
- Try using SSL connection
- Verify server address

### Memory errors

- MicroPython has limited RAM
- Reduce timer frequency
- Limit number of active widgets
- Use `gc.collect()` to free memory

### Performance issues

- Reduce `time.sleep()` duration in main loop
- Optimize timer intervals
- Avoid blocking operations

---

## File Structure

```
blynk/
├── __init__.py          # Main Blynk class
├── protocol.py          # Blynk protocol implementation
├── connection.py        # Connection handlers (WiFi, SSL, BLE)
├── widgets/
│   ├── __init__.py
│   ├── lcd.py           # LCD widget
│   ├── led.py           # LED widget
│   ├── terminal.py      # Terminal widget
│   ├── rtc.py           # RTC widget
│   ├── map.py           # Map widget
│   └── timeinput.py     # TimeInput widget
├── adapters/
│   ├── esp32.py         # ESP32 specific code
│   ├── esp8266.py       # ESP8266 specific code
│   └── pico.py          # Raspberry Pi Pico W
└── utils/
    ├── timer.py         # Timer implementation
    └── helpers.py       # Helper functions
```

---

## Examples Directory

See the `examples/` folder for more detailed examples:

- `examples/basic/` - Simple connection examples
- `examples/widgets/` - Widget usage examples
- `examples/advanced/` - Advanced features and patterns
- `examples/hardware/` - Hardware-specific examples

---

## Requirements

- MicroPython v1.19 or higher
- ESP32/ESP8266/Pico W with WiFi capability
- Blynk account and auth token

---

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

## License

This project is released under The MIT License (MIT)

---

## Resources

- [Blynk Official Website](https://blynk.io)
- [Blynk Documentation](https://docs.blynk.io)
- [MicroPython Documentation](https://docs.micropython.org)
- [Community Forum](http://community.blynk.cc)

---

## Support

For issues and questions:

- GitHub Issues: Create an issue in this repository
- Blynk Community: http://community.blynk.cc
- MicroPython Forum: https://forum.micropython.org
