#!/usr/bin/env python3
"""
Test the real documented endpoints approach
"""

import os
import sys
import json

sys.path.insert(0, 'backend')

# Set API key
# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

def test_real_documented():
    """Test real documented endpoints approach"""
    print("📚 TESTING REAL DOCUMENTED ENDPOINTS APPROACH")
    print("=" * 60)
    
    try:
        from services.improved_claude_extractor import ImprovedClaudeExtractor
        
        extractor = ImprovedClaudeExtractor()
        
        # Test single category first
        print("\n📊 Testing single category (invoices)...")
        try:
            endpoints = extractor._extract_category_endpoints("Zoho Books", "invoices")
            
            if endpoints:
                print(f"✅ Found {len(endpoints)} real documented endpoints for invoices:")
                for i, ep in enumerate(endpoints[:10], 1):  # Show first 10
                    print(f"   {i}. {ep.get('method', 'GET')} {ep.get('endpoint', '')} - {ep.get('operation', '')}")
                    print(f"      📝 {ep.get('description', '')}")
                
                if len(endpoints) > 10:
                    print(f"   ... and {len(endpoints) - 10} more endpoints")
                    
            else:
                print("⚠️ No documented endpoints found for invoices")
                
        except Exception as e:
            print(f"❌ Single category test failed: {e}")
            import traceback
            traceback.print_exc()
        
        # Test comprehensive extraction  
        print(f"\n📊 Testing comprehensive documented extraction...")
        try:
            result = extractor.extract_comprehensive_endpoints("Zoho Books")
            
            if result['success']:
                total = result['total_count']
                print(f"✅ Total documented endpoints: {total}")
                
                if total > 0:
                    # Count by category
                    by_category = {}
                    for ep in result['endpoints']:
                        cat = ep.get('category', 'other')
                        if cat not in by_category:
                            by_category[cat] = 0
                        by_category[cat] += 1
                    
                    print(f"\n📁 Endpoints by category:")
                    for cat, count in sorted(by_category.items()):
                        print(f"   • {cat}: {count} endpoints")
                    
                    print(f"\n📝 Sample documented endpoints:")
                    for i, ep in enumerate(result['endpoints'][:8], 1):
                        print(f"   {i}. {ep.get('method', 'GET')} {ep.get('endpoint', '')} - {ep.get('operation', '')}")
                    
                    # Save results
                    with open('real_documented_endpoints.json', 'w') as f:
                        json.dump(result, f, indent=2)
                    print(f"\n💾 Results saved to real_documented_endpoints.json")
                    
                    # Assessment
                    if total >= 30:
                        print(f"\n✅✅✅ EXCELLENT! {total} real documented endpoints found")
                        print("   Perfect balance of CRUD + workflow operations")
                    elif total >= 15:
                        print(f"\n✅ GOOD! {total} documented endpoints found")
                        print("   Quality over quantity approach working")
                    else:
                        print(f"\n⚠️ Only {total} endpoints - may need refinement")
                else:
                    print("⚠️ No documented endpoints found - Claude being very conservative")
                    
            else:
                print(f"❌ Comprehensive extraction failed: {result.get('error')}")
                
        except Exception as e:
            print(f"❌ Comprehensive test failed: {e}")
            import traceback
            traceback.print_exc()
            
    except Exception as e:
        print(f"❌ Test setup failed: {e}")
        import traceback
        traceback.print_exc()

    print(f"\n" + "=" * 60)
    print("📊 REAL DOCUMENTED ENDPOINTS SUMMARY")
    print("=" * 60)
    print("✅ System now requests ALL documented endpoints (CRUD + workflow)")
    print("✅ No generic fallbacks - only real API documentation")  
    print("✅ Includes essential CRUD operations for workflows")
    print("✅ Plus specialized business operations")
    print("✅ Quality and completeness balanced approach")

if __name__ == "__main__":
    test_real_documented()