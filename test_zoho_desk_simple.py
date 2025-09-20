#!/usr/bin/env python3
"""
Simple test for Zoho Desk with improved extraction
"""

import os
import sys
import json
sys.path.insert(0, 'backend/services')

# Import the improved extractor
from improved_claude_extractor import ImprovedClaudeExtractor

def test_zoho_desk_extraction():
    """Test Zoho Desk endpoint extraction"""
    print("=" * 70)
    print("🧪 TESTING ZOHO DESK ENDPOINT EXTRACTION")
    print("=" * 70)
    
    extractor = ImprovedClaudeExtractor()
    
    if not extractor.client:
        print("❌ Claude API not available. Set ANTHROPIC_API_KEY")
        return None
    
    print("🔍 Extracting Zoho Desk endpoints...")
    result = extractor.extract_comprehensive_endpoints("Zoho Desk")
    
    if result.get('success'):
        endpoints = result.get('endpoints', [])
        print(f"\n✅ Extracted {len(endpoints)} endpoints")
        
        # Analyze endpoints
        methods = {}
        resources = {}
        
        for ep in endpoints:
            # Count methods
            method = ep.get('method', 'GET')
            methods[method] = methods.get(method, 0) + 1
            
            # Extract resource
            path = ep.get('path', ep.get('endpoint', ''))
            parts = path.strip('/').split('/')
            clean_parts = [p for p in parts if not p.startswith('{')]
            if clean_parts:
                resource = clean_parts[0]
                if resource not in resources:
                    resources[resource] = {'GET': 0, 'POST': 0, 'PUT': 0, 'DELETE': 0, 'PATCH': 0}
                resources[resource][method] = resources[resource].get(method, 0) + 1
        
        print(f"\n📊 Method Distribution:")
        for method, count in sorted(methods.items()):
            print(f"  • {method}: {count}")
        
        print(f"\n📦 Resources Found ({len(resources)}):")
        for resource, ops in list(resources.items())[:10]:
            crud = []
            if ops.get('POST', 0) > 0: crud.append('C')
            if ops.get('GET', 0) > 0: crud.append('R')
            if ops.get('PUT', 0) > 0 or ops.get('PATCH', 0) > 0: crud.append('U')
            if ops.get('DELETE', 0) > 0: crud.append('D')
            print(f"  • {resource}: [{'/'.join(crud)}]")
        
        print(f"\n📝 Sample Endpoints (first 10):")
        for i, ep in enumerate(endpoints[:10]):
            print(f"  {i+1}. {ep.get('method', 'GET')} {ep.get('path', ep.get('endpoint', ''))}")
            if ep.get('description'):
                print(f"      {ep['description'][:60]}...")
        
        # Save results
        output = {
            'platform': 'Zoho Desk',
            'total_endpoints': len(endpoints),
            'method_distribution': methods,
            'resources': list(resources.keys()),
            'endpoints': endpoints
        }
        
        with open('zoho_desk_endpoints.json', 'w') as f:
            json.dump(output, f, indent=2)
        print(f"\n💾 Saved to zoho_desk_endpoints.json")
        
        return endpoints
    else:
        print(f"❌ Extraction failed: {result.get('error')}")
        return None

if __name__ == "__main__":
    endpoints = test_zoho_desk_extraction()
    
    if endpoints:
        print(f"\n✨ Successfully extracted {len(endpoints)} Zoho Desk endpoints!")
    else:
        print("\n❌ Failed to extract endpoints")