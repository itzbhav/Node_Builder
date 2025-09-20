#!/usr/bin/env python3
"""
HYBRID LLM ENGINE - Works with or without OpenAI API
Provides intelligent endpoint extraction using multiple strategies
"""

import os
import json
import re
from typing import Dict, List, Any, Optional
from datetime import datetime

class HybridLLMEngine:
    """Hybrid LLM Engine that works with or without OpenAI API"""
    
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "placeholder")
        self.use_openai = self.openai_api_key and self.openai_api_key != "placeholder"
        self.platform_name = None  # Will be set during extraction
        
        if self.use_openai:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.openai_api_key)
                print("🤖 OpenAI client initialized")
            except ImportError:
                self.client = None
                self.use_openai = False
        else:
            self.client = None
            print("🤖 Using enhanced pattern matching (no OpenAI API key)")
    
    async def extract_endpoints_intelligently(self, content: str, platform_name: str = None) -> List[Dict[str, Any]]:
        """Intelligent endpoint extraction using multiple strategies"""
        print(f"🧠 Starting intelligent endpoint extraction for {platform_name or 'unknown platform'}...")
        start_time = datetime.now()
        self.platform_name = platform_name  # Store for use in helper methods
        
        # Use the strict API extractor for better results
        from .strict_api_extractor import StrictAPIExtractor
        strict_extractor = StrictAPIExtractor()
        strict_endpoints = strict_extractor.extract_endpoints(content)
        
        if strict_endpoints:
            print(f"✅ Strict extractor found {len(strict_endpoints)} real API endpoints")
            return strict_endpoints
        
        # Fallback to original method if strict extractor finds nothing
        print("🔄 Fallback to original extraction method")
        endpoints = []
        
        # STRATEGY 1: Use OpenAI if available
        if self.use_openai and self.client:
            print("🤖 Strategy 1: Using OpenAI for intelligent extraction")
            llm_endpoints = await self._extract_with_openai(content)
            endpoints.extend(llm_endpoints)
            print(f"✅ OpenAI found {len(llm_endpoints)} endpoints")
        
        # STRATEGY 2: Enhanced pattern matching (always used)
        print("🔍 Strategy 2: Enhanced pattern matching")
        pattern_endpoints = self._extract_with_enhanced_patterns(content)
        endpoints.extend(pattern_endpoints)
        print(f"✅ Pattern matching found {len(pattern_endpoints)} endpoints")
        
        # STRATEGY 3: Preserved endpoints from preprocessing
        print("📋 Strategy 3: Extracting preserved endpoints")
        preserved_endpoints = self._extract_preserved_endpoints(content)
        endpoints.extend(preserved_endpoints)
        print(f"✅ Preserved endpoints found {len(preserved_endpoints)} endpoints")
        
        # STRATEGY 4: Context-aware extraction
        print("🧠 Strategy 4: Context-aware extraction")
        context_endpoints = self._extract_with_context_analysis(content)
        endpoints.extend(context_endpoints)
        print(f"✅ Context analysis found {len(context_endpoints)} endpoints")
        
        # Remove duplicates and validate
        unique_endpoints = self._deduplicate_and_validate(endpoints)
        
        total_time = (datetime.now() - start_time).total_seconds()
        print(f"🎯 Intelligent extraction completed in {total_time:.1f} seconds")
        print(f"🎯 Total unique endpoints: {len(unique_endpoints)}")
        
        return unique_endpoints
    
    async def _extract_with_openai(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints using OpenAI"""
        try:
            prompt = f"""
            CRITICAL: Extract ONLY actual API endpoints that developers call, NOT documentation page URLs.

            Documentation content:
            {content[:4000]}

            EXTRACT ONLY:
            1. HTTP methods: GET, POST, PUT, DELETE, PATCH
            2. Resource paths: /repos/{{owner}}/{{repo}}, /users/{{username}}
            3. Path parameters in curly braces: {{id}}, {{owner}}, {{repo}}
            4. Actual API calls that return JSON data
            5. Code examples with real API endpoints
            6. Curl commands with actual endpoints

            DO NOT EXTRACT:
            - Documentation page URLs like /rest/about-the-rest-api
            - Navigation links
            - Guide pages
            - Tutorial paths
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

            CORRECT Examples to extract:
            - /repos/{{owner}}/{{repo}}/issues (GitHub API)
            - /api/chat.postMessage (Slack API)
            - /rest/api/2/issue (Jira API)
            - /v1/users/{{userId}}/messages (Gmail API)
            - /api/pages/{{page_id}} (Notion API)

            WRONG Examples (DO NOT extract):
            - /rest/about-the-rest-api (documentation page)
            - /guides/getting-started (tutorial page)
            - /reference/overview (docs page)

            Focus ONLY on actual API endpoints that developers would call in their code.
            """
            
            response = await self._make_openai_request(prompt)
            if response:
                return self._parse_endpoints_from_response(response)
        except Exception as e:
            print(f"❌ OpenAI extraction failed: {str(e)}")
        
        return []
    
    async def _make_openai_request(self, prompt: str) -> Optional[str]:
        """Make OpenAI API request"""
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4000,
                temperature=0.1
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"❌ OpenAI request failed: {str(e)}")
            return None
    
    def _extract_with_enhanced_patterns(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints using enhanced regex patterns"""
        endpoints = []
        
        # Comprehensive patterns for actual API endpoints (NOT documentation URLs)
        patterns = [
            # Notion API patterns (actual API calls)
            r'(\/v1\/databases[^\s\)\n]*)',
            r'(\/v1\/pages[^\s\)\n]*)',
            r'(\/v1\/search[^\s\)\n]*)',
            r'(\/v1\/blocks[^\s\)\n]*)',
            r'(\/v1\/users[^\s\)\n]*)',
            
            # Jira API patterns (actual API calls)
            r'(\/rest\/api\/\d+\/issue[^\s\)\n]*)',
            r'(\/rest\/api\/\d+\/project[^\s\)\n]*)',
            r'(\/rest\/api\/\d+\/user[^\s\)\n]*)',
            r'(\/rest\/api\/\d+\/worklog[^\s\)\n]*)',
            r'(\/rest\/api\/\d+\/comment[^\s\)\n]*)',
            
            # Slack API patterns (actual API calls)
            r'(\/api\/[a-zA-Z]+\.[a-zA-Z]+)',
            r'(\/api\/[a-zA-Z]+\.[a-zA-Z]+\.[a-zA-Z]+)',
            
            # GitHub API patterns (actual API calls)
            r'(\/repos\/\{[^}]+\}\/\{[^}]+\}\/[^\s\)\n]+)',
            r'(\/user\/[^\s\)\n]+)',
            r'(\/search\/[^\s\)\n]+)',
            r'(\/orgs\/\{[^}]+\}\/[^\s\)\n]+)',
            r'(\/gists\/[^\s\)\n]+)',
            r'(\/issues\/[^\s\)\n]+)',
            
            # Generic REST patterns (actual API calls)
            r'(\/api\/[^\s\)\n]+)',
            r'(\/v\d+\/[^\s\)\n]+)',
            r'(\/rest\/[^\s\)\n]+)',
            r'(\/graphql[^\s\)\n]*)',
            
            # Path parameter patterns (actual API calls)
            r'(\/[^\s\)\n]*\{[^}]+\}[^\s\)\n]*)',
            r'(\/[^\s\)\n]*\{[^}]+\}\/[^\s\)\n]*)',
            
            # Code block patterns (actual API calls)
            r'```[^`]*?(\/[a-zA-Z0-9\/\{\}\-\_]+)[^`]*?```',
            
            # HTTP method + path patterns (actual API calls)
            r'(GET|POST|PUT|DELETE|PATCH)\s+(\/[^\s\n]+)',
            
            # Curl command patterns (actual API calls)
            r'curl[^"]*"([^"]+)"',
            
            # API endpoint: prefix patterns (actual API calls)
            r'API endpoint: (\S+)',
            
            # Documentation table patterns
            r'\|[^\|]*\|[^\|]*(\/[^\s\)\n]+)[^\|]*\|',
            
            # JSON example patterns
            r'"url":\s*"([^"]+)"',
            r'"endpoint":\s*"([^"]+)"',
            r'"path":\s*"([^"]+)"',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2 and match[0] in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                        method = match[0]
                        path = match[1]
                    else:
                        path = match[1] if len(match) > 1 else match[0]
                        method = self._determine_method_from_path(path, self.platform_name)
                else:
                    path = match
                    method = self._determine_method_from_path(path, self.platform_name)
                
                if self._is_valid_endpoint_path(path):
                    endpoint = {
                        "path": path,
                        "method": method,
                        "description": f"API endpoint: {path}",
                        "category": self._classify_endpoint_category(path)
                    }
                    endpoints.append(endpoint)
        
        return endpoints
    
    def _extract_preserved_endpoints(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints that were preserved during preprocessing"""
        endpoints = []
        
        if "API ENDPOINTS FOUND:" in content:
            api_section = content.split("API ENDPOINTS FOUND:")[1]
            if api_section:
                lines = api_section.split('\n')
                for line in lines:
                    line = line.strip()
                    if line.startswith('API endpoint: '):
                        path = line.replace('API endpoint: ', '').strip()
                        if self._is_valid_endpoint_path(path):
                            endpoint = {
                                "path": path,
                                "method": self._determine_method_from_path(path, self.platform_name),
                                "description": f"API endpoint: {path}",
                                "category": self._classify_endpoint_category(path)
                            }
                            endpoints.append(endpoint)
        
        return endpoints
    
    def _extract_with_context_analysis(self, content: str) -> List[Dict[str, Any]]:
        """Extract endpoints using context analysis"""
        endpoints = []
        
        # Look for common API documentation patterns
        context_patterns = [
            # Method documentation patterns
            r'(GET|POST|PUT|DELETE|PATCH)\s+([^\n]+)',
            r'Endpoint:\s*([^\n]+)',
            r'URL:\s*([^\n]+)',
            r'Path:\s*([^\n]+)',
            
            # Code example patterns
            r'```[^`]*?(https?://[^\s`]+)[^`]*?```',
            r'`([^`]*\/api\/[^`]*)`',
            r'`([^`]*\/rest\/[^`]*)`',
        ]
        
        for pattern in context_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    method = match[0] if match[0] in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH'] else 'GET'
                    path = match[1]
                else:
                    path = match
                    method = self._determine_method_from_path(path, self.platform_name)
                
                # Extract path from full URL if needed
                if path.startswith('http'):
                    from urllib.parse import urlparse
                    parsed = urlparse(path)
                    path = parsed.path
                
                if self._is_valid_endpoint_path(path):
                    endpoint = {
                        "path": path,
                        "method": method,
                        "description": f"API endpoint: {path}",
                        "category": self._classify_endpoint_category(path)
                    }
                    endpoints.append(endpoint)
        
        return endpoints
    
    def _deduplicate_and_validate(self, endpoints: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicates and validate endpoints"""
        seen = set()
        unique_endpoints = []
        
        for endpoint in endpoints:
            key = f"{endpoint['method']}:{endpoint['path']}"
            if key not in seen and self._is_valid_endpoint_path(endpoint['path']):
                seen.add(key)
                unique_endpoints.append(endpoint)
        
        return unique_endpoints
    
    def _parse_endpoints_from_response(self, response: str) -> List[Dict[str, Any]]:
        """Parse endpoints from LLM response"""
        try:
            # Try to extract JSON from response
            if '[' in response and ']' in response:
                start = response.find('[')
                end = response.rfind(']') + 1
                json_str = response[start:end]
                data = json.loads(json_str)
                
                if isinstance(data, list):
                    return data
        except Exception as e:
            print(f"❌ Failed to parse LLM response: {str(e)}")
        
        return []
    
    def _is_valid_endpoint_path(self, path: str) -> bool:
        """Validate if path looks like a real API endpoint"""
        if not path or len(path) < 2:
            return False
        
        # Must start with /
        if not path.startswith('/'):
            return False
        
        # Must contain API-like patterns
        api_patterns = ['/api/', '/rest/', '/v', '/graphql', '/user', '/repo', '/issue', '/project', '/database', '/page', '/search']
        if not any(pattern in path.lower() for pattern in api_patterns):
            return False
        
        # Must not be just a domain
        if path.count('/') < 2:
            return False
        
        # REJECT documentation URLs
        doc_patterns = [
            '/rest/about-', '/rest/guides/', '/rest/reference/',
            '/guides/', '/tutorials/', '/docs/', '/reference/',
            'about-the-rest-api', 'getting-started', 'overview',
            'intro', 'authentication', 'verifying-requests',
            'surfaces', 'interaction', 'payloads', 'views', 'methods'
        ]
        if any(pattern in path.lower() for pattern in doc_patterns):
            return False
        
        # ACCEPT actual API endpoints
        # Should contain resource names, path parameters, or be in specific API patterns
        resource_patterns = ['/users', '/repos', '/issues', '/messages', '/databases', '/pages', '/search', '/blocks', '/worklog', '/comment']
        if any(pattern in path.lower() for pattern in resource_patterns) or '{' in path:
            return True
        
        # Also accept generic API patterns that don't look like docs
        if any(pattern in path.lower() for pattern in ['/api/', '/rest/', '/v1/', '/v2/', '/v3/']):
            return True
        
        return False
    
    def _determine_method_from_path(self, path: str, platform_name: str = None) -> str:
        """Determine HTTP method from path patterns"""
        path_lower = path.lower()
        
        # Special handling for Slack API - uses POST for almost everything
        if platform_name and platform_name.lower() == 'slack':
            if path.startswith('/api/') or path.startswith('api/'):
                return 'POST'
        
        # Special handling for other known platforms
        if platform_name and platform_name.lower() == 'github':
            # GitHub uses proper RESTful methods
            if any(word in path_lower for word in ['create', 'add', 'post', 'upload']):
                return 'POST'
            elif any(word in path_lower for word in ['update', 'edit', 'modify', 'put']):
                return 'PUT'
            elif any(word in path_lower for word in ['delete', 'remove', 'destroy']):
                return 'DELETE'
            elif any(word in path_lower for word in ['patch', 'partial']):
                return 'PATCH'
            else:
                return 'GET'
        
        # Default pattern-based detection
        if any(word in path_lower for word in ['create', 'add', 'post', 'upload']):
            return 'POST'
        elif any(word in path_lower for word in ['update', 'edit', 'modify', 'put']):
            return 'PUT'
        elif any(word in path_lower for word in ['delete', 'remove', 'destroy']):
            return 'DELETE'
        elif any(word in path_lower for word in ['patch', 'partial']):
            return 'PATCH'
        else:
            return 'GET'
    
    def _classify_endpoint_category(self, path: str) -> str:
        """Classify endpoint into a category"""
        path_lower = path.lower()
        
        if any(word in path_lower for word in ['chat', 'message', 'conversation', 'slack']):
            return 'communication'
        elif any(word in path_lower for word in ['user', 'member', 'account']):
            return 'user_management'
        elif any(word in path_lower for word in ['file', 'upload', 'download', 'attachment']):
            return 'file_storage'
        elif any(word in path_lower for word in ['issue', 'project', 'task', 'jira']):
            return 'project_management'
        elif any(word in path_lower for word in ['repo', 'git', 'commit', 'github']):
            return 'development'
        elif any(word in path_lower for word in ['auth', 'token', 'login']):
            return 'authentication'
        elif any(word in path_lower for word in ['search', 'query']):
            return 'search'
        else:
            return 'general' 