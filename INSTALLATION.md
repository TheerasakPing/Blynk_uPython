# Installation Guide

## Requirements

- MicroPython v1.19 or higher
- ESP32, ESP8266, or Raspberry Pi Pico W
- WiFi network
- Blynk account and auth token

## Step 1: Install MicroPython

### ESP32/ESP8266

1. Download MicroPython firmware from https://micropython.org/download/
2. Flash to your device using esptool:
   ```bash
   esptool.py --chip esp32 --port /dev/ttyUSB0 erase_flash
   esptool.py --chip esp32 --port /dev/ttyUSB0 write_flash -z 0x1000 esp32-firmware.bin
   ```

### Raspberry Pi Pico W

1. Download Pico W firmware from https://micropython.org/download/
2. Hold BOOTSEL button and connect USB
3. Copy .uf2 file to RPI-RP2 drive

## Step 2: Upload Blynk Library

### Method 1: Using Thonny IDE (Easiest)

1. Install Thonny from https://thonny.org/
2. Connect your device
3. Select interpreter: MicroPython (ESP32/ESP8266/Pico)
4. Upload the entire `blynk` folder to your device

### Method 2: Using ampy

1. Install ampy:

   ```bash
   pip install adafruit-ampy
   ```

2. Upload blynk library:
   ```bash
   ampy --port /dev/ttyUSB0 put blynk
   ```

### Method 3: Using rshell

1. Install rshell:

   ```bash
   pip install rshell
   ```

2. Connect and upload:
   ```bash
   rshell --port /dev/ttyUSB0
   > cp -r blynk /pyboard/
   ```

## Step 3: Get Blynk Auth Token

1. Download Blynk app:

   - iOS: https://apps.apple.com/us/app/blynk-iot/id1559317868
   - Android: https://play.google.com/store/apps/details?id=cloud.blynk

2. Create new device/template
3. Copy auth token

## Step 4: Test Connection

Create `main.py`:

```python
import blynk
import time

blynk_client = blynk.Blynk('YOUR_AUTH_TOKEN')
blynk_client.connect_wifi('YOUR_SSID', 'YOUR_PASSWORD')

@blynk_client.on("V0")
def v0_handler(value):
    print(value)

while True:
    blynk_client.run()
    time.sleep(0.01)
```

Upload and run!

## Troubleshooting

### Import Error

- Verify `blynk` folder is in root directory
- Check folder structure is correct

### WiFi Connection Fails

- Verify SSID and password
- Check 2.4GHz network (not 5GHz)
- Check signal strength

### Blynk Connection Fails

- Verify auth token
- Check internet connection
- Try using SSL: `blynk.Blynk(auth, ssl=True)`

### Memory Error

- MicroPython has limited RAM
- Use `gc.collect()` regularly
- Reduce timer frequency
- Limit number of widgets

## Next Steps

- Check `examples/` folder for sample code
- Read API documentation in README.md
- Join Blynk community forum
