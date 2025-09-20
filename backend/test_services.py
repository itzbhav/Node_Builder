#!/usr/bin/env python3
"""
Test service initialization step by step
"""

def test_service_initialization():
    """Test each service initialization"""
    
    print("🔍 Testing Service Initialization")
    print("=" * 40)
    
    # Test 1: Import services
    print("\n1️⃣ Testing imports...")
    try:
        from services.ai_suggestions import AISuggestionService
        print("✅ AI Suggestions import successful")
    except Exception as e:
        print(f"❌ AI Suggestions import failed: {str(e)}")
        return False
    
    try:
        from services.api_discovery import UltraEffectiveAPIDiscovery
        print("✅ API Discovery import successful")
    except Exception as e:
        print(f"❌ API Discovery import failed: {str(e)}")
        return False
    
    try:
        from services.code_generator import EnhancedADKGenerator
        print("✅ Code Generator import successful")
    except Exception as e:
        print(f"❌ Code Generator import failed: {str(e)}")
        return False
    
    # Test 2: Initialize services
    print("\n2️⃣ Testing service initialization...")
    try:
        ai_service = AISuggestionService()
        print("✅ AI Suggestions initialization successful")
    except Exception as e:
        print(f"❌ AI Suggestions initialization failed: {str(e)}")
        return False
    
    try:
        api_discovery = UltraEffectiveAPIDiscovery()
        print("✅ API Discovery initialization successful")
    except Exception as e:
        print(f"❌ API Discovery initialization failed: {str(e)}")
        return False
    
    try:
        adk_generator = EnhancedADKGenerator()
        print("✅ Code Generator initialization successful")
    except Exception as e:
        print(f"❌ Code Generator initialization failed: {str(e)}")
        return False
    
    print("\n✅ All services initialized successfully!")
    return True

if __name__ == "__main__":
    test_service_initialization() 