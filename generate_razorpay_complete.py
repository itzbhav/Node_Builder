#!/usr/bin/env python3
"""
Generate Complete Razorpay Integration with all discovered operations
"""

import requests
import json
import os

def generate_razorpay():
    # Step 1: Get capabilities
    print("🔍 Discovering Razorpay capabilities...")
    response = requests.post('http://localhost:8000/api/platforms/custom/capabilities', 
        json={'platform_name': 'Razorpay', 'documentation_url': 'https://razorpay.com/docs/api'})
    
    capabilities = response.json().get('capabilities', [])
    print(f"✅ Found {len(capabilities)} Razorpay operations")
    
    # Step 2: Generate integration
    print("\n🔧 Generating Razorpay integration code...")
    
    # Select key operations for generation
    selected_ops = [cap['id'] for cap in capabilities[:20]]  # Top 20 operations
    
    response = requests.post('http://localhost:8000/api/platforms/custom/generate',
        json={
            'platform_name': 'Razorpay',
            'selected_capabilities': selected_ops,
            'config': {
                'auth_type': 'basic',
                'base_url': 'https://api.razorpay.com/v1'
            }
        })
    
    if response.status_code == 200:
        result = response.json()
        
        # Save the generated code
        output_dir = 'generated_agents/razorpay'
        os.makedirs(output_dir, exist_ok=True)
        
        # Save integration code
        if 'integration_code' in result:
            with open(f'{output_dir}/razorpay_integration.py', 'w') as f:
                f.write(result['integration_code'])
            print(f"✅ Saved integration code to {output_dir}/razorpay_integration.py")
        
        # Save test file
        if 'test_code' in result:
            with open(f'{output_dir}/test_integration.py', 'w') as f:
                f.write(result['test_code'])
            print(f"✅ Saved test code to {output_dir}/test_integration.py")
        
        # Save README
        if 'readme' in result:
            with open(f'{output_dir}/README.md', 'w') as f:
                f.write(result['readme'])
            print(f"✅ Saved README to {output_dir}/README.md")
        
        print("\n📊 Razorpay Integration Summary:")
        print(f"   • Operations: {len(selected_ops)}")
        print(f"   • Auth Type: Basic (key_id:key_secret)")
        print(f"   • Base URL: https://api.razorpay.com/v1")
        
        print("\n🎯 Key Operations Generated:")
        for op in capabilities[:10]:
            print(f"   • {op['operation']}: {op['endpoint']}")
        
        print("\n✅ Razorpay integration successfully generated!")
        print("\n📝 Next Steps:")
        print("1. Add your Razorpay credentials:")
        print("   - key_id: rzp_test_xxxxxxxxxxxxx")
        print("   - key_secret: your_secret_key_here")
        print("2. Test with: python3 generated_agents/razorpay/test_integration.py")
        print("3. Use in AgentBuilder workflows for payment processing!")
        
    else:
        print(f"❌ Failed to generate integration: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    generate_razorpay()