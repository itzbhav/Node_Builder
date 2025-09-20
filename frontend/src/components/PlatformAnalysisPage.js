import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';

const PlatformAnalysisPage = () => {
  const navigate = useNavigate();
  const [platformName, setPlatformName] = useState('Stack');
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const handleAnalyzePlatform = async () => {
    if (!platformName.trim() || platformName === 'Stack') return;
    setIsAnalyzing(true);
    
    setTimeout(() => {
      setIsAnalyzing(false);
      navigate('/processing', {
        state: {
          platformName,
          platformIcon: '🔧'
        }
      });
    }, 2000);
  };

  const platformIcons = [
    { icon: '/icons/slack.svg', name: 'Slack' },
    { icon: '/icons/gmail.svg', name: 'Gmail' },
    { icon: '/icons/calendar.svg', name: 'Calendar' },
    { icon: '/icons/notion.svg', name: 'Notion' },
    { icon: '/icons/drive.svg', name: 'Drive' },
    { icon: '/icons/docs.svg', name: 'Docs' },
    { icon: '/icons/sheets.svg', name: 'Sheets' },
    { icon: '/icons/meet.svg', name: 'Meet' },
    { icon: '/icons/slack.svg', name: 'Slack' },
    { icon: '/icons/gmail.svg', name: 'Gmail' },
    { icon: '/icons/calendar.svg', name: 'Calendar' },
    { icon: '/icons/notion.svg', name: 'Notion' },
    { icon: '/icons/drive.svg', name: 'Drive' },
    { icon: '/icons/docs.svg', name: 'Docs' },
    { icon: '/icons/sheets.svg', name: 'Sheets' },
    { icon: '/icons/meet.svg', name: 'Meet' },
    { icon: '/icons/slack.svg', name: 'Slack' },
    { icon: '/icons/gmail.svg', name: 'Gmail' },
    { icon: '/icons/calendar.svg', name: 'Calendar' },
    { icon: '/icons/notion.svg', name: 'Notion' },
    { icon: '/icons/drive.svg', name: 'Drive' },
    { icon: '/icons/docs.svg', name: 'Docs' },
    { icon: '/icons/sheets.svg', name: 'Sheets' },
    { icon: '/icons/meet.svg', name: 'Meet' }
  ];

  return (
    <div className="min-h-screen bg-black text-white font-sans p-6">
      {/* Header */}
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-xl font-semibold text-white">RF NOTES</h1>
        <button className="text-purple-400 hover:text-purple-300 transition-colors">Help</button>
      </div>

      <div className="max-w-4xl mx-auto">
        {/* Main Title */}
        <motion.h2 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-4xl font-bold text-purple-400 text-center mb-12"
        >
          Platform Analysis
        </motion.h2>

        {/* Input Section */}
        <div className="mb-12">
          <label className="block text-white font-medium mb-4 text-lg">Platform Name</label>
          <div className="relative max-w-md mx-auto">
            <input
              type="text"
              value={platformName}
              onChange={(e) => setPlatformName(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleAnalyzePlatform()}
              className="w-full px-6 py-4 bg-gray-900 border border-gray-700 rounded-xl text-white text-lg focus:outline-none focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition-all duration-300"
              placeholder="Enter platform name"
            />
          </div>
        </div>

        {/* Status Message */}
        <motion.div 
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="text-center mb-8"
        >
          <p className="text-white text-lg">
            {isAnalyzing ? 'Analyzing Platform...' : 'Ready to analyze'}
          </p>
        </motion.div>

        {/* Icon Carousel Section */}
        <div className="mb-12">
          <h3 className="text-purple-400 text-center text-xl font-semibold mb-6">Icon Carousel</h3>
          
          <div className="bg-gray-900 p-8 rounded-2xl border border-gray-700">
            <div className="grid grid-cols-8 gap-4">
              {platformIcons.map((platform, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, scale: 0.8 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: index * 0.05 }}
                  className="flex items-center justify-center p-3 bg-gray-800 rounded-lg hover:bg-gray-700 hover:shadow-[0_0_15px_rgba(142,68,243,0.4)] transition-all duration-300 cursor-pointer group"
                >
                  <div className="w-8 h-8 flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
                    <img 
                      src={platform.icon} 
                      alt={platform.name}
                      className="w-6 h-6 object-contain"
                    />
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </div>

        {/* Bottom Status */}
        <div className="text-center">
          <p className="text-white text-lg">
            Analyzing Platform
          </p>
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

export default PlatformAnalysisPage; 