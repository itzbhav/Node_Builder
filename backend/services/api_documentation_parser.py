#!/usr/bin/env python3
"""
API Documentation Parser - SMART EXTRACTION ENGINE
================================================
Automatically extracts API information from documentation to generate working integrations

GOAL: 60%+ success rate with ZERO manual fixes needed!
"""

import json
import re
import asyncio
import aiohttp
from typing import Dict, List, Any, Optional, Tuple
from urllib.parse import urljoin, urlparse
import yaml


class APIDocumentationParser:
    """
    SMART API Documentation Parser
    
    INPUT: API documentation URL or OpenAPI spec
    OUTPUT: Complete API information for perfect code generation
    
    CAPABILITIES:
    - Parse OpenAPI/Swagger specs automatically
    - Extract endpoint URLs (fix 404 errors)
    - Identify required fields (fix 400 errors) 
    - Detect authentication patterns
    - Handle regional API variations
    """
    
    def __init__(self):
        self.session = None
        self.known_patterns = {
            'openapi_indicators': [
                'openapi', 'swagger', 'spec', 'api-docs', 
                'v1/swagger', 'v2/swagger', 'v3/swagger',
                'docs/swagger', 'api/swagger'
            ],
            'doc_indicators': [
                'docs', 'documentation', 'reference', 'api-reference',
                'developers', 'dev', 'guide', 'manual'
            ]
        }
    
    async def parse_api_documentation(self, 
                                    platform_name: str,
                                    doc_url: Optional[str] = None,
                                    spec_url: Optional[str] = None) -> Dict[str, Any]:
        """
        MAIN ENTRY POINT: Parse any API documentation
        
        Returns complete API information for perfect integration generation
        """
        print(f"🔍 SMART PARSING: {platform_name}")
        
        # Use Claude Comprehensive Generator as PRIMARY method (most comprehensive)
        try:
            try:
                from .claude_comprehensive_generator import ClaudeComprehensiveGenerator
            except ImportError:
                from claude_comprehensive_generator import ClaudeComprehensiveGenerator
            
            claude_generator = ClaudeComprehensiveGenerator()
            
            if claude_generator.client:
                print("🧠 Using Claude Comprehensive Generator for complete endpoint coverage...")
                result = await claude_generator.generate_all_endpoints(platform_name)
                
                if result.get('success') and result.get('endpoints'):
                    print(f"✅ Claude generated {len(result['endpoints'])} comprehensive endpoints!")
                    # Add documentation_url if provided
                    if doc_url:
                        result['documentation_url'] = doc_url
                    return result
                else:
                    print("⚠️ Comprehensive generation failed, trying simpler approach...")
        except Exception as e:
            print(f"⚠️ Claude Comprehensive Generator not available: {e}")
            
        # Fallback to simple Claude Direct Generator
        try:
            try:
                from .claude_direct_generator import ClaudeDirectGenerator
            except ImportError:
                from claude_direct_generator import ClaudeDirectGenerator
            
            claude_generator = ClaudeDirectGenerator()
            
            if claude_generator.client:
                print("🧠 Using Claude Direct Generator as fallback...")
                result = await claude_generator.generate_endpoints(platform_name)
                
                if result.get('success') and result.get('endpoints'):
                    print(f"✅ Claude generated {len(result['endpoints'])} endpoints!")
                    if doc_url:
                        result['documentation_url'] = doc_url
                    return result
        except Exception as e:
            print(f"⚠️ Claude Direct Generator not available: {e}")
        
        # Fallback to original methods if Claude is not available
        try:
            async with aiohttp.ClientSession() as session:
                self.session = session
                
                # Try multiple discovery methods
                api_info = await self._discover_api_info(platform_name, doc_url, spec_url)
                
                if api_info['success']:
                    print(f"✅ SMART PARSING SUCCESS: Found {len(api_info['endpoints'])} endpoints")
                    return api_info
                else:
                    print(f"⚠️ Falling back to intelligent extraction...")
                    return await self._intelligent_fallback(platform_name, doc_url)
                    
        except Exception as e:
            print(f"❌ Smart parsing error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    async def _discover_api_info(self, platform_name: str, doc_url: str, spec_url: str) -> Dict:
        """Discover API information using multiple methods"""
        
        # METHOD 1: Direct OpenAPI/Swagger spec
        if spec_url:
            print(f"📋 Trying direct spec URL: {spec_url}")
            spec_result = await self._parse_openapi_spec(spec_url)
            if spec_result['success']:
                return spec_result
        
        # METHOD 2: Auto-discover OpenAPI spec from documentation
        if doc_url:
            print(f"🔍 Auto-discovering spec from docs: {doc_url}")
            discovered_spec = await self._discover_openapi_spec(doc_url)
            if discovered_spec:
                spec_result = await self._parse_openapi_spec(discovered_spec)
                if spec_result['success']:
                    return spec_result
        
        # METHOD 3: Parse documentation directly
        if doc_url:
            print(f"📖 Parsing documentation directly: {doc_url}")
            doc_result = await self._parse_documentation_page(doc_url)
            if doc_result['success']:
                return doc_result
        
        # METHOD 4: Try common OpenAPI URLs
        print(f"🎯 Trying common OpenAPI patterns for {platform_name}")
        common_specs = await self._try_common_openapi_urls(platform_name)
        if common_specs['success']:
            return common_specs
        
        return {'success': False, 'error': 'No API information found'}
    
    async def _parse_openapi_spec(self, spec_url: str) -> Dict:
        """Parse OpenAPI/Swagger specification"""
        try:
            print(f"📋 Fetching OpenAPI spec: {spec_url}")
            
            async with self.session.get(spec_url) as response:
                if response.status != 200:
                    return {'success': False, 'error': f'Spec URL returned {response.status}'}
                
                content_type = response.headers.get('content-type', '')
                content = await response.text()
                
                # Parse JSON or YAML
                if 'json' in content_type or spec_url.endswith('.json'):
                    spec_data = json.loads(content)
                else:
                    spec_data = yaml.safe_load(content)
                
                # Extract information from spec
                api_info = await self._extract_from_openapi(spec_data, spec_url)
                print(f"✅ OpenAPI parsing successful: {len(api_info.get('endpoints', []))} endpoints")
                
                return {
                    'success': True,
                    'source': 'openapi_spec',
                    'spec_url': spec_url,
                    **api_info
                }
                
        except Exception as e:
            print(f"❌ OpenAPI parsing failed: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    async def _extract_from_openapi(self, spec_data: Dict, spec_url: str) -> Dict:
        """Extract comprehensive information from OpenAPI specification"""
        
        # Get base information
        info = spec_data.get('info', {})
        servers = spec_data.get('servers', [])
        paths = spec_data.get('paths', {})
        components = spec_data.get('components', {})
        
        # Determine base URL
        base_url = self._get_base_url_from_spec(servers, spec_url)
        
        # Extract authentication info
        auth_info = self._extract_auth_from_spec(spec_data)
        
        # Extract all endpoints
        endpoints = []
        for path, path_data in paths.items():
            for method, operation_data in path_data.items():
                if method.upper() in ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']:
                    endpoint_info = self._extract_endpoint_info(
                        path, method.upper(), operation_data, components
                    )
                    endpoints.append(endpoint_info)
        
        return {
            'title': info.get('title', 'Unknown API'),
            'version': info.get('version', '1.0.0'),
            'description': info.get('description', ''),
            'base_url': base_url,
            'authentication': auth_info,
            'endpoints': endpoints,
            'total_endpoints': len(endpoints)
        }
    
    def _extract_endpoint_info(self, path: str, method: str, operation_data: Dict, components: Dict) -> Dict:
        """Extract detailed information for a single endpoint"""
        
        # Basic info
        operation_id = operation_data.get('operationId', f"{method.lower()}_{path.replace('/', '_').replace('{', '').replace('}', '')}")
        summary = operation_data.get('summary', '')
        description = operation_data.get('description', summary)
        
        # Extract parameters
        parameters = self._extract_parameters(operation_data.get('parameters', []), components)
        
        # Extract request body info
        request_body = self._extract_request_body(operation_data.get('requestBody', {}), components)
        
        # Extract response info
        responses = self._extract_response_info(operation_data.get('responses', {}), components)
        
        # Determine operation name
        operation_name = self._generate_operation_name(operation_id, method, path, summary)
        
        return {
            'operation': operation_name,
            'method': method,
            'endpoint': path,
            'operation_id': operation_id,
            'summary': summary,
            'description': description,
            'parameters': parameters,
            'request_body': request_body,
            'responses': responses,
            'tags': operation_data.get('tags', [])
        }
    
    def _extract_parameters(self, parameters: List, components: Dict) -> Dict:
        """Extract and format parameters in our required format"""
        formatted_params = {}
        
        for param in parameters:
            # Resolve $ref if needed
            if '$ref' in param:
                param = self._resolve_ref(param['$ref'], components)
            
            name = param.get('name', '')
            param_type = self._get_parameter_type(param)
            description = param.get('description', name)
            required = param.get('required', False)
            location = param.get('in', 'query')  # query, path, header, etc.
            
            # Format as our expected format: "type - description (required)"
            req_text = " (required)" if required else ""
            formatted_params[name] = f"{param_type} - {description}{req_text}"
            
            # Add metadata for smart generation
            formatted_params[f"__{name}_meta"] = {
                'location': location,
                'required': required,
                'type': param_type,
                'schema': param.get('schema', {})
            }
        
        return formatted_params
    
    def _extract_request_body(self, request_body: Dict, components: Dict) -> Dict:
        """Extract request body information"""
        if not request_body:
            return {}
        
        content = request_body.get('content', {})
        json_content = content.get('application/json', {})
        schema = json_content.get('schema', {})
        
        if '$ref' in schema:
            schema = self._resolve_ref(schema['$ref'], components)
        
        # Extract properties as parameters
        properties = schema.get('properties', {})
        required_fields = schema.get('required', [])
        
        body_params = {}
        for prop_name, prop_data in properties.items():
            prop_type = prop_data.get('type', 'string')
            description = prop_data.get('description', prop_name)
            is_required = prop_name in required_fields
            
            req_text = " (required)" if is_required else ""
            body_params[prop_name] = f"{prop_type} - {description}{req_text}"
        
        return body_params
    
    def _extract_response_info(self, responses: Dict, components: Dict) -> Dict:
        """Extract response information"""
        response_info = {}
        
        for status_code, response_data in responses.items():
            if '$ref' in response_data:
                response_data = self._resolve_ref(response_data['$ref'], components)
            
            response_info[status_code] = {
                'description': response_data.get('description', ''),
                'content': response_data.get('content', {})
            }
        
        return response_info
    
    def _extract_auth_from_spec(self, spec_data: Dict) -> Dict:
        """Extract authentication information from OpenAPI spec"""
        auth_info = {
            'type': 'none',
            'schemes': []
        }
        
        # Check security schemes
        components = spec_data.get('components', {})
        security_schemes = components.get('securitySchemes', {})
        
        for scheme_name, scheme_data in security_schemes.items():
            scheme_type = scheme_data.get('type', '')
            
            if scheme_type == 'http':
                scheme_info = {
                    'name': scheme_name,
                    'type': 'http',
                    'scheme': scheme_data.get('scheme', 'bearer'),
                    'bearer_format': scheme_data.get('bearerFormat', 'JWT')
                }
            elif scheme_type == 'apiKey':
                scheme_info = {
                    'name': scheme_name,
                    'type': 'apiKey',
                    'in': scheme_data.get('in', 'header'),
                    'key_name': scheme_data.get('name', 'X-API-Key')
                }
            elif scheme_type == 'oauth2':
                scheme_info = {
                    'name': scheme_name,
                    'type': 'oauth2',
                    'flows': scheme_data.get('flows', {})
                }
            else:
                scheme_info = {
                    'name': scheme_name,
                    'type': scheme_type,
                    'data': scheme_data
                }
            
            auth_info['schemes'].append(scheme_info)
        
        # Determine primary auth type
        if auth_info['schemes']:
            primary_scheme = auth_info['schemes'][0]
            auth_info['type'] = primary_scheme['type']
            auth_info['primary'] = primary_scheme
        
        return auth_info
    
    def _get_base_url_from_spec(self, servers: List, spec_url: str) -> str:
        """Determine base URL from OpenAPI servers"""
        if servers:
            # Use first server URL
            server_url = servers[0].get('url', '')
            if server_url.startswith('http'):
                return server_url.rstrip('/')
            else:
                # Relative URL, combine with spec URL
                spec_base = '/'.join(spec_url.split('/')[:-1])
                return urljoin(spec_base, server_url).rstrip('/')
        
        # Fallback: derive from spec URL
        parsed = urlparse(spec_url)
        return f"{parsed.scheme}://{parsed.netloc}"
    
    def _generate_operation_name(self, operation_id: str, method: str, path: str, summary: str) -> str:
        """Generate clean operation name"""
        if operation_id and operation_id != 'undefined':
            # Clean up operation ID
            clean_id = re.sub(r'[^a-zA-Z0-9_]', '_', operation_id.lower())
            return clean_id
        
        # Generate from method and path
        path_parts = [part for part in path.split('/') if part and not part.startswith('{')]
        if path_parts:
            resource = path_parts[-1].lower()
            if method == 'GET' and resource.endswith('s'):
                return f"list_{resource}"
            elif method == 'GET':
                return f"get_{resource}"
            elif method == 'POST':
                return f"create_{resource}"
            elif method == 'PUT' or method == 'PATCH':
                return f"update_{resource}"
            elif method == 'DELETE':
                return f"delete_{resource}"
        
        # Fallback
        return f"{method.lower()}_operation"
    
    def _get_parameter_type(self, param: Dict) -> str:
        """Get parameter type from OpenAPI parameter definition"""
        schema = param.get('schema', {})
        param_type = schema.get('type', 'string')
        
        # Map OpenAPI types to our format
        type_mapping = {
            'integer': 'number',
            'number': 'number',
            'boolean': 'boolean',
            'array': 'array',
            'object': 'object',
            'string': 'string'
        }
        
        return type_mapping.get(param_type, 'string')
    
    def _resolve_ref(self, ref: str, components: Dict) -> Dict:
        """Resolve $ref reference in OpenAPI spec"""
        # Simple reference resolution for #/components/...
        if ref.startswith('#/components/'):
            path_parts = ref.split('/')[2:]  # Skip #/components
            data = components
            for part in path_parts:
                data = data.get(part, {})
            return data
        return {}
    
    async def _discover_openapi_spec(self, doc_url: str) -> Optional[str]:
        """Auto-discover OpenAPI spec URL from documentation page"""
        try:
            async with self.session.get(doc_url) as response:
                if response.status != 200:
                    return None
                
                content = await response.text()
                
                # Look for common OpenAPI spec patterns
                spec_patterns = [
                    r'href=["\']([^"\']*(?:swagger|openapi)[^"\']*\.(?:json|yaml|yml))["\']',
                    r'url:["\']([^"\']*(?:swagger|openapi)[^"\']*)["\']',
                    r'spec.*?["\']([^"\']*(?:swagger|openapi)[^"\']*)["\']',
                    r'["\']([^"\']*(?:api-docs|swagger-ui)[^"\']*)["\']'
                ]
                
                base_url = '/'.join(doc_url.split('/')[:-1]) + '/'
                
                for pattern in spec_patterns:
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    for match in matches:
                        if match.startswith('http'):
                            spec_url = match
                        else:
                            spec_url = urljoin(base_url, match)
                        
                        # Test if this is a valid spec
                        if await self._test_spec_url(spec_url):
                            print(f"🎯 Discovered OpenAPI spec: {spec_url}")
                            return spec_url
                
                return None
                
        except Exception as e:
            print(f"⚠️ Spec discovery failed: {str(e)}")
            return None
    
    async def _test_spec_url(self, spec_url: str) -> bool:
        """Test if URL contains valid OpenAPI spec"""
        try:
            async with self.session.get(spec_url) as response:
                if response.status != 200:
                    return False
                
                content = await response.text()
                
                # Check for OpenAPI indicators
                openapi_indicators = ['openapi', 'swagger', 'paths', 'info']
                content_lower = content.lower()
                
                return any(indicator in content_lower for indicator in openapi_indicators)
                
        except:
            return False
    
    async def _try_common_openapi_urls(self, platform_name: str) -> Dict:
        """Try common OpenAPI URL patterns"""
        platform_lower = platform_name.lower()
        
        # Common patterns
        patterns = [
            f"https://api.{platform_lower}.com/swagger.json",
            f"https://api.{platform_lower}.com/v1/swagger.json",
            f"https://api.{platform_lower}.com/docs/swagger.json",
            f"https://api.{platform_lower}.com/api-docs",
            f"https://{platform_lower}.com/api/swagger.json",
            f"https://developers.{platform_lower}.com/swagger.json",
            f"https://docs.{platform_lower}.com/swagger.json"
        ]
        
        for pattern in patterns:
            try:
                result = await self._parse_openapi_spec(pattern)
                if result['success']:
                    print(f"🎯 Found OpenAPI spec at: {pattern}")
                    return result
            except:
                continue
        
        return {'success': False, 'error': 'No common OpenAPI URLs found'}
    
    async def _parse_documentation_page(self, doc_url: str) -> Dict:
        """Parse API documentation page directly (fallback method)"""
        try:
            async with self.session.get(doc_url) as response:
                if response.status != 200:
                    return {'success': False, 'error': f'Documentation URL returned {response.status}'}
                
                content = await response.text()
                
                # Extract endpoints using intelligent patterns
                endpoints = self._extract_endpoints_from_html(content, doc_url)
                
                if endpoints:
                    return {
                        'success': True,
                        'source': 'documentation_page',
                        'doc_url': doc_url,
                        'endpoints': endpoints,
                        'total_endpoints': len(endpoints),
                        'authentication': {'type': 'unknown'},
                        'base_url': self._guess_base_url(doc_url)
                    }
                else:
                    return {'success': False, 'error': 'No endpoints found in documentation'}
                    
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _extract_endpoints_from_html(self, content: str, doc_url: str) -> List[Dict]:
        """Extract API endpoints from HTML documentation"""
        endpoints = []
        
        # FIXED patterns for REAL API endpoints (must start with / or http)
        endpoint_patterns = [
            # Match actual API paths like: GET /api/v1/tickets
            r'(?:GET|POST|PUT|PATCH|DELETE)\s+((?:/|https?://)[^\s<>"\']+)',
            # Match code blocks with API paths
            r'<code[^>]*>(?:GET|POST|PUT|PATCH|DELETE)\s+((?:/|https?://)[^<]+)</code>',
            # Match curl commands with full URLs
            r'curl[^"\']*["\'](https?://[^"\']+api[^"\']+)["\']',
            # Match endpoint definitions that start with /
            r'endpoint["\']:\s*["\'](/[^"\']+)["\']',
            # Match URL patterns with /api/
            r'["\']((?:/api/|/v\d+/)[^"\']+)["\']'
        ]
        
        method_pattern = r'(GET|POST|PUT|PATCH|DELETE)'
        
        found_endpoints = set()
        
        for pattern in endpoint_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    match = match[0]
                
                # Find method for this endpoint
                method_matches = re.findall(method_pattern, content[:content.find(match)] + content[content.find(match):content.find(match)+100])
                method = method_matches[-1] if method_matches else 'GET'
                
                endpoint_key = f"{method}:{match}"
                if endpoint_key not in found_endpoints:
                    found_endpoints.add(endpoint_key)
                    
                    operation_name = self._generate_operation_name('', method, match, '')
                    
                    endpoints.append({
                        'operation': operation_name,
                        'method': method,
                        'endpoint': match.strip(),
                        'description': f'{operation_name} operation',
                        'parameters': self._guess_parameters(match),
                        'source': 'documentation_extraction'
                    })
        
        return endpoints
    
    def _guess_parameters(self, endpoint: str) -> Dict:
        """Guess parameters from endpoint path"""
        params = {}
        
        # Extract path parameters
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        for param in path_params:
            params[param] = f"string - {param.replace('_', ' ').title()} ID (required)"
        
        return params
    
    def _guess_base_url(self, doc_url: str) -> str:
        """Guess API base URL from documentation URL"""
        parsed = urlparse(doc_url)
        
        # Common patterns
        if 'developers.' in parsed.netloc:
            api_domain = parsed.netloc.replace('developers.', 'api.')
        elif 'docs.' in parsed.netloc:
            api_domain = parsed.netloc.replace('docs.', 'api.')
        else:
            api_domain = f"api.{parsed.netloc}"
        
        return f"{parsed.scheme}://{api_domain}"
    
    async def _intelligent_fallback(self, platform_name: str, doc_url: str) -> Dict:
        """Intelligent fallback when other methods fail"""
        print(f"🧠 Using intelligent fallback for {platform_name}")
        
        # Use existing improved extraction as fallback with documentation URL
        try:
            from improved_claude_extractor import ImprovedClaudeExtractor
            extractor = ImprovedClaudeExtractor()
            
            # Pass documentation URL for better extraction
            result = await extractor.extract_endpoints_from_url(platform_name, doc_url)
            
            if result and len(result) > 0:
                # Convert to our format
                endpoints = []
                for endpoint_data in result:
                    if isinstance(endpoint_data, dict):
                        operation_name = endpoint_data.get('operation', endpoint_data.get('name', ''))
                        endpoints.append({
                            'operation': operation_name,
                            'method': endpoint_data.get('method', 'GET'),
                            'endpoint': endpoint_data.get('endpoint', endpoint_data.get('path', '')),
                            'description': endpoint_data.get('description', f'{operation_name} operation'),
                            'parameters': endpoint_data.get('parameters', {}),
                            'source': 'intelligent_fallback'
                        })
                
                return {
                    'success': True,
                    'source': 'intelligent_fallback',
                    'platform': platform_name,
                    'endpoints': endpoints,
                    'total_endpoints': len(endpoints),
                    'authentication': {'type': 'bearer'},  # Common default
                    'base_url': f"https://api.{platform_name.lower()}.com"
                }
            
        except Exception as e:
            print(f"⚠️ Fallback extraction failed: {str(e)}")
        
        return {
            'success': False,
            'error': 'All extraction methods failed'
        }


# Test the parser
if __name__ == "__main__":
    import asyncio
    
    async def test_parser():
        parser = APIDocumentationParser()
        
        # Test with Notion (has good OpenAPI spec)
        result = await parser.parse_api_documentation(
            platform_name="Notion",
            doc_url="https://developers.notion.com/reference"
        )
        
        print(f"\n📊 PARSING RESULTS:")
        print(f"Success: {result.get('success')}")
        print(f"Source: {result.get('source')}")
        print(f"Endpoints found: {result.get('total_endpoints', 0)}")
        
        if result.get('success'):
            print(f"\n📋 First 3 endpoints:")
            for i, endpoint in enumerate(result['endpoints'][:3]):
                print(f"  {i+1}. {endpoint['operation']}: {endpoint['method']} {endpoint['endpoint']}")
    
    asyncio.run(test_parser())