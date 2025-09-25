'use client'

import { motion } from 'framer-motion'
import { 
  Upload, 
  Play, 
  Eye, 
  Car, 
  Target, 
  Zap, 
  CheckCircle,
  AlertCircle,
  FileVideo,
  Download
} from 'lucide-react'
import { useState, useRef } from 'react'

export default function VehicleDetection() {
  const [isProcessing, setIsProcessing] = useState(false)
  const [uploadedFile, setUploadedFile] = useState<File | null>(null)
  const [detectionResults, setDetectionResults] = useState<any>(null)
  const [dragActive, setDragActive] = useState(false)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true)
    } else if (e.type === 'dragleave') {
      setDragActive(false)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0])
    }
  }

  const handleFile = (file: File) => {
    if (file.type.startsWith('video/')) {
      setUploadedFile(file)
      setDetectionResults(null)
    } else {
      alert('Please upload a video file (MP4, MOV, AVI, MKV)')
    }
  }

  const handleFileInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0])
    }
  }

  const processVideo = async () => {
    if (!uploadedFile) return
    
    setIsProcessing(true)
    
    // Simulate processing
    await new Promise(resolve => setTimeout(resolve, 3000))
    
    // Mock results
    setDetectionResults({
      vehiclesDetected: Math.floor(Math.random() * 20) + 5,
      processingTime: '2.3s',
      confidence: 0.87,
      videoUrl: URL.createObjectURL(uploadedFile)
    })
    
    setIsProcessing(false)
  }

  const capabilities = [
    { label: 'Accuracy', value: '87.3%', icon: Target },
    { label: 'Speed', value: '45 FPS', icon: Zap },
    { label: 'Classes', value: '16', icon: Car },
    { label: 'Real-time', value: 'Yes', icon: Eye }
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
          🚗 Real-Time Vehicle Detection
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
          Upload a traffic video to see YOLOv8 identify vehicles in real-time with 
          bounding boxes and confidence scores.
        </p>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
        {/* Upload Section */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6 }}
          className="space-y-6"
        >
          <div className="bg-white rounded-2xl shadow-lg p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">
              Upload Traffic Video
            </h2>
            
            {/* File Upload Area */}
            <div
              className={`border-2 border-dashed rounded-xl p-8 text-center transition-colors ${
                dragActive
                  ? 'border-primary-500 bg-primary-50'
                  : 'border-gray-300 hover:border-primary-400'
              }`}
              onDragEnter={handleDrag}
              onDragLeave={handleDrag}
              onDragOver={handleDrag}
              onDrop={handleDrop}
            >
              <input
                ref={fileInputRef}
                type="file"
                accept="video/*"
                onChange={handleFileInput}
                className="hidden"
              />
              
              <div className="space-y-4">
                <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto">
                  <Upload className="w-8 h-8 text-primary-600" />
                </div>
                
                <div>
                  <p className="text-lg font-semibold text-gray-900 mb-2">
                    Drop your video here
                  </p>
                  <p className="text-gray-600 mb-4">
                    or click to browse files
                  </p>
                  <button
                    onClick={() => fileInputRef.current?.click()}
                    className="btn-primary"
                  >
                    Choose File
                  </button>
                </div>
                
                <p className="text-sm text-gray-500">
                  Supports MP4, MOV, AVI, MKV formats
                </p>
              </div>
            </div>

            {/* File Info */}
            {uploadedFile && (
              <motion.div
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                className="mt-6 p-4 bg-gray-50 rounded-lg"
              >
                <div className="flex items-center space-x-3">
                  <FileVideo className="w-5 h-5 text-primary-600" />
                  <div className="flex-1">
                    <p className="font-medium text-gray-900">{uploadedFile.name}</p>
                    <p className="text-sm text-gray-600">
                      {(uploadedFile.size / (1024 * 1024)).toFixed(2)} MB
                    </p>
                  </div>
                </div>
              </motion.div>
            )}

            {/* Process Button */}
            {uploadedFile && !detectionResults && (
              <motion.button
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                onClick={processVideo}
                disabled={isProcessing}
                className="w-full mt-6 btn-primary flex items-center justify-center space-x-2"
              >
                {isProcessing ? (
                  <>
                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                    <span>Processing...</span>
                  </>
                ) : (
                  <>
                    <Play className="w-5 h-5" />
                    <span>Process Video with AI</span>
                  </>
                )}
              </motion.button>
            )}
          </div>

          {/* Capabilities */}
          <div className="bg-white rounded-2xl shadow-lg p-8">
            <h3 className="text-xl font-bold text-gray-900 mb-6">
              Detection Capabilities
            </h3>
            <div className="grid grid-cols-2 gap-4">
              {capabilities.map((capability, index) => {
                const Icon = capability.icon
                return (
                  <div key={capability.label} className="text-center p-4 bg-gray-50 rounded-lg">
                    <Icon className="w-6 h-6 text-primary-600 mx-auto mb-2" />
                    <div className="text-2xl font-bold text-gray-900">{capability.value}</div>
                    <div className="text-sm text-gray-600">{capability.label}</div>
                  </div>
                )
              })}
            </div>
          </div>
        </motion.div>

        {/* Results Section */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6 }}
          className="space-y-6"
        >
          {detectionResults ? (
            <div className="bg-white rounded-2xl shadow-lg p-8">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">
                Detection Results
              </h2>
              
              {/* Video Player */}
              <div className="mb-6">
                <video
                  src={detectionResults.videoUrl}
                  controls
                  className="w-full rounded-lg shadow-md"
                >
                  Your browser does not support the video tag.
                </video>
              </div>

              {/* Results Stats */}
              <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="text-center p-4 bg-accent-50 rounded-lg">
                  <div className="text-3xl font-bold text-accent-600">
                    {detectionResults.vehiclesDetected}
                  </div>
                  <div className="text-sm text-gray-600">Vehicles Detected</div>
                </div>
                <div className="text-center p-4 bg-primary-50 rounded-lg">
                  <div className="text-3xl font-bold text-primary-600">
                    {detectionResults.confidence * 100}%
                  </div>
                  <div className="text-sm text-gray-600">Confidence</div>
                </div>
              </div>

              {/* Processing Info */}
              <div className="space-y-3">
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <span className="text-gray-600">Processing Time</span>
                  <span className="font-semibold">{detectionResults.processingTime}</span>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <span className="text-gray-600">Model Used</span>
                  <span className="font-semibold">YOLOv8n</span>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <span className="text-gray-600">Status</span>
                  <span className="flex items-center space-x-2 text-accent-600">
                    <CheckCircle className="w-4 h-4" />
                    <span>Completed</span>
                  </span>
                </div>
              </div>

              {/* Download Button */}
              <button className="w-full mt-6 btn-secondary flex items-center justify-center space-x-2">
                <Download className="w-5 h-5" />
                <span>Download Results</span>
              </button>
            </div>
          ) : (
            <div className="bg-white rounded-2xl shadow-lg p-8 text-center">
              <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <Eye className="w-8 h-8 text-gray-400" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                No Video Processed
              </h3>
              <p className="text-gray-600">
                Upload a video file to see AI vehicle detection in action
              </p>
            </div>
          )}

          {/* Technical Details */}
          <div className="bg-white rounded-2xl shadow-lg p-8">
            <h3 className="text-xl font-bold text-gray-900 mb-6">
              Technical Details
            </h3>
            <div className="space-y-4">
              <div className="flex justify-between items-center py-2 border-b border-gray-100">
                <span className="text-gray-600">Model Architecture</span>
                <span className="font-semibold">YOLOv8</span>
              </div>
              <div className="flex justify-between items-center py-2 border-b border-gray-100">
                <span className="text-gray-600">Dataset</span>
                <span className="font-semibold">BDD100K</span>
              </div>
              <div className="flex justify-between items-center py-2 border-b border-gray-100">
                <span className="text-gray-600">Classes</span>
                <span className="font-semibold">16 Vehicle Types</span>
              </div>
              <div className="flex justify-between items-center py-2 border-b border-gray-100">
                <span className="text-gray-600">Input Resolution</span>
                <span className="font-semibold">640x640</span>
              </div>
              <div className="flex justify-between items-center py-2">
                <span className="text-gray-600">Framework</span>
                <span className="font-semibold">Ultralytics</span>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  )
}
