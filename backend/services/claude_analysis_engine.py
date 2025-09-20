#!/usr/bin/env python3
"""
Claude Analysis Engine
Properly integrates with Anthropic Claude API to analyze API documentation
and extract endpoints with correct HTTP methods
"""

import os
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import anthropic
from anthropic import Anthropic

@dataclass
class EndpointInfo:
    """Endpoint information structure"""
    path: str
    method: str
    description: str
    parameters: List[Dict[str, Any]] = None
    response_format: str = "json"
    auth_required: bool = True
    
    def __post_init__(self):
        if self.parameters is None:
            self.parameters = []

class ClaudeAnalysisEngine:
    """Uses Claude API to analyze API documentation and extract endpoints"""
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable not set")
        
        self.client = Anthropic(api_key=self.api_key)
        self.model = "claude-3-5-sonnet-20241022"
        
    async def extract_endpoints(self, documentation: str, platform_name: str) -> List[EndpointInfo]:
        """Extract all API endpoints from documentation using Claude"""
        try:
            print(f"🤖 Using Claude to analyze {platform_name} documentation...")
            
            # Craft a precise prompt for Claude
            prompt = f"""Analyze this API documentation for {platform_name} and extract ALL API endpoints.

For each endpoint, provide:
1. The exact HTTP method (GET, POST, PUT, DELETE, PATCH, etc.)
2. The exact path/URL pattern
3. A brief description
4. Required parameters (if any)

IMPORTANT: 
- For Slack API, almost all endpoints use POST method, even list operations
- Be precise about HTTP methods - don't guess, use what the documentation specifies
- Return the data in this exact JSON format:

{{
  "endpoints": [
    {{
      "path": "/api/endpoint/path",
      "method": "POST",
      "description": "What this endpoint does",
      "parameters": [
        {{"name": "param1", "type": "string", "required": true}}
      ]
    }}
  ]
}}

Documentation to analyze:
{documentation[:50000]}  # Limit to avoid token limits

Extract ALL endpoints you can find. Return ONLY the JSON, no other text."""

            # Call Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=8000,
                temperature=0,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # Extract the JSON from Claude's response
            response_text = response.content[0].text
            
            # Try to parse JSON from the response
            try:
                # Find JSON in the response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    json_str = json_match.group()
                    data = json.loads(json_str)
                else:
                    # Fallback: try to parse the entire response
                    data = json.loads(response_text)
                
                endpoints = []
                for ep in data.get('endpoints', []):
                    endpoint = EndpointInfo(
                        path=ep.get('path', ''),
                        method=ep.get('method', 'GET').upper(),
                        description=ep.get('description', ''),
                        parameters=ep.get('parameters', [])
                    )
                    endpoints.append(endpoint)
                
                print(f"✅ Claude extracted {len(endpoints)} endpoints")
                
                # Special handling for known platforms
                if platform_name.lower() == 'slack':
                    # Ensure Slack endpoints use POST (Slack's convention)
                    for endpoint in endpoints:
                        if endpoint.path.startswith('/api/'):
                            endpoint.method = 'POST'
                
                return endpoints
                
            except json.JSONDecodeError as e:
                print(f"⚠️ Failed to parse Claude's JSON response: {e}")
                # Fallback: extract what we can with patterns
                return self._fallback_extraction(response_text, platform_name)
                
        except Exception as e:
            print(f"❌ Claude API error: {str(e)}")
            return []
    
    def _fallback_extraction(self, text: str, platform_name: str) -> List[EndpointInfo]:
        """Fallback extraction if JSON parsing fails"""
        endpoints = []
        
        # Look for patterns like "POST /api/..." or "GET /api/..."
        import re
        pattern = r'(GET|POST|PUT|DELETE|PATCH)\s+(/[^\s\n]+)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        
        for method, path in matches:
            if self._is_valid_path(path):
                endpoint = EndpointInfo(
                    path=path,
                    method=method.upper(),
                    description=f"{platform_name} API: {path}"
                )
                
                # Special handling for Slack
                if platform_name.lower() == 'slack' and path.startswith('/api/'):
                    endpoint.method = 'POST'
                
                endpoints.append(endpoint)
        
        return endpoints
    
    def _is_valid_path(self, path: str) -> bool:
        """Check if a path is a valid API endpoint"""
        if not path or not path.startswith('/'):
            return False
        
        # Filter out non-API paths
        invalid_patterns = [
            '.html', '.css', '.js', '.jpg', '.png', '.gif',
            '<', '>', '{', '}', '[', ']'
        ]
        
        return not any(pattern in path for pattern in invalid_patterns)
    
    async def analyze_platform(self, documentation: str, platform_name: str) -> Dict[str, Any]:
        """Comprehensive platform analysis using Claude"""
        try:
            prompt = f"""Analyze this API documentation for {platform_name} and provide:

1. Authentication type (oauth2, api_key, bearer_token, etc.)
2. Base URL for the API
3. Response format (json, xml, etc.)
4. Rate limiting information
5. API version
6. Key features and capabilities

Return as JSON:
{{
  "auth_type": "...",
  "base_url": "...",
  "response_format": "...",
  "rate_limiting": "...",
  "api_version": "...",
  "features": ["..."]
}}

Documentation:
{documentation[:10000]}"""

            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            response_text = response.content[0].text
            
            # Parse JSON from response
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            
            return {
                "auth_type": "api_key",
                "base_url": f"https://api.{platform_name.lower()}.com",
                "response_format": "json",
                "rate_limiting": "unknown",
                "api_version": "v1",
                "features": []
            }
            
        except Exception as e:
            print(f"⚠️ Platform analysis failed: {e}")
            return {
                "auth_type": "api_key",
                "base_url": f"https://api.{platform_name.lower()}.com",
                "response_format": "json"
            }