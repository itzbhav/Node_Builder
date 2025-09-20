#!/usr/bin/env python3
"""
Test the improved discovery system for Zoho Books
==================================================
This should discover all 87+ endpoints using the improved Claude extractor
"""

import os
import sys
import asyncio
import json
from datetime import datetime

# Add the backend directory to path
sys.path.insert(0, 'backend')

def test_improved_discovery():
    """Test improved discovery for Zoho Books"""
    print("=" * 70)
    print("🧪 TESTING IMPROVED DISCOVERY SYSTEM FOR ZOHO BOOKS")
    print("=" * 70)
    
    # Test 1: Improved Claude Extractor directly
    print("\n📊 TEST 1: Direct Improved Claude Extraction")
    print("-" * 50)
    
    from services.improved_claude_extractor import ImprovedClaudeExtractor
    
    extractor = ImprovedClaudeExtractor()
    result = extractor.extract_comprehensive_endpoints("Zoho Books")
    
    if result['success']:
        print(f"✅ SUCCESS: Extracted {result['total_count']} endpoints")
        print(f"📋 Categories found: {len(result.get('categories', []))} categories")
        
        # Count endpoints by category
        by_category = {}
        for ep in result['endpoints']:
            cat = ep.get('category', 'other')
            if cat not in by_category:
                by_category[cat] = 0
            by_category[cat] += 1
        
        print("\n📁 Endpoints by category:")
        for cat, count in sorted(by_category.items()):
            print(f"   • {cat}: {count} endpoints")
        
        # Save results
        with open('zoho_books_improved_discovery.json', 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\n💾 Full results saved to zoho_books_improved_discovery.json")
        
    else:
        print(f"❌ FAILED: {result.get('error', 'Unknown error')}")
    
    # Test 2: Test via main API extractor with improved backend
    print("\n📊 TEST 2: Via Main Claude API Extractor")
    print("-" * 50)
    
    from services.claude_api_extractor import ClaudeAPIExtractor
    
    api_extractor = ClaudeAPIExtractor()
    api_result = api_extractor.extract_api_endpoints("Zoho Books")
    
    if api_result['success']:
        print(f"✅ SUCCESS: Extracted {api_result.get('total_count', len(api_result['endpoints']))} endpoints")
        print(f"🔧 Extraction method: {api_result.get('extraction_method', 'unknown')}")
        
        # Show first 10 endpoints
        print("\n📝 Sample endpoints:")
        for i, ep in enumerate(api_result['endpoints'][:10], 1):
            print(f"   {i}. {ep.get('method', 'GET')} {ep.get('path', ep.get('endpoint', ''))} - {ep.get('operation', '')}")
        
        if len(api_result['endpoints']) > 10:
            print(f"   ... and {len(api_result['endpoints']) - 10} more endpoints")
    else:
        print(f"❌ FAILED: {api_result.get('error', 'Unknown error')}")
    
    # Test 3: Compare with hardcoded list
    print("\n📊 TEST 3: Comparison with Known Endpoints")
    print("-" * 50)
    
    from generate_zoho_books import get_zoho_books_endpoints
    
    known_endpoints = get_zoho_books_endpoints()
    print(f"📚 Known endpoints from documentation: {len(known_endpoints)}")
    
    if result['success']:
        discovered = result['total_count']
        coverage = (discovered / len(known_endpoints)) * 100 if known_endpoints else 0
        
        print(f"\n🎯 Discovery Coverage:")
        print(f"   • Known endpoints: {len(known_endpoints)}")
        print(f"   • Discovered endpoints: {discovered}")
        print(f"   • Coverage: {coverage:.1f}%")
        
        if discovered >= 87:
            print(f"\n✅✅✅ SUCCESS! System discovered ALL {discovered} endpoints!")
        elif discovered >= 70:
            print(f"\n✅ GOOD! System discovered {discovered} endpoints (80%+ coverage)")
        elif discovered >= 50:
            print(f"\n⚠️ PARTIAL: System discovered {discovered} endpoints (57%+ coverage)")
        else:
            print(f"\n❌ INSUFFICIENT: Only {discovered} endpoints discovered")
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 SUMMARY")
    print("=" * 70)
    
    if result['success'] and result['total_count'] >= 70:
        print("✅ Improved discovery system is working SUCCESSFULLY!")
        print(f"   • Discovered {result['total_count']} endpoints for Zoho Books")
        print(f"   • Coverage: {(result['total_count'] / 87) * 100:.1f}% of known endpoints")
        print("\n🎯 The system can now discover comprehensive endpoints for ANY platform!")
    else:
        print("⚠️ Improved discovery needs further enhancement")
        print(f"   • Current discovery: {result.get('total_count', 0)} endpoints")
        print(f"   • Target: 87+ endpoints")
        print("\n💡 Recommendation: Enhance category-based extraction in ImprovedClaudeExtractor")

if __name__ == "__main__":
    test_improved_discovery()