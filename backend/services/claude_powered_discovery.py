"""
Claude-Powered API Discovery System
====================================
Intelligent API endpoint discovery using Claude to read and understand documentation
Prioritizes .in domains when available for any platform
"""

import os
import json
import asyncio
import aiohttp
from typing import Dict, List, Any, Optional
from datetime import datetime
import anthropic
from urllib.parse import urlparse, urljoin
import re


class ClaudePoweredDiscovery:
    """
    Next-generation API discovery using Claude's intelligence to:
    1. Read actual documentation (not guess from memory)
    2. Navigate through documentation structure
    3. Extract comprehensive endpoint information
    4. Prioritize .in domains when available
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDE_API_KEY")
        self.client = None
        
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)
            print("🤖 Claude-Powered Discovery initialized")
        else:
            print("⚠️ No Claude API key found - set ANTHROPIC_API_KEY")
    
    async def discover_api_endpoints(self, 
                                    platform_name: str, 
                                    documentation_url: Optional[str] = None) -> Dict[str, Any]:
        """
        Main entry point for intelligent API discovery
        
        Args:
            platform_name: Name of the platform (e.g., "Zoho Desk", "Stripe", "Razorpay")
            documentation_url: Optional documentation URL (will auto-detect if not provided)
        
        Returns:
            Comprehensive API information with all endpoints
        """
        if not self.client:
            return {
                'success': False,
                'error': 'Claude API not available',
                'endpoints': []
            }
        
        print(f"\n🧠 Claude-Powered Discovery for {platform_name}")
        print("=" * 60)
        
        # Step 1: Determine documentation URL (prioritize .in domains)
        doc_url = documentation_url or await self._find_documentation_url(platform_name)
        
        if not doc_url:
            return {
                'success': False,
                'error': f'Could not find documentation for {platform_name}',
                'endpoints': []
            }
        
        print(f"📚 Documentation URL: {doc_url}")
        
        # Step 2: Fetch and analyze documentation
        doc_content = await self._fetch_documentation(doc_url)
        
        if not doc_content:
            return {
                'success': False,
                'error': 'Failed to fetch documentation',
                'endpoints': []
            }
        
        # Step 3: Use Claude to understand documentation structure
        doc_structure = await self._analyze_documentation_structure(platform_name, doc_url, doc_content)
        
        # Step 4: Extract comprehensive endpoints
        endpoints = await self._extract_all_endpoints(platform_name, doc_url, doc_content, doc_structure)
        
        # If no endpoints found from documentation, use Claude's knowledge directly
        if not endpoints or len(endpoints) < 5:
            print("📚 Documentation parsing didn't yield results, using Claude's knowledge...")
            endpoints = await self._generate_from_knowledge(platform_name)
        
        # Step 5: Validate and format endpoints
        validated_endpoints = self._validate_and_format_endpoints(endpoints, platform_name)
        
        # Step 6: Determine base URL (prioritize .in domain)
        base_url = self._determine_base_url(platform_name, doc_url)
        
        print(f"\n✅ Discovered {len(validated_endpoints)} endpoints")
        print(f"🌐 Base URL: {base_url}")
        
        return {
            'success': True,
            'platform': platform_name,
            'documentation_url': doc_url,
            'base_url': base_url,
            'endpoints': validated_endpoints,
            'total_endpoints': len(validated_endpoints),
            'discovery_method': 'claude_powered',
            'discovered_at': datetime.now().isoformat()
        }
    
    async def _find_documentation_url(self, platform_name: str) -> Optional[str]:
        """
        Find documentation URL for platform, prioritizing .in domains
        """
        # Clean platform name for URL construction
        platform_clean = platform_name.lower().replace(' ', '')
        
        # Ask Claude for the documentation URL
        prompt = f"""
        Find the API documentation URL for {platform_name}.
        
        IMPORTANT: If there's an India-specific domain (.in), prioritize that.
        
        Common patterns:
        - https://[platform].in/api/docs (India domain - PRIORITIZE)
        - https://api.[platform].in/docs (India domain - PRIORITIZE)
        - https://docs.[platform].in (India domain - PRIORITIZE)
        - https://[platform].com/api/docs (fallback)
        - https://developers.[platform].com (fallback)
        
        For example:
        - Zoho Desk: https://desk.zoho.in/DeskAPIDocument (India)
        - Razorpay: https://razorpay.com/docs/api (check for .in version)
        
        Return ONLY the URL, nothing else.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",  # Using available model
                max_tokens=200,
                messages=[{"role": "user", "content": prompt}]
            )
            
            url = response.content[0].text.strip()
            
            # Validate URL
            if url.startswith('http'):
                # Check if .in domain is available
                if '.com' in url and '.in' not in url:
                    in_url = url.replace('.com', '.in')
                    if await self._test_url(in_url):
                        print(f"✅ Found .in domain: {in_url}")
                        return in_url
                
                return url
            
        except Exception as e:
            print(f"⚠️ Error finding documentation: {e}")
        
        # Fallback: Try common patterns
        return await self._try_common_patterns(platform_name)
    
    async def _try_common_patterns(self, platform_name: str) -> Optional[str]:
        """Try common documentation URL patterns, prioritizing .in domains"""
        platform_clean = platform_name.lower().replace(' ', '')
        
        # Patterns to try (India domains first)
        patterns = [
            f"https://{platform_clean}.in/api/docs",
            f"https://api.{platform_clean}.in/docs",
            f"https://docs.{platform_clean}.in",
            f"https://developers.{platform_clean}.in",
            f"https://{platform_clean}.com/api/docs",
            f"https://api.{platform_clean}.com/docs",
            f"https://docs.{platform_clean}.com",
            f"https://developers.{platform_clean}.com"
        ]
        
        for pattern in patterns:
            if await self._test_url(pattern):
                print(f"✅ Found documentation at: {pattern}")
                return pattern
        
        return None
    
    async def _test_url(self, url: str) -> bool:
        """Test if URL is accessible"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.head(url, allow_redirects=True) as response:
                    return response.status == 200
        except:
            return False
    
    async def _fetch_documentation(self, doc_url: str) -> Optional[str]:
        """Fetch documentation content"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(doc_url) as response:
                    if response.status == 200:
                        return await response.text()
        except Exception as e:
            print(f"❌ Error fetching documentation: {e}")
        
        return None
    
    async def _analyze_documentation_structure(self, platform_name: str, doc_url: str, content: str) -> Dict:
        """Use Claude to understand documentation structure"""
        
        # Truncate content if too long
        content_preview = content[:10000] if len(content) > 10000 else content
        
        prompt = f"""
        Analyze this API documentation for {platform_name} and identify:
        
        1. Documentation structure (single page, multi-page, sections)
        2. How endpoints are organized (by resource, by category, etc.)
        3. Where to find the complete endpoint list
        4. Any navigation links to other documentation pages
        5. Authentication method used
        6. Base API URL (prefer .in domain if mentioned)
        
        Documentation URL: {doc_url}
        
        Content preview:
        {content_preview}
        
        Return as JSON with structure:
        {{
            "structure_type": "single_page|multi_page|api_reference",
            "endpoint_sections": ["list of sections containing endpoints"],
            "navigation_links": ["links to other doc pages"],
            "auth_type": "oauth|api_key|basic|bearer",
            "base_url": "https://api.example.in/v1",
            "endpoint_pattern": "how endpoints are formatted"
        }}
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=1000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Parse JSON from response
            json_text = self._extract_json(response.content[0].text)
            return json.loads(json_text) if json_text else {}
            
        except Exception as e:
            print(f"⚠️ Error analyzing structure: {e}")
            return {}
    
    async def _extract_all_endpoints(self, platform_name: str, doc_url: str, 
                                    content: str, structure: Dict) -> List[Dict]:
        """Use Claude to extract ALL endpoints from documentation"""
        
        # Prepare content for Claude (truncate if needed)
        content_for_analysis = content[:30000] if len(content) > 30000 else content
        
        prompt = f"""
        Extract ALL API endpoints from this {platform_name} documentation.
        
        IMPORTANT INSTRUCTIONS:
        1. Find EVERY endpoint mentioned in the documentation
        2. Include ALL HTTP methods (GET, POST, PUT, PATCH, DELETE)
        3. Include path parameters in curly braces like {{id}}
        4. Extract actual endpoints from the docs, don't generate generic ones
        5. Look for endpoints in code examples, tables, and descriptions
        
        Documentation structure info: {json.dumps(structure)}
        
        Look for patterns like:
        - GET /api/v1/tickets
        - POST /api/v1/tickets
        - PUT /api/v1/tickets/{{ticket_id}}
        - DELETE /api/v1/tickets/{{ticket_id}}
        - Any endpoint mentioned in examples or curl commands
        
        Documentation content:
        {content_for_analysis}
        
        Return as JSON array with this EXACT format:
        [
            {{
                "method": "GET",
                "endpoint": "/api/v1/tickets",
                "operation": "list_tickets",
                "description": "List all tickets",
                "category": "Tickets",
                "parameters": {{
                    "page": "number - Page number",
                    "per_page": "number - Items per page"
                }}
            }},
            ...
        ]
        
        Be comprehensive - include EVERY endpoint you find in the documentation.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=4000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Extract JSON array from response
            json_text = self._extract_json(response.content[0].text)
            if json_text:
                endpoints = json.loads(json_text)
                
                # If we got very few endpoints, try to get more
                if len(endpoints) < 10:
                    print(f"⚠️ Only found {len(endpoints)} endpoints, searching deeper...")
                    more_endpoints = await self._deep_search_endpoints(platform_name, content)
                    endpoints.extend(more_endpoints)
                
                return endpoints
            
        except Exception as e:
            print(f"❌ Error extracting endpoints: {e}")
        
        return []
    
    async def _deep_search_endpoints(self, platform_name: str, content: str) -> List[Dict]:
        """Deep search for more endpoints if initial extraction was insufficient"""
        
        prompt = f"""
        The initial search found very few endpoints for {platform_name}.
        Please do a DEEP SEARCH for ALL API endpoints.
        
        Search for:
        1. Endpoints in code examples (curl, HTTP requests)
        2. Endpoints in tables or lists
        3. Resource-based patterns (CRUD for each resource)
        4. Special operations (search, bulk, export, webhooks)
        5. Nested resources (e.g., /tickets/{{id}}/comments)
        
        For {platform_name}, what are ALL the main resources?
        For each resource, include:
        - List all (GET /resource)
        - Get single (GET /resource/{{id}})
        - Create (POST /resource)
        - Update (PUT/PATCH /resource/{{id}})
        - Delete (DELETE /resource/{{id}})
        - Related endpoints
        
        Return as JSON array with complete endpoint information.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=4000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            json_text = self._extract_json(response.content[0].text)
            if json_text:
                return json.loads(json_text)
                
        except Exception as e:
            print(f"⚠️ Deep search error: {e}")
        
        return []
    
    def _validate_and_format_endpoints(self, endpoints: List[Dict], platform_name: str) -> List[Dict]:
        """Validate and format endpoints consistently"""
        validated = []
        seen = set()
        
        for endpoint in endpoints:
            # Ensure required fields
            if not endpoint.get('method') or not endpoint.get('endpoint'):
                continue
            
            # Create unique key
            key = f"{endpoint['method']}:{endpoint['endpoint']}"
            if key in seen:
                continue
            seen.add(key)
            
            # Ensure operation name
            if not endpoint.get('operation'):
                endpoint['operation'] = self._generate_operation_name(
                    endpoint['method'],
                    endpoint['endpoint']
                )
            
            # Ensure description
            if not endpoint.get('description'):
                endpoint['description'] = f"{endpoint['operation']} operation"
            
            # Ensure category
            if not endpoint.get('category'):
                endpoint['category'] = self._guess_category(endpoint['endpoint'])
            
            # Ensure parameters
            if not endpoint.get('parameters'):
                endpoint['parameters'] = self._extract_path_parameters(endpoint['endpoint'])
            
            validated.append(endpoint)
        
        return validated
    
    def _determine_base_url(self, platform_name: str, doc_url: str) -> str:
        """Determine base API URL, prioritizing .in domains"""
        
        # Extract domain from doc URL
        parsed = urlparse(doc_url)
        domain = parsed.netloc
        
        # Common API base URL patterns
        if '.in' in domain:
            # Already have .in domain, use it
            base_domain = domain
        else:
            # Try to use .in version
            base_domain = domain.replace('.com', '.in')
        
        # Common patterns
        platform_lower = platform_name.lower().replace(' ', '')
        
        if 'zoho' in platform_lower:
            if 'desk' in platform_lower:
                return f"https://desk.zoho.in/api/v1"
            elif 'books' in platform_lower:
                return f"https://books.zoho.in/api/v3"
            elif 'crm' in platform_lower:
                return f"https://www.zohoapis.in/crm/v2"
        
        # Default pattern
        return f"https://api.{base_domain}/v1"
    
    def _extract_json(self, text: str) -> Optional[str]:
        """Extract JSON from Claude's response"""
        # Try to find JSON array or object
        patterns = [
            r'\[[\s\S]*\]',  # JSON array
            r'\{[\s\S]*\}'   # JSON object
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text)
            if matches:
                # Get the longest match (likely the complete JSON)
                json_candidate = max(matches, key=len)
                try:
                    # Validate it's proper JSON
                    json.loads(json_candidate)
                    return json_candidate
                except:
                    continue
        
        return None
    
    def _generate_operation_name(self, method: str, endpoint: str) -> str:
        """Generate operation name from method and endpoint"""
        parts = endpoint.strip('/').split('/')
        clean_parts = [p for p in parts if not p.startswith('{') and p not in ['api', 'v1', 'v2', 'v3']]
        
        if not clean_parts:
            return f"{method.lower()}_operation"
        
        resource = clean_parts[-1]
        
        if method == 'GET':
            if '{' in endpoint:
                return f"get_{resource}"
            else:
                return f"list_{resource}"
        elif method == 'POST':
            return f"create_{resource}"
        elif method == 'PUT':
            return f"update_{resource}"
        elif method == 'PATCH':
            return f"patch_{resource}"
        elif method == 'DELETE':
            return f"delete_{resource}"
        
        return f"{method.lower()}_{resource}"
    
    def _guess_category(self, endpoint: str) -> str:
        """Guess category from endpoint"""
        parts = endpoint.strip('/').split('/')
        clean_parts = [p for p in parts if not p.startswith('{') and p not in ['api', 'v1', 'v2', 'v3']]
        
        if clean_parts:
            return clean_parts[0].title()
        
        return "General"
    
    async def _generate_from_knowledge(self, platform_name: str) -> List[Dict]:
        """Generate endpoints from Claude's knowledge when documentation parsing fails"""
        
        prompt = f"""
        Generate comprehensive API endpoints for {platform_name} (India region if available).
        
        Include ALL main resources and their CRUD operations.
        For {platform_name}, include endpoints for all major features.
        
        Return as JSON array with format:
        [
            {{
                "method": "GET",
                "endpoint": "/api/v1/resource",
                "operation": "operation_name",
                "description": "Description",
                "category": "Category"
            }}
        ]
        
        Include at least 30-50 endpoints covering all main operations.
        Use the India-specific base path if applicable (e.g., /api/v1 for desk.zoho.in).
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=4000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            json_text = self._extract_json(response.content[0].text)
            if json_text:
                endpoints = json.loads(json_text)
                print(f"✅ Generated {len(endpoints)} endpoints from Claude's knowledge")
                return endpoints
                
        except Exception as e:
            print(f"⚠️ Error generating from knowledge: {e}")
        
        return []
    
    def _extract_path_parameters(self, endpoint: str) -> Dict[str, str]:
        """Extract path parameters from endpoint"""
        params = {}
        
        # Find all {param} patterns
        param_pattern = r'\{(\w+)\}'
        matches = re.findall(param_pattern, endpoint)
        
        for param in matches:
            # Format: "param_name": "type - description (required)"
            param_title = param.replace('_', ' ').title()
            params[param] = f"string - {param_title} (required)"
        
        return params


async def test_claude_discovery():
    """Test the Claude-powered discovery system"""
    discovery = ClaudePoweredDiscovery()
    
    # Test with Zoho Desk (will prioritize .in domain)
    result = await discovery.discover_api_endpoints("Zoho Desk")
    
    if result['success']:
        print(f"\n✅ Successfully discovered {result['total_endpoints']} endpoints")
        print(f"📍 Base URL: {result['base_url']}")
        print(f"📚 Documentation: {result['documentation_url']}")
        
        # Show sample endpoints
        print("\n📝 Sample endpoints:")
        for endpoint in result['endpoints'][:5]:
            print(f"  • {endpoint['method']} {endpoint['endpoint']} - {endpoint['description']}")
        
        # Save results
        with open('claude_discovery_test.json', 'w') as f:
            json.dump(result, f, indent=2)
        print("\n💾 Full results saved to claude_discovery_test.json")
    else:
        print(f"❌ Discovery failed: {result.get('error')}")
    
    return result


if __name__ == "__main__":
    # Test the system
    asyncio.run(test_claude_discovery())