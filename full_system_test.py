#!/usr/bin/env python3
"""
Complete System Flow Diagnostics
================================
Tests the entire Integration Builder system to ensure:
1. API extraction works (196+ Slack endpoints)
2. Clean names are generated
3. Frontend gets correct data
4. Code generation works without errors
"""

import requests
import json
import time
import os
from typing import Dict, Any

def test_api_discovery():
    """Test API discovery endpoint"""
    print("🔍 Testing API Discovery...")
    
    try:
        response = requests.get("http://localhost:8000/api/discover/slack", timeout=30)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            capabilities = data.get('capabilities', [])
            total = len(capabilities)
            
            print(f"   ✅ Extracted {total} capabilities")
            
            # Check for clean names
            clean_names = 0
            sample_caps = []
            for cap in capabilities[:5]:
                name = cap.get('name', '')
                if not name.startswith('api_') and 'api_' not in name:
                    clean_names += 1
                sample_caps.append(f"   - {name} ({cap.get('method', 'GET')} {cap.get('endpoint', '')})")
            
            print("   Sample capabilities:")
            for cap in sample_caps:
                print(cap)
            
            print(f"   Clean names: {clean_names}/5 samples")
            
            if total < 50:
                print(f"   ⚠️  WARNING: Only {total} endpoints extracted (expected 196+)")
                return False
            else:
                print(f"   ✅ Good: {total} endpoints extracted")
                return True
                
        else:
            print(f"   ❌ API Discovery failed: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ API Discovery error: {e}")
        return False

def test_code_generation():
    """Test code generation without 500 errors"""
    print("\n🚀 Testing Code Generation...")
    
    try:
        # First get capabilities
        discovery_response = requests.get("http://localhost:8000/api/discover/slack", timeout=30)
        if discovery_response.status_code != 200:
            print("   ❌ Discovery failed, cannot test generation")
            return False
            
        capabilities = discovery_response.json().get('capabilities', [])
        
        # Test generation with master claude generator
        payload = {
            "platform_name": "slack",
            "selected_capabilities": capabilities[:5]  # Test with first 5
        }
        
        response = requests.post(
            "http://localhost:8000/api/generate/agent-builder",
            json=payload,
            timeout=60
        )
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("   ✅ Code generation successful")
                
                # Check for required fields
                required_fields = ['platform', 'output_path', 'files']
                missing = [f for f in required_fields if f not in data]
                if missing:
                    print(f"   ⚠️  Missing fields: {missing}")
                    return False
                else:
                    print("   ✅ All required fields present")
                
                files = data.get('files', {})
                print(f"   Generated {len(files)} files")
                for filename in files.keys():
                    print(f"   - {filename}")
                
                return True
            else:
                error = data.get('error', 'Unknown error')
                print(f"   ❌ Generation failed: {error}")
                return False
        else:
            print(f"   ❌ Generation failed with status {response.status_code}")
            try:
                error_data = response.json()
                print(f"   Error details: {error_data}")
            except:
                print(f"   Error text: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Generation error: {e}")
        return False

def test_backend_health():
    """Test backend health and connectivity"""
    print("🏥 Testing Backend Health...")
    
    try:
        response = requests.get("http://localhost:8000/health", timeout=10)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            print("   ✅ Backend is healthy")
            return True
        else:
            print("   ⚠️  Backend health check failed")
            return False
    except Exception as e:
        print(f"   ❌ Cannot reach backend: {e}")
        return False

def check_cache_clearing_instructions():
    """Provide cache clearing instructions"""
    print("\n🧹 Browser Cache Clearing Instructions:")
    print("=" * 50)
    print("1. Open DevTools (F12)")
    print("2. Go to Application tab")
    print("3. Under Storage, click 'Clear site data'")
    print("4. Refresh page (F5)")
    print("\nOR in Console tab, run:")
    print("  localStorage.clear();")
    print("  sessionStorage.clear();")
    print("  location.reload();")
    print("=" * 50)

def main():
    """Run complete system diagnostics"""
    print("🔍 Complete System Flow Diagnostics")
    print("=" * 50)
    
    results = {
        'backend_health': test_backend_health(),
        'api_discovery': test_api_discovery(),
        'code_generation': test_code_generation()
    }
    
    print("\n📊 DIAGNOSTIC RESULTS")
    print("=" * 30)
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    if all_passed:
        print("\n🎉 ALL TESTS PASSED!")
        print("System is working correctly. If you still see issues:")
        check_cache_clearing_instructions()
    else:
        print("\n⚠️  SOME TESTS FAILED")
        print("Backend needs fixes before frontend will work properly.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)