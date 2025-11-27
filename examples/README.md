# Examples

This directory contains various examples demonstrating Blynk MicroPython library features.

## Directory Structure

```
examples/
├── basic/              # Basic connection examples
│   ├── 01_simple_connection.py
│   └── 02_virtual_pins.py
├── widgets/            # Widget usage examples
│   └── widgets_demo.py
├── advanced/           # Advanced features
│   └── ssl_connection.py
└── hardware/           # Hardware-specific examples
    └── temperature_monitor.py
```

## Basic Examples

### 01_simple_connection.py

- Basic WiFi and Blynk connection
- Simple LED control from app
- Uptime reporting to app
- Event handlers (connected/disconnected)

**Blynk App Setup:**

- V0: Switch widget (LED control)
- V1: Value display (uptime)

### 02_virtual_pins.py

- Multiple virtual pin handlers
- Reading different data types
- Sending sensor data
- Button monitoring
- System information

**Blynk App Setup:**

- V0: Slider (0-100)
- V1: Switch
- V2: Text input
- V3: Joystick (X, Y values)
- V10: LED indicator
- V20-21: Value displays (ADC)
- V30: Value display (system info)

## Widget Examples

### widgets_demo.py

- LCD widget with real-time updates
- LED widget with colors and brightness
- Terminal widget for logging
- RTC time synchronization
- Complete dashboard example

**Blynk App Setup:**

- V0: LCD widget (16x2)
- V1: LED widget
- V2: Terminal widget
- V3: Button
- V4-5: Value displays

## Advanced Examples

### ssl_connection.py

- Encrypted SSL/TLS connection
- Secure data transmission
- Same API as non-SSL

**Blynk App Setup:**

- V0: Switch
- V1: Value display

## Hardware Examples

### temperature_monitor.py

- Complete IoT monitoring system
- DHT22 temperature/humidity sensor
- Alert system with thresholds
- Data logging
- Event notification

**Blynk App Setup:**

- V0: Gauge (temperature)
- V1: Gauge (humidity)
- V2: LCD widget
- V3: Terminal
- V4: LED (alert indicator)
- V5: SuperChart (temperature history)
- V6: SuperChart (humidity history)
- V10: Button (manual refresh)
- V11: Slider (temperature thresholds)
- V12: Slider (humidity thresholds)

**Hardware Required:**

- DHT22 sensor on GPIO4

## How to Use Examples

1. **Choose an example** based on what you want to learn
2. **Set up Blynk app** with required widgets (see each example)
3. **Update credentials**:
   ```python
   BLYNK_AUTH = 'YOUR_AUTH_TOKEN'
   WIFI_SSID = 'YOUR_SSID'
   WIFI_PASSWORD = 'YOUR_PASSWORD'
   ```
4. **Upload to device** using Thonny, ampy, or rshell
5. **Run** the example and monitor output

## Tips

- Start with basic examples first
- Check serial output for debugging
- Modify examples to match your hardware
- Combine features from multiple examples
- Use `gc.collect()` if running out of memory

## Support

- GitHub Issues: Report problems
- Blynk Community: http://community.blynk.cc
- MicroPython Forum: https://forum.micropython.org
