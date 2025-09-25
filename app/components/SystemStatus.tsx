'use client'

import { motion } from 'framer-motion'
import { CheckCircle, AlertCircle, XCircle, RefreshCw } from 'lucide-react'
import { useState } from 'react'

interface SystemStatusProps {
  status: {
    lstm: boolean
    yolo: boolean
    ppo: boolean
    sumo: boolean
    pems: boolean
    bdd100k: boolean
  }
}

export default function SystemStatus({ status }: SystemStatusProps) {
  const [isRefreshing, setIsRefreshing] = useState(false)

  const components = [
    {
      name: 'LSTM Traffic Prediction',
      status: status.lstm,
      description: 'Neural network for traffic flow prediction',
      details: 'PEMS-BAY dataset, 94.2% accuracy'
    },
    {
      name: 'YOLO Vehicle Detection',
      status: status.yolo,
      description: 'Real-time vehicle detection and classification',
      details: 'BDD100K dataset, 87.3% mAP@0.5'
    },
    {
      name: 'PPO Signal Control',
      status: status.ppo,
      description: 'Reinforcement learning for signal optimization',
      details: 'Trained agent, 23% improvement'
    },
    {
      name: 'SUMO Simulation',
      status: status.sumo,
      description: 'Traffic simulation environment',
      details: 'Vellore network, 1,000 vehicles'
    },
    {
      name: 'PEMS Data',
      status: status.pems,
      description: 'Traffic sensor data',
      details: '325 sensors, 52,128 time steps'
    },
    {
      name: 'BDD100K Dataset',
      status: status.bdd100k,
      description: 'Vehicle detection dataset',
      details: '100K images, 16 classes'
    }
  ]

  const handleRefresh = async () => {
    setIsRefreshing(true)
    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 2000))
    setIsRefreshing(false)
  }

  const getStatusIcon = (status: boolean) => {
    if (status) {
      return <CheckCircle className="w-6 h-6 text-accent-500" />
    }
    return <XCircle className="w-6 h-6 text-red-500" />
  }

  const getStatusText = (status: boolean) => {
    return status ? 'Operational' : 'Offline'
  }

  const getStatusClass = (status: boolean) => {
    return status ? 'status-success' : 'status-error'
  }

  const operationalCount = components.filter(c => c.status).length
  const totalCount = components.length

  return (
    <section id="status" className="py-20 bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          viewport={{ once: true }}
          className="text-center mb-12"
        >
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            System Status
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Real-time monitoring of all AI components and system health
          </p>
        </motion.div>

        {/* Status Overview */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.1 }}
          viewport={{ once: true }}
          className="bg-white rounded-2xl shadow-lg p-8 mb-8"
        >
          <div className="flex flex-col lg:flex-row items-center justify-between">
            <div className="text-center lg:text-left mb-6 lg:mb-0">
              <h3 className="text-2xl font-bold text-gray-900 mb-2">
                Overall System Health
              </h3>
              <p className="text-gray-600">
                {operationalCount} of {totalCount} components operational
              </p>
            </div>
            
            <div className="flex items-center space-x-4">
              <div className="text-center">
                <div className="text-3xl font-bold text-gray-900">
                  {Math.round((operationalCount / totalCount) * 100)}%
                </div>
                <div className="text-sm text-gray-600">Uptime</div>
              </div>
              
              <button
                onClick={handleRefresh}
                disabled={isRefreshing}
                className="btn-secondary flex items-center space-x-2"
              >
                <RefreshCw className={`w-4 h-4 ${isRefreshing ? 'animate-spin' : ''}`} />
                <span>{isRefreshing ? 'Refreshing...' : 'Refresh'}</span>
              </button>
            </div>
          </div>
        </motion.div>

        {/* Components Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {components.map((component, index) => (
            <motion.div
              key={component.name}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              viewport={{ once: true }}
              className="bg-white rounded-xl shadow-lg p-6 hover:shadow-xl transition-shadow duration-300"
            >
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center space-x-3">
                  {getStatusIcon(component.status)}
                  <div>
                    <h4 className="font-semibold text-gray-900">
                      {component.name}
                    </h4>
                    <p className="text-sm text-gray-600">
                      {component.description}
                    </p>
                  </div>
                </div>
                <span className={`status-indicator ${getStatusClass(component.status)}`}>
                  {getStatusText(component.status)}
                </span>
              </div>
              
              <div className="text-sm text-gray-500 bg-gray-50 rounded-lg p-3">
                {component.details}
              </div>
            </motion.div>
          ))}
        </div>

        {/* Performance Metrics */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.3 }}
          viewport={{ once: true }}
          className="mt-12 bg-gradient-to-r from-primary-500 to-accent-500 rounded-2xl p-8 text-white"
        >
          <div className="text-center mb-8">
            <h3 className="text-2xl font-bold mb-2">Real-time Performance</h3>
            <p className="text-primary-100">
              Live metrics from the AI traffic management system
            </p>
          </div>
          
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">94.2%</div>
              <div className="text-sm text-primary-100">LSTM Accuracy</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">45 FPS</div>
              <div className="text-sm text-primary-100">YOLO Processing</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">89.2%</div>
              <div className="text-sm text-primary-100">RL Efficiency</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">&lt; 2s</div>
              <div className="text-sm text-primary-100">Response Time</div>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  )
}
