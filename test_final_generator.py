#!/usr/bin/env python3
"""
Test the fully fixed generator with clean data
"""

import sys
import json

sys.path.insert(0, 'backend/services')

from fully_fixed_generator import FullyFixedMasterGenerator

# Clean test data - NO DUPLICATES
test_capabilities = [
    {'operation': 'list_invoices', 'method': 'GET', 'endpoint': '/invoices', 
     'description': 'List all invoices', 'category': 'Invoices'},
    
    {'operation': 'create_invoice', 'method': 'POST', 'endpoint': '/invoices',
     'description': 'Create a new invoice', 'category': 'Invoices'},
    
    {'operation': 'get_invoice', 'method': 'GET', 'endpoint': '/invoices/{invoice_id}',
     'description': 'Get invoice by ID', 'category': 'Invoices'},
    
    {'operation': 'update_invoice', 'method': 'PUT', 'endpoint': '/invoices/{invoice_id}',
     'description': 'Update an invoice', 'category': 'Invoices'},
    
    {'operation': 'delete_invoice', 'method': 'DELETE', 'endpoint': '/invoices/{invoice_id}',
     'description': 'Delete an invoice', 'category': 'Invoices'},
    
    {'operation': 'list_contacts', 'method': 'GET', 'endpoint': '/contacts',
     'description': 'List all contacts', 'category': 'Contacts'},
    
    {'operation': 'create_contact', 'method': 'POST', 'endpoint': '/contacts',
     'description': 'Create a new contact', 'category': 'Contacts'},
    
    {'operation': 'get_contact', 'method': 'GET', 'endpoint': '/contacts/{contact_id}',
     'description': 'Get contact by ID', 'category': 'Contacts'},
    
    {'operation': 'send_invoice', 'method': 'POST', 'endpoint': '/invoices/{invoice_id}/send',
     'description': 'Send invoice to customer', 'category': 'Invoices'},
    
    {'operation': 'mark_paid', 'method': 'POST', 'endpoint': '/invoices/{invoice_id}/status/paid',
     'description': 'Mark invoice as paid', 'category': 'Invoices'}
]

generator = FullyFixedMasterGenerator()
result = generator.generate_integration('ZohoBooks', test_capabilities)

if result['success']:
    print(f"\n✅✅✅ SUCCESS! All 3 requirements met!")
    print(f"📊 Generated {result['total_operations']} operations")
    
    print(f"\n📁 Files generated:")
    for filename in result['files'].keys():
        print(f"   - {filename}")
    
    # Save files
    for filename, content in result['files'].items():
        filepath = f'generated_{filename}'
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"💾 Saved: {filepath}")
    
    # Show validation report
    validation = result['validation']
    print(f"\n✅ Validation Report:")
    print(f"   • All operations uniform: {validation['checks']['all_uniform']}")
    print(f"   • Operations in registry: {validation['checks']['operations_in_registry']}")
    print(f"   • Operations in JSON: {validation['checks']['operations_in_json']}")
    print(f"   • Operations in dispatcher: {validation['checks']['operations_in_dispatcher']}")
    
    # Show JSON sample
    json_doc = json.loads(result['files']['zohobooks.json'])
    print(f"\n📋 Sample from zohobooks.json:")
    first_op = list(json_doc['operations'].keys())[0]
    print(json.dumps(json_doc['operations'][first_op], indent=2)[:500] + "...")
    
else:
    print(f"\n❌ FAILED: {result.get('error')}")
    if 'duplicates_found' in result:
        print(f"🔍 Duplicates found: {result['duplicates_found']}")