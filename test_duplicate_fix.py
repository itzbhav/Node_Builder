#!/usr/bin/env python3
"""
Test the duplicate endpoint fix
"""

import sys
sys.path.insert(0, 'backend')

def test_deduplication():
    """Test improved deduplication logic"""
    print("🔧 TESTING IMPROVED DEDUPLICATION")
    print("=" * 50)
    
    try:
        from services.improved_claude_extractor import ImprovedClaudeExtractor
        
        extractor = ImprovedClaudeExtractor()
        
        # Create test endpoints with duplicates
        test_endpoints = [
            {'endpoint': '/retainerinvoices/{retainer_invoice_id}', 'method': 'GET', 'description': 'Get retainer invoice'},
            {'endpoint': '/retainerinvoices/{id}', 'method': 'GET', 'description': 'Get retainer invoice details'},  # Duplicate
            {'endpoint': '/settings/webhooks', 'method': 'POST', 'description': 'Create webhook'},
            {'endpoint': '/api/v3/settings/webhooks', 'method': 'POST', 'description': 'Create webhook endpoint'},  # Similar
            {'endpoint': '/invoices/{invoice_id}', 'method': 'GET', 'description': 'Get invoice'},
            {'endpoint': '/invoices/{id}', 'method': 'GET', 'description': 'Get invoice by ID'},  # Duplicate
        ]
        
        print(f"📊 Before deduplication: {len(test_endpoints)} endpoints")
        for i, ep in enumerate(test_endpoints, 1):
            print(f"   {i}. {ep['method']} {ep['endpoint']} - {ep['description']}")
        
        # Test deduplication
        deduplicated = extractor._deduplicate_endpoints(test_endpoints)
        
        print(f"\n✅ After deduplication: {len(deduplicated)} endpoints")
        for i, ep in enumerate(deduplicated, 1):
            print(f"   {i}. {ep['method']} {ep['endpoint']} - {ep['description']}")
        
        # Verify no duplicates
        keys = set()
        duplicates = []
        
        for ep in deduplicated:
            path = ep.get('endpoint', '')
            method = ep.get('method', 'GET')
            import re
            normalized_path = re.sub(r'\{[^}]*_id\}', '{id}', path)
            key = f"{method}:{normalized_path}"
            
            if key in keys:
                duplicates.append(ep)
            else:
                keys.add(key)
        
        if duplicates:
            print(f"\n❌ Still has {len(duplicates)} duplicates:")
            for dup in duplicates:
                print(f"   - {dup['method']} {dup['endpoint']}")
        else:
            print(f"\n✅ No duplicates found - deduplication working correctly!")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_deduplication()