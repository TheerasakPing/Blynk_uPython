"""
Test script to verify imports and basic functionality
"""

print("=" * 50)
print("Testing Blynk MicroPython Library")
print("=" * 50)

# Test 1: Import main module
print("\n[TEST 1] Importing blynk module...")
try:
    import sys
    sys.path.insert(0, r'D:\uPython')
    import blynk
    print("✓ Import successful")
    print(f"  Version: {blynk.__version__}")
    print(f"  Author: {blynk.__author__}")
except Exception as e:
    print(f"✗ Import failed: {e}")
    exit(1)

# Test 2: Import submodules
print("\n[TEST 2] Importing submodules...")
try:
    from blynk.protocol import BlynkProtocol
    from blynk.connection import WiFiConnection, SSLConnection
    from blynk.widgets import WidgetLCD, WidgetLED, WidgetTerminal
    print("✓ All submodules imported successfully")
except Exception as e:
    print(f"✗ Submodule import failed: {e}")
    exit(1)

# Test 3: Create Blynk instance
print("\n[TEST 3] Creating Blynk instance...")
try:
    client = blynk.Blynk('test_auth_token_1234567890abcdef')
    print("✓ Blynk instance created")
    print(f"  Auth: {client.auth[:10]}...")
    print(f"  Server: {client.server}")
    print(f"  Port: {client.port}")
    print(f"  SSL: {client.ssl}")
except Exception as e:
    print(f"✗ Failed to create Blynk instance: {e}")
    exit(1)

# Test 4: Test decorators
print("\n[TEST 4] Testing decorators...")
try:
    @client.on("V0")
    def test_handler(value):
        pass
    
    @client.timer(1000)
    def test_timer():
        pass
    
    print("✓ Decorators work correctly")
    print(f"  Handlers registered: {len(client._handlers)}")
    print(f"  Timers registered: {len(client._timers)}")
except Exception as e:
    print(f"✗ Decorator test failed: {e}")
    exit(1)

# Test 5: Test widgets
print("\n[TEST 5] Testing widgets...")
try:
    lcd = client.lcd(0)
    led = client.led(1)
    terminal = client.terminal(2)
    
    print("✓ Widgets created successfully")
    print(f"  LCD widget: {type(lcd).__name__}")
    print(f"  LED widget: {type(led).__name__}")
    print(f"  Terminal widget: {type(terminal).__name__}")
except Exception as e:
    print(f"✗ Widget test failed: {e}")
    exit(1)

# Test 6: Test protocol
print("\n[TEST 6] Testing protocol...")
try:
    from blynk.connection import WiFiConnection
    conn = WiFiConnection('test.server.com', 80)
    protocol = BlynkProtocol(conn, 'test_token')
    
    print("✓ Protocol instance created")
    print(f"  State: {protocol.state}")
    print(f"  Message ID: {protocol.msg_id}")
except Exception as e:
    print(f"✗ Protocol test failed: {e}")
    exit(1)

# Test 7: Test helpers
print("\n[TEST 7] Testing helper functions...")
try:
    from blynk.utils.helpers import clamp, map_value, parse_int
    
    result1 = clamp(150, 0, 100)
    result2 = map_value(5, 0, 10, 0, 100)
    result3 = parse_int("42", 0)
    result4 = parse_int("invalid", 99)
    
    assert result1 == 100, "clamp failed"
    assert result2 == 50, "map_value failed"
    assert result3 == 42, "parse_int failed"
    assert result4 == 99, "parse_int default failed"
    
    print("✓ Helper functions work correctly")
    print(f"  clamp(150, 0, 100) = {result1}")
    print(f"  map_value(5, 0, 10, 0, 100) = {result2}")
    print(f"  parse_int('42') = {result3}")
    print(f"  parse_int('invalid', default=99) = {result4}")
except Exception as e:
    print(f"✗ Helper functions test failed: {e}")
    exit(1)

# Test 8: Test struct operations (similar to MicroPython)
print("\n[TEST 8] Testing struct operations...")
try:
    import struct
    
    # Test message packing
    header = struct.pack('!BHH', 20, 1, 5)  # cmd=20, id=1, len=5
    assert len(header) == 5, "Header pack failed"
    
    # Test message unpacking
    cmd_type = header[0]
    msg_id = struct.unpack('!H', header[1:3])[0]
    length = struct.unpack('!H', header[3:5])[0]
    
    assert cmd_type == 20, "cmd_type unpack failed"
    assert msg_id == 1, "msg_id unpack failed"
    assert length == 5, "length unpack failed"
    
    print("✓ Struct operations work correctly")
    print(f"  Header size: {len(header)} bytes")
    print(f"  Unpacked: cmd={cmd_type}, id={msg_id}, len={length}")
except Exception as e:
    print(f"✗ Struct operations test failed: {e}")
    exit(1)

# Summary
print("\n" + "=" * 50)
print("All Tests Passed! ✓")
print("=" * 50)
print("\nLibrary is ready to use on MicroPython devices!")
print("Note: WiFi connection test requires actual hardware.")
