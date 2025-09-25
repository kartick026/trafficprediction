'use client'

import { motion } from 'framer-motion'
import { 
  Brain, 
  Eye, 
  Gamepad2, 
  Globe, 
  Car, 
  TrafficCone, 
  BarChart3,
  Zap,
  Shield,
  Target,
  Clock,
  Users
} from 'lucide-react'

export default function Features() {
  const features = [
    {
      icon: Brain,
      title: 'LSTM Traffic Prediction',
      description: 'Advanced neural networks predict traffic flow with 94.2% accuracy using PEMS-BAY dataset.',
      metrics: ['325 Sensors', '52,128 Time Steps', '94.2% Accuracy'],
      color: 'from-blue-500 to-blue-600'
    },
    {
      icon: Eye,
      title: 'YOLO Vehicle Detection',
      description: 'Real-time vehicle detection and classification with YOLOv8 achieving 87.3% mAP@0.5.',
      metrics: ['45 FPS Processing', '16 Vehicle Classes', '87.3% mAP'],
      color: 'from-green-500 to-green-600'
    },
    {
      icon: Gamepad2,
      title: 'PPO Signal Control',
      description: 'Reinforcement learning optimizes traffic signals, reducing waiting times by 23%.',
      metrics: ['23% Improvement', '89.2% Efficiency', '1,000 Episodes'],
      color: 'from-purple-500 to-purple-600'
    },
    {
      icon: Globe,
      title: 'SUMO Simulation',
      description: 'Realistic traffic simulation with 1,000 vehicles in Vellore network for testing.',
      metrics: ['2,821 Edges', '1,205 Nodes', 'Real-time GUI'],
      color: 'from-orange-500 to-orange-600'
    }
  ]

  const stats = [
    { label: 'Traffic Efficiency', value: '89.2%', icon: Target },
    { label: 'Response Time', value: '< 2s', icon: Clock },
    { label: 'Vehicles Processed', value: '1,000+', icon: Users },
    { label: 'Energy Saved', value: '15%', icon: Zap }
  ]

  return (
    <section id="features" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <h2 className="text-4xl lg:text-5xl font-bold text-gray-900 mb-6">
            Advanced AI Technologies
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Our system integrates cutting-edge AI technologies to create a comprehensive 
            traffic management solution for smart cities.
          </p>
        </motion.div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-16">
          {features.map((feature, index) => {
            const Icon = feature.icon
            return (
              <motion.div
                key={feature.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                viewport={{ once: true }}
                className="feature-card group"
              >
                <div className="flex items-start space-x-4">
                  <div className={`w-16 h-16 bg-gradient-to-br ${feature.color} rounded-2xl flex items-center justify-center flex-shrink-0 group-hover:scale-110 transition-transform duration-300`}>
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                  <div className="flex-1">
                    <h3 className="text-2xl font-bold text-gray-900 mb-3">
                      {feature.title}
                    </h3>
                    <p className="text-gray-600 mb-4 leading-relaxed">
                      {feature.description}
                    </p>
                    <div className="flex flex-wrap gap-2">
                      {feature.metrics.map((metric, metricIndex) => (
                        <span
                          key={metricIndex}
                          className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm font-medium"
                        >
                          {metric}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              </motion.div>
            )
          })}
        </div>

        {/* Stats Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          viewport={{ once: true }}
          className="bg-gradient-to-r from-primary-50 to-accent-50 rounded-3xl p-8 lg:p-12"
        >
          <div className="text-center mb-8">
            <h3 className="text-3xl font-bold text-gray-900 mb-4">
              Performance Metrics
            </h3>
            <p className="text-lg text-gray-600">
              Real-world results from our AI traffic management system
            </p>
          </div>
          
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-8">
            {stats.map((stat, index) => {
              const Icon = stat.icon
              return (
                <motion.div
                  key={stat.label}
                  initial={{ opacity: 0, scale: 0.8 }}
                  whileInView={{ opacity: 1, scale: 1 }}
                  transition={{ duration: 0.6, delay: index * 0.1 }}
                  viewport={{ once: true }}
                  className="metric-card text-center"
                >
                  <div className="w-12 h-12 bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl flex items-center justify-center mx-auto mb-4">
                    <Icon className="w-6 h-6 text-white" />
                  </div>
                  <div className="text-3xl font-bold text-gray-900 mb-2">
                    {stat.value}
                  </div>
                  <div className="text-gray-600 font-medium">
                    {stat.label}
                  </div>
                </motion.div>
              )
            })}
          </div>
        </motion.div>
      </div>
    </section>
  )
}
