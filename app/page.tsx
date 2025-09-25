'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { 
  Brain, 
  Eye, 
  Gamepad2, 
  Globe, 
  Car, 
  TrafficCone, 
  BarChart3, 
  Play,
  Upload,
  Settings,
  CheckCircle,
  AlertCircle,
  XCircle
} from 'lucide-react'

// Components
import Header from './components/Header'
import Hero from './components/Hero'
import Features from './components/Features'
import SystemStatus from './components/SystemStatus'
import VehicleDetection from './components/VehicleDetection'
import TrafficSimulation from './components/TrafficSimulation'
import SystemOverview from './components/SystemOverview'
import Footer from './components/Footer'
import Loading3D from './components/Loading3D'
import TrafficVisualization3D from './components/TrafficVisualization3D'
import AIDashboard from './components/AIDashboard'

export default function Home() {
  const [activeTab, setActiveTab] = useState('home')
  const [isLoading, setIsLoading] = useState(true)
  const [systemStatus, setSystemStatus] = useState({
    lstm: true,
    yolo: true,
    ppo: true,
    sumo: true,
    pems: true,
    bdd100k: true
  })

  useEffect(() => {
    // Simulate loading time for 3D animation
    const timer = setTimeout(() => {
      setIsLoading(false)
    }, 3000)

    return () => clearTimeout(timer)
  }, [])

  const tabs = [
    { id: 'home', label: 'Home', icon: Globe },
    { id: 'detection', label: 'Vehicle Detection', icon: Eye },
    { id: 'simulation', label: 'Traffic Simulation', icon: Gamepad2 },
    { id: 'visualization', label: '3D Traffic View', icon: Car },
    { id: 'overview', label: 'System Overview', icon: BarChart3 },
    { id: 'dashboard', label: 'AI Dashboard', icon: Brain },
  ]

  const renderContent = () => {
    switch (activeTab) {
      case 'home':
        return (
          <>
            <Hero />
            <Features />
            <SystemStatus status={systemStatus} />
          </>
        )
      case 'detection':
        return <VehicleDetection />
      case 'simulation':
        return <TrafficSimulation />
      case 'visualization':
        return <TrafficVisualization3D />
      case 'overview':
        return <SystemOverview />
      case 'dashboard':
        return <AIDashboard />
      default:
        return <Hero />
    }
  }

  if (isLoading) {
    return <Loading3D />
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
      <Header />
      
      {/* Navigation Tabs */}
      <div className="sticky top-0 z-40 bg-white/80 backdrop-blur-md border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex space-x-8 overflow-x-auto">
            {tabs.map((tab) => {
              const Icon = tab.icon
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center space-x-2 py-4 px-2 border-b-2 font-medium text-sm whitespace-nowrap transition-colors ${
                    activeTab === tab.id
                      ? 'border-blue-500 text-blue-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  <span>{tab.label}</span>
                </button>
              )
            })}
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <main className="flex-1">
        <motion.div
          key={activeTab}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.3 }}
        >
          {renderContent()}
        </motion.div>
      </main>

      <Footer />
    </div>
  )
}
