"""
API Information Extractor
=========================
Extracts detailed API information including parameters, schemas, and validation rules.
"""

import re
import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
import requests
from bs4 import BeautifulSoup


class ParameterType(Enum):
    """Parameter data types"""
    STRING = "string"
    INTEGER = "integer"
    NUMBER = "number"
    BOOLEAN = "boolean"
    ARRAY = "array"
    OBJECT = "object"
    FILE = "file"


@dataclass
class ParameterSchema:
    """Complete parameter schema"""
    name: str
    type: ParameterType
    required: bool
    description: str
    location: str  # path, query, header, body
    default: Any = None
    example: Any = None
    enum: List[Any] = field(default_factory=list)
    minimum: Optional[float] = None
    maximum: Optional[float] = None
    pattern: Optional[str] = None
    format: Optional[str] = None  # email, date, uuid, etc.
    items: Optional[Dict] = None  # For arrays
    properties: Optional[Dict] = None  # For objects


@dataclass
class EndpointInfo:
    """Complete endpoint information"""
    path: str
    method: str
    operation_id: str
    summary: str
    description: str
    parameters: List[ParameterSchema]
    request_body: Optional[Dict]
    response_schemas: Dict[str, Dict]
    error_codes: Dict[str, str]
    examples: List[Dict]
    rate_limits: Optional[Dict]
    auth_required: bool


@dataclass
class ExtractedAPIInfo:
    """Complete extracted API information"""
    endpoints: List[EndpointInfo]
    global_parameters: List[ParameterSchema]
    authentication: Dict[str, Any]
    base_headers: Dict[str, str]
    rate_limits: Dict[str, Any]
    error_patterns: Dict[str, str]
    data_formats: Dict[str, Any]


class APIInformationExtractor:
    """
    Extracts complete API information from various sources
    """
    
    def __init__(self):
        self.type_patterns = {
            'string': [r'string', r'text', r'str', r'varchar'],
            'integer': [r'int', r'integer', r'number', r'long'],
            'boolean': [r'bool', r'boolean', r'true.*false'],
            'array': [r'array', r'list', r'\[\]'],
            'object': [r'object', r'dict', r'json', r'{}'],
            'number': [r'float', r'double', r'decimal', r'number'],
        }
        
        self.format_patterns = {
            'email': r'[\w\.-]+@[\w\.-]+\.\w+',
            'url': r'https?://[\w\.-]+',
            'uuid': r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',
            'date': r'\d{4}-\d{2}-\d{2}',
            'datetime': r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}',
            'phone': r'\+?\d{1,3}[-.\s]?\(?\d{1,3}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,4}'
        }
    
    def extract_api_info(self, platform_info: Dict[str, Any]) -> ExtractedAPIInfo:
        """
        Extract complete API information from platform discovery data using enhanced extraction
        """
        endpoints = []
        
        # Try enhanced extraction first if we have api_docs_url
        if platform_info.get('api_docs_url'):
            try:
                from .enhanced_endpoint_extractor import EnhancedEndpointExtractor
                import asyncio
                
                print("🚀 Using enhanced endpoint extraction...")
                enhanced_extractor = EnhancedEndpointExtractor()
                
                # Run the async extraction
                platform_name = platform_info.get('name', 'unknown')
                
                # Check if we're already in an async context
                try:
                    # Try to get the current loop
                    loop = asyncio.get_running_loop()
                    # If we get here, we're in an async context - use a thread pool
                    import concurrent.futures
                    import threading
                    
                    def run_extraction():
                        # Create a new event loop in the thread
                        new_loop = asyncio.new_event_loop()
                        asyncio.set_event_loop(new_loop)
                        try:
                            return new_loop.run_until_complete(
                                enhanced_extractor.extract_endpoints(
                                    platform_info['api_docs_url'], 
                                    platform_name
                                )
                            )
                        finally:
                            new_loop.close()
                    
                    with concurrent.futures.ThreadPoolExecutor() as executor:
                        future = executor.submit(run_extraction)
                        extraction_result = future.result(timeout=30)  # 30 second timeout
                        
                except RuntimeError:
                    # No running loop, safe to create one
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    try:
                        extraction_result = loop.run_until_complete(
                            enhanced_extractor.extract_endpoints(
                                platform_info['api_docs_url'], 
                                platform_name
                            )
                        )
                    finally:
                        loop.close()
                
                # Convert enhanced endpoints to legacy format
                endpoints = self._convert_enhanced_endpoints_to_legacy(extraction_result.endpoints)
                
                print(f"✅ Enhanced extraction: {len(endpoints)} endpoints (quality: {extraction_result.quality_score:.1f}/100)")
                
            except Exception as e:
                print(f"⚠️ Enhanced extraction failed, falling back to legacy: {e}")
                # Fallback to legacy extraction
                endpoints = self._fallback_legacy_extraction(platform_info)
        else:
            # Use legacy extraction for non-URL sources
            endpoints = self._fallback_legacy_extraction(platform_info)
        
        # Extract global information
        global_params = self._extract_global_parameters(endpoints)
        auth_info = self._enhance_authentication(platform_info.get('auth_method', {}))
        headers = self._extract_required_headers(platform_info, endpoints)
        rate_limits = self._extract_rate_limits(platform_info)
        error_patterns = self._extract_error_patterns(endpoints)
        data_formats = self._detect_data_formats(endpoints)
        
        return ExtractedAPIInfo(
            endpoints=endpoints,
            global_parameters=global_params,
            authentication=auth_info,
            base_headers=headers,
            rate_limits=rate_limits,
            error_patterns=error_patterns,
            data_formats=data_formats
        )
    
    def _convert_enhanced_endpoints_to_legacy(self, enhanced_endpoints) -> List[EndpointInfo]:
        """Convert enhanced endpoints to legacy EndpointInfo format"""
        legacy_endpoints = []
        
        for enhanced_ep in enhanced_endpoints:
            # Convert parameters
            parameters = []
            for param in enhanced_ep.parameters:
                param_type = self._map_parameter_type(param.get('type', 'string'))
                
                parameter = ParameterSchema(
                    name=param.get('name', ''),
                    type=param_type,
                    required=param.get('required', False),
                    description=param.get('description', ''),
                    location=param.get('location', 'query'),
                    default=param.get('default'),
                    example=param.get('example'),
                    enum=param.get('enum', []),
                    minimum=param.get('minimum'),
                    maximum=param.get('maximum'),
                    pattern=param.get('pattern'),
                    format=param.get('format'),
                    items=param.get('items'),
                    properties=param.get('properties')
                )
                parameters.append(parameter)
            
            # Create legacy endpoint with ALL required fields matching the EndpointInfo dataclass
            legacy_endpoint = EndpointInfo(
                path=enhanced_ep.path,
                method=enhanced_ep.method,
                operation_id=enhanced_ep.path.replace('/', '_').replace('{', '').replace('}', '').strip('_') or f"{enhanced_ep.method.lower()}_{enhanced_ep.path.replace('/', '_').strip('_')}",
                summary=enhanced_ep.summary or f"{enhanced_ep.method} {enhanced_ep.path}",
                description=enhanced_ep.description or enhanced_ep.summary or f"Endpoint for {enhanced_ep.method} {enhanced_ep.path}",
                parameters=parameters,
                request_body={} if not hasattr(enhanced_ep, 'request_body') else enhanced_ep.request_body,
                response_schemas={'200': {'type': 'object', 'description': 'Success'}, '400': {'type': 'object', 'description': 'Bad Request'}},
                error_codes={'400': 'Bad Request', '401': 'Unauthorized', '403': 'Forbidden', '404': 'Not Found', '500': 'Internal Server Error'},
                examples=enhanced_ep.examples[:3] if enhanced_ep.examples else [],
                rate_limits=enhanced_ep.rate_limiting if hasattr(enhanced_ep, 'rate_limiting') else None,
                auth_required=enhanced_ep.authentication is not None if hasattr(enhanced_ep, 'authentication') else True
            )
            legacy_endpoints.append(legacy_endpoint)
        
        return legacy_endpoints
    
    def _map_parameter_type(self, type_str: str) -> ParameterType:
        """Map string type to ParameterType enum"""
        type_mapping = {
            'string': ParameterType.STRING,
            'integer': ParameterType.INTEGER,
            'number': ParameterType.NUMBER,
            'boolean': ParameterType.BOOLEAN,
            'array': ParameterType.ARRAY,
            'object': ParameterType.OBJECT,
            'file': ParameterType.FILE
        }
        return type_mapping.get(type_str.lower(), ParameterType.STRING)
    
    def _fallback_legacy_extraction(self, platform_info: Dict[str, Any]) -> List[EndpointInfo]:
        """Fallback to legacy extraction methods"""
        endpoints = []
        
        # Process OpenAPI spec if available
        if platform_info.get('openapi_spec_url'):
            endpoints = self._extract_from_openapi(platform_info['openapi_spec_url'])
        
        # Enhance or extract from documentation using legacy method
        if not endpoints and platform_info.get('api_docs_url'):
            endpoints = self._extract_from_documentation(
                platform_info['api_docs_url'],
                platform_info.get('endpoints', [])
            )
        
        return endpoints
    
    def _extract_from_openapi(self, openapi_url: str) -> List[EndpointInfo]:
        """
        Extract endpoint information from OpenAPI specification
        """
        try:
            response = requests.get(openapi_url, timeout=10)
            spec = response.json()
            
            endpoints = []
            paths = spec.get('paths', {})
            
            # Get global parameters if any
            global_params = spec.get('components', {}).get('parameters', {})
            
            for path, path_item in paths.items():
                # Get path-level parameters
                path_params = path_item.get('parameters', [])
                
                for method in ['get', 'post', 'put', 'patch', 'delete']:
                    if method not in path_item:
                        continue
                    
                    operation = path_item[method]
                    
                    # Extract parameters
                    params = self._parse_openapi_parameters(
                        operation.get('parameters', []) + path_params,
                        global_params
                    )
                    
                    # Extract request body
                    request_body = self._parse_request_body(
                        operation.get('requestBody', {})
                    )
                    
                    # Extract responses
                    responses = self._parse_responses(
                        operation.get('responses', {})
                    )
                    
                    # Extract examples
                    examples = self._extract_examples(operation)
                    
                    endpoint = EndpointInfo(
                        path=path,
                        method=method.upper(),
                        operation_id=operation.get('operationId', ''),
                        summary=operation.get('summary', ''),
                        description=operation.get('description', ''),
                        parameters=params,
                        request_body=request_body,
                        response_schemas=responses['schemas'],
                        error_codes=responses['errors'],
                        examples=examples,
                        rate_limits=None,
                        auth_required=bool(operation.get('security', True))
                    )
                    
                    endpoints.append(endpoint)
            
            return endpoints
            
        except Exception as e:
            print(f"Error extracting from OpenAPI: {e}")
            return []
    
    def _extract_from_documentation(self, docs_url: str, 
                                   basic_endpoints: List[Dict]) -> List[EndpointInfo]:
        """
        Extract endpoint information from HTML documentation
        """
        endpoints = []
        
        try:
            response = requests.get(docs_url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Enhance basic endpoints with documentation info
            for basic_endpoint in basic_endpoints:
                # Try to find detailed info for this endpoint
                endpoint_info = self._find_endpoint_details(
                    soup,
                    basic_endpoint['path'],
                    basic_endpoint['method']
                )
                
                # Extract parameters from documentation
                params = self._extract_parameters_from_html(soup, basic_endpoint['path'])
                
                # Create endpoint info
                endpoint = EndpointInfo(
                    path=basic_endpoint['path'],
                    method=basic_endpoint['method'],
                    operation_id=self._generate_operation_id(
                        basic_endpoint['method'],
                        basic_endpoint['path']
                    ),
                    summary=endpoint_info.get('summary', ''),
                    description=endpoint_info.get('description', ''),
                    parameters=params,
                    request_body=endpoint_info.get('request_body'),
                    response_schemas=endpoint_info.get('responses', {}),
                    error_codes=endpoint_info.get('errors', {}),
                    examples=endpoint_info.get('examples', []),
                    rate_limits=None,
                    auth_required=True
                )
                
                endpoints.append(endpoint)
            
            return endpoints
            
        except Exception as e:
            print(f"Error extracting from documentation: {e}")
            return []
    
    def _parse_openapi_parameters(self, parameters: List[Dict], 
                                 global_params: Dict) -> List[ParameterSchema]:
        """
        Parse OpenAPI parameter definitions
        """
        parsed = []
        
        for param in parameters:
            # Handle parameter references
            if '$ref' in param:
                ref_name = param['$ref'].split('/')[-1]
                if ref_name in global_params:
                    param = global_params[ref_name]
            
            schema = param.get('schema', {})
            
            param_schema = ParameterSchema(
                name=param.get('name', ''),
                type=self._map_openapi_type(schema.get('type', 'string')),
                required=param.get('required', False),
                description=param.get('description', ''),
                location=param.get('in', 'query'),
                default=schema.get('default'),
                example=schema.get('example') or param.get('example'),
                enum=schema.get('enum', []),
                minimum=schema.get('minimum'),
                maximum=schema.get('maximum'),
                pattern=schema.get('pattern'),
                format=schema.get('format'),
                items=schema.get('items'),
                properties=schema.get('properties')
            )
            
            parsed.append(param_schema)
        
        return parsed
    
    def _parse_request_body(self, request_body: Dict) -> Optional[Dict]:
        """
        Parse request body schema
        """
        if not request_body:
            return None
        
        content = request_body.get('content', {})
        
        # Prefer JSON content
        if 'application/json' in content:
            json_content = content['application/json']
            schema = json_content.get('schema', {})
            
            return {
                'type': 'json',
                'required': request_body.get('required', False),
                'schema': self._simplify_schema(schema),
                'example': json_content.get('example')
            }
        
        # Handle form data
        elif 'application/x-www-form-urlencoded' in content:
            form_content = content['application/x-www-form-urlencoded']
            schema = form_content.get('schema', {})
            
            return {
                'type': 'form',
                'required': request_body.get('required', False),
                'schema': self._simplify_schema(schema)
            }
        
        # Handle multipart (file uploads)
        elif 'multipart/form-data' in content:
            multipart_content = content['multipart/form-data']
            schema = multipart_content.get('schema', {})
            
            return {
                'type': 'multipart',
                'required': request_body.get('required', False),
                'schema': self._simplify_schema(schema)
            }
        
        return None
    
    def _parse_responses(self, responses: Dict) -> Dict[str, Any]:
        """
        Parse response definitions
        """
        response_schemas = {}
        error_codes = {}
        
        for status_code, response in responses.items():
            description = response.get('description', '')
            
            # Map error codes
            if status_code.startswith('4') or status_code.startswith('5'):
                error_codes[status_code] = description
            
            # Extract response schema
            content = response.get('content', {})
            if 'application/json' in content:
                json_content = content['application/json']
                schema = json_content.get('schema', {})
                
                response_schemas[status_code] = {
                    'description': description,
                    'schema': self._simplify_schema(schema),
                    'example': json_content.get('example')
                }
        
        return {
            'schemas': response_schemas,
            'errors': error_codes
        }
    
    def _extract_examples(self, operation: Dict) -> List[Dict]:
        """
        Extract examples from operation
        """
        examples = []
        
        # Check for x-code-samples
        if 'x-code-samples' in operation:
            for sample in operation['x-code-samples']:
                examples.append({
                    'lang': sample.get('lang', 'curl'),
                    'source': sample.get('source', '')
                })
        
        # Check request body examples
        request_body = operation.get('requestBody', {})
        content = request_body.get('content', {})
        
        if 'application/json' in content:
            json_content = content['application/json']
            if 'example' in json_content:
                examples.append({
                    'type': 'request',
                    'format': 'json',
                    'data': json_content['example']
                })
            elif 'examples' in json_content:
                for name, example in json_content['examples'].items():
                    examples.append({
                        'type': 'request',
                        'name': name,
                        'format': 'json',
                        'data': example.get('value')
                    })
        
        return examples
    
    def _extract_parameters_from_html(self, soup: BeautifulSoup, 
                                     endpoint_path: str) -> List[ParameterSchema]:
        """
        Extract parameters from HTML documentation
        """
        params = []
        
        # Look for parameter tables
        tables = soup.find_all('table')
        
        for table in tables:
            # Check if this table is for our endpoint
            prev_element = table.find_previous(['h2', 'h3', 'h4', 'code'])
            if prev_element and endpoint_path in prev_element.get_text():
                # Parse parameter table
                rows = table.find_all('tr')
                
                for row in rows[1:]:  # Skip header
                    cells = row.find_all(['td', 'th'])
                    
                    if len(cells) >= 2:
                        name = cells[0].get_text().strip()
                        type_text = cells[1].get_text().strip() if len(cells) > 1 else 'string'
                        required = 'required' in row.get_text().lower()
                        description = cells[2].get_text().strip() if len(cells) > 2 else ''
                        
                        param = ParameterSchema(
                            name=name,
                            type=self._detect_type(type_text),
                            required=required,
                            description=description,
                            location=self._detect_param_location(name, endpoint_path)
                        )
                        
                        params.append(param)
        
        return params
    
    def _detect_type(self, type_text: str) -> ParameterType:
        """
        Detect parameter type from text
        """
        type_lower = type_text.lower()
        
        for param_type, patterns in self.type_patterns.items():
            for pattern in patterns:
                if re.search(pattern, type_lower):
                    return ParameterType(param_type)
        
        return ParameterType.STRING
    
    def _detect_param_location(self, param_name: str, endpoint_path: str) -> str:
        """
        Detect where parameter should be sent
        """
        # Check if parameter is in path
        if f'{{{param_name}}}' in endpoint_path:
            return 'path'
        
        # Common header parameters
        header_params = ['authorization', 'content-type', 'accept', 'user-agent', 'api-key']
        if param_name.lower() in header_params:
            return 'header'
        
        # Default to query for GET, body for POST/PUT/PATCH
        return 'query'  # This should be determined by method
    
    def _find_endpoint_details(self, soup: BeautifulSoup, 
                              path: str, method: str) -> Dict[str, Any]:
        """
        Find detailed information for a specific endpoint
        """
        details = {
            'summary': '',
            'description': '',
            'request_body': None,
            'responses': {},
            'errors': {},
            'examples': []
        }
        
        # Look for endpoint section
        endpoint_text = f"{method} {path}"
        
        # Find all text containing endpoint
        for element in soup.find_all(text=re.compile(re.escape(endpoint_text), re.I)):
            parent = element.parent
            
            # Look for description in nearby elements
            next_p = parent.find_next_sibling('p')
            if next_p:
                details['description'] = next_p.get_text().strip()
            
            # Look for code examples
            next_code = parent.find_next_sibling('pre')
            if next_code:
                details['examples'].append({
                    'type': 'code',
                    'content': next_code.get_text().strip()
                })
            
            # Look for response information
            response_section = parent.find_next('h4', text=re.compile('response', re.I))
            if response_section:
                response_code = response_section.find_next('code')
                if response_code:
                    details['responses']['200'] = {
                        'example': response_code.get_text().strip()
                    }
        
        return details
    
    def _generate_operation_id(self, method: str, path: str) -> str:
        """
        Generate operation ID from method and path
        """
        # Remove parameters from path
        clean_path = re.sub(r'\{[^}]+\}', '', path)
        
        # Split path and get meaningful parts
        parts = clean_path.strip('/').split('/')
        
        # Create operation ID
        if parts:
            resource = parts[-1]
            action = method.lower()
            
            if method == 'GET':
                action = 'get' if '{' in path else 'list'
            elif method == 'POST':
                action = 'create'
            elif method == 'PUT' or method == 'PATCH':
                action = 'update'
            elif method == 'DELETE':
                action = 'delete'
            
            return f"{action}_{resource}"
        
        return f"{method.lower()}_operation"
    
    def _extract_global_parameters(self, endpoints: List[EndpointInfo]) -> List[ParameterSchema]:
        """
        Extract parameters that appear across multiple endpoints
        """
        param_frequency = {}
        
        # Count parameter occurrences
        for endpoint in endpoints:
            for param in endpoint.parameters:
                key = f"{param.name}:{param.location}"
                if key not in param_frequency:
                    param_frequency[key] = {
                        'param': param,
                        'count': 0
                    }
                param_frequency[key]['count'] += 1
        
        # Extract parameters that appear in >30% of endpoints
        threshold = len(endpoints) * 0.3
        global_params = []
        
        for key, data in param_frequency.items():
            if data['count'] >= threshold:
                global_params.append(data['param'])
        
        return global_params
    
    def _enhance_authentication(self, auth_method: Dict) -> Dict[str, Any]:
        """
        Enhance authentication information with details
        """
        auth_type = auth_method.get('type', 'unknown')
        details = auth_method.get('details', {})
        
        enhanced = {
            'type': auth_type,
            'details': details,
            'required_for_all': True
        }
        
        # Add type-specific enhancements
        if auth_type == 'bearer':
            enhanced['header_format'] = 'Authorization: Bearer {token}'
            enhanced['token_placeholder'] = 'YOUR_API_TOKEN'
        elif auth_type == 'api_key':
            location = details.get('in', 'header')
            name = details.get('name', 'X-API-Key')
            
            if location == 'header':
                enhanced['header_format'] = f'{name}: {{api_key}}'
            else:
                enhanced['query_param'] = name
        elif auth_type == 'oauth2':
            enhanced['flow'] = details.get('flow', 'authorization_code')
            enhanced['scopes'] = details.get('scopes', [])
        
        return enhanced
    
    def _extract_required_headers(self, platform_info: Dict, 
                                 endpoints: List[EndpointInfo]) -> Dict[str, str]:
        """
        Extract required headers
        """
        headers = {}
        
        # Common headers
        headers['Content-Type'] = 'application/json'
        headers['Accept'] = 'application/json'
        
        # Platform-specific headers
        platform_name = platform_info.get('name', '').lower()
        
        if 'notion' in platform_name:
            headers['Notion-Version'] = '2022-06-28'
        elif 'stripe' in platform_name:
            headers['Stripe-Version'] = '2020-08-27'
        elif 'github' in platform_name:
            headers['X-GitHub-Api-Version'] = '2022-11-28'
        
        return headers
    
    def _extract_rate_limits(self, platform_info: Dict) -> Dict[str, Any]:
        """
        Extract rate limiting information
        """
        metadata = platform_info.get('metadata', {})
        rate_limits = metadata.get('rate_limits', {})
        
        # Add defaults if not found
        if not rate_limits:
            rate_limits = {
                'default': {
                    'requests': 1000,
                    'window': 'hour',
                    'retry_after_header': 'Retry-After'
                }
            }
        
        return rate_limits
    
    def _extract_error_patterns(self, endpoints: List[EndpointInfo]) -> Dict[str, str]:
        """
        Extract common error patterns
        """
        errors = {
            '400': 'Bad Request - Invalid parameters',
            '401': 'Unauthorized - Invalid or missing authentication',
            '403': 'Forbidden - Insufficient permissions',
            '404': 'Not Found - Resource does not exist',
            '429': 'Too Many Requests - Rate limit exceeded',
            '500': 'Internal Server Error',
            '503': 'Service Unavailable'
        }
        
        # Collect endpoint-specific errors
        for endpoint in endpoints:
            for code, message in endpoint.error_codes.items():
                if message and code not in errors:
                    errors[code] = message
        
        return errors
    
    def _detect_data_formats(self, endpoints: List[EndpointInfo]) -> Dict[str, Any]:
        """
        Detect common data formats used
        """
        formats = {
            'request_format': 'json',
            'response_format': 'json',
            'date_format': 'ISO8601',
            'pagination_style': 'offset',
            'id_format': 'uuid'
        }
        
        # Analyze endpoints to detect patterns
        for endpoint in endpoints:
            for param in endpoint.parameters:
                # Check for pagination
                if param.name in ['page', 'offset', 'cursor']:
                    if param.name == 'cursor':
                        formats['pagination_style'] = 'cursor'
                    elif param.name == 'page':
                        formats['pagination_style'] = 'page'
                
                # Check date format
                if param.format == 'date-time':
                    formats['date_format'] = 'ISO8601'
                elif param.format == 'date':
                    formats['date_format'] = 'YYYY-MM-DD'
        
        return formats
    
    def _simplify_schema(self, schema: Dict) -> Dict:
        """
        Simplify complex schema for easier use
        """
        simplified = {
            'type': schema.get('type', 'object')
        }
        
        if 'properties' in schema:
            simplified['properties'] = {}
            for prop_name, prop_schema in schema['properties'].items():
                simplified['properties'][prop_name] = {
                    'type': prop_schema.get('type', 'string'),
                    'required': prop_name in schema.get('required', []),
                    'description': prop_schema.get('description', '')
                }
        
        if 'items' in schema:
            simplified['items'] = self._simplify_schema(schema['items'])
        
        return simplified
    
    def _map_openapi_type(self, openapi_type: str) -> ParameterType:
        """
        Map OpenAPI type to our ParameterType
        """
        type_map = {
            'string': ParameterType.STRING,
            'integer': ParameterType.INTEGER,
            'number': ParameterType.NUMBER,
            'boolean': ParameterType.BOOLEAN,
            'array': ParameterType.ARRAY,
            'object': ParameterType.OBJECT,
            'file': ParameterType.FILE
        }
        
        return type_map.get(openapi_type, ParameterType.STRING)


# Test function
def test_extractor():
    """Test the API information extractor"""
    extractor = APIInformationExtractor()
    
    # Sample platform info
    platform_info = {
        'name': 'stripe',
        'openapi_spec_url': 'https://api.stripe.com/v1/openapi',
        'api_docs_url': 'https://stripe.com/docs/api',
        'auth_method': {
            'type': 'bearer',
            'details': {'format': 'Bearer sk_test_xxx'}
        },
        'endpoints': [
            {
                'path': '/v1/charges',
                'method': 'POST',
                'summary': 'Create a charge'
            }
        ]
    }
    
    # Extract API information
    api_info = extractor.extract_api_info(platform_info)
    
    print(f"\n📊 Extracted API Information:")
    print(f"  Endpoints: {len(api_info.endpoints)}")
    print(f"  Global Parameters: {len(api_info.global_parameters)}")
    print(f"  Auth Type: {api_info.authentication.get('type')}")
    print(f"  Required Headers: {list(api_info.base_headers.keys())}")
    print(f"  Error Patterns: {len(api_info.error_patterns)}")
    
    if api_info.endpoints:
        endpoint = api_info.endpoints[0]
        print(f"\n  Sample Endpoint: {endpoint.method} {endpoint.path}")
        print(f"    Parameters: {len(endpoint.parameters)}")
        print(f"    Auth Required: {endpoint.auth_required}")
    
    return api_info


if __name__ == "__main__":
    test_extractor()