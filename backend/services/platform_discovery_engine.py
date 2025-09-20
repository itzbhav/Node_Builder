"""
Platform Discovery Engine
=========================
Discovers API documentation, endpoints, and authentication for any platform.
"""

import asyncio
import aiohttp
import json
import re
from typing import Dict, List, Any, Optional, Tuple
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import requests
from dataclasses import dataclass
from datetime import datetime


@dataclass
class PlatformInfo:
    """Complete platform information"""
    name: str
    display_name: str
    api_docs_url: Optional[str]
    openapi_spec_url: Optional[str]
    auth_method: Dict[str, Any]
    base_url: str
    endpoints: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    discovery_quality: str  # 'high', 'medium', 'low'
    discovered_at: str


class PlatformDiscoveryEngine:
    """
    Discovers and extracts all API information for any platform
    """
    
    def __init__(self):
        self.common_api_patterns = [
            "{platform}.com/api",
            "api.{platform}.com",
            "developers.{platform}.com",
            "{platform}.com/developers",
            "docs.{platform}.com",
            "{platform}.com/docs/api",
            "api-docs.{platform}.com",
            "{platform}.dev",
        ]
        
        self.openapi_patterns = [
            "/openapi.json",
            "/swagger.json",
            "/api-docs",
            "/v1/openapi",
            "/v2/openapi",
            "/v3/openapi",
            "/spec/openapi.json",
            "/swagger/v1/swagger.json",
            "/.well-known/openapi.json"
        ]
        
        self.auth_keywords = {
            "bearer": "Bearer Token",
            "api_key": "API Key",
            "oauth": "OAuth 2.0",
            "basic": "Basic Auth",
            "token": "Token Auth",
            "jwt": "JWT Token",
            "secret": "Client Secret"
        }
    
    async def discover_platform(self, platform_name: str) -> PlatformInfo:
        """
        Main discovery method - finds all information about a platform
        """
        print(f"🔍 Discovering API information for {platform_name}...")
        
        # Step 1: Find API documentation
        api_docs_url = await self._find_api_documentation(platform_name)
        
        # Step 2: Check for OpenAPI/Swagger spec
        openapi_spec_url = await self._find_openapi_spec(platform_name, api_docs_url)
        
        # Step 3: Determine base URL
        base_url = self._determine_base_url(platform_name, api_docs_url, openapi_spec_url)
        
        # Step 4: Discover authentication method
        auth_method = await self._discover_authentication(api_docs_url, openapi_spec_url)
        
        # Step 5: Extract endpoints
        endpoints = await self._extract_endpoints(api_docs_url, openapi_spec_url)
        
        # Step 6: Extract metadata (rate limits, headers, etc.)
        metadata = await self._extract_metadata(api_docs_url, base_url)
        
        # Determine discovery quality
        quality = self._assess_discovery_quality(
            api_docs_url, openapi_spec_url, endpoints, auth_method
        )
        
        return PlatformInfo(
            name=platform_name.lower(),
            display_name=platform_name.title(),
            api_docs_url=api_docs_url,
            openapi_spec_url=openapi_spec_url,
            auth_method=auth_method,
            base_url=base_url,
            endpoints=endpoints,
            metadata=metadata,
            discovery_quality=quality,
            discovered_at=datetime.now().isoformat()
        )
    
    async def _find_api_documentation(self, platform_name: str) -> Optional[str]:
        """
        Find the API documentation URL for a platform
        """
        platform_lower = platform_name.lower()
        urls_to_try = []
        
        # Generate URLs to try
        for pattern in self.common_api_patterns:
            url = f"https://{pattern.replace('{platform}', platform_lower)}"
            urls_to_try.append(url)
        
        # Try each URL
        async with aiohttp.ClientSession() as session:
            for url in urls_to_try:
                try:
                    async with session.get(url, timeout=5) as response:
                        if response.status == 200:
                            text = await response.text()
                            # Check if it's actually API documentation
                            if self._is_api_documentation(text):
                                print(f"✅ Found API documentation at {url}")
                                return url
                except:
                    continue
        
        # Fallback: Try Google search
        search_url = await self._google_search_api_docs(platform_name)
        if search_url:
            print(f"✅ Found API documentation via search: {search_url}")
            return search_url
        
        print(f"⚠️ Could not find API documentation for {platform_name}")
        return None
    
    async def _find_openapi_spec(self, platform_name: str, api_docs_url: Optional[str]) -> Optional[str]:
        """
        Find OpenAPI/Swagger specification
        """
        base_urls = []
        
        if api_docs_url:
            parsed = urlparse(api_docs_url)
            base_urls.append(f"{parsed.scheme}://{parsed.netloc}")
        
        # Add common API URLs
        platform_lower = platform_name.lower()
        base_urls.extend([
            f"https://api.{platform_lower}.com",
            f"https://{platform_lower}.com"
        ])
        
        async with aiohttp.ClientSession() as session:
            for base_url in base_urls:
                for pattern in self.openapi_patterns:
                    url = urljoin(base_url, pattern)
                    try:
                        async with session.get(url, timeout=5) as response:
                            if response.status == 200:
                                content = await response.text()
                                # Check if it's valid OpenAPI/Swagger
                                if self._is_openapi_spec(content):
                                    print(f"✅ Found OpenAPI spec at {url}")
                                    return url
                    except:
                        continue
        
        print(f"ℹ️ No OpenAPI specification found for {platform_name}")
        return None
    
    def _determine_base_url(self, platform_name: str, api_docs_url: Optional[str], 
                           openapi_spec_url: Optional[str]) -> str:
        """
        Determine the base API URL
        """
        # Try to extract from OpenAPI spec
        if openapi_spec_url:
            try:
                response = requests.get(openapi_spec_url, timeout=5)
                spec = response.json()
                
                # OpenAPI 3.0
                if 'servers' in spec and spec['servers']:
                    return spec['servers'][0]['url']
                
                # Swagger 2.0
                if 'host' in spec:
                    scheme = spec.get('schemes', ['https'])[0]
                    base_path = spec.get('basePath', '')
                    return f"{scheme}://{spec['host']}{base_path}"
            except:
                pass
        
        # Try to extract from API docs URL
        if api_docs_url:
            parsed = urlparse(api_docs_url)
            if 'api' in parsed.netloc:
                return f"{parsed.scheme}://{parsed.netloc}"
        
        # Default pattern
        platform_lower = platform_name.lower()
        return f"https://api.{platform_lower}.com"
    
    async def _discover_authentication(self, api_docs_url: Optional[str], 
                                      openapi_spec_url: Optional[str]) -> Dict[str, Any]:
        """
        Discover authentication method
        """
        auth_info = {
            "type": "unknown",
            "details": {},
            "confidence": 0.0
        }
        
        # Check OpenAPI spec first
        if openapi_spec_url:
            try:
                response = requests.get(openapi_spec_url, timeout=5)
                spec = response.json()
                
                # OpenAPI 3.0
                if 'components' in spec and 'securitySchemes' in spec['components']:
                    schemes = spec['components']['securitySchemes']
                    auth_info = self._parse_openapi_auth(schemes)
                    auth_info['confidence'] = 0.95
                    return auth_info
                
                # Swagger 2.0
                if 'securityDefinitions' in spec:
                    auth_info = self._parse_swagger_auth(spec['securityDefinitions'])
                    auth_info['confidence'] = 0.95
                    return auth_info
            except:
                pass
        
        # Check API documentation
        if api_docs_url:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(api_docs_url, timeout=10) as response:
                        text = await response.text()
                        auth_info = self._extract_auth_from_docs(text)
                        auth_info['confidence'] = 0.7
                        return auth_info
            except:
                pass
        
        return auth_info
    
    async def _extract_endpoints(self, api_docs_url: Optional[str], 
                                openapi_spec_url: Optional[str]) -> List[Dict[str, Any]]:
        """
        Extract all API endpoints
        """
        endpoints = []
        
        # Extract from OpenAPI spec
        if openapi_spec_url:
            try:
                response = requests.get(openapi_spec_url, timeout=10)
                spec = response.json()
                endpoints = self._parse_openapi_endpoints(spec)
                if endpoints:
                    print(f"✅ Extracted {len(endpoints)} endpoints from OpenAPI spec")
                    return endpoints
            except:
                pass
        
        # Extract from documentation
        if api_docs_url:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(api_docs_url, timeout=10) as response:
                        text = await response.text()
                        endpoints = self._extract_endpoints_from_docs(text)
                        if endpoints:
                            print(f"✅ Extracted {len(endpoints)} endpoints from documentation")
                            return endpoints
            except:
                pass
        
        print(f"⚠️ Could not extract endpoints")
        return endpoints
    
    async def _extract_metadata(self, api_docs_url: Optional[str], base_url: str) -> Dict[str, Any]:
        """
        Extract metadata like rate limits, required headers, etc.
        """
        metadata = {
            "rate_limits": {},
            "required_headers": {},
            "api_version": None,
            "sdks": []
        }
        
        if api_docs_url:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(api_docs_url, timeout=10) as response:
                        text = await response.text()
                        
                        # Extract rate limits
                        rate_limit_patterns = [
                            r'(\d+)\s*requests?\s*per\s*(second|minute|hour)',
                            r'rate\s*limit[:\s]+(\d+)',
                            r'quota[:\s]+(\d+)'
                        ]
                        for pattern in rate_limit_patterns:
                            match = re.search(pattern, text, re.IGNORECASE)
                            if match:
                                metadata['rate_limits'] = {
                                    'limit': match.group(1),
                                    'window': match.group(2) if len(match.groups()) > 1 else 'unknown'
                                }
                                break
                        
                        # Extract API version
                        version_patterns = [
                            r'api\s*version[:\s]+([\d.]+)',
                            r'v(\d+)',
                            r'version[:\s]+([\d.]+)'
                        ]
                        for pattern in version_patterns:
                            match = re.search(pattern, text, re.IGNORECASE)
                            if match:
                                metadata['api_version'] = match.group(1)
                                break
            except:
                pass
        
        return metadata
    
    def _is_api_documentation(self, html_content: str) -> bool:
        """
        Check if the content is API documentation
        """
        api_indicators = [
            'api', 'endpoint', 'request', 'response', 'authentication',
            'rest', 'graphql', 'webhook', 'method', 'parameter'
        ]
        
        content_lower = html_content.lower()
        score = sum(1 for indicator in api_indicators if indicator in content_lower)
        
        return score >= 3
    
    def _is_openapi_spec(self, content: str) -> bool:
        """
        Check if content is valid OpenAPI/Swagger spec
        """
        try:
            data = json.loads(content)
            # OpenAPI 3.0
            if 'openapi' in data and data['openapi'].startswith('3.'):
                return True
            # Swagger 2.0
            if 'swagger' in data and data['swagger'].startswith('2.'):
                return True
        except:
            pass
        return False
    
    def _parse_openapi_auth(self, security_schemes: Dict) -> Dict[str, Any]:
        """
        Parse OpenAPI 3.0 security schemes
        """
        for name, scheme in security_schemes.items():
            if scheme.get('type') == 'http':
                if scheme.get('scheme') == 'bearer':
                    return {
                        "type": "bearer",
                        "details": {
                            "header": "Authorization",
                            "format": "Bearer {token}"
                        }
                    }
            elif scheme.get('type') == 'apiKey':
                return {
                    "type": "api_key",
                    "details": {
                        "in": scheme.get('in', 'header'),
                        "name": scheme.get('name', 'X-API-Key')
                    }
                }
            elif scheme.get('type') == 'oauth2':
                return {
                    "type": "oauth2",
                    "details": {
                        "flows": scheme.get('flows', {})
                    }
                }
        
        return {"type": "unknown", "details": {}}
    
    def _parse_swagger_auth(self, security_definitions: Dict) -> Dict[str, Any]:
        """
        Parse Swagger 2.0 security definitions
        """
        for name, definition in security_definitions.items():
            if definition.get('type') == 'basic':
                return {
                    "type": "basic",
                    "details": {
                        "header": "Authorization",
                        "format": "Basic {credentials}"
                    }
                }
            elif definition.get('type') == 'apiKey':
                return {
                    "type": "api_key",
                    "details": {
                        "in": definition.get('in', 'header'),
                        "name": definition.get('name', 'X-API-Key')
                    }
                }
            elif definition.get('type') == 'oauth2':
                return {
                    "type": "oauth2",
                    "details": {
                        "flow": definition.get('flow'),
                        "authorizationUrl": definition.get('authorizationUrl'),
                        "tokenUrl": definition.get('tokenUrl')
                    }
                }
        
        return {"type": "unknown", "details": {}}
    
    def _extract_auth_from_docs(self, html_content: str) -> Dict[str, Any]:
        """
        Extract authentication info from documentation HTML
        """
        content_lower = html_content.lower()
        
        # Check for different auth types
        if 'bearer' in content_lower and 'token' in content_lower:
            return {
                "type": "bearer",
                "details": {
                    "header": "Authorization",
                    "format": "Bearer {token}"
                }
            }
        elif 'api key' in content_lower or 'api-key' in content_lower:
            return {
                "type": "api_key",
                "details": {
                    "in": "header",
                    "name": "X-API-Key"
                }
            }
        elif 'oauth' in content_lower:
            return {
                "type": "oauth2",
                "details": {}
            }
        elif 'basic auth' in content_lower:
            return {
                "type": "basic",
                "details": {
                    "header": "Authorization",
                    "format": "Basic {credentials}"
                }
            }
        
        return {"type": "unknown", "details": {}}
    
    def _parse_openapi_endpoints(self, spec: Dict) -> List[Dict[str, Any]]:
        """
        Parse endpoints from OpenAPI/Swagger spec
        """
        endpoints = []
        
        # Get paths
        paths = spec.get('paths', {})
        
        for path, path_item in paths.items():
            for method in ['get', 'post', 'put', 'patch', 'delete']:
                if method in path_item:
                    operation = path_item[method]
                    
                    endpoint = {
                        "path": path,
                        "method": method.upper(),
                        "operation_id": operation.get('operationId', ''),
                        "summary": operation.get('summary', ''),
                        "description": operation.get('description', ''),
                        "parameters": self._parse_parameters(operation.get('parameters', [])),
                        "request_body": self._parse_request_body(operation.get('requestBody', {})),
                        "responses": self._parse_responses(operation.get('responses', {})),
                        "tags": operation.get('tags', [])
                    }
                    
                    endpoints.append(endpoint)
        
        return endpoints
    
    def _parse_parameters(self, parameters: List[Dict]) -> List[Dict[str, Any]]:
        """
        Parse parameter definitions
        """
        parsed = []
        
        for param in parameters:
            parsed_param = {
                "name": param.get('name'),
                "in": param.get('in'),  # path, query, header, cookie
                "required": param.get('required', False),
                "description": param.get('description', ''),
                "type": self._get_parameter_type(param),
                "default": param.get('default'),
                "enum": param.get('enum')
            }
            
            # Handle schema if present
            if 'schema' in param:
                schema = param['schema']
                parsed_param['type'] = schema.get('type', 'string')
                parsed_param['format'] = schema.get('format')
                parsed_param['minimum'] = schema.get('minimum')
                parsed_param['maximum'] = schema.get('maximum')
            
            parsed.append(parsed_param)
        
        return parsed
    
    def _get_parameter_type(self, param: Dict) -> str:
        """
        Extract parameter type
        """
        if 'schema' in param:
            return param['schema'].get('type', 'string')
        return param.get('type', 'string')
    
    def _parse_request_body(self, request_body: Dict) -> Dict[str, Any]:
        """
        Parse request body definition
        """
        if not request_body:
            return {}
        
        content = request_body.get('content', {})
        
        # Prefer JSON
        if 'application/json' in content:
            json_content = content['application/json']
            return {
                "type": "json",
                "schema": json_content.get('schema', {}),
                "required": request_body.get('required', False)
            }
        
        return {}
    
    def _parse_responses(self, responses: Dict) -> Dict[str, Any]:
        """
        Parse response definitions
        """
        parsed = {}
        
        for status_code, response in responses.items():
            parsed[status_code] = {
                "description": response.get('description', ''),
                "content": self._parse_response_content(response.get('content', {}))
            }
        
        return parsed
    
    def _parse_response_content(self, content: Dict) -> Dict:
        """
        Parse response content
        """
        if 'application/json' in content:
            json_content = content['application/json']
            return {
                "type": "json",
                "schema": json_content.get('schema', {})
            }
        return {}
    
    def _extract_endpoints_from_docs(self, html_content: str) -> List[Dict[str, Any]]:
        """
        Extract endpoints from HTML documentation
        """
        endpoints = []
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Look for common patterns
        # Pattern 1: Method + Path
        method_pattern = r'(GET|POST|PUT|PATCH|DELETE)\s+(/[\w/\{\}]+)'
        matches = re.findall(method_pattern, html_content)
        
        for method, path in matches:
            endpoints.append({
                "method": method,
                "path": path,
                "parameters": [],
                "description": ""
            })
        
        # Pattern 2: Code blocks with endpoints
        code_blocks = soup.find_all('code')
        for block in code_blocks:
            text = block.get_text()
            if '/' in text and any(method in text.upper() for method in ['GET', 'POST', 'PUT', 'DELETE']):
                # Try to parse endpoint from code block
                match = re.search(method_pattern, text)
                if match:
                    endpoints.append({
                        "method": match.group(1),
                        "path": match.group(2),
                        "parameters": [],
                        "description": ""
                    })
        
        # Remove duplicates
        seen = set()
        unique_endpoints = []
        for endpoint in endpoints:
            key = f"{endpoint['method']}:{endpoint['path']}"
            if key not in seen:
                seen.add(key)
                unique_endpoints.append(endpoint)
        
        return unique_endpoints
    
    async def _google_search_api_docs(self, platform_name: str) -> Optional[str]:
        """
        Fallback: Search Google for API documentation
        """
        # This would require Google Custom Search API
        # For now, return None
        return None
    
    def _assess_discovery_quality(self, api_docs_url: Optional[str], 
                                 openapi_spec_url: Optional[str],
                                 endpoints: List[Dict], 
                                 auth_method: Dict) -> str:
        """
        Assess the quality of discovery
        """
        score = 0
        
        if api_docs_url:
            score += 2
        if openapi_spec_url:
            score += 3
        if len(endpoints) > 0:
            score += 2
        if len(endpoints) > 10:
            score += 1
        if auth_method['type'] != 'unknown':
            score += 2
        
        if score >= 8:
            return 'high'
        elif score >= 5:
            return 'medium'
        else:
            return 'low'


# Test function
async def test_discovery():
    """Test the discovery engine"""
    engine = PlatformDiscoveryEngine()
    
    # Test with a known platform
    platform_info = await engine.discover_platform("slack")
    
    print(f"\n📊 Discovery Results for Slack:")
    print(f"  Display Name: {platform_info.display_name}")
    print(f"  API Docs: {platform_info.api_docs_url}")
    print(f"  OpenAPI: {platform_info.openapi_spec_url}")
    print(f"  Base URL: {platform_info.base_url}")
    print(f"  Auth Type: {platform_info.auth_method['type']}")
    print(f"  Endpoints Found: {len(platform_info.endpoints)}")
    print(f"  Discovery Quality: {platform_info.discovery_quality}")
    
    return platform_info


if __name__ == "__main__":
    # Run test
    asyncio.run(test_discovery())