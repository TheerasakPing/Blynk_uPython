"""
Blynk Protocol Implementation

Project: Blynk MicroPython Library
Description: Core Blynk protocol implementation for MicroPython
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * Protocol state machine
  * Message handling
  * Command processing
  * Heartbeat mechanism
  * Auto-reconnection

Features:
- Full Blynk protocol v1.0.0
- Virtual pin operations
- Hardware pin operations
- Internal commands
- Response handling
- Message queueing

Functions:
- BlynkProtocol(connection, auth): Initialize protocol
- connect(timeout): Connect to server
- disconnect(): Disconnect from server
- run(): Process protocol events
- virtual_write(pin, *values): Write to virtual pin
- sync_virtual(*pins): Sync virtual pins
- send_command(cmd_type, *args): Send command to server
"""

import struct
import time
import gc

# Protocol commands
BLYNK_CMD_RESPONSE = 0
BLYNK_CMD_REGISTER = 1
BLYNK_CMD_LOGIN = 2
BLYNK_CMD_SAVE_PROF = 3
BLYNK_CMD_LOAD_PROF = 4
BLYNK_CMD_GET_TOKEN = 5
BLYNK_CMD_PING = 6
BLYNK_CMD_ACTIVATE = 7
BLYNK_CMD_DEACTIVATE = 8
BLYNK_CMD_REFRESH = 9
BLYNK_CMD_GET_GRAPH_DATA = 10
BLYNK_CMD_GET_GRAPH_DATA_RESPONSE = 11
BLYNK_CMD_TWEET = 12
BLYNK_CMD_EMAIL = 13
BLYNK_CMD_NOTIFY = 14
BLYNK_CMD_BRIDGE = 15
BLYNK_CMD_HARDWARE_SYNC = 16
BLYNK_CMD_INTERNAL = 17
BLYNK_CMD_SMS = 18
BLYNK_CMD_PROPERTY = 19
BLYNK_CMD_HARDWARE = 20
BLYNK_CMD_HW_LOGIN = 29
BLYNK_CMD_EVENT_LOG = 64

# Status codes
BLYNK_SUCCESS = 200
BLYNK_INVALID_TOKEN = 9

# Internal commands
BLYNK_INT_RTC = b'rtc\x00'
BLYNK_INT_UTC = b'utc\x00'

# Protocol constants
BLYNK_HEARTBEAT = 45  # seconds
BLYNK_TIMEOUT = 15  # seconds
BLYNK_MAX_MSG_SIZE = 1024


class BlynkProtocol:
    """
    Blynk protocol implementation
    Handles message encoding/decoding and protocol state machine
    """
    
    # Protocol states
    STATE_DISCONNECTED = 0
    STATE_CONNECTING = 1
    STATE_CONNECTED = 2
    STATE_INVALID_TOKEN = 3
    
    def __init__(self, connection, auth):
        """
        Initialize protocol
        
        Args:
            connection: Connection object (WiFi or SSL)
            auth (str): Authentication token
        """
        self.connection = connection
        self.auth = auth
        
        # State
        self.state = self.STATE_DISCONNECTED
        self.msg_id = 1
        
        # Timing
        self.last_send = 0
        self.last_recv = 0
        self.last_heartbeat = 0
        
        # Buffers
        self.rx_buffer = bytearray()
        self.pending_commands = []
        
    def connect(self, timeout=30):
        """
        Connect to Blynk server
        
        Args:
            timeout (int): Connection timeout in seconds
            
        Returns:
            bool: True if connected successfully
        """
        try:
            # Open connection
            if not self.connection.connect():
                print("Connection failed!")
                return False
                
            self.state = self.STATE_CONNECTING
            
            # Send login command
            self._send_login()
            
            # Wait for response
            start_time = time.time()
            while self.state == self.STATE_CONNECTING:
                if time.time() - start_time > timeout:
                    print("Login timeout!")
                    self.disconnect()
                    return False
                    
                self.run()
                time.sleep(0.1)
                
            if self.state == self.STATE_CONNECTED:
                print("Protocol connected!")
                return True
            elif self.state == self.STATE_INVALID_TOKEN:
                print("Invalid auth token!")
                return False
            else:
                print("Connection failed!")
                return False
                
        except Exception as e:
            print(f"Protocol connect error: {e}")
            return False
            
    def disconnect(self):
        """Disconnect from server"""
        try:
            self.connection.disconnect()
            self.state = self.STATE_DISCONNECTED
            self.rx_buffer = bytearray()
            self.pending_commands = []
        except Exception as e:
            print(f"Protocol disconnect error: {e}")
            
    def run(self):
        """
        Process protocol events
        Must be called regularly
        """
        if self.state == self.STATE_DISCONNECTED:
            return
            
        current_time = time.time()
        
        # Check connection
        if not self.connection.is_connected():
            print("Connection lost!")
            self.state = self.STATE_DISCONNECTED
            return
            
        # Receive data
        try:
            data = self.connection.receive(256)
            if data:
                print(f"[DEBUG] Received {len(data)} bytes")
                self.rx_buffer.extend(data)
                self.last_recv = current_time
                self._process_buffer()
        except Exception as e:
            print(f"Receive error: {e}")
            
        # Send heartbeat if needed
        if self.state == self.STATE_CONNECTED:
            if current_time - self.last_send > BLYNK_HEARTBEAT:
                self._send_ping()
                
            # Check for timeout
            if current_time - self.last_recv > (BLYNK_HEARTBEAT + BLYNK_TIMEOUT):
                print("Heartbeat timeout!")
                self.disconnect()
                
    def _process_buffer(self):
        """Process received data buffer"""
        while len(self.rx_buffer) >= 5:  # Minimum header size
            # Parse header
            try:
                cmd_type = self.rx_buffer[0]
                msg_id = struct.unpack('!H', self.rx_buffer[1:3])[0]
                length = struct.unpack('!H', self.rx_buffer[3:5])[0]
                
                # Check if we have full message
                if len(self.rx_buffer) < 5 + length:
                    break  # Wait for more data
                    
                # Extract body
                body = bytes(self.rx_buffer[5:5+length])
                
                # Remove processed message from buffer
                self.rx_buffer = self.rx_buffer[5+length:]
                
                # Process message
                self._process_message(cmd_type, msg_id, body)
                
            except Exception as e:
                print(f"Buffer processing error: {e}")
                self.rx_buffer = bytearray()  # Clear corrupted buffer
                break
                
    def _process_message(self, cmd_type, msg_id, body):
        """Process received message"""
        print(f"[DEBUG] Processing message: cmd_type={cmd_type}, msg_id={msg_id}, body_len={len(body)}")
        
        if cmd_type == BLYNK_CMD_RESPONSE:
            # Response to our command
            status = struct.unpack('!H', body)[0] if body else BLYNK_SUCCESS
            print(f"[DEBUG] Response received: msg_id={msg_id}, status={status}")
            
            if self.state == self.STATE_CONNECTING and msg_id == 1:
                # Login response
                if status == BLYNK_SUCCESS:
                    self.state = self.STATE_CONNECTED
                    print("Login successful!")
                elif status == BLYNK_INVALID_TOKEN:
                    self.state = self.STATE_INVALID_TOKEN
                    print("Invalid token!")
                else:
                    print(f"Login failed: {status}")
                    
        elif cmd_type == BLYNK_CMD_PING:
            # Ping request - send response
            self._send_response(msg_id, BLYNK_SUCCESS)
            
        elif cmd_type == BLYNK_CMD_HARDWARE:
            # Hardware command
            self._process_hardware_command(body)
            self._send_response(msg_id, BLYNK_SUCCESS)
            
        elif cmd_type == BLYNK_CMD_INTERNAL:
            # Internal command
            self._process_internal_command(body)
            
    def _process_hardware_command(self, body):
        """Process hardware command"""
        try:
            # Parse command: "vw\x00pin\x00value1\x00value2..."
            parts = body.split(b'\x00')
            if len(parts) < 2:
                return
                
            operation = parts[0].decode()
            pin_str = parts[1].decode()
            
            # Extract pin number
            if pin_str.startswith('V') or pin_str.startswith('v'):
                pin = int(pin_str[1:])
            else:
                pin = int(pin_str)
                
            # Extract values
            values = []
            for i in range(2, len(parts)):
                if parts[i]:
                    try:
                        # Try to convert to number
                        if b'.' in parts[i]:
                            values.append(float(parts[i].decode()))
                        else:
                            values.append(int(parts[i].decode()))
                    except:
                        # Keep as string
                        values.append(parts[i].decode())
                        
            # Create command object
            cmd = {
                'type': 'hw',
                'operation': operation,
                'pin': pin,
                'values': values
            }
            
            self.pending_commands.append(cmd)
            
        except Exception as e:
            print(f"Hardware command error: {e}")
            
    def _process_internal_command(self, body):
        """Process internal command"""
        try:
            # Parse: "rtc\x00timestamp" or "utc\x00timestamp"
            parts = body.split(b'\x00', 1)
            if len(parts) < 2:
                return
                
            cmd_name = parts[0]
            
            if cmd_name == b'rtc':
                timestamp = int(parts[1].decode())
                cmd = {
                    'type': 'internal',
                    'internal_type': 'rtc',
                    'timestamp': timestamp
                }
                self.pending_commands.append(cmd)
                
        except Exception as e:
            print(f"Internal command error: {e}")
            
    def _send_login(self):
        """Send login command"""
        auth_bytes = self.auth.encode()
        print(f"[DEBUG] Sending login with auth token (length: {len(auth_bytes)} bytes)")
        print(f"[DEBUG] Login command type: {BLYNK_CMD_HW_LOGIN}")
        self._send_command(BLYNK_CMD_HW_LOGIN, auth_bytes)
        
    def _send_ping(self):
        """Send ping (heartbeat) command"""
        self._send_command(BLYNK_CMD_PING)
        self.last_heartbeat = time.time()
        
    def _send_response(self, msg_id, status):
        """Send response"""
        body = struct.pack('!H', status)
        self._send_command(BLYNK_CMD_RESPONSE, body, msg_id=msg_id)
        
    def _send_command(self, cmd_type, body=b'', msg_id=None):
        """
        Send command to server
        
        Args:
            cmd_type (int): Command type
            body (bytes): Command body
            msg_id (int): Message ID (auto-generated if None)
        """
        try:
            # Get message ID
            if msg_id is None:
                msg_id = self.msg_id
                self.msg_id = (self.msg_id % 65535) + 1
                
            # Build header
            length = len(body) if body else 0
            header = struct.pack('!BHH', cmd_type, msg_id, length)
            
            # Send message
            message = header + body
            print(f"[DEBUG] Sending command: cmd_type={cmd_type}, msg_id={msg_id}, length={length}")
            self.connection.send(message)
            
            self.last_send = time.time()
            
        except Exception as e:
            print(f"Send command error: {e}")
            raise
            
    def virtual_write(self, pin, *values):
        """
        Write to virtual pin
        
        Args:
            pin (int): Virtual pin number
            *values: Values to write
        """
        # Build command: "vw\x00Vpin\x00value1\x00value2..."
        parts = [b'vw', f'V{pin}'.encode()]
        
        for value in values:
            if isinstance(value, (int, float)):
                parts.append(str(value).encode())
            else:
                parts.append(str(value).encode())
                
        body = b'\x00'.join(parts)
        self._send_command(BLYNK_CMD_HARDWARE, body)
        
    def sync_virtual(self, *pins):
        """
        Sync virtual pin values from server
        
        Args:
            *pins: Virtual pin numbers
        """
        # Build command: "vr\x00Vpin1\x00Vpin2..."
        parts = [b'vr']
        
        for pin in pins:
            parts.append(f'V{pin}'.encode())
            
        body = b'\x00'.join(parts)
        self._send_command(BLYNK_CMD_HARDWARE_SYNC, body)
        
    def sync_rtc(self):
        """Request RTC sync"""
        body = b'rtc\x00'
        self._send_command(BLYNK_CMD_INTERNAL, body)
        
    def log_event(self, event_name, description=""):
        """
        Log event
        
        Args:
            event_name (str): Event name
            description (str): Event description
        """
        body = f"{event_name}\x00{description}".encode()
        self._send_command(BLYNK_CMD_EVENT_LOG, body)
        
    def has_pending(self):
        """Check if there are pending commands"""
        return len(self.pending_commands) > 0
        
    def get_pending(self):
        """Get next pending command"""
        if self.pending_commands:
            return self.pending_commands.pop(0)
        return None
