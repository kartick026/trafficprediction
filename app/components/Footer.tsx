'use client'

import { motion } from 'framer-motion'
import { Brain, Github, Linkedin, Mail, ExternalLink } from 'lucide-react'

export default function Footer() {
  const currentYear = new Date().getFullYear()

  const quickLinks = [
    { name: 'Features', href: '#features' },
    { name: 'Vehicle Detection', href: '#detection' },
    { name: 'Traffic Simulation', href: '#simulation' },
    { name: 'System Overview', href: '#overview' }
  ]

  const technologies = [
    'TensorFlow',
    'PyTorch',
    'YOLOv8',
    'Stable-Baselines3',
    'SUMO',
    'React',
    'Next.js',
    'Tailwind CSS'
  ]

  const socialLinks = [
    { name: 'GitHub', icon: Github, href: 'https://github.com' },
    { name: 'LinkedIn', icon: Linkedin, href: 'https://linkedin.com' },
    { name: 'Email', icon: Mail, href: 'mailto:contact@example.com' }
  ]

  return (
    <footer className="bg-gray-900 text-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        {/* Main Footer Content */}
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-8 mb-12">
          {/* Brand Section */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            viewport={{ once: true }}
            className="lg:col-span-1"
          >
            <div className="flex items-center space-x-3 mb-6">
              <div className="w-12 h-12 bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl flex items-center justify-center">
                <Brain className="w-7 h-7 text-white" />
              </div>
              <div>
                <h3 className="text-2xl font-bold">AI Traffic Management</h3>
                <p className="text-gray-400 text-sm">Smart City Solutions</p>
              </div>
            </div>
            
            <p className="text-gray-400 mb-6 leading-relaxed">
              Advanced AI technologies for intelligent traffic control and optimization. 
              Revolutionizing urban mobility with machine learning and computer vision.
            </p>
            
            <div className="flex space-x-4">
              {socialLinks.map((social) => {
                const Icon = social.icon
                return (
                  <a
                    key={social.name}
                    href={social.href}
                    className="w-10 h-10 bg-gray-800 rounded-lg flex items-center justify-center hover:bg-primary-600 transition-colors"
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    <Icon className="w-5 h-5" />
                  </a>
                )
              })}
            </div>
          </motion.div>

          {/* Quick Links */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            viewport={{ once: true }}
          >
            <h4 className="text-lg font-semibold mb-6">Quick Links</h4>
            <ul className="space-y-3">
              {quickLinks.map((link) => (
                <li key={link.name}>
                  <a
                    href={link.href}
                    className="text-gray-400 hover:text-white transition-colors flex items-center space-x-2"
                  >
                    <span>{link.name}</span>
                    <ExternalLink className="w-4 h-4" />
                  </a>
                </li>
              ))}
            </ul>
          </motion.div>

          {/* Technologies */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            viewport={{ once: true }}
          >
            <h4 className="text-lg font-semibold mb-6">Technologies</h4>
            <div className="grid grid-cols-2 gap-2">
              {technologies.map((tech) => (
                <span
                  key={tech}
                  className="text-gray-400 text-sm bg-gray-800 px-3 py-2 rounded-lg text-center"
                >
                  {tech}
                </span>
              ))}
            </div>
          </motion.div>

          {/* Contact Info */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.3 }}
            viewport={{ once: true }}
          >
            <h4 className="text-lg font-semibold mb-6">Contact</h4>
            <div className="space-y-4">
              <div className="flex items-center space-x-3">
                <Mail className="w-5 h-5 text-primary-500" />
                <span className="text-gray-400">contact@aitraffic.com</span>
              </div>
              <div className="text-gray-400">
                <p>AI Traffic Management Team</p>
                <p>Smart City Solutions</p>
                <p>India</p>
              </div>
            </div>
          </motion.div>
        </div>

        {/* Performance Stats */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.4 }}
          viewport={{ once: true }}
          className="bg-gradient-to-r from-primary-600 to-accent-600 rounded-2xl p-8 mb-8"
        >
          <div className="text-center mb-6">
            <h3 className="text-2xl font-bold mb-2">System Performance</h3>
            <p className="text-primary-100">Real-world results from our AI traffic management system</p>
          </div>
          
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">94.2%</div>
              <div className="text-sm text-primary-100">LSTM Accuracy</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">87.3%</div>
              <div className="text-sm text-primary-100">YOLO mAP</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">23%</div>
              <div className="text-sm text-primary-100">Improvement</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold mb-1">45 FPS</div>
              <div className="text-sm text-primary-100">Processing Speed</div>
            </div>
          </div>
        </motion.div>

        {/* Bottom Bar */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.5 }}
          viewport={{ once: true }}
          className="border-t border-gray-800 pt-8"
        >
          <div className="flex flex-col lg:flex-row justify-between items-center space-y-4 lg:space-y-0">
            <div className="text-gray-400 text-sm">
              © {currentYear} AI Traffic Management System. All rights reserved.
            </div>
            
            <div className="flex space-x-6 text-sm">
              <a href="#" className="text-gray-400 hover:text-white transition-colors">
                Privacy Policy
              </a>
              <a href="#" className="text-gray-400 hover:text-white transition-colors">
                Terms of Service
              </a>
              <a href="#" className="text-gray-400 hover:text-white transition-colors">
                Documentation
              </a>
            </div>
          </div>
        </motion.div>
      </div>
    </footer>
  )
}
