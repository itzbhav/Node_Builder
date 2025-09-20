import React from 'react';
import { motion } from 'framer-motion';
import { FileText } from 'lucide-react';

const LandingPage = () => {
  const handleStartBuilding = () => {
    console.log('Start Building clicked');
    // Navigation logic will be added later
  };

  return (
    <div className="min-h-screen bg-background text-text-primary font-sans relative overflow-hidden">
      {/* Cyber Grid Background */}
      <div className="absolute inset-0 bg-cyber-grid bg-grid opacity-20"></div>
      
      {/* Floating Orbs */}
      <motion.div
        className="absolute top-20 left-20 w-4 h-4 bg-accent-primary rounded-full opacity-30"
        animate={{ y: [-10, 10, -10] }}
        transition={{ duration: 4, repeat: Infinity }}
      />
      <motion.div
        className="absolute top-40 right-32 w-6 h-6 bg-accent-secondary rounded-full opacity-20"
        animate={{ y: [10, -10, 10] }}
        transition={{ duration: 6, repeat: Infinity }}
      />
      <motion.div
        className="absolute bottom-32 left-1/3 w-3 h-3 bg-accent-tertiary rounded-full opacity-40"
        animate={{ y: [-5, 15, -5] }}
        transition={{ duration: 5, repeat: Infinity }}
      />

      {/* Header */}
      <motion.header 
        className="flex justify-between items-center p-8"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <div className="text-text-primary text-xl font-semibold">
          Integration Builder
        </div>
        <div className="flex items-center space-x-2 text-text-secondary hover:text-text-primary transition-colors cursor-pointer">
          <FileText className="w-4 h-4" />
          <span>Docs</span>
        </div>
      </motion.header>

      {/* Main Content */}
      <div className="flex items-center justify-center min-h-[calc(100vh-200px)] px-8">
        <div className="text-center max-w-4xl">
          {/* Main Heading */}
          <motion.h1 
            className="text-6xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-accent-primary via-accent-secondary to-accent-tertiary bg-clip-text text-transparent"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
          >
            Build AI-powered integrations in minutes
          </motion.h1>

          {/* Subtitle */}
          <motion.p 
            className="text-xl md:text-2xl text-text-secondary mb-12 max-w-2xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
          >
            Create agents for platforms with only one line.
          </motion.p>

          {/* CTA Button */}
          <motion.button
            onClick={handleStartBuilding}
            className="relative px-12 py-4 bg-gradient-to-r from-accent-primary to-accent-secondary text-white font-semibold text-lg rounded-lg shadow-neon-purple hover:shadow-neon-purple/80 transition-all duration-300 transform hover:scale-105"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.6 }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            <span className="relative z-10">Start Building</span>
            <div className="absolute inset-0 bg-gradient-to-r from-accent-primary to-accent-secondary rounded-lg opacity-0 hover:opacity-20 transition-opacity duration-300"></div>
          </motion.button>

          {/* Feature Pills */}
          <motion.div 
            className="flex flex-wrap justify-center gap-4 mt-12"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, delay: 0.8 }}
          >
            <div className="px-4 py-2 bg-surface-glass backdrop-blur-xl border border-border-glow rounded-full text-text-secondary text-sm">
              AI-Powered
            </div>
            <div className="px-4 py-2 bg-surface-glass backdrop-blur-xl border border-border-glow rounded-full text-text-secondary text-sm">
              No-Code
            </div>
            <div className="px-4 py-2 bg-surface-glass backdrop-blur-xl border border-border-glow rounded-full text-text-secondary text-sm">
              Enterprise Ready
            </div>
          </motion.div>
        </div>
      </div>

      {/* Bottom Glow */}
      <div className="absolute bottom-0 left-0 right-0 h-32 bg-gradient-to-t from-background to-transparent"></div>
    </div>
  );
};

export default LandingPage; 