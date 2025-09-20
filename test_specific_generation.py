#!/usr/bin/env python3
"""
Test Specific Platform Generation
=================================
Test generation for a specific platform to validate improvements.
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

# Add backend/services to path
sys.path.insert(0, 'backend/services')

async def test_slack_generation():
    """Test Slack integration generation with improvements"""
    
    print("🚀 TESTING SLACK INTEGRATION GENERATION")
    print("=" * 50)
    
    try:
        # Import components directly (avoid relative imports)
        import sys
        import os
        sys.path.append(os.path.join(os.getcwd(), 'backend', 'services'))
        
        from improved_claude_extractor import ImprovedClaudeExtractor
        
        # Test endpoint extraction first
        print("1️⃣ Testing endpoint extraction...")
        extractor = ImprovedClaudeExtractor()
        
        extraction_result = extractor.extract_comprehensive_endpoints("Slack")
        
        if extraction_result['success']:
            endpoints_found = len(extraction_result['endpoints'])
            print(f"✅ Found {endpoints_found} Slack endpoints")
            
            # Show categories
            categories = {}
            for ep in extraction_result['endpoints']:
                cat = ep.get('category', 'other')
                if cat not in categories:
                    categories[cat] = 0
                categories[cat] += 1
            
            print(f"📊 Categories found:")
            for cat, count in sorted(categories.items()):
                print(f"   {cat}: {count} endpoints")
            
            # Test if we found a good variety (should be 20+ for Slack)
            if endpoints_found >= 20:
                print(f"✅ Slack endpoint discovery: EXCELLENT ({endpoints_found} endpoints)")
            elif endpoints_found >= 10:
                print(f"⚠️ Slack endpoint discovery: GOOD ({endpoints_found} endpoints)")
            else:
                print(f"❌ Slack endpoint discovery: POOR ({endpoints_found} endpoints)")
            
            return extraction_result
        else:
            print(f"❌ Extraction failed: {extraction_result.get('error')}")
            return None
    
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return None

async def test_razorpay_generation():
    """Test Razorpay generation with correct authentication"""
    
    print("\n🚀 TESTING RAZORPAY INTEGRATION GENERATION")
    print("=" * 50)
    
    try:
        from platform_auth_detector import PlatformAuthDetector
        
        # Test authentication detection
        print("1️⃣ Testing authentication detection...")
        auth_detector = PlatformAuthDetector()
        
        auth_pattern = auth_detector.detect_authentication("Razorpay")
        auth_code = auth_detector.generate_auth_code("Razorpay")
        
        print(f"✅ Auth type detected: {auth_pattern.get('type')}")
        print(f"✅ Auth format: {auth_pattern.get('format')}")
        
        # Check if Basic Auth is correctly detected
        if auth_pattern.get('type') == 'basic':
            print(f"✅ Razorpay authentication: CORRECT (Basic Auth)")
        else:
            print(f"❌ Razorpay authentication: WRONG (should be Basic Auth)")
        
        # Check if the generated code has base64 import
        if 'base64' in auth_code:
            print(f"✅ Basic Auth implementation: CORRECT (includes base64)")
        else:
            print(f"❌ Basic Auth implementation: WRONG (missing base64)")
        
        return {
            'auth_type': auth_pattern.get('type'),
            'has_base64': 'base64' in auth_code,
            'auth_code_length': len(auth_code)
        }
        
    except Exception as e:
        print(f"❌ Razorpay test failed: {e}")
        import traceback
        traceback.print_exc()
        return None

async def main():
    """Run all tests"""
    
    print("🧪 TESTING IMPROVED INTEGRATION BUILDER")
    print("=" * 70)
    
    # Test Slack endpoint discovery
    slack_result = await test_slack_generation()
    
    # Test Razorpay authentication
    razorpay_result = await test_razorpay_generation()
    
    # Summary
    print(f"\n🎯 TEST SUMMARY")
    print("=" * 30)
    
    if slack_result:
        slack_endpoints = len(slack_result.get('endpoints', []))
        print(f"✅ Slack: {slack_endpoints} endpoints discovered")
    else:
        print(f"❌ Slack: Discovery failed")
    
    if razorpay_result:
        auth_correct = razorpay_result['auth_type'] == 'basic' and razorpay_result['has_base64']
        print(f"{'✅' if auth_correct else '❌'} Razorpay: {'Correct' if auth_correct else 'Incorrect'} authentication")
    else:
        print(f"❌ Razorpay: Auth detection failed")
    
    # Overall assessment
    tests_passed = 0
    if slack_result and len(slack_result.get('endpoints', [])) >= 20:
        tests_passed += 1
    if razorpay_result and razorpay_result['auth_type'] == 'basic' and razorpay_result['has_base64']:
        tests_passed += 1
    
    print(f"\n🏆 OVERALL: {tests_passed}/2 tests passed")
    if tests_passed == 2:
        print(f"🎉 SYSTEM STATUS: EXCELLENT - All improvements working!")
    elif tests_passed == 1:
        print(f"⚠️ SYSTEM STATUS: PARTIAL - Some improvements working")
    else:
        print(f"❌ SYSTEM STATUS: FAILED - Improvements need more work")

if __name__ == "__main__":
    asyncio.run(main())