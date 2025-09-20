"""
Claude Comprehensive Generator - Multi-Pass Approach
====================================================
Generate comprehensive endpoints by making multiple targeted calls
"""

import os
import json
from typing import Dict, List, Any
import anthropic
import asyncio
from datetime import datetime

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class ClaudeComprehensiveGenerator:
    """
    Multi-pass approach to get ALL endpoints by querying different resource groups
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)
            print("🤖 Claude Comprehensive Generator initialized")
        else:
            print("⚠️ No Claude API key found")
    
    async def generate_all_endpoints(self, platform_name: str) -> Dict[str, Any]:
        """
        Generate comprehensive endpoints using multi-pass approach
        """
        if not self.client:
            return {'success': False, 'error': 'Claude API not available'}
        
        print(f"\n🧠 Comprehensive Multi-Pass Generation for {platform_name}")
        print("=" * 70)
        
        # Define resource groups for Zoho Desk
        if 'zoho' in platform_name.lower() and 'desk' in platform_name.lower():
            resource_groups = [
                {
                    'name': 'Core Admin',
                    'resources': ['Organizations', 'Agents', 'Profiles', 'Roles', 'Teams', 'Departments']
                },
                {
                    'name': 'Ticket Management', 
                    'resources': ['Tickets', 'Threads', 'Comments', 'Attachments', 'Time Entries']
                },
                {
                    'name': 'Contact & Account Management',
                    'resources': ['Contacts', 'Accounts', 'Contact Groups']
                },
                {
                    'name': 'Knowledge Base',
                    'resources': ['Articles', 'Categories', 'Sections', 'Article Templates']
                },
                {
                    'name': 'Automation & Reports',
                    'resources': ['Rules', 'Workflows', 'SLA Policies', 'Reports', 'Dashboards', 'Analytics']
                },
                {
                    'name': 'System & Settings',
                    'resources': ['Custom Fields', 'Views', 'Layouts', 'Webhooks', 'Email Templates']
                }
            ]
        else:
            # Generic approach for other platforms
            resource_groups = [
                {
                    'name': 'Core Resources',
                    'resources': ['Users', 'Organizations', 'Projects', 'Teams']
                },
                {
                    'name': 'Main Features',
                    'resources': ['Primary Resource', 'Secondary Resource', 'Related Resources']
                }
            ]
        
        all_endpoints = []
        
        # Generate endpoints for each resource group
        for group in resource_groups:
            print(f"\n🔍 Generating {group['name']} endpoints...")
            group_endpoints = await self._generate_resource_group(platform_name, group)
            if group_endpoints:
                all_endpoints.extend(group_endpoints)
                print(f"   ✅ Generated {len(group_endpoints)} endpoints for {group['name']}")
            else:
                print(f"   ⚠️ No endpoints generated for {group['name']}")
            
            # Small delay to avoid rate limiting
            await asyncio.sleep(0.5)
        
        # Remove duplicates
        unique_endpoints = self._deduplicate_endpoints(all_endpoints)
        
        # Get base URL
        base_url = self._get_base_url(platform_name)
        
        # Analyze results
        methods = {}
        categories = {}
        for ep in unique_endpoints:
            method = ep.get('method', 'GET')
            methods[method] = methods.get(method, 0) + 1
            
            category = ep.get('category', 'General')
            if category not in categories:
                categories[category] = 0
            categories[category] += 1
        
        print(f"\n✅ Total unique endpoints: {len(unique_endpoints)}")
        print(f"📊 Methods: {methods}")
        print(f"📦 Categories: {list(categories.keys())}")
        
        return {
            'success': True,
            'platform': platform_name,
            'base_url': base_url,
            'endpoints': unique_endpoints,
            'total_endpoints': len(unique_endpoints),
            'method_distribution': methods,
            'categories': list(categories.keys()),
            'discovery_method': 'claude_comprehensive_multipass',
            'generated_at': datetime.now().isoformat()
        }
    
    async def _generate_resource_group(self, platform_name: str, group: Dict) -> List[Dict]:
        """Generate endpoints for a specific resource group"""
        
        resources_text = ', '.join(group['resources'])
        
        prompt = f"""
        Generate comprehensive API endpoints for {platform_name} - {group['name']} group.
        
        Focus ONLY on these resources: {resources_text}
        
        For EACH resource, include ALL possible operations:
        - List all (GET /resource)
        - Get single (GET /resource/{{id}})
        - Create (POST /resource)
        - Update (PUT/PATCH /resource/{{id}})
        - Delete (DELETE /resource/{{id}})
        - Special operations (activate, deactivate, merge, clone, etc.)
        - Related operations (get related data, associations, etc.)
        
        IMPORTANT: Use SIMPLE, SHORT operation names like:
        - "list_tickets" (not "retrieves_a_list_of_all_tickets")
        - "get_ticket" (not "retrieves_the_details_of_a_specific_ticket")  
        - "create_ticket" (not "creates_a_new_ticket_in_the_system")
        - "update_ticket" (not "updates_the_details_of_a_specific_ticket")
        - "delete_ticket" (not "deletes_a_specific_ticket_by_its_id")
        
        Return ONLY a JSON array with this exact format:
        [
            {{
                "method": "GET",
                "endpoint": "/api/v1/resource",
                "operation": "list_resource",
                "description": "List all resources",
                "category": "Resource"
            }}
        ]
        
        Be comprehensive for this specific group. Include 15-25 endpoints.
        Use real Zoho Desk API paths like /api/v1/tickets, /api/v1/agents, etc.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=2500,
                messages=[{"role": "user", "content": prompt}]
            )
            
            response_text = response.content[0].text
            
            # Extract JSON
            start = response_text.find('[')
            end = response_text.rfind(']')
            
            if start != -1 and end != -1:
                json_text = response_text[start:end+1]
                
                # Handle truncated responses
                if not json_text.rstrip().endswith(']'):
                    last_brace = json_text.rfind('}')
                    if last_brace > 0:
                        json_text = json_text[:last_brace+1] + ']'
                
                try:
                    endpoints = json.loads(json_text)
                    if isinstance(endpoints, list):
                        return self._validate_endpoints(endpoints)
                except json.JSONDecodeError:
                    pass
            
            return []
            
        except Exception as e:
            print(f"❌ Error generating {group['name']}: {e}")
            return []
    
    def _validate_endpoints(self, endpoints: List[Dict]) -> List[Dict]:
        """Validate and clean endpoints"""
        validated = []
        
        for ep in endpoints:
            if not ep.get('method') or not ep.get('endpoint'):
                continue
            
            # Ensure required fields
            endpoint = {
                'method': ep.get('method', 'GET').upper(),
                'endpoint': ep.get('endpoint', ''),
                'operation': ep.get('operation', 'unknown'),
                'description': ep.get('description', 'API operation'),
                'category': ep.get('category', 'General')
            }
            
            # Add parameters for path variables
            if '{' in endpoint['endpoint']:
                import re
                path_params = re.findall(r'\{(\w+)\}', endpoint['endpoint'])
                endpoint['parameters'] = {}
                for param in path_params:
                    param_name = param.replace('_', ' ').title()
                    endpoint['parameters'][param] = f"string - {param_name} (required)"
            else:
                endpoint['parameters'] = {}
            
            validated.append(endpoint)
        
        return validated
    
    def _deduplicate_endpoints(self, endpoints: List[Dict]) -> List[Dict]:
        """Remove duplicate endpoints"""
        seen = set()
        unique = []
        
        for ep in endpoints:
            key = f"{ep['method']}:{ep['endpoint']}"
            if key not in seen:
                seen.add(key)
                unique.append(ep)
        
        return unique
    
    def _get_base_url(self, platform_name: str) -> str:
        """Get base URL with India preference"""
        platform_lower = platform_name.lower()
        
        if 'zoho desk' in platform_lower:
            return 'https://desk.zoho.in/api/v1'
        elif 'zoho books' in platform_lower:
            return 'https://books.zoho.in/api/v3'
        elif 'razorpay' in platform_lower:
            return 'https://api.razorpay.com/v1'
        else:
            clean_name = platform_lower.replace(' ', '')
            return f"https://api.{clean_name}.in/v1"


# Test function
async def test_comprehensive_generation():
    """Test the comprehensive generator"""
    generator = ClaudeComprehensiveGenerator()
    result = await generator.generate_all_endpoints('Zoho Desk')
    
    if result['success']:
        print(f"\n🎉 SUCCESS! Generated {result['total_endpoints']} endpoints")
        print(f"📍 Base URL: {result['base_url']}")
        
        # Group by category
        endpoints_by_category = {}
        for ep in result['endpoints']:
            cat = ep['category']
            if cat not in endpoints_by_category:
                endpoints_by_category[cat] = []
            endpoints_by_category[cat].append(ep)
        
        print(f"\n📋 Endpoints by Category:")
        for cat, eps in endpoints_by_category.items():
            print(f"  • {cat}: {len(eps)} endpoints")
            for ep in eps[:2]:  # Show first 2 from each category
                print(f"    - {ep['method']} {ep['endpoint']}")
        
        # Save results
        with open('zoho_desk_comprehensive.json', 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\n💾 Saved comprehensive results to zoho_desk_comprehensive.json")
        
        return result
    else:
        print(f"❌ Failed: {result.get('error')}")
        return None


if __name__ == "__main__":
    asyncio.run(test_comprehensive_generation())