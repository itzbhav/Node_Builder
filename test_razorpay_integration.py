#!/usr/bin/env python3
"""
Generate Razorpay Integration for AgentBuilder
"""

import asyncio
import json
from backend.services.complete_integration_builder import CompleteIntegrationBuilder

async def generate_razorpay_integration():
    """Generate complete Razorpay integration"""
    print("🚀 Generating Razorpay Integration for AgentBuilder...")
    print("=" * 60)
    
    builder = CompleteIntegrationBuilder()
    
    # Razorpay-specific configuration
    platform_info = {
        "name": "Razorpay",
        "description": "Payment gateway integration for Razorpay",
        "auth_type": "basic",  # Razorpay uses Basic Auth with key_id and key_secret
        "base_url": "https://api.razorpay.com/v1",
        "documentation_url": "https://razorpay.com/docs/api",
        "category": "payment"
    }
    
    # Common Razorpay operations (will be discovered automatically, but we can hint)
    suggested_operations = [
        "create_payments",
        "capture_payments", 
        "refund_payments",
        "get_payments",
        "list_payments",
        "create_customers",
        "get_customers",
        "create_orders",
        "get_orders",
        "list_orders",
        "create_subscriptions",
        "cancel_subscriptions",
        "create_invoices",
        "list_invoices",
        "create_payment_links",
        "get_settlements",
        "list_transactions",
        "create_virtual_accounts",
        "create_fund_accounts",
        "create_payouts"
    ]
    
    print(f"📋 Suggested operations: {len(suggested_operations)}")
    for op in suggested_operations[:5]:
        print(f"   • {op}")
    print(f"   ... and {len(suggested_operations)-5} more")
    
    try:
        # Generate the integration
        result = await builder.build_complete_integration(
            platform_name="Razorpay",
            documentation_url=platform_info.get("documentation_url")
        )
        
        if result['success']:
            print("\n✅ Razorpay Integration Generated Successfully!")
            print(f"📁 Output directory: {result.get('output_dir', 'generated_agents/razorpay')}")
            print(f"📊 Total operations: {result.get('total_capabilities', 0)}")
            print(f"📝 Files generated: {len(result.get('files', {}))}")
            
            # List generated files
            print("\n📦 Generated files:")
            for filename in result.get('files', {}).keys():
                print(f"   • {filename}")
            
            # Show sample configuration
            print("\n🔧 Sample configuration for Razorpay node:")
            print(json.dumps({
                "api_key_id": "rzp_test_xxxxxxxxxxxxx",
                "api_key_secret": "your_secret_key_here",
                "operation": "create_payments",
                "mode": "test"  # or "live"
            }, indent=2))
            
            print("\n💡 Next steps:")
            print("1. Add your Razorpay API credentials to the config")
            print("2. Test the integration with the test file")
            print("3. Use in AgentBuilder workflows for payment processing")
            
        else:
            print(f"\n❌ Failed to generate integration: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"\n❌ Error generating Razorpay integration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(generate_razorpay_integration())