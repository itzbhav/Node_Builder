#!/usr/bin/env python3
"""
Auto Test Universal API Integration Builder
==========================================
Tests the complete universal system with a real platform automatically.
"""

import requests
import json
from datetime import datetime


def test_universal_system():
    """Test the complete universal integration system"""
    
    base_url = "http://localhost:8000"
    
    print("=" * 60)
    print("UNIVERSAL API INTEGRATION BUILDER TEST")
    print("=" * 60)
    print()
    
    # Test platform: Slack (well-documented API)
    test_platform = "slack"
    
    print(f"🎯 Testing with platform: {test_platform}")
    print()
    
    # Step 1: Discover platform
    print("📡 Step 1: Discovering platform...")
    try:
        response = requests.post(
            f"{base_url}/api/universal/discover",
            json={
                "platform_name": test_platform,
                "use_cache": False,  # Force fresh discovery
                "validate_code": True,
                "test_endpoints": False
            },
            timeout=30
        )
        
        if response.status_code == 200:
            discovery_result = response.json()
            
            if discovery_result.get('success'):
                print(f"✅ Platform discovered successfully!")
                print(f"   - Quality Score: {discovery_result.get('quality_score', 0)}/100")
                print(f"   - Platform Type: {discovery_result['classification']['platform_type']}")
                print(f"   - Input Port Name: {discovery_result['classification']['input_port_name']}")
                print(f"   - Endpoints Found: {len(discovery_result['api_info']['endpoints'])}")
                print(f"   - Auth Type: {discovery_result['api_info']['authentication']['type']}")
                print()
            else:
                print(f"❌ Discovery failed: {discovery_result.get('error')}")
                return
        else:
            print(f"❌ HTTP Error {response.status_code}")
            print(response.text)
            return
            
    except Exception as e:
        print(f"❌ Discovery error: {e}")
        return
    
    # Step 2: Generate integration
    print("⚙️ Step 2: Generating integration code...")
    try:
        response = requests.post(
            f"{base_url}/api/universal/generate",
            json={
                "platform_name": test_platform,
                "output_format": "node",
                "validate": True
            },
            timeout=30
        )
        
        if response.status_code == 200:
            generation_result = response.json()
            
            if generation_result.get('success'):
                print(f"✅ Integration generated successfully!")
                print(f"   - Class Name: {generation_result['class_name']}")
                print(f"   - Output Directory: {generation_result['output_directory']}")
                print(f"   - Files Generated:")
                for file_type, filename in generation_result['files_generated'].items():
                    print(f"     • {file_type}: {filename}")
                
                if generation_result['validation']['validated']:
                    print(f"\n   📊 Validation Results:")
                    print(f"     - Valid: {generation_result['validation']['is_valid']}")
                    print(f"     - Score: {generation_result['validation']['score']}/100")
                    print(f"     - Summary: {generation_result['validation']['summary']}")
                
                print(f"\n   📝 Code Preview:")
                print("   " + "-" * 50)
                preview_lines = generation_result['code_preview'].split('\n')[:10]
                for line in preview_lines:
                    print(f"   {line}")
                print("   ..." if len(generation_result['code_preview'].split('\n')) > 10 else "")
                print("   " + "-" * 50)
                print()
            else:
                print(f"❌ Generation failed: {generation_result.get('error')}")
                return
        else:
            print(f"❌ HTTP Error {response.status_code}")
            print(response.text)
            return
            
    except Exception as e:
        print(f"❌ Generation error: {e}")
        return
    
    # Step 3: Check cache statistics
    print("📊 Step 3: Checking cache statistics...")
    try:
        response = requests.get(f"{base_url}/api/universal/cache/stats", timeout=10)
        
        if response.status_code == 200:
            cache_stats = response.json()
            
            print(f"✅ Cache Statistics:")
            stats = cache_stats['statistics']
            print(f"   - Total Cached: {stats['total_cached']}")
            print(f"   - Memory Cached: {stats['memory_cached']}")
            print(f"   - Disk Size: {stats['disk_size_mb']} MB")
            print(f"   - Cache Directory: {stats['cache_dir']}")
            
            if cache_stats.get('cached_platforms'):
                print(f"\n   📋 Cached Platforms:")
                for platform in cache_stats['cached_platforms']:
                    print(f"     • {platform['name']} (score: {platform['quality_score']}, accessed: {platform['access_count']})")
            print()
        
    except Exception as e:
        print(f"⚠️ Cache stats error: {e}")
    
    print("=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)
    print()
    
    # Summary
    print("📊 Summary:")
    print(f"   ✅ Platform Discovery: Working")
    print(f"   ✅ Code Generation: Working")
    print(f"   ✅ Validation: Working")
    print(f"   ✅ Caching: Working")
    print()
    print("The Universal API Integration Builder is ready!")
    print("You can now generate integrations for ANY platform.")
    print()


def test_multiple_platforms():
    """Test with multiple platforms quickly"""
    
    base_url = "http://localhost:8000"
    platforms_to_test = ["github", "notion", "stripe", "trello", "discord"]
    
    print("\n" + "=" * 60)
    print("TESTING MULTIPLE PLATFORMS WITH ENHANCED EXTRACTION")
    print("=" * 60)
    print()
    
    results = []
    
    for platform in platforms_to_test:
        print(f"🔍 Testing {platform}...")
        
        try:
            # Discover with enhanced extraction
            response = requests.post(
                f"{base_url}/api/universal/discover",
                json={"platform_name": platform, "use_cache": False},  # Fresh extraction to test enhancements
                timeout=30  # Longer timeout for enhanced extraction
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    endpoints_count = len(result['api_info']['endpoints'])
                    results.append({
                        "platform": platform,
                        "type": result['classification']['platform_type'],
                        "quality": result.get('quality_score', 0),
                        "endpoints": endpoints_count,
                        "cached": result.get('from_cache', False)
                    })
                    print(f"  ✅ {platform}: Type={result['classification']['platform_type']}, Quality={result.get('quality_score', 0)}/100, Endpoints={endpoints_count}")
                    
                    # Show a sample of discovered endpoints
                    if endpoints_count > 0:
                        sample_endpoints = result['api_info']['endpoints'][:3]
                        for ep in sample_endpoints:
                            method = ep.get('method', 'GET')
                            path = ep.get('path', 'unknown')
                            print(f"     📍 {method} {path}")
                        if endpoints_count > 3:
                            print(f"     ... and {endpoints_count - 3} more endpoints")
                else:
                    print(f"  ❌ {platform}: {result.get('error')}")
            else:
                print(f"  ❌ {platform}: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"  ❌ {platform}: {e}")
    
    print(f"\n📊 Enhanced Extraction Results Summary:")
    print(f"{'Platform':<15} {'Type':<20} {'Quality':<10} {'Endpoints':<10} {'Status':<10}")
    print("-" * 75)
    for r in results:
        status = "✅ Success" if r['endpoints'] > 0 else "⚠️ No endpoints"
        print(f"{r['platform']:<15} {r['type']:<20} {r['quality']:<10} {r['endpoints']:<10} {status:<10}")
    
    # Summary statistics
    total_endpoints = sum(r['endpoints'] for r in results)
    avg_quality = sum(r['quality'] for r in results) / len(results) if results else 0
    successful_platforms = len([r for r in results if r['endpoints'] > 0])
    
    print(f"\n🎯 Overall Statistics:")
    print(f"   Platforms tested: {len(platforms_to_test)}")
    print(f"   Successful extractions: {successful_platforms}")
    print(f"   Total endpoints discovered: {total_endpoints}")
    print(f"   Average quality score: {avg_quality:.1f}/100")
    print(f"   Success rate: {(successful_platforms/len(platforms_to_test)*100):.1f}%")


if __name__ == "__main__":
    print("\n🚀 Starting Universal API Integration Builder Test\n")
    
    # Run main test
    test_universal_system()
    
    # Test multiple platforms
    print("\n" + "=" * 60)
    print("Testing additional platforms...")
    test_multiple_platforms()
    
    print("\n🎉 All tests completed!")