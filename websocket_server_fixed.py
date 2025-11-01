import asyncio
import websockets
import json
import logging
from datetime import datetime
from colorama import Fore, Back, Style, init
from typing import Optional

# Import config with proper error handling
try:
    from config import WEBSOCKET_HOST, WEBSOCKET_PORT, WEBSOCKET_RECONNECT_DELAY
except ImportError:
    # Default values if config import fails
    WEBSOCKET_HOST = '0.0.0.0'
    WEBSOCKET_PORT = 8765
    WEBSOCKET_RECONNECT_DELAY = 5

init(autoreset=True)

class RobloxWebSocketServer:
    def __init__(self):
        self.clients = set()
        self.server = None
        self.loop = asyncio.get_event_loop()
        
        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)

    def log(self, message, color=Fore.WHITE):
        timestamp = datetime.now().strftime('%H:%M:%S')
        print(f"[{timestamp}] [WEBSOCKET] {color}{message}{Style.RESET_ALL}")

    async def handle_client(self, websocket, path):
        """Handle a new WebSocket connection."""
        client_ip = websocket.remote_address[0]
        self.log(f"New connection from {client_ip}", Fore.CYAN)
        
        try:
            self.clients.add(websocket)
            self.log(f"Active connections: {len(self.clients)}", Fore.GREEN)
            
            # Keep the connection alive
            async for message in websocket:
                try:
                    # Echo the message back
                    await websocket.send(f"Echo: {message}")
                except websockets.exceptions.ConnectionClosed:
                    break
                    
        except Exception as e:
            self.log(f"Error in client {client_ip}: {e}", Fore.RED)
        finally:
            self.clients.discard(websocket)
            self.log(f"Connection closed: {client_ip}. Active connections: {len(self.clients)}", Fore.YELLOW)

    async def start(self):
        self.log(f"🚀 Starting WebSocket server on ws://{WEBSOCKET_HOST}:{WEBSOCKET_PORT}", Fore.GREEN)
        
        try:
            self.server = await websockets.serve(
                self.handle_client,
                WEBSOCKET_HOST,
                WEBSOCKET_PORT,
                ping_interval=20,
                ping_timeout=20,
                close_timeout=5
            )

            self.log("✅ WebSocket server started successfully", Fore.GREEN)
            
            # Keep the server running
            await asyncio.Future()  # Run forever
            
        except asyncio.CancelledError:
            self.log("ℹ️ WebSocket server shutting down...", Fore.YELLOW)
        except Exception as e:
            self.log(f"❌ Error in WebSocket server: {str(e)}", Fore.RED)
            raise
        finally:
            await self.stop()

    async def stop(self):
        if self.server:
            self.server.close()
            await self.server.wait_closed()
            self.log("🔌 WebSocket server stopped", Fore.RED)

def start_websocket_server():
    server = RobloxWebSocketServer()
    
    try:
        asyncio.run(server.start())
    except KeyboardInterrupt:
        print("\nWebSocket server stopped by user")
    except Exception as e:
        print(f"WebSocket server error: {e}")
        raise

if __name__ == "__main__":
    print(f"Starting WebSocket server on port {WEBSOCKET_PORT}...")
    start_websocket_server()
