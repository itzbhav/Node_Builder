#!/usr/bin/env python3
"""
COMPONENT 4: LLM ANALYSIS ENGINE (HIGHEST COMPLEXITY - CRITICAL)
Extract ALL endpoints and understand platform capabilities using Claude
"""

import os
import json
import asyncio
from typing import Dict, List, Any, Optional
import requests
import re
from datetime import datetime

class LLMAnalysisEngine:
    """COMPONENT 4: LLM ANALYSIS ENGINE - Extract ALL endpoints and understand platform capabilities using Claude"""
    
    def __init__(self):
        self.claude_api_key = os.getenv("ANTHROPIC_API_KEY", "placeholder")
        self.claude_model = "claude-3-5-sonnet-20241022"
        
        if self.claude_api_key and self.claude_api_key != "placeholder":
            self.client = "claude"
            print("🤖 Using Claude for LLM analysis")
        else:
            self.client = None
            print("⚠️ No Claude API key found, LLM analysis disabled")
        
        # Analysis configuration
        self.max_tokens_per_request = 8000
        self.max_concurrent_requests = 5
        self.retry_attempts = 3
        
    async def analyze_documentation(self, content: str, platform_name: str = None) -> Dict[str, Any]:
        """Analyze documentation content to extract ALL endpoints and capabilities"""
        try:
            print(f"🤖 Starting LLM analysis of documentation...")
            start_time = datetime.now()
            
            # STEP 1: MULTI-PASS ENDPOINT EXTRACTION
            print(f"🔍 Step 1: Multi-pass endpoint extraction")
            endpoints = await self._multi_pass_endpoint_extraction(content)
            print(f"✅ Extracted {len(endpoints)} endpoints")
            
            # STEP 2: CONTEXT-AWARE ANALYSIS
            print(f"🧠 Step 2: Context-aware analysis")
            context_analysis = await self._context_aware_analysis(content, endpoints)
            print(f"✅ Context analysis completed")
            
            # STEP 3: SCHEMA AND PARAMETER EXTRACTION
            print(f"📋 Step 3: Schema and parameter extraction")
            enhanced_endpoints = await self._extract_schemas_and_parameters(endpoints, content)
            print(f"✅ Enhanced {len(enhanced_endpoints)} endpoints with schemas")
            
            # STEP 4: AUTHENTICATION REQUIREMENT ANALYSIS
            print(f"🔐 Step 4: Authentication requirement analysis")
            auth_analysis = await self._analyze_authentication_requirements(content)
            print(f"✅ Authentication analysis completed")
            
            # STEP 5: CAPABILITY SYNTHESIS
            print(f"🎯 Step 5: Capability synthesis")
            capabilities = await self._synthesize_capabilities(enhanced_endpoints, platform_name)
            print(f"✅ Synthesized {len(capabilities)} capabilities")
            
            # STEP 6: MULTI-PASS VALIDATION
            print(f"✅ Step 6: Multi-pass validation")
            validated_capabilities = await self._validate_extraction_results(capabilities, content)
            print(f"✅ Validated {len(validated_capabilities)} capabilities")
            
            total_time = (datetime.now() - start_time).total_seconds()
            print(f"🎯 LLM analysis completed in {total_time:.1f} seconds")
            
            return {
                "success": True,
                "platform_name": platform_name,
                "capabilities": validated_capabilities,
                "total_capabilities": len(validated_capabilities),
                "endpoints_found": len(endpoints),
                "auth_requirements": auth_analysis,
                "context_analysis": context_analysis,
                "processing_time": total_time,
                "llm_model": self.openai_model
            }
            
        except Exception as e:
            print(f"❌ LLM analysis error: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "platform_name": platform_name
            }
    
    async def _multi_pass_endpoint_extraction(self, content: str) -> List[Dict[str, Any]]:
        """Multi-pass endpoint extraction to ensure comprehensive coverage"""
        # Try Claude first for high accuracy
        try:
            from .claude_analysis_engine import ClaudeAnalysisEngine
            claude_engine = ClaudeAnalysisEngine()
            claude_endpoints = await claude_engine.extract_endpoints(content, "unknown")
            
            if claude_endpoints:
                print(f"✅ Claude extracted {len(claude_endpoints)} endpoints")
                # Convert to standard format
                return [
                    {
                        "path": endpoint.path,
                        "method": endpoint.method,
                        "description": endpoint.description,
                        "category": self._classify_endpoint_category(endpoint.path)
                    }
                    for endpoint in claude_endpoints
                ]
        except Exception as e:
            print(f"⚠️ Claude extraction failed: {str(e)}")
        
        # Fallback to existing methods
        if not self.client:
            print(f"🤖 LLM client not available, using hybrid intelligent extraction")
            # Use the hybrid engine for better results
            from .hybrid_llm_engine import HybridLLMEngine
            hybrid_engine = HybridLLMEngine()
            return await hybrid_engine.extract_endpoints_intelligently(content, platform_name)
        
        endpoints = []
        
        # PASS 1: Direct endpoint extraction
        print(f"   🔍 Pass 1: Direct endpoint extraction")
        pass1_endpoints = await self._extract_endpoints_pass1(content)
        endpoints.extend(pass1_endpoints)
        
        # PASS 2: Pattern-based extraction
        print(f"   🔍 Pass 2: Pattern-based extraction")
        pass2_endpoints = await self._extract_endpoints_pass2(content)
        endpoints.extend(pass2_endpoints)
        
        # PASS 3: Context-based extraction
        print(f"   🔍 Pass 3: Context-based extraction")
        pass3_endpoints = await self._extract_endpoints_pass3(content)
        endpoints.extend(pass3_endpoints)
        
        # Remove duplicates
        unique_endpoints = self._deduplicate_endpoints(endpoints)
        
        # Validate and filter endpoints
        validated_endpoints = self._validate_extracted_endpoints(unique_endpoints)
        
        print(f"✅ Multi-pass extraction: {len(unique_endpoints)} total, {len(validated_endpoints)} validated")
        return validated_endpoints
    
    async def _extract_endpoints_pass1(self, content: str) -> List[Dict[str, Any]]:
        """Pass 1: Direct endpoint extraction using LLM"""
        prompt = f"""
        You are an expert API developer extracting ACTUAL API endpoints from documentation.

        CRITICAL: Extract only endpoints that developers call to perform operations, NOT documentation pages.

        EXTRACT THESE (Real API endpoints):
        - GET /users/{{user_id}} (retrieve user)
        - POST /repos (create repository)  
        - PUT /files/{{file_id}} (update file)
        - DELETE /webhooks/{{webhook_id}} (delete webhook)
        - PATCH /issues/{{issue_id}} (update issue)

        DO NOT EXTRACT THESE (Documentation URLs):
        - /docs/api-reference (documentation page)
        - /guides/getting-started (guide page)
        - /tutorials/authentication (tutorial page)
        - /about/rest-api (about page)
        - /reference/overview (reference page)

        VALIDATION RULES:
        1. Must have HTTP method (GET, POST, PUT, DELETE, PATCH)
        2. Must operate on data/resources, not serve documentation
        3. Use {{parameter_name}} for path parameters
        4. Must NOT contain words: docs, guides, tutorials, about, help, reference

        Documentation content:
        {content[:4000]}

        OUTPUT FORMAT (JSON array only):
        [
          {{
            "method": "GET",
            "path": "/users/{{user_id}}",
            "description": "Get user by ID",
            "parameters": {{
              "path": {{"user_id": "string"}},
              "query": {{"include": "string"}}
            }}
          }}
        ]

        Focus ONLY on actual API endpoints that developers would call in their code.
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                return self._parse_endpoints_from_response(response)
        except Exception as e:
            print(f"Pass 1 extraction failed: {str(e)}")
        
        return []
    
    async def _extract_endpoints_pass2(self, content: str) -> List[Dict[str, Any]]:
        """Pass 2: Pattern-based extraction"""
        prompt = f"""
        CRITICAL: Look for actual API endpoint patterns, NOT documentation URLs.

        Documentation content:
        {content[:4000]}

        LOOK FOR:
        1. API URL patterns: /api/, /v1/, /rest/, /graphql
        2. HTTP method patterns: GET, POST, PUT, DELETE, PATCH
        3. Path parameter patterns: {{id}}, {{userId}}, {{resourceId}}
        4. Resource patterns: /users/, /repos/, /issues/, /messages/
        5. Code examples with real API calls

        IGNORE:
        - Documentation page URLs
        - Navigation links
        - Guide and tutorial paths
        - Documentation structure URLs

        Return a JSON array of endpoints with this exact format:
        [
            {{
                "path": "/api/endpoint",
                "method": "GET|POST|PUT|DELETE|PATCH",
                "description": "Brief description",
                "category": "communication|file_storage|project_management|crm|development|calendar|social_media|ecommerce|analytics|automation|general"
            }}
        ]

        Focus ONLY on actual API endpoints that developers would call.
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                return self._parse_endpoints_from_response(response)
        except Exception as e:
            print(f"Pass 2 extraction failed: {str(e)}")
        
        return []
    
    async def _extract_endpoints_pass3(self, content: str) -> List[Dict[str, Any]]:
        """Pass 3: Context-based extraction"""
        prompt = f"""
        Analyze this documentation for business context and extract endpoints that would logically exist based on the platform's functionality.

        Documentation content:
        {content[:4000]}

        Look for:
        1. Business functions mentioned (users, messages, files, etc.)
        2. Resource types discussed
        3. Workflow patterns
        4. Integration points
        5. Common API patterns for similar platforms

        Return a JSON array of logical endpoints with this exact format:
        [
            {{
                "path": "/api/endpoint",
                "method": "GET|POST|PUT|DELETE|PATCH",
                "description": "Brief description",
                "category": "communication|file_storage|project_management|crm|development|calendar|social_media|ecommerce|analytics|automation|general"
            }}
        ]

        Include endpoints that would logically exist even if not explicitly mentioned.
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                return self._parse_endpoints_from_response(response)
        except Exception as e:
            print(f"Pass 3 extraction failed: {str(e)}")
        
        return []
    
    async def _context_aware_analysis(self, content: str, endpoints: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Context-aware analysis to understand relationships between endpoints"""
        if not self.client:
            return {"relationships": [], "workflows": []}
        
        prompt = f"""
        Analyze these API endpoints and understand their relationships and business workflows:

        Endpoints:
        {json.dumps(endpoints[:20], indent=2)}

        Documentation context:
        {content[:2000]}

        Return a JSON object with:
        1. endpoint_relationships: How endpoints relate to each other
        2. business_workflows: Common workflows using these endpoints
        3. resource_hierarchy: How resources are organized
        4. authentication_patterns: Authentication requirements
        5. rate_limiting_patterns: Rate limiting considerations

        Format:
        {{
            "endpoint_relationships": [...],
            "business_workflows": [...],
            "resource_hierarchy": [...],
            "authentication_patterns": [...],
            "rate_limiting_patterns": [...]
        }}
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                return json.loads(response)
        except Exception as e:
            print(f"Context analysis failed: {str(e)}")
        
        return {"relationships": [], "workflows": []}
    
    async def _extract_schemas_and_parameters(self, endpoints: List[Dict[str, Any]], content: str) -> List[Dict[str, Any]]:
        """Extract schemas and parameters for each endpoint"""
        enhanced_endpoints = []
        
        for endpoint in endpoints[:10]:  # Limit to first 10 for speed
            try:
                enhanced = await self._enhance_endpoint_with_schemas(endpoint, content)
                enhanced_endpoints.append(enhanced)
            except Exception as e:
                print(f"Schema extraction failed for {endpoint['path']}: {str(e)}")
                enhanced_endpoints.append(endpoint)
        
        # Add remaining endpoints without enhancement
        enhanced_endpoints.extend(endpoints[10:])
        
        return enhanced_endpoints
    
    async def _enhance_endpoint_with_schemas(self, endpoint: Dict[str, Any], content: str) -> Dict[str, Any]:
        """Enhance a single endpoint with schema information"""
        if not self.client:
            return endpoint
        
        prompt = f"""
        Extract detailed schema information for this API endpoint:

        Endpoint: {endpoint['path']}
        Method: {endpoint['method']}
        Description: {endpoint['description']}

        Documentation context:
        {content[:2000]}

        Return a JSON object with:
        1. path_parameters: Parameters in the URL path
        2. query_parameters: Query string parameters
        3. request_body_schema: Request body structure (for POST/PUT/PATCH)
        4. response_schema: Response structure
        5. authentication_required: Whether auth is needed
        6. rate_limiting: Rate limiting info

        Format:
        {{
            "path_parameters": [...],
            "query_parameters": [...],
            "request_body_schema": {{...}},
            "response_schema": {{...}},
            "authentication_required": true/false,
            "rate_limiting": "..."
        }}
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                schema_info = json.loads(response)
                endpoint.update(schema_info)
        except Exception as e:
            print(f"Schema enhancement failed: {str(e)}")
        
        return endpoint
    
    async def _analyze_authentication_requirements(self, content: str) -> Dict[str, Any]:
        """Analyze authentication requirements from documentation"""
        if not self.client:
            return {"auth_types": [], "auth_methods": []}
        
        prompt = f"""
        Analyze the authentication requirements in this API documentation:

        Documentation content:
        {content[:3000]}

        Return a JSON object with:
        1. auth_types: Types of authentication (API Key, OAuth, Bearer, etc.)
        2. auth_methods: Specific authentication methods mentioned
        3. auth_scopes: Required scopes or permissions
        4. auth_endpoints: Authentication-related endpoints
        5. auth_headers: Required headers for authentication

        Format:
        {{
            "auth_types": [...],
            "auth_methods": [...],
            "auth_scopes": [...],
            "auth_endpoints": [...],
            "auth_headers": [...]
        }}
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                return json.loads(response)
        except Exception as e:
            print(f"Authentication analysis failed: {str(e)}")
        
        return {"auth_types": [], "auth_methods": []}
    
    async def _synthesize_capabilities(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> List[Dict[str, Any]]:
        """Synthesize endpoints into user-friendly capabilities"""
        capabilities = []
        
        for endpoint in endpoints:
            try:
                capability = {
                    "id": self._endpoint_to_capability_id(endpoint['path']),
                    "name": self._endpoint_to_capability_name(endpoint['path'], endpoint['method']),
                    "description": endpoint.get('description', f"{endpoint['method']} {endpoint['path']}"),
                    "category": endpoint.get('category', 'general'),
                    "method": endpoint['method'],
                    "endpoint": endpoint['path'],
                    "parameters": self._extract_parameters_from_endpoint(endpoint),
                    "platform": platform_name,
                    "valid": True,
                    "schema": endpoint.get('request_body_schema', {}),
                    "response_schema": endpoint.get('response_schema', {}),
                    "auth_required": endpoint.get('authentication_required', False),
                    "rate_limiting": endpoint.get('rate_limiting', '')
                }
                capabilities.append(capability)
            except Exception as e:
                print(f"Capability synthesis failed for {endpoint['path']}: {str(e)}")
        
        return capabilities
    
    async def _validate_extraction_results(self, capabilities: List[Dict[str, Any]], content: str) -> List[Dict[str, Any]]:
        """Validate extraction results for consistency and completeness"""
        if not self.client:
            return capabilities
        
        prompt = f"""
        Validate these extracted API capabilities against the original documentation:

        Capabilities:
        {json.dumps(capabilities[:10], indent=2)}

        Documentation content:
        {content[:2000]}

        Check for:
        1. Missing endpoints that should exist
        2. Incorrect endpoint paths
        3. Wrong HTTP methods
        4. Missing parameters
        5. Inconsistent descriptions

        Return a JSON object with:
        1. validation_results: List of validation issues found
        2. missing_endpoints: Endpoints that should exist but weren't found
        3. corrections: Corrections to existing capabilities
        4. confidence_score: Overall confidence in extraction (0-100)

        Format:
        {{
            "validation_results": [...],
            "missing_endpoints": [...],
            "corrections": [...],
            "confidence_score": 85
        }}
        """
        
        try:
            response = await self._make_llm_request(prompt)
            if response:
                validation = json.loads(response)
                
                # Apply corrections
                for correction in validation.get('corrections', []):
                    for capability in capabilities:
                        if capability['id'] == correction.get('id'):
                            capability.update(correction)
                
                # Add missing endpoints
                for missing in validation.get('missing_endpoints', []):
                    capabilities.append(missing)
                
                print(f"Validation confidence: {validation.get('confidence_score', 0)}%")
                
        except Exception as e:
            print(f"Validation failed: {str(e)}")
        
        return capabilities
    
    async def _make_llm_request(self, prompt: str) -> Optional[str]:
        """Make Claude API request with retry logic"""
        if not self.client:
            return None
            
        for attempt in range(self.retry_attempts):
            try:
                # Claude API request
                headers = {
                    'Content-Type': 'application/json',
                    'x-api-key': self.claude_api_key,
                    'anthropic-version': '2023-06-01'
                }
                
                payload = {
                    'model': self.claude_model,
                    'max_tokens': self.max_tokens_per_request,
                    'messages': [
                        {
                            'role': 'user',
                            'content': prompt
                        }
                    ]
                }
                
                response = requests.post(
                    'https://api.anthropic.com/v1/messages',
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result['content'][0]['text']
                else:
                    print(f"Claude API error: {response.status_code} - {response.text}")
                    
            except Exception as e:
                print(f"LLM request attempt {attempt + 1} failed: {str(e)}")
                if attempt < self.retry_attempts - 1:
                    await asyncio.sleep(1)
        
        return None
    
    def _parse_endpoints_from_response(self, response: str) -> List[Dict[str, Any]]:
        """Parse endpoints from LLM response"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\[.*\]', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except Exception as e:
            print(f"Failed to parse endpoints from response: {str(e)}")
        
        return []
    
    def _deduplicate_endpoints(self, endpoints: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate endpoints"""
        seen = set()
        unique_endpoints = []
        
        for endpoint in endpoints:
            key = f"{endpoint['method']}:{endpoint['path']}"
            if key not in seen:
                seen.add(key)
                unique_endpoints.append(endpoint)
        
        return unique_endpoints
    
    def _endpoint_to_capability_id(self, path: str) -> str:
        """Convert endpoint path to capability ID"""
        import re
        clean_path = re.sub(r'[^a-zA-Z0-9_]', '_', path)
        clean_path = re.sub(r'_+', '_', clean_path)
        clean_path = clean_path.strip('_')
        return f"capability_{clean_path}"
    
    def _endpoint_to_capability_name(self, path: str, method: str) -> str:
        """Convert endpoint path to capability name"""
        parts = path.split('/')
        meaningful_parts = [part for part in parts if part and part not in ['api', 'v1', 'v2', 'v3']]
        
        if meaningful_parts:
            name = ' '.join(meaningful_parts).replace('_', ' ').replace('-', ' ').title()
            return f"{method} {name}"
        else:
            return f"{method} {path}"
    
    def _extract_parameters_from_endpoint(self, endpoint: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract parameters from endpoint"""
        parameters = []
        
        # Path parameters
        path_params = re.findall(r'\{([^}]+)\}', endpoint['path'])
        for param in path_params:
            parameters.append({
                "name": param,
                "type": "string",
                "required": True,
                "in": "path",
                "description": f"Path parameter: {param}"
            })
        
        # Query parameters from schema
        if 'query_parameters' in endpoint:
            for param in endpoint['query_parameters']:
                parameters.append({
                    "name": param.get('name', ''),
                    "type": param.get('type', 'string'),
                    "required": param.get('required', False),
                    "in": "query",
                    "description": param.get('description', '')
                })
        
        return parameters

    def _enhanced_fallback_extraction(self, content: str) -> List[Dict[str, Any]]:
        """Enhanced fallback extraction that uses preserved endpoints and improved patterns"""
        endpoints = []

        print(f"🔍 Enhanced fallback extraction analyzing {len(content)} characters")
        print(f"📄 Content preview: {content[:200]}...")

        # STEP 1: Extract preserved endpoints from preprocessing
        preserved_endpoints = self._extract_preserved_endpoints(content)
        print(f"📋 Found {len(preserved_endpoints)} preserved endpoints from preprocessing")
        
        # STEP 2: Use enhanced regex patterns
        regex_endpoints = self._extract_with_enhanced_patterns(content)
        print(f"🔍 Found {len(regex_endpoints)} endpoints with enhanced patterns")
        
        # STEP 3: Combine and deduplicate
        all_endpoints = preserved_endpoints + regex_endpoints
        unique_endpoints = self._deduplicate_endpoints(all_endpoints)
        
        print(f"🎯 Total unique endpoints found: {len(unique_endpoints)}")
        return unique_endpoints

    def _extract_preserved_endpoints(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints that were preserved during preprocessing"""
        endpoints = []
        
        # Look for the "API ENDPOINTS FOUND:" section that was added during preprocessing
        if "API ENDPOINTS FOUND:" in content:
            api_section = content.split("API ENDPOINTS FOUND:")[1]
            if api_section:
                # Extract endpoints from the preserved section
                lines = api_section.split('\n')
                for line in lines:
                    line = line.strip()
                    if line.startswith('API endpoint: '):
                        path = line.replace('API endpoint: ', '').strip()
                        if self._is_valid_endpoint_path(path):
                            endpoint = {
                                "path": path,
                                "method": self._determine_method_from_path(path),
                                "description": f"API endpoint: {path}",
                                "category": self._classify_endpoint_category(path)
                            }
                            endpoints.append(endpoint)
                            print(f"   ✅ Preserved endpoint: {path}")
        
        return endpoints

    def _extract_with_enhanced_patterns(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints using enhanced regex patterns"""
        endpoints = []

        # Enhanced patterns for better extraction
        patterns = [
            # Direct API endpoint patterns (no quotes needed)
            r'(\/repos\/\{[^}]+\}\/\{[^}]+\}\/[^\s\)]+)',
            r'(\/user\/[^\s\)]+)',
            r'(\/search\/[^\s\)]+)',
            r'(\/orgs\/\{[^}]+\}\/[^\s\)]+)',

            # Slack API patterns
            r'(\/api\/chat\.[^\s\)]+)',
            r'(\/api\/conversations\.[^\s\)]+)',
            r'(\/api\/users\.[^\s\)]+)',
            r'(\/api\/files\.[^\s\)]+)',

            # Jira API patterns
            r'(\/rest\/api\/\d+\/[^\s\)]+)',
            r'(\/rest\/api\/\d+\/issue[^\s\)]*)',
            r'(\/rest\/api\/\d+\/project[^\s\)]*)',

            # Generic API patterns
            r'(\/api\/[^\s\)]+)',
            r'(\/v\d+\/[^\s\)]+)',
            r'(\/rest\/[^\s\)]+)',
            r'(\/graphql[^\s\)]*)',

            # Path parameter patterns
            r'(\/[^\s\)]*\{[^}]+\}[^\s\)]*)',

            # Code block patterns (for documentation)
            r'```[^`]*?(\/[a-zA-Z0-9\/\{\}\-\_]+)[^`]*?```',

            # Markdown link patterns
            r'\[([^\]]+)\]\(([^)]+)\)',

            # Quoted patterns (backup)
            r'["\'](\/[^\s"\']+)["\']',

            # API endpoint: prefix patterns
            r'API endpoint: (\S+)',

            # Curl command patterns
            r'curl[^"]*"([^"]+)"',

            # HTTP method + path patterns
            r'(GET|POST|PUT|DELETE|PATCH)\s+(\/[^\s]+)'
        ]
        
        for i, pattern in enumerate(patterns):
            matches = re.findall(pattern, content, re.IGNORECASE)
            print(f"   Pattern {i+1}: Found {len(matches)} matches")
            for match in matches:
                if isinstance(match, tuple):
                    # Handle tuple matches (like from markdown links or HTTP method + path)
                    if len(match) == 2 and match[0] in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                        # HTTP method + path pattern
                        method = match[0]
                        path = match[1]
                    else:
                        # Other tuple patterns
                        path = match[1] if len(match) > 1 else match[0]
                        method = self._determine_method_from_path(path)
                else:
                    path = match
                    method = self._determine_method_from_path(path)

                print(f"   Match: {path}")

                if self._is_valid_endpoint_path(path):
                    endpoint = {
                        "path": path,
                        "method": method,
                        "description": f"API endpoint: {path}",
                        "category": self._classify_endpoint_category(path)
                    }
                    endpoints.append(endpoint)
                    print(f"   ✅ Valid endpoint: {path} ({method})")
                else:
                    print(f"   ❌ Invalid endpoint: {path}")

        print(f"🎯 Total endpoints found: {len(endpoints)}")
        return endpoints

    def _fallback_endpoint_extraction(self, content: str) -> List[Dict[str, Any]]:
        """Legacy fallback endpoint extraction (kept for backward compatibility)"""
        return self._enhanced_fallback_extraction(content)
    
    def _is_valid_endpoint_path(self, path: str) -> bool:
        """Validate if path looks like a real API endpoint"""
        if not path or len(path) < 3:
            return False
        
        # Must start with /
        if not path.startswith('/'):
            return False
        
        # Must contain API-like patterns
        api_patterns = ['/api/', '/v', '/rest/', '/graphql', '/endpoint', '/repos/', '/user/', '/search/']
        if not any(pattern in path.lower() for pattern in api_patterns):
            return False
        
        # Avoid obvious non-endpoints
        invalid_patterns = ['javascript:', 'mailto:', 'tel:', '#', '.css', '.js', '.png', '.jpg', '.html']
        if any(pattern in path.lower() for pattern in invalid_patterns):
            return False
        
        return True
    
    def _determine_method_from_path(self, path: str) -> str:
        """Determine HTTP method based on endpoint path"""
        path_lower = path.lower()
        
        if any(word in path_lower for word in ['create', 'add', 'post', 'send', 'upload', 'new']):
            return 'POST'
        elif any(word in path_lower for word in ['update', 'put', 'modify', 'edit', 'change']):
            return 'PUT'
        elif any(word in path_lower for word in ['delete', 'remove', 'destroy', 'cancel']):
            return 'DELETE'
        elif any(word in path_lower for word in ['patch', 'partial']):
            return 'PATCH'
        else:
            return 'GET'
    
    def _classify_endpoint_category(self, path: str) -> str:
        """Classify endpoint based on path"""
        path_lower = path.lower()
        
        if any(word in path_lower for word in ['user', 'auth', 'login', 'token', 'account']):
            return 'authentication'
        elif any(word in path_lower for word in ['message', 'chat', 'send', 'email', 'notification']):
            return 'communication'
        elif any(word in path_lower for word in ['file', 'upload', 'download', 'media', 'attachment']):
            return 'file_management'
        elif any(word in path_lower for word in ['search', 'query', 'find', 'filter']):
            return 'search'
        elif any(word in path_lower for word in ['issue', 'project', 'task', 'workflow']):
            return 'project_management'
        elif any(word in path_lower for word in ['repo', 'code', 'commit', 'pull']):
            return 'development'
        else:
            return 'general'
    
    def _validate_extracted_endpoints(self, endpoints: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Filter out documentation URLs and invalid endpoints"""
        validated = []
        
        for endpoint in endpoints:
            # Skip if no HTTP method
            method = endpoint.get('method', '').upper()
            if method not in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                print(f"❌ Skipped (no valid method): {endpoint}")
                continue
                
            # Skip documentation URLs
            path = endpoint.get('path', '')
            if self._is_documentation_url(path):
                print(f"❌ Skipped (documentation URL): {path}")
                continue
                
            # Skip if no API pattern
            if not self._has_api_pattern(path):
                print(f"❌ Skipped (not API pattern): {path}")
                continue
                
            validated.append(endpoint)
        
        return validated
    
    def _is_documentation_url(self, path: str) -> bool:
        """Check if path is a documentation URL"""
        doc_indicators = [
            'docs', 'guides', 'tutorial', 'about', 'help', 
            'reference', 'overview', 'getting-started',
            'introduction', 'examples', 'quickstart', 'guide',
            'authentication', 'verifying', 'surfaces', 'interaction',
            'payloads', 'views', 'methods'
        ]
        path_lower = path.lower()
        return any(indicator in path_lower for indicator in doc_indicators)
    
    def _has_api_pattern(self, path: str) -> bool:
        """Check if path looks like an API endpoint"""
        import re
        
        # Must start with /
        if not path.startswith('/'):
            return False
            
        # Should have resource pattern or parameters
        has_parameters = '{' in path and '}' in path
        has_resource = re.match(r'^/[a-zA-Z0-9_-]+', path)
        
        return has_parameters or has_resource 