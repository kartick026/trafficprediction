#!/usr/bin/env python3
"""
Simple WebSocket Server for AI Traffic Management System
Works without SUMO dependency
"""

import asyncio
import json
import logging
import time
import websockets
from websockets.server import WebSocketServerProtocol

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SimpleTrafficServer:
    """Simple Traffic Server with mock data"""
    
    def __init__(self, websocket_port: int = 8765):
        self.websocket_port = websocket_port
        self.connected_clients: set[WebSocketServerProtocol] = set()
        self.simulation_running = False
        
    def generate_mock_traffic_data(self) -> dict:
        """Generate mock traffic data for demonstration"""
        current_time = time.time()
        
        # Generate mock lane data
        lanes_data = {}
        lane_names = ["lane_1", "lane_2", "lane_3", "lane_4", "lane_5", "lane_6"]
        
        for i, lane_id in enumerate(lane_names):
            # Simulate traffic patterns
            base_vehicles = 5 + (i * 2)
            vehicles = base_vehicles + int(10 * (0.5 + 0.5 * (time.time() % 10) / 10))
            
            # Traffic light state (alternating)
            is_green = (int(current_time) + i) % 4 < 2
            
            lanes_data[lane_id] = {
                "vehicles": vehicles,
                "green": is_green,
                "speed": 25 + (i * 5) + (10 * (0.5 + 0.5 * (time.time() % 8) / 8)),
                "occupancy": min(vehicles / 20.0, 1.0)
            }
        
        # Generate mock ambulances (occasionally)
        ambulances = []
        if int(current_time) % 15 < 3:  # Ambulance appears every 15 seconds for 3 seconds
            ambulances.append({
                "id": f"ambulance_{int(current_time)}",
                "lane": lane_names[int(current_time) % len(lane_names)],
                "pos": (current_time % 100) / 100.0,
                "speed": 45.0
            })
        
        # Calculate total vehicles
        total_vehicles = sum(lane["vehicles"] for lane in lanes_data.values())
        
        return {
            "time": current_time,
            "lanes": lanes_data,
            "ambulances": ambulances,
            "total_vehicles": total_vehicles,
            "running": self.simulation_running
        }
    
    async def simulation_loop(self):
        """Main simulation loop that generates mock data"""
        while self.simulation_running:
            try:
                # Generate traffic data
                traffic_data = self.generate_mock_traffic_data()
                
                # Send to all connected clients
                if self.connected_clients:
                    message = json.dumps(traffic_data)
                    await asyncio.gather(
                        *[client.send(message) for client in self.connected_clients],
                        return_exceptions=True
                    )
                
            except Exception as e:
                logger.error(f"Error in simulation loop: {e}")
                break
            
            # Small delay to prevent overwhelming the system
            await asyncio.sleep(0.5)  # Update every 500ms
    
    async def handle_client(self, websocket: WebSocketServerProtocol, path: str):
        """Handle WebSocket client connections"""
        client_id = f"client_{len(self.connected_clients)}"
        self.connected_clients.add(websocket)
        logger.info(f"Client {client_id} connected. Total clients: {len(self.connected_clients)}")
        
        try:
            # Send initial connection message
            await websocket.send(json.dumps({
                "type": "connection",
                "message": "Connected to AI Traffic Server",
                "client_id": client_id
            }))
            
            # Keep connection alive
            async for message in websocket:
                try:
                    data = json.loads(message)
                    logger.info(f"Received from {client_id}: {data}")
                    
                    # Handle client commands
                    if data.get("type") == "start_simulation":
                        if not self.simulation_running:
                            self.simulation_running = True
                            # Start simulation loop in background
                            asyncio.create_task(self.simulation_loop())
                            await websocket.send(json.dumps({
                                "type": "status",
                                "message": "Simulation started"
                            }))
                    
                    elif data.get("type") == "stop_simulation":
                        self.simulation_running = False
                        await websocket.send(json.dumps({
                            "type": "status",
                            "message": "Simulation stopped"
                        }))
                    
                except json.JSONDecodeError:
                    logger.warning(f"Invalid JSON from {client_id}: {message}")
                    
        except websockets.exceptions.ConnectionClosed:
            logger.info(f"Client {client_id} disconnected")
        except Exception as e:
            logger.error(f"Error handling client {client_id}: {e}")
        finally:
            self.connected_clients.remove(websocket)
            logger.info(f"Client {client_id} removed. Total clients: {len(self.connected_clients)}")
    
    async def start_server(self):
        """Start the WebSocket server"""
        logger.info(f"Starting WebSocket server on port {self.websocket_port}")
        
        # Start WebSocket server
        server = await websockets.serve(
            self.handle_client,
            "localhost",
            self.websocket_port
        )
        
        logger.info(f"WebSocket server running on ws://localhost:{self.websocket_port}")
        
        # Keep server running
        await server.wait_closed()

def main():
    """Main function to start the server"""
    # Configuration
    websocket_port = 8765
    
    # Create and start server
    server = SimpleTrafficServer(websocket_port)
    
    try:
        asyncio.run(server.start_server())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")

if __name__ == "__main__":
    main()
