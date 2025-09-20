"""
OpenAPI Specification Processor
================================
Directly processes OpenAPI/Swagger specifications to extract all endpoints
"""

import json
import yaml
import requests
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field


@dataclass
class OpenAPIEndpoint:
    """Endpoint extracted from OpenAPI spec"""
    path: str
    method: str
    operation_id: Optional[str]
    summary: Optional[str]
    description: Optional[str]
    parameters: List[Dict[str, Any]]
    request_body: Optional[Dict[str, Any]]
    responses: Dict[str, Any]
    tags: List[str]
    security: List[Dict[str, Any]]


class OpenAPISpecProcessor:
    """
    Processes OpenAPI/Swagger specifications to extract comprehensive endpoint information
    """
    
    # Known OpenAPI spec URLs for popular platforms
    KNOWN_SPEC_URLS = {
        'slack': 'https://api.slack.com/specs/openapi/v2/slack_web.json',
        'github': 'https://raw.githubusercontent.com/github/rest-api-description/main/descriptions/api.github.com/api.github.com.json',
        'stripe': 'https://raw.githubusercontent.com/stripe/openapi/master/openapi/spec3.json',
        'twilio': 'https://raw.githubusercontent.com/twilio/twilio-oai/main/spec/json/twilio_api_v2010.json',
        'sendgrid': 'https://raw.githubusercontent.com/sendgrid/sendgrid-oai/main/oai.json',
        'discord': 'https://raw.githubusercontent.com/discord/discord-api-spec/main/specs/openapi.json',
        'notion': 'https://bump.sh/bump-examples/doc/notion.json',
        'spotify': 'https://raw.githubusercontent.com/sonallux/spotify-web-api/main/official-spotify-open-api.yml',
        'openai': 'https://raw.githubusercontent.com/openai/openai-openapi/master/openapi.yaml',
        'anthropic': 'https://raw.githubusercontent.com/anthropics/anthropic-sdk-python/main/openapi.json'
    }
    
    def __init__(self):
        self.spec_cache = {}
    
    def get_spec_url_for_platform(self, platform_name: str) -> Optional[str]:
        """Get known OpenAPI spec URL for a platform"""
        return self.KNOWN_SPEC_URLS.get(platform_name.lower())
    
    def fetch_spec(self, spec_url: str) -> Dict[str, Any]:
        """Fetch and parse OpenAPI specification from URL"""
        print(f"📥 Fetching OpenAPI spec from: {spec_url}")
        
        # Check cache
        if spec_url in self.spec_cache:
            print("  Using cached spec")
            return self.spec_cache[spec_url]
        
        try:
            response = requests.get(spec_url, timeout=30, headers={
                'User-Agent': 'API-Integration-Builder/1.0',
                'Accept': 'application/json, application/yaml, text/yaml'
            })
            response.raise_for_status()
            
            # Parse based on content type or file extension
            content_type = response.headers.get('content-type', '').lower()
            
            if 'yaml' in content_type or spec_url.endswith(('.yml', '.yaml')):
                spec = yaml.safe_load(response.text)
            else:
                spec = response.json()
            
            # Cache the spec
            self.spec_cache[spec_url] = spec
            
            print(f"✅ Successfully fetched OpenAPI spec (version: {spec.get('openapi', spec.get('swagger', 'unknown'))})")
            return spec
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Failed to fetch spec: {e}")
            raise
        except (json.JSONDecodeError, yaml.YAMLError) as e:
            print(f"❌ Failed to parse spec: {e}")
            raise
    
    def extract_endpoints(self, spec: Dict[str, Any]) -> List[OpenAPIEndpoint]:
        """Extract all endpoints from OpenAPI specification"""
        endpoints = []
        
        # Get paths section
        paths = spec.get('paths', {})
        
        # Get global parameters and security if any
        global_params = spec.get('parameters', [])
        global_security = spec.get('security', [])
        
        # Get servers for base URL
        servers = spec.get('servers', [])
        base_url = servers[0].get('url', '') if servers else ''
        
        print(f"📊 Processing {len(paths)} paths from OpenAPI spec...")
        
        # Handle Swagger 2.0 format (different structure)
        if 'swagger' in spec and spec['swagger'] == '2.0':
            return self._extract_swagger_2_endpoints(spec)
        
        # Handle cases where there's no 'paths' but there are direct endpoints
        if not paths and 'definitions' in spec:
            print("  No paths found, checking for Swagger 2.0 format...")
            return self._extract_swagger_2_endpoints(spec)
        
        for path, path_item in paths.items():
            # Skip if not a dict (could be a $ref)
            if not isinstance(path_item, dict):
                continue
            
            # Get path-level parameters
            path_params = path_item.get('parameters', [])
            
            # Process each HTTP method
            for method in ['get', 'post', 'put', 'patch', 'delete', 'options', 'head', 'trace']:
                if method not in path_item:
                    continue
                
                operation = path_item[method]
                
                # Skip if not a dict
                if not isinstance(operation, dict):
                    continue
                
                # Combine parameters
                all_params = []
                all_params.extend(self._resolve_parameters(global_params, spec))
                all_params.extend(self._resolve_parameters(path_params, spec))
                all_params.extend(self._resolve_parameters(
                    operation.get('parameters', []), spec
                ))
                
                # Get request body
                request_body = operation.get('requestBody')
                if request_body and '$ref' in request_body:
                    request_body = self._resolve_ref(request_body['$ref'], spec)
                
                # Get responses
                responses = operation.get('responses', {})
                resolved_responses = {}
                for status_code, response in responses.items():
                    if '$ref' in response:
                        resolved_responses[status_code] = self._resolve_ref(response['$ref'], spec)
                    else:
                        resolved_responses[status_code] = response
                
                # Get security requirements
                security = operation.get('security', global_security)
                
                # Create endpoint
                endpoint = OpenAPIEndpoint(
                    path=path,
                    method=method.upper(),
                    operation_id=operation.get('operationId'),
                    summary=operation.get('summary'),
                    description=operation.get('description'),
                    parameters=all_params,
                    request_body=request_body,
                    responses=resolved_responses,
                    tags=operation.get('tags', []),
                    security=security
                )
                
                endpoints.append(endpoint)
        
        print(f"✅ Extracted {len(endpoints)} endpoints from OpenAPI spec")
        return endpoints
    
    def _resolve_parameters(self, parameters: List, spec: Dict) -> List[Dict]:
        """Resolve parameter references"""
        resolved = []
        for param in parameters:
            if isinstance(param, dict):
                if '$ref' in param:
                    resolved.append(self._resolve_ref(param['$ref'], spec))
                else:
                    resolved.append(param)
        return resolved
    
    def _resolve_ref(self, ref: str, spec: Dict) -> Dict:
        """Resolve a $ref pointer in the spec"""
        if not ref.startswith('#/'):
            return {}
        
        # Remove '#/' prefix and split path
        path_parts = ref[2:].split('/')
        
        # Navigate to the referenced object
        current = spec
        for part in path_parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return {}
        
        return current
    
    def _extract_swagger_2_endpoints(self, spec: Dict[str, Any]) -> List[OpenAPIEndpoint]:
        """Extract endpoints from Swagger 2.0 format"""
        endpoints = []
        paths = spec.get('paths', {})
        
        print(f"📊 Processing Swagger 2.0 spec with {len(paths)} paths...")
        
        for path, path_item in paths.items():
            if not isinstance(path_item, dict):
                continue
                
            for method in ['get', 'post', 'put', 'patch', 'delete', 'options', 'head']:
                if method not in path_item:
                    continue
                    
                operation = path_item[method]
                if not isinstance(operation, dict):
                    continue
                
                # Extract parameters
                parameters = []
                for param in operation.get('parameters', []):
                    if isinstance(param, dict):
                        parameters.append(param)
                
                # Extract responses
                responses = operation.get('responses', {})
                
                # Create endpoint
                endpoint = OpenAPIEndpoint(
                    path=path,
                    method=method.upper(),
                    operation_id=operation.get('operationId'),
                    summary=operation.get('summary'),
                    description=operation.get('description'),
                    parameters=parameters,
                    request_body=None,  # Swagger 2.0 uses parameters
                    responses=responses,
                    tags=operation.get('tags', []),
                    security=operation.get('security', [])
                )
                
                endpoints.append(endpoint)
        
        print(f"✅ Extracted {len(endpoints)} endpoints from Swagger 2.0 spec")
        return endpoints
    
    def process_platform(self, platform_name: str, custom_spec_url: Optional[str] = None) -> Dict[str, Any]:
        """Process a platform using its OpenAPI spec"""
        # Get spec URL
        spec_url = custom_spec_url or self.get_spec_url_for_platform(platform_name)
        
        if not spec_url:
            return {
                'success': False,
                'error': f'No OpenAPI spec URL known for platform: {platform_name}'
            }
        
        try:
            # Fetch and parse spec
            spec = self.fetch_spec(spec_url)
            
            # Extract endpoints
            endpoints = self.extract_endpoints(spec)
            
            # Get API info
            info = spec.get('info', {})
            
            return {
                'success': True,
                'platform': platform_name,
                'spec_url': spec_url,
                'api_title': info.get('title', platform_name),
                'api_version': info.get('version', '1.0.0'),
                'api_description': info.get('description', ''),
                'endpoints': endpoints,
                'total_endpoints': len(endpoints),
                'openapi_version': spec.get('openapi', spec.get('swagger', 'unknown'))
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


# Example: Direct Slack OpenAPI spec processing
def process_slack_openapi():
    """Example of processing Slack's OpenAPI spec directly"""
    processor = OpenAPISpecProcessor()
    
    # Use Slack's official OpenAPI spec
    result = processor.process_platform('slack')
    
    if result['success']:
        print(f"\n🎯 Successfully processed Slack OpenAPI spec:")
        print(f"   API: {result['api_title']} v{result['api_version']}")
        print(f"   Total endpoints: {result['total_endpoints']}")
        print(f"   OpenAPI version: {result['openapi_version']}")
        
        # Show sample endpoints
        if result['endpoints']:
            print("\n   Sample endpoints:")
            for endpoint in result['endpoints'][:5]:
                print(f"     {endpoint.method} {endpoint.path}")
                if endpoint.summary:
                    print(f"       {endpoint.summary}")
    else:
        print(f"❌ Failed: {result['error']}")
    
    return result


if __name__ == "__main__":
    process_slack_openapi()