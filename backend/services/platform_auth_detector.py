"""
Platform Authentication Detector
=================================
Automatically detects the correct authentication method for each platform
to ensure generated integrations use the right auth pattern.
"""

import os
from typing import Dict, Any, Optional
import anthropic


class PlatformAuthDetector:
    """
    Detects and provides correct authentication patterns for different platforms
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        
        if self.api_key:
            try:
                self.client = anthropic.Anthropic(api_key=self.api_key)
                print("✅ Platform Auth Detector Claude API enabled")
            except Exception as e:
                print(f"⚠️ Auth Detector Claude API setup failed: {e}")
                self.client = None
        
        # Known authentication patterns for common platforms
        self.known_auth_patterns = {
            'razorpay': {
                'type': 'basic',
                'header': 'Authorization',
                'format': 'Basic {base64(key:secret)}',
                'credentials_format': 'key:secret',
                'requires_base64': True
            },
            'stripe': {
                'type': 'bearer',
                'header': 'Authorization', 
                'format': 'Bearer {secret_key}',
                'credentials_format': 'secret_key',
                'requires_base64': False
            },
            'paypal': {
                'type': 'basic',
                'header': 'Authorization',
                'format': 'Basic {base64(client_id:client_secret)}',
                'credentials_format': 'client_id:client_secret',
                'requires_base64': True
            },
            'notion': {
                'type': 'bearer',
                'header': 'Authorization',
                'format': 'Bearer {token}',
                'credentials_format': 'token',
                'requires_base64': False,
                'extra_headers': {
                    'Notion-Version': '2022-06-28'
                }
            },
            'slack': {
                'type': 'bearer',
                'header': 'Authorization',
                'format': 'Bearer {token}',
                'credentials_format': 'token',
                'requires_base64': False
            },
            'github': {
                'type': 'bearer',
                'header': 'Authorization',
                'format': 'Bearer {token}',
                'credentials_format': 'token',
                'requires_base64': False
            },
            'zoho books': {
                'type': 'bearer',
                'header': 'Authorization',
                'format': 'Zoho-oauthtoken {token}',
                'credentials_format': 'token',
                'requires_base64': False
            },
            'zoho desk': {
                'type': 'bearer',
                'header': 'Authorization',
                'format': 'Zoho-oauthtoken {token}',
                'credentials_format': 'token',
                'requires_base64': False
            }
        }
    
    def detect_authentication(self, platform_name: str) -> Dict[str, Any]:
        """
        Detect the correct authentication method for a platform
        """
        platform_lower = platform_name.lower()
        
        # Check known patterns first
        for known_platform, auth_pattern in self.known_auth_patterns.items():
            if known_platform in platform_lower:
                print(f"✅ Using known auth pattern for {platform_name}: {auth_pattern['type']}")
                return auth_pattern
        
        # Use Claude to detect authentication
        if self.client:
            return self._detect_auth_with_claude(platform_name)
        
        # Fallback to Bearer token
        return {
            'type': 'bearer',
            'header': 'Authorization',
            'format': 'Bearer {token}',
            'credentials_format': 'token',
            'requires_base64': False
        }
    
    def _detect_auth_with_claude(self, platform_name: str) -> Dict[str, Any]:
        """
        Use Claude to detect authentication pattern
        """
        try:
            prompt = f"""
            What authentication method does the {platform_name} API use?
            
            Analyze the official {platform_name} API documentation and determine:
            
            1. Authentication type: Bearer token, Basic Auth, API Key in header, OAuth2, custom
            2. Header name: Authorization, X-API-Key, etc.
            3. Header format: "Bearer token", "Basic base64(key:secret)", "API-Key key", etc.
            4. Credentials format: single token, key:secret pair, client_id:client_secret, etc.
            5. Whether base64 encoding is required
            
            Return as JSON:
            {{
                "type": "bearer|basic|api_key|oauth2|custom",
                "header": "Authorization|X-API-Key|etc",
                "format": "Bearer {{token}}|Basic {{base64}}|etc", 
                "credentials_format": "token|key:secret|client_id:client_secret",
                "requires_base64": true|false,
                "notes": "any special requirements"
            }}
            
            Be accurate - use only what's documented for {platform_name}.
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            result = response.content[0].text.strip()
            
            # Parse JSON response
            if '```json' in result:
                result = result.split('```json')[1].split('```')[0]
            elif '```' in result:
                result = result.split('```')[1].split('```')[0]
            
            import json
            auth_pattern = json.loads(result.strip())
            
            print(f"✅ Claude detected auth pattern for {platform_name}: {auth_pattern.get('type')}")
            return auth_pattern
            
        except Exception as e:
            print(f"⚠️ Claude auth detection failed: {e}")
            # Fallback based on platform type
            return self._get_fallback_auth_pattern(platform_name)
    
    def _get_fallback_auth_pattern(self, platform_name: str) -> Dict[str, Any]:
        """
        Get fallback authentication pattern based on platform type
        """
        platform_lower = platform_name.lower()
        
        # Payment platforms typically use Basic Auth
        if any(word in platform_lower for word in ['pay', 'payment', 'billing', 'invoice']):
            return {
                'type': 'basic',
                'header': 'Authorization',
                'format': 'Basic {base64(key:secret)}',
                'credentials_format': 'key:secret',
                'requires_base64': True
            }
        
        # Most other APIs use Bearer tokens
        return {
            'type': 'bearer',
            'header': 'Authorization',
            'format': 'Bearer {token}',
            'credentials_format': 'token',
            'requires_base64': False
        }
    
    def generate_auth_code(self, platform_name: str) -> str:
        """
        Generate the correct authentication code for the platform
        """
        auth_pattern = self.detect_authentication(platform_name)
        
        if auth_pattern['type'] == 'basic' and auth_pattern['requires_base64']:
            return f"""
            # Setup authentication headers - {auth_pattern['type'].upper()} AUTH
            import base64
            if ':' in api_token:
                api_key, api_secret = api_token.split(':', 1)
                auth_string = base64.b64encode(f"{{api_key}}:{{api_secret}}".encode()).decode()
                headers = {{
                    'Authorization': f'Basic {{auth_string}}',
                    'Content-Type': 'application/json'
                }}
            else:
                return {{
                    'success': False,
                    'error': '{platform_name} requires API credentials in format: key:secret',
                    'operation': operation
                }}"""
        
        elif auth_pattern['type'] == 'bearer':
            # Use api_credentials with fallback to api_token for compatibility
            header_format = auth_pattern['format'].replace('{token}', '{{auth_token}}')
            if 'zoho' in platform_name.lower():
                header_format = f"Zoho-oauthtoken {{auth_token}}"
            
            # Check for extra headers (like Notion-Version)
            extra_headers = ""
            if 'extra_headers' in auth_pattern:
                for header_name, header_value in auth_pattern['extra_headers'].items():
                    extra_headers += f",\n                '{header_name}': '{header_value}'"
            
            return f"""
            # Setup authentication headers - {auth_pattern['type'].upper()} AUTH
            auth_token = api_credentials or api_token
            headers = {{
                'Authorization': f'{header_format}',
                'Content-Type': 'application/json'{extra_headers}
            }}"""
        
        elif auth_pattern['type'] == 'api_key':
            return f"""
            # Setup authentication headers - API KEY AUTH
            headers = {{
                '{auth_pattern['header']}': api_token,
                'Content-Type': 'application/json'
            }}"""
        
        else:
            # Custom auth - use Claude to generate
            if self.client:
                return self._generate_custom_auth_code(platform_name, auth_pattern)
            else:
                # Fallback to Bearer
                return """
            # Setup authentication headers - BEARER TOKEN (FALLBACK)
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }"""
    
    def _generate_custom_auth_code(self, platform_name: str, auth_pattern: Dict) -> str:
        """
        Generate custom authentication code using Claude
        """
        try:
            prompt = f"""
            Generate Python code for {platform_name} authentication based on this pattern:
            {auth_pattern}
            
            The code should:
            1. Take api_token from config
            2. Setup proper headers dictionary
            3. Handle credential validation
            4. Return error if credentials invalid
            
            Use this template structure:
            ```python
            # Setup authentication headers - {auth_pattern['type'].upper()} AUTH
            # [your custom auth logic here]
            headers = {{
                '{auth_pattern['header']}': '...',
                'Content-Type': 'application/json'
            }}
            ```
            
            Return only the Python code, no explanation.
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=800,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            auth_code = response.content[0].text.strip()
            
            if '```python' in auth_code:
                auth_code = auth_code.split('```python')[1].split('```')[0]
            elif '```' in auth_code:
                auth_code = auth_code.split('```')[1].split('```')[0]
            
            return auth_code.strip()
            
        except Exception as e:
            print(f"⚠️ Custom auth generation failed: {e}")
            return """
            # Setup authentication headers - FALLBACK
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }"""


# Test function
def test_auth_detector():
    """Test the authentication detector"""
    detector = PlatformAuthDetector()
    
    test_platforms = ['Razorpay', 'Stripe', 'Notion', 'Slack', 'Zoho Books']
    
    for platform in test_platforms:
        print(f"\n🔍 Testing {platform}:")
        auth_pattern = detector.detect_authentication(platform)
        print(f"   Type: {auth_pattern['type']}")
        print(f"   Format: {auth_pattern['format']}")
        
        auth_code = detector.generate_auth_code(platform)
        print(f"   Code length: {len(auth_code)} chars")


if __name__ == "__main__":
    test_auth_detector()