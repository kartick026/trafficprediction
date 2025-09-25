#!/usr/bin/env python3
"""
Mock Traffic Data Server
Simple HTTP server that provides mock traffic data
"""

import json
import time
import random
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class MockTrafficHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests for traffic data"""
        if self.path == '/traffic-data':
            # Generate mock traffic data
            current_time = time.time()
            
            # Generate mock lane data
            lanes_data = {}
            lane_names = ["lane_1", "lane_2", "lane_3", "lane_4", "lane_5", "lane_6"]
            
            for i, lane_id in enumerate(lane_names):
                # Simulate traffic patterns
                base_vehicles = 5 + (i * 2)
                vehicles = base_vehicles + int(10 * random.random())
                
                # Traffic light state (alternating)
                is_green = (int(current_time) + i) % 4 < 2
                
                lanes_data[lane_id] = {
                    "vehicles": vehicles,
                    "green": is_green,
                    "speed": 25 + (i * 5) + (10 * random.random()),
                    "occupancy": min(vehicles / 20.0, 1.0)
                }
            
            # Generate mock ambulances (occasionally)
            ambulances = []
            if random.random() < 0.3:  # 30% chance of ambulance
                ambulances.append({
                    "id": f"ambulance_{int(current_time)}",
                    "lane": random.choice(lane_names),
                    "pos": random.random(),
                    "speed": 45.0
                })
            
            # Calculate total vehicles
            total_vehicles = sum(lane["vehicles"] for lane in lanes_data.values())
            
            traffic_data = {
                "time": current_time,
                "lanes": lanes_data,
                "ambulances": ambulances,
                "total_vehicles": total_vehicles,
                "running": True
            }
            
            # Send response
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(traffic_data).encode())
            
        elif self.path == '/status':
            # Health check endpoint
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "running", "time": time.time()}).encode())
            
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass

def main():
    """Start the mock server"""
    port = 8765
    server = HTTPServer(('localhost', port), MockTrafficHandler)
    print(f"Mock Traffic Server running on http://localhost:{port}")
    print("Endpoints:")
    print(f"  - http://localhost:{port}/traffic-data")
    print(f"  - http://localhost:{port}/status")
    print("Press Ctrl+C to stop")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        server.shutdown()

if __name__ == "__main__":
    main()
