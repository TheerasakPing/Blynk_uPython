# Changelog

All notable changes to the Blynk MicroPython Library will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-27

### Added

- Initial release of Blynk MicroPython Library
- Full Blynk protocol v1.0.0 implementation
- WiFi connection support for ESP32, ESP8266, Raspberry Pi Pico W
- SSL/TLS encrypted connection support
- Virtual pin read/write operations
- Hardware pin support (digital/analog/PWM)
- Event handling system (@on decorator)
- Timer functionality (@timer decorator)
- Auto-reconnection mechanism
- Heartbeat protocol implementation

#### Widgets

- LCD Widget with print and clear functions
- LED Widget with on/off, brightness, and RGB color control
- Terminal Widget with write, println, and clear
- RTC Widget with time synchronization and formatting
- Map Widget with location markers
- TimeInput Widget with time range parsing

#### Platform Adapters

- ESP32 adapter with chip ID, hall sensor, temperature sensor
- ESP8266 adapter with chip ID and flash info
- Raspberry Pi Pico W adapter with chip ID and temperature

#### Utilities

- Timer manager for interval and timeout timers
- Helper functions for memory management and value mapping
- String formatting utilities

#### Examples

- Basic connection example
- Virtual pins example
- Widgets demonstration
- SSL connection example
- Temperature/humidity monitoring system

#### Documentation

- Comprehensive README with API reference
- Installation guide for multiple platforms
- Examples documentation
- Migration guide from Arduino/C++
- Troubleshooting section

### Changed

- N/A (initial release)

### Deprecated

- N/A (initial release)

### Removed

- N/A (initial release)

### Fixed

- N/A (initial release)

### Security

- Implemented SSL/TLS support for encrypted connections
- Auth token validation
- Secure protocol implementation

---

## Future Roadmap

### Planned Features

- [ ] BLE (Bluetooth Low Energy) connection support
- [ ] Additional widgets (Video Stream, Time Input events)
- [ ] Device state persistence
- [ ] OTA (Over-The-Air) updates
- [ ] WebSocket support
- [ ] Local Blynk server support
- [ ] Power management features
- [ ] Advanced debugging tools

### Platform Support

- [ ] Additional board support (STM32, RP2040)
- [ ] Async/await implementation
- [ ] Multi-threading support

---

## Contributing

We welcome contributions! Please see CONTRIBUTING.md for details.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
