'use client'

import { motion, useScroll, useTransform } from 'framer-motion'
import { Play, ArrowRight, Sparkles, Zap, Shield, Brain, Car, TrafficCone } from 'lucide-react'
import { useRef } from 'react'

export default function Hero() {
  const containerRef = useRef<HTMLDivElement>(null)
  const { scrollYProgress } = useScroll({
    target: containerRef,
    offset: ["start start", "end start"]
  })

  const y = useTransform(scrollYProgress, [0, 1], ["0%", "50%"])
  const opacity = useTransform(scrollYProgress, [0, 0.5], [1, 0])

  return (
    <section ref={containerRef} className="relative overflow-hidden py-20 lg:py-32 min-h-screen flex items-center">
      {/* 3D Background Elements */}
      <div className="absolute inset-0 bg-gradient-to-br from-blue-50 via-white to-green-50" />
      
      {/* 3D Animated Background Pattern */}
      <motion.div 
        className="absolute inset-0 opacity-30"
        style={{ y }}
        animate={{ 
          backgroundPosition: ["0% 0%", "100% 100%"],
        }}
        transition={{ 
          duration: 20, 
          repeat: Infinity, 
          repeatType: "reverse" 
        }}
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%239C92AC' fill-opacity='0.1'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
          backgroundSize: "60px 60px"
        }}
      />

      {/* 3D Floating Geometric Shapes */}
      <motion.div
        className="absolute top-20 left-10 w-32 h-32 bg-gradient-to-br from-blue-400 to-blue-600 rounded-3xl opacity-20"
        animate={{ 
          rotateY: [0, 360],
          rotateX: [0, 180],
          y: [0, -30, 0],
          scale: [1, 1.1, 1]
        }}
        transition={{ 
          duration: 8, 
          repeat: Infinity,
          ease: "easeInOut"
        }}
        style={{ 
          transformStyle: "preserve-3d",
          perspective: "1000px"
        }}
      />
      
      <motion.div
        className="absolute top-40 right-20 w-24 h-24 bg-gradient-to-br from-green-400 to-green-600 rounded-full opacity-20"
        animate={{ 
          rotateZ: [0, 360],
          x: [0, 20, 0],
          y: [0, -20, 0],
          scale: [1, 1.2, 1]
        }}
        transition={{ 
          duration: 6, 
          repeat: Infinity,
          ease: "easeInOut",
          delay: 1
        }}
        style={{ 
          transformStyle: "preserve-3d"
        }}
      />
      
      <motion.div
        className="absolute bottom-20 left-1/4 w-20 h-20 bg-gradient-to-br from-purple-400 to-purple-600 rounded-2xl opacity-20"
        animate={{ 
          rotateX: [0, 360],
          rotateY: [0, 180],
          y: [0, -25, 0],
          scale: [1, 1.15, 1]
        }}
        transition={{ 
          duration: 10, 
          repeat: Infinity,
          ease: "easeInOut",
          delay: 2
        }}
        style={{ 
          transformStyle: "preserve-3d"
        }}
      />

      {/* 3D Traffic Icons */}
      <motion.div
        className="absolute top-1/4 right-1/4"
        animate={{ 
          rotateY: [0, 360],
          y: [0, -15, 0]
        }}
        transition={{ 
          duration: 12, 
          repeat: Infinity,
          ease: "linear"
        }}
        style={{ 
          transformStyle: "preserve-3d"
        }}
      >
        <div className="w-16 h-16 bg-gradient-to-br from-orange-400 to-red-500 rounded-full flex items-center justify-center shadow-2xl">
          <TrafficCone className="w-8 h-8 text-white" />
        </div>
      </motion.div>

      <motion.div
        className="absolute bottom-1/3 right-1/3"
        animate={{ 
          rotateX: [0, 360],
          x: [0, 20, 0]
        }}
        transition={{ 
          duration: 8, 
          repeat: Infinity,
          ease: "easeInOut",
          delay: 1.5
        }}
        style={{ 
          transformStyle: "preserve-3d"
        }}
      >
        <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-blue-600 rounded-full flex items-center justify-center shadow-2xl">
          <Car className="w-6 h-6 text-white" />
        </div>
      </motion.div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 z-10">
        <div className="text-center">
          {/* 3D Main Heading */}
          <motion.div
            initial={{ opacity: 0, y: 50, rotateX: -15 }}
            animate={{ opacity: 1, y: 0, rotateX: 0 }}
            transition={{ duration: 1, ease: "easeOut" }}
            style={{ 
              transformStyle: "preserve-3d",
              perspective: "1000px"
            }}
          >
            <motion.h1 
              className="text-5xl lg:text-7xl font-bold text-gray-900 mb-6"
              animate={{ 
                textShadow: [
                  "0 0 0px rgba(59, 130, 246, 0)",
                  "0 0 20px rgba(59, 130, 246, 0.3)",
                  "0 0 0px rgba(59, 130, 246, 0)"
                ]
              }}
              transition={{ 
                duration: 3, 
                repeat: Infinity,
                ease: "easeInOut"
              }}
            >
              AI-Powered
              <motion.span 
                className="block text-gradient"
                animate={{ 
                  scale: [1, 1.05, 1],
                  rotateY: [0, 5, 0]
                }}
                transition={{ 
                  duration: 4, 
                  repeat: Infinity,
                  ease: "easeInOut"
                }}
                style={{ 
                  transformStyle: "preserve-3d"
                }}
              >
                Traffic Management
              </motion.span>
            </motion.h1>
            
            <motion.p 
              className="text-xl lg:text-2xl text-gray-600 mb-8 max-w-3xl mx-auto"
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 0.3 }}
            >
              Revolutionizing urban mobility with cutting-edge AI technologies for 
              intelligent traffic control and optimization.
            </motion.p>
          </motion.div>

          {/* 3D Action Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.5 }}
            className="flex flex-col sm:flex-row gap-6 justify-center items-center mb-16"
          >
            <motion.button
              whileHover={{ 
                scale: 1.05, 
                rotateY: 5,
                boxShadow: "0 20px 40px rgba(59, 130, 246, 0.3)"
              }}
              whileTap={{ scale: 0.95 }}
              className="btn-primary text-lg px-8 py-4 flex items-center space-x-2 relative overflow-hidden"
              style={{ 
                transformStyle: "preserve-3d"
              }}
            >
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-blue-600 to-blue-700 opacity-0"
                whileHover={{ opacity: 1 }}
                transition={{ duration: 0.3 }}
              />
              <Play className="w-5 h-5 relative z-10" />
              <span className="relative z-10">Watch Demo</span>
            </motion.button>
            
            <motion.button
              whileHover={{ 
                scale: 1.05, 
                rotateY: -5,
                boxShadow: "0 20px 40px rgba(107, 114, 128, 0.3)"
              }}
              whileTap={{ scale: 0.95 }}
              className="btn-secondary text-lg px-8 py-4 flex items-center space-x-2 relative overflow-hidden"
              style={{ 
                transformStyle: "preserve-3d"
              }}
            >
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-gray-100 to-gray-200 opacity-0"
                whileHover={{ opacity: 1 }}
                transition={{ duration: 0.3 }}
              />
              <span className="relative z-10">Learn More</span>
              <ArrowRight className="w-5 h-5 relative z-10" />
            </motion.button>
          </motion.div>

          {/* 3D Feature Cards */}
          <motion.div
            initial={{ opacity: 0, y: 50 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.7 }}
            className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto"
          >
            <FeatureCard3D
              icon={Brain}
              title="94.2% Accuracy"
              description="LSTM neural networks for precise traffic prediction"
              gradient="from-blue-500 to-blue-600"
              delay={0}
            />

            <FeatureCard3D
              icon={Zap}
              title="45 FPS Processing"
              description="Real-time vehicle detection with YOLOv8"
              gradient="from-green-500 to-green-600"
              delay={0.2}
            />

            <FeatureCard3D
              icon={Shield}
              title="23% Improvement"
              description="PPO reinforcement learning for signal optimization"
              gradient="from-purple-500 to-purple-600"
              delay={0.4}
            />
          </motion.div>
        </div>
      </div>

      {/* 3D Particle System */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        {[...Array(20)].map((_, i) => (
          <motion.div
            key={i}
            className="absolute w-2 h-2 bg-blue-400 rounded-full opacity-30"
            style={{
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
            }}
            animate={{
              y: [0, -100, 0],
              x: [0, Math.random() * 50 - 25, 0],
              opacity: [0, 1, 0],
              scale: [0, 1, 0]
            }}
            transition={{
              duration: Math.random() * 3 + 2,
              repeat: Infinity,
              delay: Math.random() * 2,
              ease: "easeInOut"
            }}
          />
        ))}
      </div>
    </section>
  )
}

interface FeatureCard3DProps {
  icon: React.ElementType
  title: string
  description: string
  gradient: string
  delay: number
}

function FeatureCard3D({ icon: Icon, title, description, gradient, delay }: FeatureCard3DProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 50, rotateX: -15 }}
      animate={{ opacity: 1, y: 0, rotateX: 0 }}
      transition={{ duration: 0.8, delay: 0.8 + delay }}
      whileHover={{ 
        scale: 1.05, 
        rotateY: 5,
        rotateX: 5,
        z: 50
      }}
      className="feature-card text-center relative overflow-hidden"
      style={{ 
        transformStyle: "preserve-3d",
        perspective: "1000px"
      }}
    >
      <motion.div
        className="absolute inset-0 bg-gradient-to-br from-white to-gray-50 opacity-0"
        whileHover={{ opacity: 1 }}
        transition={{ duration: 0.3 }}
      />
      
      <motion.div
        className={`w-20 h-20 bg-gradient-to-br ${gradient} rounded-3xl flex items-center justify-center mx-auto mb-6 shadow-2xl`}
        animate={{ 
          rotateY: [0, 360],
          scale: [1, 1.1, 1]
        }}
        transition={{ 
          duration: 6, 
          repeat: Infinity,
          ease: "easeInOut",
          delay: delay
        }}
        style={{ 
          transformStyle: "preserve-3d"
        }}
      >
        <Icon className="w-10 h-10 text-white" />
      </motion.div>
      
      <h3 className="text-2xl font-bold text-gray-900 mb-3 relative z-10">
        {title}
      </h3>
      <p className="text-gray-600 relative z-10">
        {description}
      </p>
      
      {/* 3D Glow Effect */}
      <motion.div
        className={`absolute inset-0 bg-gradient-to-br ${gradient} opacity-0 rounded-xl`}
        whileHover={{ opacity: 0.1 }}
        transition={{ duration: 0.3 }}
        style={{
          filter: "blur(20px)",
          transform: "translateZ(-10px)"
        }}
      />
    </motion.div>
  )
}
