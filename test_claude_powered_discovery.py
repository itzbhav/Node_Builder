#!/usr/bin/env python3
"""
Test Claude-Powered Discovery System
=====================================
Test the new intelligent discovery that uses Claude to read and understand documentation
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from backend/.env
load_dotenv('backend/.env')

sys.path.insert(0, 'backend/services')

from claude_powered_discovery import ClaudePoweredDiscovery


async def test_discovery(platform_name: str, doc_url: str = None):
    """Test discovery for a platform"""
    print(f"\n{'='*70}")
    print(f"🧪 Testing Claude-Powered Discovery for {platform_name}")
    print(f"{'='*70}")
    
    discovery = ClaudePoweredDiscovery()
    
    if not discovery.client:
        print("❌ Claude API not available. Set ANTHROPIC_API_KEY")
        return None
    
    print(f"🔍 Starting intelligent discovery...")
    if doc_url:
        print(f"📚 Using provided URL: {doc_url}")
    else:
        print(f"🔍 Will auto-detect documentation URL (prioritizing .in domains)")
    
    result = await discovery.discover_api_endpoints(platform_name, doc_url)
    
    if result.get('success'):
        print(f"\n✅ Discovery SUCCESSFUL!")
        print(f"📊 Statistics:")
        print(f"  • Total endpoints: {result['total_endpoints']}")
        print(f"  • Base URL: {result['base_url']}")
        print(f"  • Documentation: {result['documentation_url']}")
        
        # Analyze by method
        method_counts = {}
        categories = {}
        
        for endpoint in result['endpoints']:
            # Count methods
            method = endpoint.get('method', 'UNKNOWN')
            method_counts[method] = method_counts.get(method, 0) + 1
            
            # Count categories
            category = endpoint.get('category', 'General')
            if category not in categories:
                categories[category] = []
            categories[category].append(endpoint)
        
        print(f"\n📈 Method Distribution:")
        for method, count in sorted(method_counts.items()):
            print(f"  • {method}: {count}")
        
        print(f"\n📦 Categories ({len(categories)}):")
        for category, endpoints in list(categories.items())[:5]:
            print(f"  • {category}: {len(endpoints)} endpoints")
        
        # Check for CRUD completeness
        print(f"\n🔍 CRUD Analysis:")
        for category, endpoints in list(categories.items())[:3]:
            methods = set(ep['method'] for ep in endpoints)
            crud = []
            if 'POST' in methods: crud.append('C')
            if 'GET' in methods: crud.append('R')
            if 'PUT' in methods or 'PATCH' in methods: crud.append('U')
            if 'DELETE' in methods: crud.append('D')
            print(f"  • {category}: [{'/'.join(crud)}]")
        
        print(f"\n📝 Sample Endpoints:")
        for i, endpoint in enumerate(result['endpoints'][:10], 1):
            print(f"  {i}. {endpoint['method']} {endpoint['endpoint']}")
            if endpoint.get('description'):
                print(f"      {endpoint['description']}")
        
        # Check for India domain usage
        if '.in' in result.get('base_url', ''):
            print(f"\n✅ Using India domain (.in) as prioritized!")
        
        return result
    else:
        print(f"\n❌ Discovery FAILED!")
        print(f"Error: {result.get('error', 'Unknown error')}")
        return None


async def test_multiple_platforms():
    """Test multiple platforms to verify universal functionality"""
    platforms = [
        ("Zoho Desk", None),  # Will auto-detect and prioritize .in
        ("Razorpay", None),   # Indian payment gateway
        ("Stripe", None),      # International (no .in domain)
        ("Freshworks", None),  # Has .in domain option
    ]
    
    results = {}
    
    for platform_name, doc_url in platforms:
        result = await test_discovery(platform_name, doc_url)
        if result:
            results[platform_name] = {
                'total_endpoints': result['total_endpoints'],
                'base_url': result['base_url'],
                'uses_in_domain': '.in' in result.get('base_url', '')
            }
        
        # Small delay between requests
        await asyncio.sleep(2)
    
    # Summary
    print(f"\n{'='*70}")
    print(f"📊 DISCOVERY SUMMARY")
    print(f"{'='*70}")
    
    for platform, info in results.items():
        in_status = "✅" if info['uses_in_domain'] else "⚠️"
        print(f"{in_status} {platform}:")
        print(f"   • Endpoints: {info['total_endpoints']}")
        print(f"   • Base URL: {info['base_url']}")
    
    # Save results
    with open('claude_discovery_results.json', 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'platforms_tested': list(results.keys()),
            'results': results
        }, f, indent=2)
    
    print(f"\n💾 Results saved to claude_discovery_results.json")


async def main():
    """Main test function"""
    print("\n🚀 CLAUDE-POWERED DISCOVERY SYSTEM TEST")
    print("Testing intelligent API discovery with .in domain prioritization\n")
    
    # Test single platform first
    zoho_result = await test_discovery("Zoho Desk")
    
    if zoho_result and zoho_result.get('success'):
        # Save detailed Zoho Desk results
        with open('zoho_desk_claude_discovery.json', 'w') as f:
            json.dump(zoho_result, f, indent=2)
        print(f"\n💾 Detailed Zoho Desk results saved to zoho_desk_claude_discovery.json")
        
        # Ask if user wants to test more platforms
        print("\n" + "="*70)
        print("Would you like to test more platforms? (uncomment the line below)")
        # await test_multiple_platforms()
    
    print("\n✨ Discovery test complete!")


if __name__ == "__main__":
    asyncio.run(main())