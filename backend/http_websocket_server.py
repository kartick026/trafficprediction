#!/usr/bin/env python3
"""
HTTP + WebSocket Server for AI Traffic Management System
Handles both HTTP API endpoints and WebSocket connections
"""

import asyncio
import json
import logging
import time
from typing import Dict, List, Any, Optional
import websockets
from websockets.server import WebSocketServerProtocol
from aiohttp import web, WSMsgType
import aiohttp_cors

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class TrafficServer:
    """HTTP + WebSocket Traffic Server"""
    
    def __init__(self, port: int = 8765):
        self.port = port
        self.connected_clients: set[WebSocketServerProtocol] = set()
        self.simulation_running = False
        self.traffic_data = self.generate_mock_traffic_data()
        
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
            "running": self.simulation_running,
            "active_vehicles": total_vehicles,
            "ambulances_count": len(ambulances),
            "traffic_lights": 12,
            "system_status": "optimal"
        }
    
    async def update_traffic_data(self):
        """Update traffic data periodically"""
        while True:
            self.traffic_data = self.generate_mock_traffic_data()
            await asyncio.sleep(1)  # Update every second
    
    # HTTP API Endpoints
    async def status_handler(self, request):
        """Handle /status endpoint"""
        return web.json_response({
            "status": "running",
            "connected": True,
            "simulation_running": self.simulation_running,
            "clients": len(self.connected_clients)
        })
    
    async def traffic_data_handler(self, request):
        """Handle /traffic-data endpoint"""
        return web.json_response(self.traffic_data)
    
    async def start_simulation_handler(self, request):
        """Handle /start-simulation endpoint"""
        self.simulation_running = True
        return web.json_response({"status": "started", "message": "Simulation started"})
    
    async def stop_simulation_handler(self, request):
        """Handle /stop-simulation endpoint"""
        self.simulation_running = False
        return web.json_response({"status": "stopped", "message": "Simulation stopped"})
    
    # WebSocket handlers
    async def websocket_handler(self, request):
        """Handle WebSocket connections"""
        ws = web.WebSocketResponse()
        await ws.prepare(request)
        
        client_id = f"client_{len(self.connected_clients)}"
        self.connected_clients.add(ws)
        logger.info(f"WebSocket client {client_id} connected. Total clients: {len(self.connected_clients)}")
        
        try:
            async for msg in ws:
                if msg.type == WSMsgType.TEXT:
                    try:
                        data = json.loads(msg.data)
                        
                        if data.get("type") == "start_simulation":
                            self.simulation_running = True
                            await ws.send_str(json.dumps({
                                "type": "status",
                                "message": "Simulation started"
                            }))
                        
                        elif data.get("type") == "stop_simulation":
                            self.simulation_running = False
                            await ws.send_str(json.dumps({
                                "type": "status",
                                "message": "Simulation stopped"
                            }))
                    
                    except json.JSONDecodeError:
                        logger.warning(f"Invalid JSON from {client_id}: {msg.data}")
                
                elif msg.type == WSMsgType.ERROR:
                    logger.error(f"WebSocket error from {client_id}: {ws.exception()}")
        
        except Exception as e:
            logger.error(f"Error handling WebSocket client {client_id}: {e}")
        
        finally:
            self.connected_clients.discard(ws)
            logger.info(f"WebSocket client {client_id} disconnected. Total clients: {len(self.connected_clients)}")
        
        return ws
    
    async def broadcast_traffic_data(self):
        """Broadcast traffic data to all WebSocket clients"""
        while True:
            if self.connected_clients and self.simulation_running:
                try:
                    message = json.dumps(self.traffic_data)
                    # Send to all connected WebSocket clients
                    for client in list(self.connected_clients):
                        try:
                            await client.send_str(message)
                        except Exception as e:
                            logger.warning(f"Failed to send to client: {e}")
                            self.connected_clients.discard(client)
                except Exception as e:
                    logger.error(f"Error broadcasting data: {e}")
            
            await asyncio.sleep(0.5)  # Broadcast every 500ms
    
    async def start_server(self):
        """Start the HTTP + WebSocket server"""
        app = web.Application()
        
        # Configure CORS
        cors = aiohttp_cors.setup(app, defaults={
            "*": aiohttp_cors.ResourceOptions(
                allow_credentials=True,
                expose_headers="*",
                allow_headers="*",
                allow_methods="*"
            )
        })
        
        # Add routes
        app.router.add_get('/status', self.status_handler)
        app.router.add_get('/traffic-data', self.traffic_data_handler)
        app.router.add_post('/start-simulation', self.start_simulation_handler)
        app.router.add_post('/stop-simulation', self.stop_simulation_handler)
        app.router.add_get('/ws', self.websocket_handler)
        
        # Add CORS to all routes
        for route in list(app.router.routes()):
            cors.add(route)
        
        # Start background tasks
        asyncio.create_task(self.update_traffic_data())
        asyncio.create_task(self.broadcast_traffic_data())
        
        logger.info(f"Starting HTTP + WebSocket server on port {self.port}")
        logger.info("Available endpoints:")
        logger.info("  GET  /status - Server status")
        logger.info("  GET  /traffic-data - Current traffic data")
        logger.info("  POST /start-simulation - Start simulation")
        logger.info("  POST /stop-simulation - Stop simulation")
        logger.info("  GET  /ws - WebSocket connection")
        
        return app

async def main():
    """Main function"""
    server = TrafficServer(8765)
    app = await server.start_server()
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    site = web.TCPSite(runner, 'localhost', 8765)
    await site.start()
    
    logger.info("🚀 Server started successfully!")
    logger.info("🌐 HTTP API: http://localhost:8765")
    logger.info("🔌 WebSocket: ws://localhost:8765/ws")
    
    # Keep server running
    try:
        await asyncio.Future()  # Run forever
    except KeyboardInterrupt:
        logger.info("Shutting down server...")

if __name__ == "__main__":
    asyncio.run(main())
