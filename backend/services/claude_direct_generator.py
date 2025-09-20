"""
Claude Direct Generator - Simplified and Effective
===================================================
Skip complex documentation parsing and use Claude's knowledge directly
Prioritizes .in domains for Indian region
"""

import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
import anthropic

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class ClaudeDirectGenerator:
    """
    Simplified approach: Ask Claude directly for comprehensive endpoints
    No complex parsing, just pure Claude intelligence
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDE_API_KEY")
        self.client = None
        
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)
            print("🤖 Claude Direct Generator initialized")
        else:
            print("⚠️ No Claude API key found")
    
    async def generate_endpoints(self, platform_name: str) -> Dict[str, Any]:
        """
        Generate comprehensive endpoints using Claude's knowledge
        
        Args:
            platform_name: Name of the platform (e.g., "Zoho Desk", "Razorpay")
        
        Returns:
            Complete endpoint information ready for code generation
        """
        if not self.client:
            return {
                'success': False,
                'error': 'Claude API not available',
                'endpoints': []
            }
        
        print(f"\n🧠 Claude Direct Generation for {platform_name}")
        print("=" * 60)
        
        # Step 1: Get base URL with .in priority
        base_url = self._get_base_url(platform_name)
        print(f"📍 Base URL: {base_url}")
        
        # Step 2: Generate comprehensive endpoints
        endpoints = await self._generate_comprehensive_endpoints(platform_name)
        
        if not endpoints:
            return {
                'success': False,
                'error': 'Failed to generate endpoints',
                'endpoints': []
            }
        
        # Step 3: Validate and enhance endpoints
        enhanced_endpoints = self._enhance_endpoints(endpoints, platform_name)
        
        print(f"✅ Generated {len(enhanced_endpoints)} endpoints")
        
        # Analyze results
        methods = {}
        categories = {}
        for ep in enhanced_endpoints:
            method = ep.get('method', 'GET')
            methods[method] = methods.get(method, 0) + 1
            
            category = ep.get('category', 'General')
            if category not in categories:
                categories[category] = 0
            categories[category] += 1
        
        print(f"📊 Methods: {methods}")
        print(f"📦 Categories: {list(categories.keys())}")
        
        return {
            'success': True,
            'platform': platform_name,
            'base_url': base_url,
            'endpoints': enhanced_endpoints,
            'total_endpoints': len(enhanced_endpoints),
            'method_distribution': methods,
            'categories': list(categories.keys()),
            'discovery_method': 'claude_direct',
            'generated_at': datetime.now().isoformat()
        }
    
    def _get_base_url(self, platform_name: str) -> str:
        """Get base URL with .in domain priority for Indian region"""
        platform_lower = platform_name.lower()
        
        # Platform-specific URLs (India first)
        url_map = {
            'zoho desk': 'https://desk.zoho.in/api/v1',
            'zoho books': 'https://books.zoho.in/api/v3',
            'zoho crm': 'https://www.zohoapis.in/crm/v2',
            'zoho invoice': 'https://invoice.zoho.in/api/v3',
            'razorpay': 'https://api.razorpay.com/v1',
            'paytm': 'https://api.paytm.com/v1',
            'freshworks': 'https://api.freshworks.com/v2',
            'freshdesk': 'https://api.freshdesk.com/v2',
            'chargebee': 'https://api.chargebee.com/v2',
            'clevertap': 'https://api.clevertap.com/1',
            'stripe': 'https://api.stripe.com/v1',
            'slack': 'https://slack.com/api',
            'github': 'https://api.github.com',
            'notion': 'https://api.notion.com/v1'
        }
        
        # Check for exact match
        for key, url in url_map.items():
            if key in platform_lower:
                return url
        
        # Default pattern
        clean_name = platform_lower.replace(' ', '')
        return f"https://api.{clean_name}.in/v1"  # Default to .in domain
    
    async def _generate_comprehensive_endpoints(self, platform_name: str) -> List[Dict]:
        """Generate comprehensive endpoints using Claude"""
        
        # Platform-specific prompts for better results
        platform_lower = platform_name.lower()
        
        if 'zoho' in platform_lower:
            if 'desk' in platform_lower:
                resource_hint = """
                For Zoho Desk, include ALL these resources with complete CRUD + special operations:
                
                CORE RESOURCES:
                - Organizations (get, list, update, logo, favicon, markDefault)
                - Agents (get, list, count, activate, deactivate, create, update, delete, photo, preferences, reassignment)
                - Profiles (list, get, clone, update, delete, permissions)
                - Roles (list, get, create, update, delete, count, personal)
                - Teams (create, update, delete, get, list, members, associables)
                - Departments (get, list, create, update, disable, enable, associate/dissociate agents, logo)
                - Channels (list)
                
                TICKET MANAGEMENT:
                - Tickets (get, list, create, update, delete, move, merge, split, markSpam, markRead, close, history, resolution, metrics)
                - Threads (get, list, send reply, draft reply, conversations, review)
                - Attachments (upload, download, delete)
                - Comments (add, list, update, delete)
                - Time entries (add, list, update, delete)
                
                CONTACT MANAGEMENT:
                - Contacts (get, list, create, update, delete, merge, photo)
                - Accounts (get, list, create, update, delete)
                
                KNOWLEDGE BASE:
                - Articles (get, list, create, update, delete, publish, categories)
                - Categories (get, list, create, update, delete)
                - Sections (get, list, create, update, delete)
                
                AUTOMATION & WORKFLOWS:
                - Rules (list, create, update, delete)
                - Workflows (list, create, update, delete)
                - SLA policies (list, create, update, delete)
                - Escalation rules (list, create, update, delete)
                
                REPORTING & ANALYTICS:
                - Reports (list, generate, download)
                - Dashboards (list, create, update)
                - Analytics (tickets, agents, departments)
                
                SYSTEM & SETTINGS:
                - Custom fields (list, create, update, delete)
                - Views (list, create, update, delete)
                - Layouts (list, update)
                - Webhooks (list, create, update, delete)
                - API limits (check)
                
                Include ALL documented endpoints with proper HTTP methods.
                """
            else:
                resource_hint = """
                For other Zoho products, include comprehensive resources:
                - Invoices/Bills (for Books)
                - Leads/Contacts (for CRM)
                - Organizations/Accounts
                - Users/Agents
                - Departments/Teams
                - Products/Items
                - Reports/Analytics
                - Webhooks
                - Custom fields
                """
        elif 'payment' in platform_lower or 'razorpay' in platform_lower or 'paytm' in platform_lower:
            resource_hint = """
            For payment platforms, include:
            - Payments
            - Orders
            - Customers
            - Refunds
            - Settlements
            - Disputes
            - Invoices
            - Subscriptions
            - Plans
            - Webhooks
            """
        else:
            resource_hint = "Include all major resources and features for this platform."
        
        prompt = f"""
        Generate a comprehensive list of API endpoints for {platform_name}.
        
        IMPORTANT: This is for the India region, so use appropriate paths.
        
        {resource_hint}
        
        For EACH resource, include:
        1. List all - GET /resource
        2. Get single - GET /resource/{{id}}
        3. Create - POST /resource
        4. Update - PUT/PATCH /resource/{{id}}
        5. Delete - DELETE /resource/{{id}}
        6. Special operations (search, bulk, export, etc.)
        
        IMPORTANT: Return ONLY the JSON array, no explanatory text before or after.
        Start your response with [ and end with ]
        
        Return ONLY a JSON array with this exact format:
        [
            {{
                "method": "GET",
                "endpoint": "/api/v1/tickets",
                "operation": "list_tickets",
                "description": "List all tickets",
                "category": "Tickets",
                "parameters": {{
                    "page": "number - Page number for pagination",
                    "per_page": "number - Items per page (max 100)"
                }}
            }}
        ]
        
        CRITICAL: Use SIMPLE, SHORT operation names:
        - "list_tickets" (not "retrieves_a_list_of_all_tickets") 
        - "get_ticket" (not "retrieves_the_details_of_a_specific_ticket")
        - "create_ticket" (not "creates_a_new_ticket_in_the_system")
        - "update_ticket" (not "updates_an_existing_ticket")
        - "delete_ticket" (not "deletes_an_existing_ticket")
        - "activate_ticket" (not "activates_an_existing_ticket")
        
        Generate 60-80 comprehensive endpoints covering ALL features.
        Be extremely comprehensive - include every possible endpoint.
        Include special operations, admin functions, and advanced features.
        This should be a complete API reference, not just basic CRUD.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=4000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Extract JSON from response
            response_text = response.content[0].text
            
            # Find JSON array - more robust extraction
            import re
            
            # Look for array starting with [ and ending with ]
            # Find the first [ and last ] in the response
            start_idx = response_text.find('[')
            end_idx = response_text.rfind(']')
            
            if start_idx != -1:
                # If we have a start but no proper end, the response might be truncated
                if end_idx == -1 or end_idx <= start_idx:
                    # Response is likely truncated, try to salvage what we can
                    json_text = response_text[start_idx:]
                    # Find the last complete object
                    last_complete = json_text.rfind('},')
                    if last_complete > 0:
                        json_text = json_text[:last_complete+1] + ']'
                else:
                    json_text = response_text[start_idx:end_idx+1]
                
                # Clean up common issues
                json_text = json_text.replace(',\n]', '\n]').replace(',]', ']')
                
                try:
                    endpoints = json.loads(json_text)
                    if isinstance(endpoints, list) and len(endpoints) > 0:
                        print(f"✅ Successfully parsed {len(endpoints)} endpoints")
                        return endpoints
                except json.JSONDecodeError as e:
                    # Try one more fix for truncated responses
                    if not json_text.rstrip().endswith(']'):
                        # Find last complete object and close array
                        last_brace = json_text.rfind('}')
                        if last_brace > 0:
                            json_text = json_text[:last_brace+1] + ']'
                            try:
                                endpoints = json.loads(json_text)
                                if isinstance(endpoints, list) and len(endpoints) > 0:
                                    print(f"✅ Recovered {len(endpoints)} endpoints from truncated response")
                                    return endpoints
                            except:
                                pass
                    print(f"⚠️ JSON decode error: {str(e)[:100]}")
            
            # If no valid JSON found, try to parse the entire response
            try:
                endpoints = json.loads(response_text)
                if isinstance(endpoints, list):
                    return endpoints
            except:
                pass
            
            print("⚠️ Could not extract valid JSON from response")
            print(f"Response preview: {response_text[:200]}...")
            return []
                
        except Exception as e:
            print(f"❌ Error generating endpoints: {e}")
            return []
    
    def _enhance_endpoints(self, endpoints: List[Dict], platform_name: str) -> List[Dict]:
        """Enhance and validate endpoints"""
        enhanced = []
        seen = set()
        
        for ep in endpoints:
            # Create unique key
            key = f"{ep.get('method', 'GET')}:{ep.get('endpoint', '')}"
            if key in seen:
                continue
            seen.add(key)
            
            # Ensure all required fields
            endpoint = {
                'method': ep.get('method', 'GET').upper(),
                'endpoint': ep.get('endpoint', '/unknown'),
                'operation': ep.get('operation', 'unknown_operation'),
                'description': ep.get('description', 'API operation'),
                'category': ep.get('category', 'General'),
                'parameters': ep.get('parameters', {})
            }
            
            # Add path parameters if not present
            if '{' in endpoint['endpoint']:
                import re
                path_params = re.findall(r'\{(\w+)\}', endpoint['endpoint'])
                for param in path_params:
                    if param not in endpoint['parameters']:
                        param_name = param.replace('_', ' ').title()
                        endpoint['parameters'][param] = f"string - {param_name} (required)"
            
            # Add common query parameters for list operations
            if endpoint['method'] == 'GET' and 'list' in endpoint['operation']:
                if 'page' not in endpoint['parameters']:
                    endpoint['parameters']['page'] = "number - Page number for pagination"
                if 'per_page' not in endpoint['parameters']:
                    endpoint['parameters']['per_page'] = "number - Items per page"
            
            enhanced.append(endpoint)
        
        return enhanced


# Convenience function for easy testing
async def generate_for_platform(platform_name: str) -> Dict[str, Any]:
    """Generate endpoints for a platform"""
    generator = ClaudeDirectGenerator()
    return await generator.generate_endpoints(platform_name)


if __name__ == "__main__":
    # Test the generator
    import asyncio
    
    async def test():
        platforms = ["Zoho Desk", "Razorpay", "Freshdesk"]
        
        for platform in platforms:
            print(f"\n{'='*70}")
            result = await generate_for_platform(platform)
            
            if result['success']:
                print(f"✅ Success for {platform}!")
                print(f"   Generated {result['total_endpoints']} endpoints")
                print(f"   Base URL: {result['base_url']}")
                
                # Save to file
                filename = f"{platform.lower().replace(' ', '_')}_endpoints.json"
                with open(filename, 'w') as f:
                    json.dump(result, f, indent=2)
                print(f"   Saved to {filename}")
            else:
                print(f"❌ Failed for {platform}: {result.get('error')}")
            
            await asyncio.sleep(1)  # Rate limiting
    
    asyncio.run(test())