#!/usr/bin/env python3
"""Test full code generation"""
import os
import json
from backend.services.master_claude_generator import MasterClaudeGenerator

def test_full_generation():
    print("="*60)
    print("TESTING FULL CODE GENERATION")
    print("="*60)
    
    generator = MasterClaudeGenerator()
    
    # Test with Notion capabilities
    capabilities = [
        {'name': 'create_page', 'path': '/v1/pages', 'method': 'POST', 'description': 'Create a page'},
        {'name': 'query_database', 'path': '/v1/databases/{database_id}/query', 'method': 'POST', 'description': 'Query database'},
    ]
    
    result = generator.generate_integration('Notion', selected_capabilities=capabilities)
    
    if result['success']:
        code = result['files']['notion_integration.py']
        
        # Check for generate_code method
        if 'def generate_code' in code:
            print("✅ generate_code method FOUND!")
        else:
            print("❌ generate_code method MISSING!")
            
        # Check for helper methods
        if 'async def _create_page' in code:
            print("✅ Helper methods FOUND!")
        else:
            print("❌ Helper methods MISSING!")
            
        # Save to file for inspection
        with open('generated_notion_test.py', 'w') as f:
            f.write(code)
        print("\nGenerated code saved to: generated_notion_test.py")
        
        # Show the last part of the file
        lines = code.split('\n')
        print(f"\nLast 30 lines of generated code:")
        print("-"*40)
        for line in lines[-30:]:
            print(line)
        print("-"*40)
        
        return True
    else:
        print(f"❌ Generation failed: {result.get('message')}")
        return False

if __name__ == "__main__":
    success = test_full_generation()
    print("\n" + "="*60)
    if success:
        print("✅ TEST COMPLETED")
    else:
        print("❌ TEST FAILED")
    print("="*60)