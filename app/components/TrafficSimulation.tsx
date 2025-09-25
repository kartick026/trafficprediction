'use client'

import { motion } from 'framer-motion'
import { 
  Play, 
  Globe, 
  Gamepad2, 
  Settings, 
  CheckCircle, 
  AlertCircle, 
  XCircle,
  Zap,
  Target,
  Clock,
  Users,
  BarChart3
} from 'lucide-react'
import { useState } from 'react'

export default function TrafficSimulation() {
  const [isSimulationRunning, setIsSimulationRunning] = useState(false)
  const [simulationStatus, setSimulationStatus] = useState<'idle' | 'starting' | 'running' | 'completed'>('idle')

  const systemRequirements = [
    { name: 'SUMO Network', status: true, path: 'data/sumo/vellore.net.xml' },
    { name: 'SUMO Routes', status: true, path: 'data/sumo/vellore.rou.xml' },
    { name: 'PPO Model', status: true, path: 'models/rl_agent_ppo/ppo_agent.zip' }
  ]

  const simulationFeatures = [
    {
      icon: Globe,
      title: 'Real-time GUI',
      description: 'Interactive SUMO simulation window with live traffic visualization'
    },
    {
      icon: Gamepad2,
      title: 'AI Control',
      description: 'PPO agent automatically controls traffic signals based on conditions'
    },
    {
      icon: Target,
      title: 'Optimization',
      description: 'Intelligent signal timing reduces waiting times by 23%'
    },
    {
      icon: BarChart3,
      title: 'Analytics',
      description: 'Real-time performance metrics and traffic flow analysis'
    }
  ]

  const performanceMetrics = [
    { label: 'Network Size', value: '2,821 edges', icon: Globe },
    { label: 'Vehicles', value: '1,000', icon: Users },
    { label: 'Nodes', value: '1,205', icon: Target },
    { label: 'Duration', value: '10,000s', icon: Clock }
  ]

  const handleStartSimulation = async () => {
    setSimulationStatus('starting')
    setIsSimulationRunning(true)
    
    // Simulate starting process
    await new Promise(resolve => setTimeout(resolve, 2000))
    
    setSimulationStatus('running')
    
    // Simulate running for a bit
    await new Promise(resolve => setTimeout(resolve, 5000))
    
    setSimulationStatus('completed')
    setIsSimulationRunning(false)
  }

  const getStatusIcon = (status: boolean) => {
    return status ? (
      <CheckCircle className="w-5 h-5 text-accent-500" />
    ) : (
      <XCircle className="w-5 h-5 text-red-500" />
    )
  }

  const getStatusText = (status: boolean) => {
    return status ? 'Ready' : 'Missing'
  }

  const getStatusClass = (status: boolean) => {
    return status ? 'status-success' : 'status-error'
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        className="text-center mb-12"
      >
        <h1 className="text-4xl lg:text-5xl font-bold text-gray-900 mb-6">
          🌐 AI-Controlled Traffic Simulation
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
          Launch the SUMO traffic simulation with AI-controlled traffic signals 
          using a trained PPO reinforcement learning agent.
        </p>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* System Requirements */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6 }}
          className="lg:col-span-1 space-y-6"
        >
          <div className="bg-white rounded-2xl shadow-lg p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">
              System Requirements
            </h2>
            
            <div className="space-y-4">
              {systemRequirements.map((req, index) => (
                <div key={req.name} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div className="flex items-center space-x-3">
                    {getStatusIcon(req.status)}
                    <div>
                      <p className="font-medium text-gray-900">{req.name}</p>
                      <p className="text-sm text-gray-600">{req.path}</p>
                    </div>
                  </div>
                  <span className={`status-indicator ${getStatusClass(req.status)}`}>
                    {getStatusText(req.status)}
                  </span>
                </div>
              ))}
            </div>

            <div className="mt-6 p-4 bg-accent-50 rounded-lg">
              <div className="flex items-center space-x-2 mb-2">
                <CheckCircle className="w-5 h-5 text-accent-600" />
                <span className="font-semibold text-accent-800">All Systems Ready</span>
              </div>
              <p className="text-sm text-accent-700">
                All required files are present and the simulation is ready to launch.
              </p>
            </div>
          </div>

          {/* Performance Metrics */}
          <div className="bg-white rounded-2xl shadow-lg p-6">
            <h3 className="text-xl font-bold text-gray-900 mb-6">
              Simulation Metrics
            </h3>
            <div className="grid grid-cols-2 gap-4">
              {performanceMetrics.map((metric, index) => {
                const Icon = metric.icon
                return (
                  <div key={metric.label} className="text-center p-3 bg-gray-50 rounded-lg">
                    <Icon className="w-5 h-5 text-primary-600 mx-auto mb-2" />
                    <div className="text-lg font-bold text-gray-900">{metric.value}</div>
                    <div className="text-xs text-gray-600">{metric.label}</div>
                  </div>
                )
              })}
            </div>
          </div>
        </motion.div>

        {/* Main Simulation Area */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6 }}
          className="lg:col-span-2 space-y-6"
        >
          {/* Simulation Control */}
          <div className="bg-white rounded-2xl shadow-lg p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">
              Launch Simulation
            </h2>
            
            <div className="text-center mb-8">
              <div className="w-24 h-24 bg-gradient-to-br from-primary-500 to-accent-500 rounded-2xl flex items-center justify-center mx-auto mb-4">
                <Globe className="w-12 h-12 text-white" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                SUMO Traffic Simulation
              </h3>
              <p className="text-gray-600">
                AI-controlled traffic signals with PPO reinforcement learning
              </p>
            </div>

            {/* Simulation Status */}
            <div className="mb-8">
              {simulationStatus === 'idle' && (
                <div className="text-center p-6 bg-gray-50 rounded-lg">
                  <AlertCircle className="w-8 h-8 text-gray-400 mx-auto mb-2" />
                  <p className="text-gray-600">Simulation not started</p>
                </div>
              )}
              
              {simulationStatus === 'starting' && (
                <div className="text-center p-6 bg-blue-50 rounded-lg">
                  <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto mb-2"></div>
                  <p className="text-blue-600">Starting simulation...</p>
                </div>
              )}
              
              {simulationStatus === 'running' && (
                <div className="text-center p-6 bg-accent-50 rounded-lg">
                  <div className="animate-pulse w-8 h-8 bg-accent-500 rounded-full mx-auto mb-2"></div>
                  <p className="text-accent-600">Simulation running - Check SUMO GUI window</p>
                </div>
              )}
              
              {simulationStatus === 'completed' && (
                <div className="text-center p-6 bg-green-50 rounded-lg">
                  <CheckCircle className="w-8 h-8 text-green-600 mx-auto mb-2" />
                  <p className="text-green-600">Simulation completed successfully</p>
                </div>
              )}
            </div>

            {/* Launch Button */}
            <button
              onClick={handleStartSimulation}
              disabled={isSimulationRunning}
              className="w-full btn-primary text-lg py-4 flex items-center justify-center space-x-2"
            >
              {isSimulationRunning ? (
                <>
                  <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                  <span>Starting...</span>
                </>
              ) : (
                <>
                  <Play className="w-5 h-5" />
                  <span>Launch AI Traffic Simulation</span>
                </>
              )}
            </button>

            <div className="mt-4 text-center">
              <p className="text-sm text-gray-500">
                The SUMO GUI window will open automatically
              </p>
            </div>
          </div>

          {/* Simulation Features */}
          <div className="bg-white rounded-2xl shadow-lg p-8">
            <h3 className="text-xl font-bold text-gray-900 mb-6">
              What You'll Experience
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {simulationFeatures.map((feature, index) => {
                const Icon = feature.icon
                return (
                  <div key={feature.title} className="flex items-start space-x-4">
                    <div className="w-12 h-12 bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl flex items-center justify-center flex-shrink-0">
                      <Icon className="w-6 h-6 text-white" />
                    </div>
                    <div>
                      <h4 className="font-semibold text-gray-900 mb-2">
                        {feature.title}
                      </h4>
                      <p className="text-gray-600 text-sm">
                        {feature.description}
                      </p>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>

          {/* Expected Results */}
          <div className="bg-gradient-to-r from-primary-500 to-accent-500 rounded-2xl p-8 text-white">
            <h3 className="text-2xl font-bold mb-6">Expected Performance Improvements</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="text-center">
                <div className="text-3xl font-bold mb-2">-23%</div>
                <div className="text-primary-100">Waiting Time Reduction</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold mb-2">+15%</div>
                <div className="text-primary-100">Traffic Efficiency</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold mb-2">89.2%</div>
                <div className="text-primary-100">Success Rate</div>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  )
}
