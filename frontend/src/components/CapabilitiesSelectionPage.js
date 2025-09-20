import React, { useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';

const CapabilitiesSelectionPage = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);
  const platformName = location.state?.platformName || 'Slack';
  const platformIcon = location.state?.platformIcon || '🔧';

  const capabilities = [
    {
      id: 'send_message',
      title: 'Send Message',
      description: 'Send messages to various parts of the integration platform.',
      icon: '/icons/slack.svg'
    },
    {
      id: 'get_messages',
      title: 'Get Messages',
      description: 'Retrieve user\'s messages to ensure the integration',
      icon: '/icons/slack.svg'
    },
    {
      id: 'create_channel',
      title: 'Create Channel',
      description: 'Create a new channel within the integration platform.',
      icon: '/icons/slack.svg'
    },
    {
      id: 'get_channel',
      title: 'Get Channel',
      description: 'Fetch details of a specific channel in the integration platform',
      icon: '/icons/slack.svg'
    },
    {
      id: 'update_settings',
      title: 'Update Settings',
      description: 'Update settings of the integration platform',
      icon: '/icons/slack.svg'
    },
    {
      id: 'update_settings2',
      title: 'Update Settings',
      description: 'Update settings of the integration platform for',
      icon: '/icons/slack.svg'
    }
  ];

  const handleCapabilityToggle = (capabilityId) => {
    setSelectedCapabilities(prev => 
      prev.includes(capabilityId)
        ? prev.filter(id => id !== capabilityId)
        : [...prev, capabilityId]
    );
  };

  const handleBack = () => {
    navigate('/platform-analysis');
  };

  const handleNext = () => {
    navigate('/review-final', { 
      state: { 
        platformName,
        platformIcon,
        selectedCapabilities: capabilities.filter(cap => selectedCapabilities.includes(cap.id))
      }
    });
  };

  return (
    <div className="min-h-screen bg-black text-white font-sans p-6">
      {/* Step Indicator */}
      <div className="flex justify-center items-center mb-12">
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-gray-700 rounded-full flex items-center justify-center">
              <svg className="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </div>
            <span className="text-gray-400">Platform Analysis</span>
          </div>
          
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center">
              <svg className="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <span className="text-white font-semibold">Capability Selection</span>
          </div>
          
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-gray-700 rounded-full flex items-center justify-center">
              <svg className="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
              </svg>
            </div>
            <span className="text-gray-400">Authentication</span>
          </div>
        </div>
      </div>

      <div className="max-w-6xl mx-auto">
        {/* Capabilities Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
          {capabilities.map((capability, index) => (
            <motion.div
              key={capability.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              onClick={() => handleCapabilityToggle(capability.id)}
              className={`group relative bg-gray-900 border rounded-xl p-6 cursor-pointer transition-all duration-300 hover:scale-105 ${
                selectedCapabilities.includes(capability.id)
                  ? 'border-purple-500 shadow-[0_0_20px_rgba(142,68,243,0.4)]'
                  : 'border-gray-700 hover:border-purple-500/50'
              }`}
            >
              {/* Glowing border effect when selected */}
              {selectedCapabilities.includes(capability.id) && (
                <div className="absolute inset-0 bg-gradient-to-r from-purple-500/20 via-transparent to-pink-500/20 rounded-xl animate-pulse"></div>
              )}
              
              <div className="relative z-10 flex items-start gap-4">
                <div className="w-12 h-12 rounded-lg bg-gray-800 flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
                  <img 
                    src={capability.icon} 
                    alt={capability.title}
                    className="w-6 h-6 object-contain"
                  />
                </div>
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-white mb-2">
                    {capability.title}
                  </h3>
                  <p className="text-gray-300 text-sm leading-relaxed">
                    {capability.description}
                  </p>
                </div>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Navigation Buttons */}
        <div className="flex justify-between items-center">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={handleBack}
            className="px-8 py-3 text-purple-400 hover:text-purple-300 transition-colors font-semibold"
          >
            Back
          </motion.button>
          
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={handleNext}
            disabled={selectedCapabilities.length === 0}
            className="px-8 py-3 bg-purple-600 text-white font-semibold rounded-lg hover:bg-purple-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Next
          </motion.button>
        </div>
      </div>

      {/* Background Effects */}
      <div className="fixed inset-0 pointer-events-none">
        <div className="absolute top-1/4 left-1/4 w-64 h-64 bg-purple-500/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-pink-500/10 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>
    </div>
  );
};

export default CapabilitiesSelectionPage; 