import { create } from 'zustand';

const useIntegrationStore = create((set, get) => ({
  // Current step in the wizard
  currentStep: 1,
  
  // Platform data
  platformName: '',
  platformIcon: '',
  
  // Selected capabilities
  selectedCapabilities: [],
  
  // Analysis state
  isAnalyzing: false,
  analysisProgress: 0,
  
  // Generation state
  isGenerating: false,
  
  // Navigation
  setCurrentStep: (step) => set({ currentStep: step }),
  
  // Platform actions
  setPlatformName: (name) => set({ platformName: name }),
  setPlatformIcon: (icon) => set({ platformIcon: icon }),
  
  // Capability actions
  toggleCapability: (capabilityId) => {
    const { selectedCapabilities } = get();
    const newCapabilities = selectedCapabilities.includes(capabilityId)
      ? selectedCapabilities.filter(id => id !== capabilityId)
      : [...selectedCapabilities, capabilityId];
    set({ selectedCapabilities: newCapabilities });
  },
  
  // Analysis actions
  startAnalysis: () => set({ isAnalyzing: true, analysisProgress: 0 }),
  updateAnalysisProgress: (progress) => set({ analysisProgress: progress }),
  completeAnalysis: () => set({ isAnalyzing: false, analysisProgress: 100 }),
  
  // Generation actions
  startGeneration: () => set({ isGenerating: true }),
  completeGeneration: () => set({ isGenerating: false }),
  
  // Reset
  reset: () => set({
    currentStep: 1,
    platformName: '',
    platformIcon: '',
    selectedCapabilities: [],
    isAnalyzing: false,
    analysisProgress: 0,
    isGenerating: false,
  }),
}));

export default useIntegrationStore; 