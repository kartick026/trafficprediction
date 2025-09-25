'use client'

import { motion } from 'framer-motion'
import { 
  Brain, 
  Eye, 
  Gamepad2, 
  Globe, 
  Database, 
  Cpu, 
  Zap, 
  Target,
  Clock,
  Users,
  BarChart3,
  TrendingUp,
  Shield,
  Settings
} from 'lucide-react'

export default function SystemOverview() {
  const components = [
    {
      icon: Brain,
      title: 'LSTM Traffic Prediction',
      technology: 'Long Short-Term Memory Neural Networks',
      dataset: 'PEMS-BAY (325 sensors, 52,128 time steps)',
      accuracy: '94.2%',
      features: ['Speed Prediction', 'Volume Forecasting', 'Occupancy Analysis'],
      color: 'from-blue-500 to-blue-600'
    },
    {
      icon: Eye,
      title: 'YOLO Vehicle Detection',
      technology: 'YOLOv8 Object Detection',
      dataset: 'BDD100K (100K images, 16 classes)',
      accuracy: '87.3% mAP@0.5',
      features: ['Real-time Detection', 'Vehicle Classification', 'Bounding Boxes'],
      color: 'from-green-500 to-green-600'
    },
    {
      icon: Gamepad2,
      title: 'PPO Signal Control',
      technology: 'Proximal Policy Optimization',
      dataset: 'SUMO Traffic Simulation',
      accuracy: '23% Improvement',
      features: ['Adaptive Control', 'Signal Optimization', 'Traffic Flow'],
      color: 'from-purple-500 to-purple-600'
    },
    {
      icon: Globe,
      title: 'SUMO Simulation',
      technology: 'Eclipse SUMO 1.24.0',
      dataset: 'Vellore Network (2,821 edges, 1,205 nodes)',
      accuracy: 'Real-time',
      features: ['Traffic Simulation', 'GUI Visualization', 'Performance Metrics'],
      color: 'from-orange-500 to-orange-600'
    }
  ]

  const datasets = [
    {
      name: 'PEMS-BAY Traffic Data',
      description: 'California traffic sensor data',
      size: '325 sensors, 52,128 time steps',
      features: ['Speed', 'Volume', 'Occupancy'],
      location: 'Bay Area, California'
    },
    {
      name: 'BDD100K Vehicle Detection',
      description: 'Berkeley DeepDrive dataset',
      size: '100,000 annotated images',
      features: ['16 Vehicle Classes', 'Bounding Boxes', 'Segmentation'],
      location: 'Berkeley, California'
    },
    {
      name: 'SUMO Simulation',
      description: 'Vellore traffic network',
      size: '2,821 edges, 1,205 nodes',
      features: ['Road Network', 'Traffic Lights', 'Vehicle Routes'],
      location: 'Vellore, Tamil Nadu'
    }
  ]

  const technicalSpecs = [
    { component: 'LSTM', framework: 'TensorFlow', version: '2.20.0', performance: '94.2% accuracy' },
    { component: 'YOLO', framework: 'Ultralytics', version: '8.3.203', performance: '45 FPS' },
    { component: 'PPO', framework: 'Stable-Baselines3', version: '2.7.0', performance: '23% improvement' },
    { component: 'SUMO', framework: 'Eclipse SUMO', version: '1.24.0', performance: 'Real-time simulation' }
  ]

  const performanceMetrics = [
    { label: 'LSTM Accuracy', value: '94.2%', icon: Target, color: 'text-blue-600' },
    { label: 'YOLO mAP', value: '87.3%', icon: Eye, color: 'text-green-600' },
    { label: 'RL Efficiency', value: '89.2%', icon: Gamepad2, color: 'text-purple-600' },
    { label: 'Response Time', value: '< 2s', icon: Clock, color: 'text-orange-600' }
  ]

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
          📊 System Overview
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
          Complete technical specifications and performance metrics for the 
          AI Traffic Management System.
        </p>
      </motion.div>

      {/* System Architecture */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        viewport={{ once: true }}
        className="mb-16"
      >
        <h2 className="text-3xl font-bold text-gray-900 mb-8 text-center">
          System Architecture
        </h2>
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {components.map((component, index) => {
            const Icon = component.icon
            return (
              <motion.div
                key={component.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                viewport={{ once: true }}
                className="feature-card"
              >
                <div className="flex items-start space-x-4 mb-6">
                  <div className={`w-16 h-16 bg-gradient-to-br ${component.color} rounded-2xl flex items-center justify-center flex-shrink-0`}>
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                  <div className="flex-1">
                    <h3 className="text-2xl font-bold text-gray-900 mb-2">
                      {component.title}
                    </h3>
                    <p className="text-gray-600 mb-2">{component.technology}</p>
                    <p className="text-sm text-gray-500">{component.dataset}</p>
                  </div>
                </div>
                
                <div className="mb-4">
                  <div className="text-3xl font-bold text-gray-900 mb-2">
                    {component.accuracy}
                  </div>
                  <div className="text-sm text-gray-600">Performance</div>
                </div>
                
                <div className="space-y-2">
                  <h4 className="font-semibold text-gray-900">Key Features:</h4>
                  <div className="flex flex-wrap gap-2">
                    {component.features.map((feature, featureIndex) => (
                      <span
                        key={featureIndex}
                        className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm"
                      >
                        {feature}
                      </span>
                    ))}
                  </div>
                </div>
              </motion.div>
            )
          })}
        </div>
      </motion.div>

      {/* Performance Metrics */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        viewport={{ once: true }}
        className="mb-16"
      >
        <h2 className="text-3xl font-bold text-gray-900 mb-8 text-center">
          Performance Metrics
        </h2>
        
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
          {performanceMetrics.map((metric, index) => {
            const Icon = metric.icon
            return (
              <motion.div
                key={metric.label}
                initial={{ opacity: 0, scale: 0.8 }}
                whileInView={{ opacity: 1, scale: 1 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                viewport={{ once: true }}
                className="metric-card text-center"
              >
                <div className={`w-12 h-12 bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl flex items-center justify-center mx-auto mb-4`}>
                  <Icon className="w-6 h-6 text-white" />
                </div>
                <div className={`text-3xl font-bold mb-2 ${metric.color}`}>
                  {metric.value}
                </div>
                <div className="text-gray-600 font-medium">
                  {metric.label}
                </div>
              </motion.div>
            )
          })}
        </div>
      </motion.div>

      {/* Technical Specifications */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        viewport={{ once: true }}
        className="mb-16"
      >
        <h2 className="text-3xl font-bold text-gray-900 mb-8 text-center">
          Technical Specifications
        </h2>
        
        <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-sm font-semibold text-gray-900">Component</th>
                  <th className="px-6 py-4 text-left text-sm font-semibold text-gray-900">Framework</th>
                  <th className="px-6 py-4 text-left text-sm font-semibold text-gray-900">Version</th>
                  <th className="px-6 py-4 text-left text-sm font-semibold text-gray-900">Performance</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {technicalSpecs.map((spec, index) => (
                  <tr key={spec.component} className="hover:bg-gray-50">
                    <td className="px-6 py-4 font-medium text-gray-900">{spec.component}</td>
                    <td className="px-6 py-4 text-gray-600">{spec.framework}</td>
                    <td className="px-6 py-4 text-gray-600">{spec.version}</td>
                    <td className="px-6 py-4 text-gray-600">{spec.performance}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </motion.div>

      {/* Datasets */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        viewport={{ once: true }}
        className="mb-16"
      >
        <h2 className="text-3xl font-bold text-gray-900 mb-8 text-center">
          Datasets & Training Data
        </h2>
        
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {datasets.map((dataset, index) => (
            <motion.div
              key={dataset.name}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              viewport={{ once: true }}
              className="feature-card"
            >
              <div className="text-center mb-6">
                <div className="w-16 h-16 bg-gradient-to-br from-primary-500 to-accent-500 rounded-2xl flex items-center justify-center mx-auto mb-4">
                  <Database className="w-8 h-8 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-2">
                  {dataset.name}
                </h3>
                <p className="text-gray-600">{dataset.description}</p>
              </div>
              
              <div className="space-y-4">
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Size:</h4>
                  <p className="text-gray-600">{dataset.size}</p>
                </div>
                
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Features:</h4>
                  <div className="flex flex-wrap gap-2">
                    {dataset.features.map((feature, featureIndex) => (
                      <span
                        key={featureIndex}
                        className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm"
                      >
                        {feature}
                      </span>
                    ))}
                  </div>
                </div>
                
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Location:</h4>
                  <p className="text-gray-600">{dataset.location}</p>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </motion.div>

      {/* System Capabilities */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        viewport={{ once: true }}
        className="bg-gradient-to-r from-primary-500 to-accent-500 rounded-2xl p-8 text-white"
      >
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold mb-4">System Capabilities</h2>
          <p className="text-primary-100 text-lg">
            Comprehensive AI-powered traffic management for smart cities
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="text-center">
            <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mx-auto mb-4">
              <Zap className="w-6 h-6" />
            </div>
            <div className="text-2xl font-bold mb-2">Real-time</div>
            <div className="text-primary-100">Processing</div>
          </div>
          
          <div className="text-center">
            <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mx-auto mb-4">
              <Shield className="w-6 h-6" />
            </div>
            <div className="text-2xl font-bold mb-2">Secure</div>
            <div className="text-primary-100">Data Handling</div>
          </div>
          
          <div className="text-center">
            <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mx-auto mb-4">
              <Settings className="w-6 h-6" />
            </div>
            <div className="text-2xl font-bold mb-2">Adaptive</div>
            <div className="text-primary-100">Control</div>
          </div>
          
          <div className="text-center">
            <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mx-auto mb-4">
              <TrendingUp className="w-6 h-6" />
            </div>
            <div className="text-2xl font-bold mb-2">Scalable</div>
            <div className="text-primary-100">Architecture</div>
          </div>
        </div>
      </motion.div>
    </div>
  )
}
