"""
Connection Handlers for Blynk

Project: Blynk MicroPython Library
Description: WiFi and SSL connection implementations
Version: 1.0.0
Author: Converted from Blynk C++ Library
License: MIT
Date: 2025-11-27

Changelog:
- v1.0.0 (2025-11-27): Initial implementation
  * WiFi connection handler
  * SSL/TLS connection handler
  * Socket management
  * Auto-reconnection support

Features:
- WiFi socket connection
- SSL/TLS encrypted connection
- Connection state management
- Send/receive operations
- Timeout handling

Functions:
- WiFiConnection(server, port): Create WiFi connection
- SSLConnection(server, port): Create SSL connection
- connect(): Establish connection
- disconnect(): Close connection
- send(data): Send data
- receive(size): Receive data
- is_connected(): Check connection status
"""

import socket
import time

try:
    import ssl
    SSL_AVAILABLE = True
except:
    SSL_AVAILABLE = False


class WiFiConnection:
    """
    WiFi socket connection handler
    """
    
    def __init__(self, server, port):
        """
        Initialize WiFi connection
        
        Args:
            server (str): Server address
            port (int): Server port
        """
        self.server = server
        self.port = port
        self.sock = None
        self._connected = False
        
    def connect(self):
        """
        Connect to server
        
        Returns:
            bool: True if connected successfully
        """
        try:
            # Resolve hostname
            addr_info = socket.getaddrinfo(self.server, self.port)
            addr = addr_info[0][-1]
            
            # Create socket
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(10)
            
            # Connect
            print(f"Connecting to {self.server}:{self.port}...")
            self.sock.connect(addr)
            
            # Set non-blocking mode
            self.sock.setblocking(False)
            
            self._connected = True
            print("Socket connected!")
            return True
            
        except Exception as e:
            print(f"WiFi connection error: {e}")
            self._connected = False
            if self.sock:
                try:
                    self.sock.close()
                except:
                    pass
                self.sock = None
            return False
            
    def disconnect(self):
        """Disconnect from server"""
        self._connected = False
        if self.sock:
            try:
                self.sock.close()
            except:
                pass
            self.sock = None
            print("Socket disconnected")
            
    def send(self, data):
        """
        Send data to server
        
        Args:
            data (bytes): Data to send
            
        Returns:
            int: Number of bytes sent
        """
        if not self._connected or not self.sock:
            raise Exception("Not connected")
            
        try:
            sent = self.sock.send(data)
            return sent
        except OSError as e:
            if e.args[0] == 11:  # EAGAIN - would block
                return 0
            print(f"Send error: {e}")
            self._connected = False
            raise
            
    def receive(self, max_size=1024):
        """
        Receive data from server
        
        Args:
            max_size (int): Maximum bytes to receive
            
        Returns:
            bytes: Received data or None
        """
        if not self._connected or not self.sock:
            return None
            
        try:
            data = self.sock.recv(max_size)
            if not data:
                # Connection closed by server
                self._connected = False
                return None
            return data
        except OSError as e:
            if e.args[0] == 11:  # EAGAIN - no data available
                return None
            print(f"Receive error: {e}")
            self._connected = False
            return None
            
    def is_connected(self):
        """
        Check if connected
        
        Returns:
            bool: True if connected
        """
        return self._connected and self.sock is not None


class SSLConnection:
    """
    SSL/TLS encrypted connection handler
    """
    
    def __init__(self, server, port):
        """
        Initialize SSL connection
        
        Args:
            server (str): Server address
            port (int): Server port
        """
        if not SSL_AVAILABLE:
            raise Exception("SSL not available in this MicroPython build")
            
        self.server = server
        self.port = port
        self.sock = None
        self.ssl_sock = None
        self._connected = False
        
    def connect(self):
        """
        Connect to server with SSL/TLS
        
        Returns:
            bool: True if connected successfully
        """
        try:
            # Resolve hostname
            addr_info = socket.getaddrinfo(self.server, self.port)
            addr = addr_info[0][-1]
            
            # Create socket
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(10)
            
            # Connect
            print(f"Connecting to {self.server}:{self.port} (SSL)...")
            self.sock.connect(addr)
            
            # Wrap with SSL
            self.ssl_sock = ssl.wrap_socket(
                self.sock,
                server_hostname=self.server,
                cert_reqs=ssl.CERT_NONE  # Skip cert validation (for simplicity)
            )
            
            # Set non-blocking mode
            self.ssl_sock.setblocking(False)
            
            self._connected = True
            print("SSL socket connected!")
            return True
            
        except Exception as e:
            print(f"SSL connection error: {e}")
            self._connected = False
            if self.ssl_sock:
                try:
                    self.ssl_sock.close()
                except:
                    pass
                self.ssl_sock = None
            if self.sock:
                try:
                    self.sock.close()
                except:
                    pass
                self.sock = None
            return False
            
    def disconnect(self):
        """Disconnect from server"""
        self._connected = False
        if self.ssl_sock:
            try:
                self.ssl_sock.close()
            except:
                pass
            self.ssl_sock = None
        if self.sock:
            try:
                self.sock.close()
            except:
                pass
            self.sock = None
        print("SSL socket disconnected")
        
    def send(self, data):
        """
        Send data to server
        
        Args:
            data (bytes): Data to send
            
        Returns:
            int: Number of bytes sent
        """
        if not self._connected or not self.ssl_sock:
            raise Exception("Not connected")
            
        try:
            sent = self.ssl_sock.write(data)
            return sent
        except OSError as e:
            if e.args[0] == 11:  # EAGAIN - would block
                return 0
            print(f"SSL send error: {e}")
            self._connected = False
            raise
            
    def receive(self, max_size=1024):
        """
        Receive data from server
        
        Args:
            max_size (int): Maximum bytes to receive
            
        Returns:
            bytes: Received data or None
        """
        if not self._connected or not self.ssl_sock:
            return None
            
        try:
            data = self.ssl_sock.read(max_size)
            if not data:
                # Connection closed by server
                self._connected = False
                return None
            return data
        except OSError as e:
            if e.args[0] == 11:  # EAGAIN - no data available
                return None
            print(f"SSL receive error: {e}")
            self._connected = False
            return None
            
    def is_connected(self):
        """
        Check if connected
        
        Returns:
            bool: True if connected
        """
        return self._connected and self.ssl_sock is not None
