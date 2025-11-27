"""
Blynk MicroPython Library

Project: Blynk IoT Platform for MicroPython
Description: Complete MicroPython implementation of Blynk IoT platform
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial MicroPython conversion
  * Core protocol implementation
  * WiFi/SSL connection support
  * Virtual pin handlers
  * Widget system (LCD, LED, Terminal, RTC, Map, TimeInput)
  * Timer functionality
  * Auto-reconnection
  * Heartbeat mechanism

Features:
- Full Blynk protocol support
- Virtual pin read/write
- Hardware pin control
- Widget library
- Event system
- Timers
- Auto-reconnect
- Multi-platform support (ESP32, ESP8266, Pico W)

Functions:
- Blynk(auth, server, port, ssl): Initialize Blynk client
- connect_wifi(ssid, password): Connect to WiFi
- run(): Main event loop processor
- virtual_write(pin, *values): Write to virtual pin
- sync_virtual(pin): Sync virtual pin from server
- on(event): Event handler decorator
- timer(interval_ms): Timer decorator
- lcd(pin): Get LCD widget
- led(pin): Get LED widget  
- terminal(pin): Get Terminal widget
"""

from .protocol import BlynkProtocol
from .connection import WiFiConnection, SSLConnection
from .widgets import WidgetLCD, WidgetLED, WidgetTerminal, WidgetRTC, WidgetMap, WidgetTimeInput
from .utils.timer import Timer
from .utils.helpers import *
import time
import gc

# MicroPython compatibility
try:
    time.ticks_ms
except AttributeError:
    # Add ticks_ms for regular Python (testing)
    time.ticks_ms = lambda: int(time.time() * 1000)
    time.ticks_diff = lambda a, b: a - b


__version__ = '1.0.0'
__author__ = 'Blynk MicroPython Team'
__all__ = ['Blynk', 'BlynkError']


class BlynkError(Exception):
    """Blynk exception class"""
    pass


class Blynk:
    """
    Main Blynk client class
    
    Usage:
        blynk = Blynk('YourAuthToken')
        blynk.connect_wifi('SSID', 'PASSWORD')
        
        @blynk.on("V0")
        def v0_handler(value):
            print(value)
            
        while True:
            blynk.run()
            time.sleep(0.01)
    """
    
    def __init__(self, auth, server='blynk.cloud', port=None, ssl=False):
        """
        Initialize Blynk client
        
        Args:
            auth (str): Authentication token from Blynk app
            server (str): Blynk server address (default: blynk.cloud)
            port (int): Server port (default: 80 for HTTP, 443 for SSL)
            ssl (bool): Use SSL/TLS connection (default: False)
        """
        self.auth = auth
        self.server = server
        self.ssl = ssl
        
        # Auto-select port if not specified
        if port is None:
            self.port = 443 if ssl else 80
        else:
            self.port = port
            
        # Initialize connection
        if ssl:
            self.connection = SSLConnection(server, self.port)
        else:
            self.connection = WiFiConnection(server, self.port)
            
        # Initialize protocol
        self.protocol = BlynkProtocol(self.connection, auth)
        
        # Event handlers
        self._handlers = {}
        self._timers = []
        
        # Widgets cache
        self._widgets = {}
        
        # State
        self._connected = False
        self._wifi_connected = False
        
    def connect_wifi(self, ssid, password, timeout=30):
        """
        Connect to WiFi network
        
        Args:
            ssid (str): WiFi network name
            password (str): WiFi password
            timeout (int): Connection timeout in seconds
            
        Returns:
            bool: True if connected successfully
        """
        print(f"Connecting to WiFi: {ssid}...")
        
        try:
            import network
            sta_if = network.WLAN(network.STA_IF)
            
            if not sta_if.isconnected():
                sta_if.active(True)
                sta_if.connect(ssid, password)
                
                start_time = time.time()
                while not sta_if.isconnected():
                    if time.time() - start_time > timeout:
                        print("WiFi connection timeout!")
                        return False
                    time.sleep(0.1)
                    
            print(f"WiFi connected! IP: {sta_if.ifconfig()[0]}")
            self._wifi_connected = True
            
            # Connect to Blynk server
            return self._connect_blynk()
            
        except Exception as e:
            print(f"WiFi connection error: {e}")
            return False
            
    def _connect_blynk(self):
        """Connect to Blynk server"""
        try:
            print(f"Connecting to Blynk server: {self.server}:{self.port}")
            
            if self.protocol.connect():
                self._connected = True
                print("Blynk connected!")
                
                # Call connected handler
                if 'connected' in self._handlers:
                    self._handlers['connected']()
                    
                return True
            else:
                print("Blynk connection failed!")
                return False
                
        except Exception as e:
            print(f"Blynk connection error: {e}")
            return False
            
    def run(self):
        """
        Process Blynk events
        Must be called continuously in main loop
        """
        if not self._wifi_connected:
            return
            
        # Check WiFi connection
        try:
            import network
            sta_if = network.WLAN(network.STA_IF)
            if not sta_if.isconnected():
                self._wifi_connected = False
                self._connected = False
                print("WiFi disconnected!")
                return
        except:
            pass
            
        # Auto-reconnect to Blynk
        if not self._connected:
            time.sleep(1)
            self._connect_blynk()
            return
            
        # Process protocol
        try:
            self.protocol.run()
            
            # Process received commands
            while self.protocol.has_pending():
                cmd = self.protocol.get_pending()
                self._process_command(cmd)
                
            # Process timers
            self._process_timers()
            
            # Periodic garbage collection
            if int(time.time()) % 60 == 0:
                gc.collect()
                
        except Exception as e:
            print(f"Blynk run error: {e}")
            self._connected = False
            if 'disconnected' in self._handlers:
                self._handlers['disconnected']()
                
    def _process_command(self, cmd):
        """Process received command from server"""
        cmd_type = cmd.get('type')
        
        if cmd_type == 'hw':
            # Hardware command
            operation = cmd.get('operation')
            pin = cmd.get('pin')
            values = cmd.get('values', [])
            
            if operation == 'vw':
                # Virtual write
                handler_key = f"V{pin}"
                if handler_key in self._handlers:
                    try:
                        self._handlers[handler_key](values)
                    except Exception as e:
                        print(f"Handler error for {handler_key}: {e}")
                        
        elif cmd_type == 'internal':
            # Internal command
            internal_type = cmd.get('internal_type')
            
            if internal_type == 'rtc':
                if 'internal:rtc' in self._handlers:
                    timestamp = cmd.get('timestamp')
                    self._handlers['internal:rtc'](timestamp)
                    
    def _process_timers(self):
        """Process registered timers"""
        current_time = time.ticks_ms()
        
        for timer in self._timers:
            if time.ticks_diff(current_time, timer['last_run']) >= timer['interval']:
                try:
                    timer['callback']()
                    timer['last_run'] = current_time
                except Exception as e:
                    print(f"Timer error: {e}")
                    
    def virtual_write(self, pin, *values):
        """
        Write value(s) to virtual pin
        
        Args:
            pin (int): Virtual pin number
            *values: One or more values to write
            
        Example:
            blynk.virtual_write(0, 100)
            blynk.virtual_write(1, 25.5, 60.2, "hello")
        """
        if not self._connected:
            return
            
        try:
            self.protocol.virtual_write(pin, *values)
        except Exception as e:
            print(f"Virtual write error: {e}")
            
    def sync_virtual(self, *pins):
        """
        Request current values of virtual pin(s) from server
        
        Args:
            *pins: One or more virtual pin numbers
            
        Example:
            blynk.sync_virtual(0)
            blynk.sync_virtual(0, 1, 2)
        """
        if not self._connected:
            return
            
        try:
            self.protocol.sync_virtual(*pins)
        except Exception as e:
            print(f"Sync virtual error: {e}")
            
    def sync_rtc(self):
        """Request RTC sync from server"""
        if not self._connected:
            return
            
        try:
            self.protocol.sync_rtc()
        except Exception as e:
            print(f"RTC sync error: {e}")
            
    def log_event(self, event_name, description=""):
        """
        Log event to Blynk
        
        Args:
            event_name (str): Event name
            description (str): Event description
        """
        if not self._connected:
            return
            
        try:
            self.protocol.log_event(event_name, description)
        except Exception as e:
            print(f"Log event error: {e}")
            
    def on(self, event):
        """
        Decorator to register event handler
        
        Args:
            event (str): Event name (e.g., "V0", "V1", "connected", "disconnected")
            
        Example:
            @blynk.on("V0")
            def v0_handler(value):
                print(value)
                
            @blynk.on("connected")
            def on_connected():
                print("Connected!")
        """
        def decorator(func):
            self._handlers[event] = func
            return func
        return decorator
        
    def timer(self, interval_ms):
        """
        Decorator to register timer function
        
        Args:
            interval_ms (int): Timer interval in milliseconds
            
        Example:
            @blynk.timer(1000)  # Run every 1 second
            def my_timer():
                print("Timer tick!")
        """
        def decorator(func):
            timer_obj = {
                'interval': interval_ms,
                'callback': func,
                'last_run': time.ticks_ms()
            }
            self._timers.append(timer_obj)
            return func
        return decorator
        
    def lcd(self, pin):
        """
        Get LCD widget for virtual pin
        
        Args:
            pin (int): Virtual pin number
            
        Returns:
            WidgetLCD: LCD widget instance
            
        Example:
            lcd = blynk.lcd(0)
            lcd.print(0, 0, "Hello")
            lcd.print(0, 1, "World!")
        """
        key = f"lcd_{pin}"
        if key not in self._widgets:
            self._widgets[key] = WidgetLCD(self, pin)
        return self._widgets[key]
        
    def led(self, pin):
        """
        Get LED widget for virtual pin
        
        Args:
            pin (int): Virtual pin number
            
        Returns:
            WidgetLED: LED widget instance
            
        Example:
            led = blynk.led(1)
            led.on()
            led.set_brightness(128)
        """
        key = f"led_{pin}"
        if key not in self._widgets:
            self._widgets[key] = WidgetLED(self, pin)
        return self._widgets[key]
        
    def terminal(self, pin):
        """
        Get Terminal widget for virtual pin
        
        Args:
            pin (int): Virtual pin number
            
        Returns:
            WidgetTerminal: Terminal widget instance
            
        Example:
            term = blynk.terminal(2)
            term.println("Hello from device!")
        """
        key = f"terminal_{pin}"
        if key not in self._widgets:
            self._widgets[key] = WidgetTerminal(self, pin)
        return self._widgets[key]
        
    @property
    def connected(self):
        """Check if connected to Blynk server"""
        return self._connected
        
    @property
    def wifi_connected(self):
        """Check if connected to WiFi"""
        return self._wifi_connected
        
    def disconnect(self):
        """Disconnect from Blynk server"""
        if self._connected:
            self.protocol.disconnect()
            self._connected = False
            print("Blynk disconnected")
            
            if 'disconnected' in self._handlers:
                self._handlers['disconnected']()
