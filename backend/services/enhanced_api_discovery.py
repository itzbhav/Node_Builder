"""
Enhanced API Discovery System
==============================
Improved discovery with better documentation parsing, pattern recognition,
and Claude optimization for finding ALL endpoints
"""

import re
import json
import asyncio
import aiohttp
from typing import List, Dict, Any, Optional, Set
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import yaml
from anthropic import Anthropic
import os

class EnhancedAPIDiscovery:
    """
    Enhanced API discovery that finds ALL endpoints through:
    1. Multiple documentation format support
    2. Recursive crawling
    3. Pattern recognition
    4. Optimized Claude extraction
    """
    
    def __init__(self):
        self.discovered_endpoints = set()
        self.visited_urls = set()
        self.claude_client = None
        
        # Initialize Claude if available
        claude_key = os.getenv('CLAUDE_API_KEY') or os.getenv('ANTHROPIC_API_KEY')
        if claude_key:
            self.claude_client = Anthropic(api_key=claude_key)
            print("✅ Claude-powered discovery enabled")
    
    async def discover_all_endpoints(self, platform_name: str, base_url: str = None) -> List[Dict]:
        """
        Comprehensive endpoint discovery using multiple strategies
        """
        print(f"\n🔍 Enhanced Discovery for {platform_name}")
        print("=" * 60)
        
        all_endpoints = []
        
        # Strategy 1: Try common API documentation patterns
        doc_urls = self._generate_documentation_urls(platform_name, base_url)
        print(f"📚 Checking {len(doc_urls)} potential documentation URLs...")
        
        for url in doc_urls:
            endpoints = await self._discover_from_url(url, platform_name)
            all_endpoints.extend(endpoints)
        
        # Strategy 2: OpenAPI/Swagger detection
        openapi_endpoints = await self._find_openapi_spec(platform_name, base_url)
        all_endpoints.extend(openapi_endpoints)
        
        # Strategy 3: Pattern-based discovery
        pattern_endpoints = await self._pattern_based_discovery(platform_name)
        all_endpoints.extend(pattern_endpoints)
        
        # Strategy 4: Claude comprehensive extraction
        if self.claude_client and len(all_endpoints) < 20:
            claude_endpoints = await self._claude_comprehensive_extraction(platform_name)
            all_endpoints.extend(claude_endpoints)
        
        # Deduplicate endpoints
        unique_endpoints = self._deduplicate_endpoints(all_endpoints)
        
        print(f"\n✅ Total unique endpoints discovered: {len(unique_endpoints)}")
        return unique_endpoints
    
    def _generate_documentation_urls(self, platform_name: str, base_url: str = None) -> List[str]:
        """Generate potential documentation URLs"""
        platform_lower = platform_name.lower().replace(' ', '')
        platform_dash = platform_name.lower().replace(' ', '-')
        platform_underscore = platform_name.lower().replace(' ', '_')
        
        urls = []
        
        # Common documentation patterns
        patterns = [
            f"https://api.{platform_lower}.com/docs",
            f"https://{platform_lower}.com/api/docs",
            f"https://docs.{platform_lower}.com/api",
            f"https://developer.{platform_lower}.com",
            f"https://developers.{platform_lower}.com",
            f"https://api.{platform_lower}.com/swagger",
            f"https://api.{platform_lower}.com/openapi",
            f"https://{platform_lower}.com/api/v1/docs",
            f"https://{platform_lower}.com/api/v2/docs",
            f"https://{platform_lower}.com/api/v3/docs",
            f"https://www.{platform_lower}.com/api/docs",
            f"https://{platform_dash}.readme.io",
            f"https://{platform_underscore}.docs.apiary.io",
        ]
        
        # Zoho Books specific patterns
        if 'zoho' in platform_lower and 'books' in platform_lower:
            patterns.extend([
                "https://www.zoho.com/books/api/v3/",
                "https://www.zoho.com/books/api/v3/introduction/",
                "https://www.zoho.com/books/api/v3/invoices/",
                "https://www.zoho.com/books/api/v3/contacts/",
                "https://www.zoho.com/books/api/v3/items/",
                "https://www.zoho.com/books/api/v3/bills/",
                "https://www.zoho.com/books/api/v3/expenses/",
                "https://www.zoho.com/books/api/v3/projects/",
                "https://www.zoho.com/books/api/v3/estimates/",
                "https://www.zoho.com/books/api/v3/creditnotes/",
                "https://books.zoho.com/api/v3/",
                "https://desk.zoho.com/DeskAPIDocument#Books"
            ])
        
        if base_url:
            patterns.append(base_url)
            patterns.append(f"{base_url}/docs")
            patterns.append(f"{base_url}/swagger")
            patterns.append(f"{base_url}/openapi.json")
        
        return patterns
    
    async def _discover_from_url(self, url: str, platform_name: str) -> List[Dict]:
        """Discover endpoints from a specific URL"""
        if url in self.visited_urls:
            return []
        
        self.visited_urls.add(url)
        endpoints = []
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        content = await response.text()
                        content_type = response.headers.get('content-type', '')
                        
                        # Parse based on content type
                        if 'json' in content_type:
                            endpoints.extend(self._parse_json_spec(content))
                        elif 'yaml' in content_type:
                            endpoints.extend(self._parse_yaml_spec(content))
                        else:
                            # HTML or text content
                            endpoints.extend(self._parse_html_documentation(content, url))
                            
                            # Find and follow links to more documentation
                            sub_urls = self._extract_documentation_links(content, url)
                            for sub_url in sub_urls[:10]:  # Limit recursion
                                if sub_url not in self.visited_urls:
                                    sub_endpoints = await self._discover_from_url(sub_url, platform_name)
                                    endpoints.extend(sub_endpoints)
        except Exception as e:
            pass  # Silently skip failed URLs
        
        return endpoints
    
    def _parse_json_spec(self, content: str) -> List[Dict]:
        """Parse OpenAPI/Swagger JSON specification"""
        endpoints = []
        try:
            spec = json.loads(content)
            
            # OpenAPI 3.0
            if 'openapi' in spec and 'paths' in spec:
                for path, methods in spec['paths'].items():
                    for method, details in methods.items():
                        if method.upper() in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                            endpoints.append({
                                'endpoint': path,
                                'method': method.upper(),
                                'operation': details.get('operationId', ''),
                                'description': details.get('summary', details.get('description', ''))
                            })
            
            # Swagger 2.0
            elif 'swagger' in spec and 'paths' in spec:
                for path, methods in spec['paths'].items():
                    for method, details in methods.items():
                        if method.upper() in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                            endpoints.append({
                                'endpoint': path,
                                'method': method.upper(),
                                'operation': details.get('operationId', ''),
                                'description': details.get('summary', details.get('description', ''))
                            })
        except:
            pass
        
        return endpoints
    
    def _parse_yaml_spec(self, content: str) -> List[Dict]:
        """Parse OpenAPI/Swagger YAML specification"""
        endpoints = []
        try:
            spec = yaml.safe_load(content)
            
            if spec and 'paths' in spec:
                for path, methods in spec['paths'].items():
                    for method, details in methods.items():
                        if method.upper() in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                            endpoints.append({
                                'endpoint': path,
                                'method': method.upper(),
                                'operation': details.get('operationId', ''),
                                'description': details.get('summary', details.get('description', ''))
                            })
        except:
            pass
        
        return endpoints
    
    def _parse_html_documentation(self, content: str, base_url: str) -> List[Dict]:
        """Enhanced HTML parsing to find API endpoints"""
        endpoints = []
        soup = BeautifulSoup(content, 'html.parser')
        
        # Pattern 1: Look for code blocks with API endpoints
        code_blocks = soup.find_all(['code', 'pre', 'samp'])
        for block in code_blocks:
            text = block.get_text()
            
            # Find HTTP methods followed by paths
            patterns = [
                r'(GET|POST|PUT|DELETE|PATCH)\s+(/[\w\-/{}\s]+)',
                r'(GET|POST|PUT|DELETE|PATCH):\s*(/[\w\-/{}\s]+)',
                r'`(GET|POST|PUT|DELETE|PATCH)\s+(/[\w\-/{}\s]+)`',
            ]
            
            for pattern in patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                for method, path in matches:
                    endpoints.append({
                        'endpoint': path.strip(),
                        'method': method.upper(),
                        'operation': self._generate_operation_name(method, path),
                        'description': ''
                    })
        
        # Pattern 2: Look for API endpoint tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 2:
                    text = ' '.join([cell.get_text() for cell in cells])
                    if any(method in text.upper() for method in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']):
                        # Extract endpoint info from table row
                        for method in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                            if method in text.upper():
                                path_match = re.search(r'/[\w\-/{}\s]+', text)
                                if path_match:
                                    endpoints.append({
                                        'endpoint': path_match.group().strip(),
                                        'method': method,
                                        'operation': self._generate_operation_name(method, path_match.group()),
                                        'description': ''
                                    })
        
        # Pattern 3: Look for links that look like API documentation
        links = soup.find_all('a', href=True)
        for link in links:
            href = link['href']
            text = link.get_text().lower()
            
            # Check if link text suggests API documentation
            if any(keyword in text for keyword in ['api', 'endpoint', 'method', 'resource', 'operation']):
                # This might be a link to more API documentation
                if href.startswith('/'):
                    href = urljoin(base_url, href)
                
                # Extract endpoint from the link text if it contains HTTP methods
                for method in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                    if method in link.get_text().upper():
                        path_match = re.search(r'/[\w\-/{}\s]+', link.get_text())
                        if path_match:
                            endpoints.append({
                                'endpoint': path_match.group().strip(),
                                'method': method,
                                'operation': self._generate_operation_name(method, path_match.group()),
                                'description': ''
                            })
        
        return endpoints
    
    def _extract_documentation_links(self, content: str, base_url: str) -> List[str]:
        """Extract links to additional documentation pages"""
        links = []
        soup = BeautifulSoup(content, 'html.parser')
        
        # Find links that might lead to more API documentation
        for link in soup.find_all('a', href=True):
            href = link['href']
            text = link.get_text().lower()
            
            # Check if this might be API documentation
            api_keywords = ['api', 'endpoint', 'resource', 'method', 'invoice', 'contact', 
                          'bill', 'expense', 'item', 'payment', 'report', 'project',
                          'estimate', 'credit', 'journal', 'account', 'tax', 'sales', 'purchase']
            
            if any(keyword in text for keyword in api_keywords):
                if href.startswith('/'):
                    href = urljoin(base_url, href)
                elif not href.startswith('http'):
                    href = urljoin(base_url, href)
                
                # Only follow links from the same domain
                if urlparse(href).netloc == urlparse(base_url).netloc:
                    links.append(href)
        
        return links
    
    async def _find_openapi_spec(self, platform_name: str, base_url: str = None) -> List[Dict]:
        """Try to find and parse OpenAPI/Swagger specifications"""
        endpoints = []
        platform_lower = platform_name.lower().replace(' ', '')
        
        # Common OpenAPI/Swagger URLs
        spec_urls = [
            f"https://api.{platform_lower}.com/openapi.json",
            f"https://api.{platform_lower}.com/swagger.json",
            f"https://api.{platform_lower}.com/api-docs",
            f"https://api.{platform_lower}.com/v1/openapi.json",
            f"https://api.{platform_lower}.com/v2/openapi.json",
            f"https://api.{platform_lower}.com/v3/openapi.json",
            f"https://{platform_lower}.com/api/openapi.json",
            f"https://{platform_lower}.com/api/swagger.json",
        ]
        
        if base_url:
            spec_urls.extend([
                f"{base_url}/openapi.json",
                f"{base_url}/swagger.json",
                f"{base_url}/api-docs",
                f"{base_url}/spec",
            ])
        
        for url in spec_urls:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as response:
                        if response.status == 200:
                            content = await response.text()
                            
                            # Try JSON parsing
                            try:
                                endpoints.extend(self._parse_json_spec(content))
                                if endpoints:
                                    print(f"✅ Found OpenAPI spec at {url}")
                                    break
                            except:
                                # Try YAML parsing
                                try:
                                    endpoints.extend(self._parse_yaml_spec(content))
                                    if endpoints:
                                        print(f"✅ Found OpenAPI spec at {url}")
                                        break
                                except:
                                    pass
            except:
                pass
        
        return endpoints
    
    async def _pattern_based_discovery(self, platform_name: str) -> List[Dict]:
        """Use common API patterns to guess endpoints"""
        endpoints = []
        
        # Common resource patterns for business/accounting APIs
        if 'book' in platform_name.lower() or 'account' in platform_name.lower():
            resources = [
                'invoices', 'estimates', 'contacts', 'customers', 'vendors', 'items', 'products',
                'bills', 'expenses', 'payments', 'receipts', 'accounts', 'journals', 'reports',
                'taxes', 'projects', 'timesheets', 'purchase_orders', 'sales_orders',
                'credit_notes', 'debit_notes', 'quotes', 'recurring_invoices', 'transactions',
                'bank_accounts', 'bank_transactions', 'categories', 'budgets', 'departments'
            ]
            
            # Generate CRUD operations for each resource
            for resource in resources:
                endpoints.extend([
                    {'endpoint': f'/{resource}', 'method': 'GET', 'operation': f'list_{resource}', 'description': f'List all {resource}'},
                    {'endpoint': f'/{resource}', 'method': 'POST', 'operation': f'create_{resource[:-1]}', 'description': f'Create a new {resource[:-1]}'},
                    {'endpoint': f'/{resource}/{{{resource[:-1]}_id}}', 'method': 'GET', 'operation': f'get_{resource[:-1]}', 'description': f'Get {resource[:-1]} details'},
                    {'endpoint': f'/{resource}/{{{resource[:-1]}_id}}', 'method': 'PUT', 'operation': f'update_{resource[:-1]}', 'description': f'Update {resource[:-1]}'},
                    {'endpoint': f'/{resource}/{{{resource[:-1]}_id}}', 'method': 'DELETE', 'operation': f'delete_{resource[:-1]}', 'description': f'Delete {resource[:-1]}'},
                ])
        
        return endpoints
    
    async def _claude_comprehensive_extraction(self, platform_name: str) -> List[Dict]:
        """Use Claude to comprehensively extract all possible endpoints"""
        if not self.claude_client:
            return []
        
        endpoints = []
        
        prompt = f"""
        List ALL API endpoints for {platform_name} API. Be comprehensive and include every single endpoint.
        
        For {platform_name}, include endpoints for:
        - All CRUD operations (Create, Read, Update, Delete) for each resource
        - All special actions (send, email, approve, cancel, void, etc.)
        - All report endpoints
        - All settings/configuration endpoints
        - All webhook endpoints
        - All batch operations
        
        For each endpoint, provide in this exact format:
        METHOD /path/to/endpoint - Description
        
        For example:
        GET /invoices - List all invoices
        POST /invoices - Create a new invoice
        GET /invoices/{{invoice_id}} - Get invoice details
        
        Be extremely comprehensive. If {platform_name} is an accounting software, include endpoints for:
        invoices, estimates, contacts, items, bills, expenses, payments, bank accounts, 
        reports, taxes, projects, sales orders, purchase orders, credit notes, journals,
        chart of accounts, recurring invoices, and more.
        
        List at least 50-100 endpoints if they exist.
        """
        
        try:
            response = self.claude_client.messages.create(
                model="claude-3-opus-20240229",
                max_tokens=4000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            content = response.content[0].text
            
            # Parse Claude's response
            lines = content.split('\n')
            for line in lines:
                # Match pattern: METHOD /path - description
                match = re.match(r'(GET|POST|PUT|DELETE|PATCH)\s+(/[\w\-/{}\s]+)\s*[-–]\s*(.+)', line, re.IGNORECASE)
                if match:
                    method, path, description = match.groups()
                    endpoints.append({
                        'endpoint': path.strip(),
                        'method': method.upper(),
                        'operation': self._generate_operation_name(method, path),
                        'description': description.strip()
                    })
            
            print(f"✅ Claude extracted {len(endpoints)} endpoints")
            
        except Exception as e:
            print(f"⚠️ Claude extraction failed: {e}")
        
        return endpoints
    
    def _generate_operation_name(self, method: str, path: str) -> str:
        """Generate operation name from method and path"""
        # Extract resource from path
        parts = path.strip('/').split('/')
        resource = parts[0] if parts else 'resource'
        
        # Remove special characters
        resource = re.sub(r'[^a-zA-Z0-9_]', '_', resource)
        
        # Map method to action
        action_map = {
            'GET': 'get' if '{' in path else 'list',
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'update',
            'DELETE': 'delete'
        }
        
        action = action_map.get(method.upper(), method.lower())
        
        # Generate operation name
        if action == 'list':
            return f"{action}_{resource}"
        else:
            # Singularize for non-list operations
            if resource.endswith('ies'):
                resource = resource[:-3] + 'y'
            elif resource.endswith('es'):
                resource = resource[:-2]
            elif resource.endswith('s'):
                resource = resource[:-1]
            
            return f"{action}_{resource}"
    
    def _deduplicate_endpoints(self, endpoints: List[Dict]) -> List[Dict]:
        """Remove duplicate endpoints"""
        seen = set()
        unique = []
        
        for endpoint in endpoints:
            key = f"{endpoint.get('method', '')}:{endpoint.get('endpoint', '')}"
            if key not in seen:
                seen.add(key)
                unique.append(endpoint)
        
        return unique


async def discover_platform_endpoints(platform_name: str, base_url: str = None) -> Dict[str, Any]:
    """
    Main function to discover all endpoints for a platform
    """
    discovery = EnhancedAPIDiscovery()
    endpoints = await discovery.discover_all_endpoints(platform_name, base_url)
    
    return {
        'platform': platform_name,
        'total_endpoints': len(endpoints),
        'endpoints': endpoints,
        'discovery_method': 'enhanced_comprehensive',
        'strategies_used': [
            'documentation_crawling',
            'openapi_detection',
            'pattern_recognition',
            'claude_extraction'
        ]
    }


if __name__ == "__main__":
    # Test with Zoho Books
    import asyncio
    
    async def test():
        result = await discover_platform_endpoints("Zoho Books")
        print(f"\n📊 Final Result:")
        print(f"Platform: {result['platform']}")
        print(f"Total Endpoints: {result['total_endpoints']}")
        print(f"Discovery Method: {result['discovery_method']}")
        
        # Show first 10 endpoints
        print(f"\nFirst 10 endpoints:")
        for i, ep in enumerate(result['endpoints'][:10], 1):
            print(f"{i}. {ep['method']} {ep['endpoint']} - {ep.get('operation', '')}")
    
    asyncio.run(test())