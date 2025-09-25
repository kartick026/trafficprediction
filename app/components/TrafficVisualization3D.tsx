'use client'

import { Suspense, useRef, useEffect, useState } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { OrbitControls, Text, Box, Sphere } from '@react-three/drei'

interface TrafficData {
  time: number
  lanes: Record<string, {
    vehicles: number
    green: boolean
    speed: number
    occupancy: number
  }>
  ambulances: Array<{
    id: string
    lane: string
    pos: number
    speed: number
  }>
  total_vehicles: number
  running: boolean
  error?: string
}

interface Lane3DProps {
  laneId: string
  laneData: {
    vehicles: number
    green: boolean
    speed: number
    occupancy: number
  }
  position: [number, number, number]
}

function Lane3D({ laneId, laneData, position }: Lane3DProps) {
  const meshRef = useRef<THREE.Mesh>(null)
  const [hovered, setHovered] = useState(false)
  
  useFrame((state) => {
    if (meshRef.current) {
      // Animate based on traffic data
      const intensity = Math.min(laneData.vehicles / 20, 1) // Normalize vehicle count
      meshRef.current.scale.y = 0.1 + intensity * 0.5
      
      // Color based on traffic light state
      if (laneData.green) {
        meshRef.current.material.color.setHex(0x00ff00) // Green
      } else {
        meshRef.current.material.color.setHex(0xff0000) // Red
      }
      
      // Pulsing effect for high traffic
      if (laneData.vehicles > 10) {
        meshRef.current.scale.x = 1 + Math.sin(state.clock.elapsedTime * 2) * 0.1
      }
    }
  })
  
  return (
    <group position={position}>
      <Box
        ref={meshRef}
        args={[2, 0.1, 0.5]}
        onPointerOver={() => setHovered(true)}
        onPointerOut={() => setHovered(false)}
      >
        <meshStandardMaterial 
          color={laneData.green ? 0x00ff00 : 0xff0000}
          emissive={laneData.green ? 0x002200 : 0x220000}
          emissiveIntensity={0.3}
        />
      </Box>
      
      {/* Vehicle count text */}
      <Text
        position={[0, 0.5, 0]}
        fontSize={0.3}
        color="white"
        anchorX="center"
        anchorY="middle"
      >
        {laneData.vehicles}
      </Text>
      
      {/* Lane ID */}
      <Text
        position={[0, -0.3, 0]}
        fontSize={0.2}
        color="yellow"
        anchorX="center"
        anchorY="middle"
      >
        {laneId}
      </Text>
      
      {/* Hover info */}
      {hovered && (
        <Text
          position={[0, 1, 0]}
          fontSize={0.15}
          color="white"
          anchorX="center"
          anchorY="middle"
        >
          Speed: {laneData.speed.toFixed(1)} km/h
        </Text>
      )}
    </group>
  )
}

interface Ambulance3DProps {
  ambulance: {
    id: string
    lane: string
    pos: number
    speed: number
  }
  position: [number, number, number]
}

function Ambulance3D({ ambulance, position }: Ambulance3DProps) {
  const meshRef = useRef<THREE.Mesh>(null)
  
  useFrame((state) => {
    if (meshRef.current) {
      // Rotating siren effect
      meshRef.current.rotation.y = state.clock.elapsedTime * 4
      
      // Pulsing red light
      const pulse = Math.sin(state.clock.elapsedTime * 8) * 0.5 + 0.5
      meshRef.current.material.emissiveIntensity = pulse * 0.5
    }
  })
  
  return (
    <group position={position}>
      <Sphere ref={meshRef} args={[0.3, 8, 8]}>
        <meshStandardMaterial 
          color={0xff0000}
          emissive={0xff0000}
          emissiveIntensity={0.3}
        />
      </Sphere>
      
      <Text
        position={[0, 0.8, 0]}
        fontSize={0.2}
        color="red"
        anchorX="center"
        anchorY="middle"
      >
        AMBULANCE
      </Text>
      
      <Text
        position={[0, -0.5, 0]}
        fontSize={0.15}
        color="white"
        anchorX="center"
        anchorY="middle"
      >
        {ambulance.id}
      </Text>
    </group>
  )
}

interface TrafficSceneProps {
  trafficData: TrafficData | null
}

function TrafficScene({ trafficData }: TrafficSceneProps) {
  const { camera } = useThree()
  
  useEffect(() => {
    // Set up camera position
    camera.position.set(10, 10, 10)
    camera.lookAt(0, 0, 0)
  }, [camera])
  
  if (!trafficData) {
    return (
      <Text
        position={[0, 0, 0]}
        fontSize={1}
        color="white"
        anchorX="center"
        anchorY="middle"
      >
        Waiting for traffic data...
      </Text>
    )
  }
  
  return (
    <>
      {/* Ground plane */}
      <Box args={[20, 0.1, 20]} position={[0, -0.5, 0]}>
        <meshStandardMaterial color={0x333333} />
      </Box>
      
      {/* Traffic lanes */}
      {Object.entries(trafficData.lanes).map(([laneId, laneData], index) => (
        <Lane3D
          key={laneId}
          laneId={laneId}
          laneData={laneData}
          position={[
            (index % 4) * 3 - 4.5,
            0,
            Math.floor(index / 4) * 3 - 3
          ]}
        />
      ))}
      
      {/* Ambulances */}
      {trafficData.ambulances.map((ambulance, index) => (
        <Ambulance3D
          key={ambulance.id}
          ambulance={ambulance}
          position={[
            Math.random() * 10 - 5,
            0.5,
            Math.random() * 10 - 5
          ]}
        />
      ))}
      
      {/* Simulation info */}
      <Text
        position={[-8, 5, 0]}
        fontSize={0.5}
        color="white"
        anchorX="left"
        anchorY="top"
      >
        Time: {trafficData.time.toFixed(1)}s
      </Text>
      
      <Text
        position={[-8, 4, 0]}
        fontSize={0.4}
        color="cyan"
        anchorX="left"
        anchorY="top"
      >
        Vehicles: {trafficData.total_vehicles}
      </Text>
      
      <Text
        position={[-8, 3, 0]}
        fontSize={0.4}
        color={trafficData.running ? "green" : "red"}
        anchorX="left"
        anchorY="top"
      >
        Status: {trafficData.running ? "Running" : "Stopped"}
      </Text>
    </>
  )
}

interface TrafficVisualization3DProps {
  className?: string
}

export default function TrafficVisualization3D({ className = "" }: TrafficVisualization3DProps) {
  const [trafficData, setTrafficData] = useState<TrafficData | null>(null)
  const [connected, setConnected] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [isSimulationRunning, setIsSimulationRunning] = useState(false)
  
  useEffect(() => {
    // Check if backend is running
    const checkBackend = async () => {
      try {
        const response = await fetch('http://localhost:8765/status')
        if (response.ok) {
          setConnected(true)
          setError(null)
        } else {
          setConnected(false)
          setError('Backend server not responding')
        }
      } catch (err) {
        setConnected(false)
        setError('Failed to connect to backend server')
      }
    }
    
    checkBackend()
    
    // Set up polling for traffic data
    const interval = setInterval(async () => {
      if (isSimulationRunning && connected) {
        try {
          const response = await fetch('http://localhost:8765/traffic-data')
          if (response.ok) {
            const data = await response.json()
            setTrafficData(data)
          }
        } catch (err) {
          console.error('Error fetching traffic data:', err)
        }
      }
    }, 1000) // Update every second
    
    return () => clearInterval(interval)
  }, [isSimulationRunning, connected])
  
  const startSimulation = async () => {
    try {
      const response = await fetch('http://localhost:8765/start-simulation', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      })
      if (response.ok) {
        setIsSimulationRunning(true)
        console.log('Simulation started')
      }
    } catch (err) {
      console.error('Failed to start simulation:', err)
    }
  }
  
  const stopSimulation = async () => {
    try {
      const response = await fetch('http://localhost:8765/stop-simulation', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      })
      if (response.ok) {
        setIsSimulationRunning(false)
        setTrafficData(null)
        console.log('Simulation stopped')
      }
    } catch (err) {
      console.error('Failed to stop simulation:', err)
    }
  }
  
  return (
    <div className={`w-full h-screen ${className}`}>
      {/* Control Panel */}
      <div className="absolute top-4 left-4 z-10 bg-black/70 backdrop-blur-sm rounded-lg p-4 text-white max-w-sm">
        <h3 className="text-lg font-bold mb-2">🚦 AI Traffic Control</h3>
        
        {/* Connection Status */}
        <div className="mb-3">
          <div className="flex items-center gap-2 mb-1">
            <div className={`w-3 h-3 rounded-full ${connected ? 'bg-green-400 animate-pulse' : 'bg-red-400'}`} />
            <span className="text-sm font-medium">
              {connected ? 'Connected to Server' : 'Disconnected'}
            </span>
          </div>
          {error && (
            <div className="text-red-400 text-xs bg-red-900/30 p-2 rounded">
              ⚠️ {error}
            </div>
          )}
        </div>
        
        {/* Control Buttons */}
        <div className="flex gap-2 mb-3">
          <button
            onClick={startSimulation}
            disabled={!connected || isSimulationRunning}
            className="px-3 py-2 bg-green-600 hover:bg-green-700 disabled:bg-gray-500 disabled:cursor-not-allowed rounded text-sm font-medium transition-colors"
          >
            ▶️ Start Simulation
          </button>
          <button
            onClick={stopSimulation}
            disabled={!connected || !isSimulationRunning}
            className="px-3 py-2 bg-red-600 hover:bg-red-700 disabled:bg-gray-500 disabled:cursor-not-allowed rounded text-sm font-medium transition-colors"
          >
            ⏹️ Stop
          </button>
        </div>
        
        {/* Traffic Data Summary */}
        {trafficData && (
          <div className="text-xs space-y-1 bg-white/10 p-2 rounded">
            <div>⏱️ Time: {trafficData.time.toFixed(1)}s</div>
            <div>🚗 Vehicles: {trafficData.total_vehicles}</div>
            <div>🚨 Ambulances: {trafficData.ambulances.length}</div>
            <div>🛣️ Lanes: {Object.keys(trafficData.lanes).length}</div>
            <div className={`${trafficData.running ? 'text-green-400' : 'text-red-400'}`}>
              {trafficData.running ? '🟢 Running' : '🔴 Stopped'}
            </div>
          </div>
        )}
        
        {/* Instructions */}
        {!connected && (
          <div className="text-xs text-yellow-300 bg-yellow-900/30 p-2 rounded">
            💡 Make sure the backend server is running:<br/>
            <code className="text-yellow-200">python backend/mock_server.py</code>
          </div>
        )}
      </div>
      
      {/* 3D Scene */}
      <Canvas
        camera={{ position: [10, 10, 10], fov: 60 }}
        style={{ background: 'linear-gradient(to bottom, #1e3a8a, #0f172a)' }}
      >
        <Suspense fallback={null}>
          <ambientLight intensity={0.4} />
          <directionalLight position={[10, 10, 5]} intensity={1} />
          <pointLight position={[0, 10, 0]} intensity={0.5} />
          
          <TrafficScene trafficData={trafficData} />
          
          <OrbitControls
            enablePan={true}
            enableZoom={true}
            enableRotate={true}
            minDistance={5}
            maxDistance={50}
          />
        </Suspense>
      </Canvas>
    </div>
  )
}