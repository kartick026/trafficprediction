#!/usr/bin/env python3
"""
Optimized SUMO Traffic Simulator WebSocket Server
Clean, production-ready implementation
"""

import asyncio
import json
import logging
import os
import sys
import time
from typing import Dict, List, Any, Optional
import websockets
from websockets.server import WebSocketServerProtocol

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SUMOTrafficServer:
    """Optimized SUMO Traffic Server with clean architecture"""
    
    def __init__(self, sumo_config: str, websocket_port: int = 8765):
        self.sumo_config = sumo_config
        self.websocket_port = websocket_port
        self.connected_clients: set[WebSocketServerProtocol] = set()
        self.simulation_running = False
        self.sumo_process = None
        
    async def start_sumo_simulation(self) -> bool:
        """Start SUMO simulation with TraCI"""
        try:
            # Import traci only when needed
            import traci
            
            # Start SUMO with TraCI
            sumo_cmd = [
                "sumo", "-c", self.sumo_config,
                "--remote-port", "8813",
                "--step-length", "0.1",
                "--no-warnings", "true"
            ]
            
            logger.info(f"Starting SUMO with command: {' '.join(sumo_cmd)}")
            traci.start(sumo_cmd)
            self.simulation_running = True
            logger.info("SUMO simulation started successfully")
            return True
            
        except ImportError:
            logger.error("TraCI not available. Please install SUMO and ensure it's in your PATH")
            return False
        except Exception as e:
            logger.error(f"Failed to start SUMO simulation: {e}")
            return False
    
    def extract_traffic_data(self) -> Dict[str, Any]:
        """Extract traffic data from SUMO simulation"""
        try:
            import traci
            
            current_time = traci.simulation.getCurrentTime() / 1000.0  # Convert to seconds
            
            # Get all traffic lights
            traffic_lights = traci.trafficlight.getIDList()
            lanes_data = {}
            
            # Extract lane data
            for tl_id in traffic_lights:
                controlled_lanes = traci.trafficlight.getControlledLanes(tl_id)
                current_phase = traci.trafficlight.getPhase(tl_id)
                
                for lane_id in controlled_lanes:
                    # Get vehicle count in lane
                    vehicle_count = traci.lane.getLastStepVehicleNumber(lane_id)
                    
                    # Check if lane has green light (simplified logic)
                    is_green = current_phase in [0, 2, 4, 6]  # Adjust based on your traffic light phases
                    
                    lanes_data[lane_id] = {
                        "vehicles": vehicle_count,
                        "green": is_green,
                        "speed": traci.lane.getLastStepMeanSpeed(lane_id),
                        "occupancy": traci.lane.getLastStepOccupancy(lane_id)
                    }
            
            # Detect ambulances
            ambulances = []
            all_vehicles = traci.vehicle.getIDList()
            
            for vehicle_id in all_vehicles:
                try:
                    vehicle_type = traci.vehicle.getTypeID(vehicle_id)
                    if "ambulance" in vehicle_type.lower():
                        lane_id = traci.vehicle.getLaneID(vehicle_id)
                        position = traci.vehicle.getLanePosition(vehicle_id)
                        
                        ambulances.append({
                            "id": vehicle_id,
                            "lane": lane_id,
                            "pos": position,
                            "speed": traci.vehicle.getSpeed(vehicle_id)
                        })
                except:
                    continue  # Skip vehicles that might have left the simulation
            
            # Get simulation statistics
            simulation_data = {
                "time": current_time,
                "lanes": lanes_data,
                "ambulances": ambulances,
                "total_vehicles": len(all_vehicles),
                "running": traci.simulation.getMinExpectedNumber() > 0
            }
            
            return simulation_data
            
        except Exception as e:
            logger.error(f"Error extracting traffic data: {e}")
            return {"error": str(e), "time": 0, "lanes": {}, "ambulances": []}
    
    async def simulation_loop(self):
        """Main simulation loop that runs SUMO and extracts data"""
        while self.simulation_running:
            try:
                import traci
                
                if traci.simulation.getMinExpectedNumber() > 0:
                    # Extract traffic data
                    traffic_data = self.extract_traffic_data()
                    
                    # Send to all connected clients
                    if self.connected_clients:
                        message = json.dumps(traffic_data)
                        await asyncio.gather(
                            *[client.send(message) for client in self.connected_clients],
                            return_exceptions=True
                        )
                    
                    # Advance simulation by one step
                    traci.simulationStep()
                    
                else:
                    logger.info("Simulation finished")
                    self.simulation_running = False
                    break
                    
            except Exception as e:
                logger.error(f"Error in simulation loop: {e}")
                break
            
            # Small delay to prevent overwhelming the system
            await asyncio.sleep(0.1)
    
    async def handle_client(self, websocket: WebSocketServerProtocol, path: str):
        """Handle WebSocket client connections"""
        client_id = f"client_{len(self.connected_clients)}"
        self.connected_clients.add(websocket)
        logger.info(f"Client {client_id} connected. Total clients: {len(self.connected_clients)}")
        
        try:
            # Send initial connection message
            await websocket.send(json.dumps({
                "type": "connection",
                "message": "Connected to SUMO Traffic Server",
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
                            await self.start_sumo_simulation()
                            if self.simulation_running:
                                # Start simulation loop in background
                                asyncio.create_task(self.simulation_loop())
                    
                    elif data.get("type") == "stop_simulation":
                        self.simulation_running = False
                        try:
                            import traci
                            traci.close()
                        except:
                            pass
                    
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
    sumo_config = "data/sumo/vellore.sumocfg"
    websocket_port = 8765
    
    # Check if SUMO config exists
    if not os.path.exists(sumo_config):
        logger.error(f"SUMO config file not found: {sumo_config}")
        logger.info("Please ensure your SUMO configuration file exists")
        sys.exit(1)
    
    # Create and start server
    server = SUMOTrafficServer(sumo_config, websocket_port)
    
    try:
        asyncio.run(server.start_server())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
    finally:
        try:
            import traci
            if traci.isLoaded():
                traci.close()
        except:
            pass

if __name__ == "__main__":
    main()