#!/usr/bin/env python3
"""
Test Claude-powered system with a simpler approach
Using Claude to enhance known endpoints rather than discover from scratch
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

sys.path.insert(0, 'backend/services')

import anthropic


async def test_claude_enhancement():
    """Test Claude's ability to enhance and complete endpoint information"""
    
    # Initialize Claude
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ No API key found")
        return
    
    client = anthropic.Anthropic(api_key=api_key)
    print("✅ Claude initialized")
    
    # Ask Claude to provide comprehensive Zoho Desk endpoints
    prompt = """
    List all Zoho Desk API endpoints for the India region (desk.zoho.in).
    
    Focus on the main resources:
    - Tickets (support tickets)
    - Contacts (customers)
    - Agents (support staff)
    - Departments
    - Teams
    - Accounts (organizations)
    - Tasks
    - Articles (knowledge base)
    
    For EACH resource, include ALL standard operations:
    1. List all (GET /api/v1/resource)
    2. Get single (GET /api/v1/resource/{id})
    3. Create (POST /api/v1/resource)
    4. Update (PUT /api/v1/resource/{id})
    5. Delete (DELETE /api/v1/resource/{id})
    6. Any special operations (like /tickets/{id}/comments, /tickets/{id}/attachments)
    
    Return as a JSON array with this exact format:
    [
        {
            "method": "GET",
            "endpoint": "/api/v1/tickets",
            "operation": "list_tickets",
            "description": "List all tickets",
            "category": "Tickets"
        },
        {
            "method": "POST",
            "endpoint": "/api/v1/tickets",
            "operation": "create_ticket",
            "description": "Create a new ticket",
            "category": "Tickets"
        }
    ]
    
    Include at least 50+ endpoints covering all main operations.
    Base URL for India: https://desk.zoho.in/api/v1
    """
    
    try:
        print("🤖 Asking Claude for Zoho Desk endpoints...")
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=4000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        # Extract JSON from response
        response_text = response.content[0].text
        
        # Find JSON array in response
        import re
        json_match = re.search(r'\[[\s\S]*\]', response_text)
        
        if json_match:
            json_text = json_match.group(0)
            endpoints = json.loads(json_text)
            
            print(f"✅ Claude provided {len(endpoints)} endpoints")
            
            # Analyze results
            methods = {}
            categories = {}
            
            for ep in endpoints:
                # Count methods
                method = ep.get('method', 'GET')
                methods[method] = methods.get(method, 0) + 1
                
                # Count categories
                category = ep.get('category', 'General')
                if category not in categories:
                    categories[category] = []
                categories[category].append(ep)
            
            print(f"\n📊 Analysis:")
            print(f"Methods: {methods}")
            print(f"Categories: {list(categories.keys())}")
            
            # Show some examples
            print(f"\n📝 Sample endpoints:")
            for ep in endpoints[:10]:
                print(f"  • {ep['method']} {ep['endpoint']} - {ep['description']}")
            
            # Save results
            result = {
                'platform': 'Zoho Desk',
                'base_url': 'https://desk.zoho.in/api/v1',
                'total_endpoints': len(endpoints),
                'endpoints': endpoints,
                'method_distribution': methods,
                'categories': list(categories.keys()),
                'generated_at': datetime.now().isoformat()
            }
            
            with open('zoho_desk_claude_endpoints.json', 'w') as f:
                json.dump(result, f, indent=2)
            
            print(f"\n💾 Saved {len(endpoints)} endpoints to zoho_desk_claude_endpoints.json")
            
            # Test integration with generator
            print(f"\n🔧 Testing integration generation with these endpoints...")
            
            from master_claude_generator import MasterClaudeGenerator
            generator = MasterClaudeGenerator()
            
            # Convert to capabilities format
            capabilities = []
            for ep in endpoints:
                capabilities.append({
                    'operation': ep.get('operation', ''),
                    'method': ep.get('method', 'GET'),
                    'endpoint': ep.get('endpoint', ''),
                    'description': ep.get('description', ''),
                    'category': ep.get('category', 'General'),
                    'parameters': {}
                })
            
            # Generate integration
            integration_result = await generator.generate_integration(
                platform_name="Zoho Desk",
                documentation_url=None,
                selected_capabilities=capabilities
            )
            
            if integration_result.get('success'):
                print(f"✅ Integration generated successfully!")
                print(f"   • Total operations: {integration_result.get('total_operations', 0)}")
                print(f"   • Files generated: {len(integration_result.get('files', {}))}")
            else:
                print(f"❌ Integration generation failed: {integration_result.get('error')}")
            
            return endpoints
            
        else:
            print("❌ No JSON found in Claude's response")
            print("Response:", response_text[:500])
            return None
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    print("🚀 Testing Claude-Enhanced Endpoint Discovery")
    print("=" * 60)
    
    endpoints = asyncio.run(test_claude_enhancement())
    
    if endpoints:
        print(f"\n✨ Successfully generated {len(endpoints)} endpoints using Claude!")
        print("\nThis demonstrates that Claude can provide comprehensive endpoint lists")
        print("when asked directly, even if parsing documentation is complex.")
    else:
        print("\n❌ Failed to generate endpoints")
    
    print("\n" + "=" * 60)
    print("Test complete!")