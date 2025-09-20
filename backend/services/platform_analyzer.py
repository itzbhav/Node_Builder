import os
import json
import openai
from typing import Dict, List, Optional, Any
from pydantic import BaseModel

class PlatformInfo(BaseModel):
    name: str
    description: str
    base_url: Optional[str]
    docs_url: Optional[str]
    platform_type: str  # 'oauth', 'standard', 'custom'
    auth_types: List[str]  # ['oauth2', 'api_key', 'bearer']
    integration_types: List[Dict[str, Any]]
    common_patterns: Dict[str, str]

class PlatformAnalyzer:
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
        else:
            print("Warning: OPENAI_API_KEY not found. Platform analysis will be limited.")

    async def analyze_platform(self, platform_name: str, description: str = "") -> PlatformInfo:
        """
        Analyzes a platform to determine its characteristics, integration types, and capabilities.
        """
        try:
            # Step 1: Research Platform
            platform_info = await self._research_platform(platform_name, description)
            
            # Step 2: Determine Integration Types
            integration_types = await self._determine_integration_types(platform_info)
            
            # Step 3: Analyze Auth Methods
            auth_types = await self._analyze_auth_methods(platform_info)
            
            # Step 4: Identify Common Patterns
            common_patterns = await self._identify_patterns(platform_info)
            
            return PlatformInfo(
                name=platform_name,
                description=platform_info.get('description', description),
                base_url=platform_info.get('base_url'),
                docs_url=platform_info.get('docs_url'),
                platform_type=platform_info.get('platform_type', 'standard'),
                auth_types=auth_types,
                integration_types=integration_types,
                common_patterns=common_patterns
            )
            
        except Exception as e:
            print(f"Error analyzing platform {platform_name}: {str(e)}")
            # Return basic platform info as fallback
            return PlatformInfo(
                name=platform_name,
                description=description,
                base_url=None,
                docs_url=None,
                platform_type='standard',
                auth_types=['bearer'],
                integration_types=[{
                    'name': 'standard',
                    'title': 'Standard Integration',
                    'description': 'Basic API integration',
                    'use_cases': ['API automation'],
                    'common_scopes': []
                }],
                common_patterns={
                    'pagination': 'offset',
                    'rate_limits': 'headers',
                    'error_formats': 'standard'
                }
            )

    async def _research_platform(self, platform_name: str, description: str = "") -> Dict[str, Any]:
        """
        Uses OpenAI to research the platform and gather basic information.
        """
        prompt = f"""
Analyze the API platform: {platform_name}
Description: {description}

Return a JSON object with the following information:
1. Platform type (oauth, standard, custom)
2. Base API URL
3. Documentation URL
4. Brief description
5. Common authentication methods
6. Integration patterns

Example format:
{{
    "platform_type": "oauth",
    "base_url": "https://api.example.com/v1",
    "docs_url": "https://developers.example.com",
    "description": "Platform description...",
    "auth_methods": ["oauth2", "api_key"],
    "patterns": {{
        "pagination": "cursor",
        "rate_limits": "headers",
        "error_formats": "standard"
    }}
}}
"""
        try:
            if not self.openai_api_key:
                raise Exception("OpenAI API key not configured")

            response = await openai.ChatCompletion.acreate(
                model=self.openai_model,
                messages=[
                    {"role": "system", "content": "You are an API platform expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content.strip()
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            
            return json.loads(content)
            
        except Exception as e:
            print(f"Error researching platform: {str(e)}")
            return {
                "platform_type": "standard",
                "base_url": f"https://api.{platform_name.lower().replace(' ', '')}.com",
                "docs_url": None,
                "description": description or f"{platform_name} API Integration",
                "auth_methods": ["bearer"],
                "patterns": {
                    "pagination": "offset",
                    "rate_limits": "headers",
                    "error_formats": "standard"
                }
            }

    async def _determine_integration_types(self, platform_info: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Determines possible integration types based on platform characteristics.
        """
        prompt = f"""
Analyze this API platform and determine all possible integration types:

Platform: {json.dumps(platform_info, indent=2)}

Return a JSON array of integration types with:
1. Name (machine-readable)
2. Title (human-readable)
3. Description
4. Use cases
5. Common scopes/permissions

Example format:
[
    {{
        "name": "bot",
        "title": "Bot Integration",
        "description": "Automated bot that can...",
        "use_cases": ["Automated messaging", "Event handling"],
        "common_scopes": ["chat:write", "channels:read"]
    }}
]
"""
        try:
            if not self.openai_api_key:
                raise Exception("OpenAI API key not configured")

            response = await openai.ChatCompletion.acreate(
                model=self.openai_model,
                messages=[
                    {"role": "system", "content": "You are an API integration expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content.strip()
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            
            types = json.loads(content)
            return types if isinstance(types, list) else []
            
        except Exception as e:
            print(f"Error determining integration types: {str(e)}")
            return [{
                "name": "standard",
                "title": "Standard Integration",
                "description": "Basic API integration with full access",
                "use_cases": ["API automation", "Data synchronization"],
                "common_scopes": []
            }]

    async def _analyze_auth_methods(self, platform_info: Dict[str, Any]) -> List[str]:
        """
        Analyzes and validates authentication methods for the platform.
        """
        auth_methods = platform_info.get('auth_methods', ['bearer'])
        
        # Validate and standardize auth methods
        valid_methods = []
        for method in auth_methods:
            method = method.lower()
            if method in ['oauth2', 'oauth']:
                valid_methods.append('oauth2')
            elif method in ['api_key', 'apikey', 'key']:
                valid_methods.append('api_key')
            elif method in ['bearer', 'token']:
                valid_methods.append('bearer')
            elif method in ['basic']:
                valid_methods.append('basic')
                
        return valid_methods if valid_methods else ['bearer']

    async def _identify_patterns(self, platform_info: Dict[str, Any]) -> Dict[str, str]:
        """
        Identifies common API patterns and conventions.
        """
        patterns = platform_info.get('patterns', {})
        
        # Ensure all required patterns are present
        default_patterns = {
            'pagination': 'offset',
            'rate_limits': 'headers',
            'error_formats': 'standard'
        }
        
        return {**default_patterns, **patterns} 