"""
Claude-Powered Integration Validator & Fixer
============================================
Uses Claude AI to double-check and fix generated integration code
Ensures accuracy for authentication, parameters, and API-specific requirements
"""

import os
import json
import re
from typing import Dict, Any, List, Optional, Tuple
from anthropic import Anthropic
import asyncio

class ClaudeIntegrationValidator:
    """
    Uses Claude to validate and fix generated integration code
    Ensures API-specific accuracy and best practices
    """
    
    def __init__(self):
        self.claude_api_key = os.getenv('CLAUDE_API_KEY', os.getenv('ANTHROPIC_API_KEY'))
        if self.claude_api_key:
            self.client = Anthropic(api_key=self.claude_api_key)
            self.model = "claude-3-opus-20240229"
            print("✅ Claude Integration Validator initialized")
        else:
            self.client = None
            print("⚠️ Claude API key not found - validation will be limited")
    
    async def validate_authentication(self, api_name: str, generated_code: str) -> Dict[str, Any]:
        """
        Use Claude to validate and fix authentication method
        """
        if not self.client:
            return self._fallback_auth_validation(api_name, generated_code)
        
        prompt = f"""
        Analyze the authentication method for {api_name} API in this generated code.
        
        Generated Code:
        ```python
        {generated_code[:2000]}  # First 2000 chars
        ```
        
        Questions:
        1. What authentication method does {api_name} actually use? (Bearer token, Basic Auth, API Key header, OAuth, etc.)
        2. Is the authentication in the generated code correct?
        3. What are the exact parameter names {api_name} expects? (e.g., api_key, api_secret, key_id, key_secret, etc.)
        
        For example:
        - Razorpay uses Basic Auth with key_id:key_secret
        - OpenAI uses Bearer token with api_key
        - Stripe uses Basic Auth with secret_key and empty password
        - Slack uses Bearer token with bot token
        
        Respond in JSON format:
        {{
            "auth_type": "basic_auth|bearer_token|api_key_header|oauth",
            "is_correct": true|false,
            "required_params": ["param1", "param2"],
            "correct_implementation": "Python code for correct auth headers",
            "explanation": "Why this is correct/incorrect"
        }}
        """
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Parse Claude's response
            result = self._parse_json_response(response.content[0].text)
            
            if result and not result.get('is_correct', True):
                print(f"🔧 Claude detected incorrect auth for {api_name}")
                print(f"   Should be: {result.get('auth_type')}")
                print(f"   Params needed: {result.get('required_params')}")
                
                # Generate fixed code
                result['fixed_code'] = self._generate_auth_code(
                    result.get('auth_type'),
                    result.get('required_params', []),
                    api_name
                )
            
            return result
            
        except Exception as e:
            print(f"⚠️ Claude validation error: {e}")
            return self._fallback_auth_validation(api_name, generated_code)
    
    async def validate_parameters(self, api_name: str, operation: str, generated_code: str) -> Dict[str, Any]:
        """
        Use Claude to validate parameter handling
        """
        if not self.client:
            return self._fallback_param_validation(generated_code)
        
        prompt = f"""
        Analyze the parameter handling for {api_name} API's {operation} operation.
        
        Code snippet:
        ```python
        {self._extract_operation_code(generated_code, operation)[:1500]}
        ```
        
        Check:
        1. Are parameters being extracted from the correct source? (inputs vs config)
        2. Are required parameters for {operation} included?
        3. Is the API endpoint constructed correctly?
        4. Are parameters in the correct format (JSON body vs query params)?
        
        Common issues:
        - Config params (api_key) vs Input params (operation, data)
        - Missing required fields
        - Wrong parameter names
        - Incorrect endpoint construction
        
        Respond in JSON format:
        {{
            "params_correct": true|false,
            "config_params": ["api_key", "api_secret"],
            "input_params": ["operation", "data"],
            "required_params": ["param1", "param2"],
            "issues": ["issue1", "issue2"],
            "fixes": {{"param_name": "correct_usage"}},
            "explanation": "Details about parameters"
        }}
        """
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            result = self._parse_json_response(response.content[0].text)
            
            if result and not result.get('params_correct', True):
                print(f"🔧 Claude found parameter issues in {operation}")
                for issue in result.get('issues', []):
                    print(f"   ⚠️ {issue}")
            
            return result
            
        except Exception as e:
            print(f"⚠️ Claude parameter validation error: {e}")
            return self._fallback_param_validation(generated_code)
    
    async def fix_fstring_syntax(self, generated_code: str) -> Tuple[str, List[str]]:
        """
        Use Claude to detect and fix f-string syntax errors
        """
        if not self.client:
            return self._simple_fstring_fix(generated_code)
        
        prompt = f"""
        Find and fix ALL f-string syntax errors in this Python code.
        
        Code to check:
        ```python
        {generated_code[:3000]}
        ```
        
        Common f-string errors to fix:
        1. Double braces: f'{{{{variable}}}}' should be f'{{variable}}'
        2. Wrong in templates: f'{{str(e)}}' should be f'{{str(e)}}'
        3. URL construction: f'{{{{base_url}}}}{{{{endpoint}}}}' should be f'{{base_url}}{{endpoint}}'
        
        Respond in JSON format:
        {{
            "errors_found": ["error1", "error2"],
            "fixes": [
                {{"line": "wrong_line", "fixed": "corrected_line"}},
                {{"line": "wrong_line2", "fixed": "corrected_line2"}}
            ],
            "has_errors": true|false
        }}
        """
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            result = self._parse_json_response(response.content[0].text)
            
            if result and result.get('has_errors'):
                fixed_code = generated_code
                errors = []
                
                for fix in result.get('fixes', []):
                    if 'line' in fix and 'fixed' in fix:
                        fixed_code = fixed_code.replace(fix['line'], fix['fixed'])
                        errors.append(f"Fixed: {fix['line'][:50]}...")
                
                print(f"🔧 Claude fixed {len(errors)} f-string errors")
                return fixed_code, errors
            
            return generated_code, []
            
        except Exception as e:
            print(f"⚠️ Claude f-string validation error: {e}")
            return self._simple_fstring_fix(generated_code)
    
    async def research_api_requirements(self, api_name: str) -> Dict[str, Any]:
        """
        Use Claude to research API-specific requirements
        """
        if not self.client:
            return self._get_known_api_requirements(api_name)
        
        prompt = f"""
        Research {api_name} API requirements. Provide accurate technical details.
        
        I need to know:
        1. Authentication method (Bearer token, Basic Auth, API Key, OAuth)
        2. Request format (JSON, form-data, XML)
        3. Error response format
        4. Rate limiting approach
        5. Pagination style (cursor, page, offset)
        6. Required headers
        7. Base URL
        8. Common operations/endpoints
        
        For example, Razorpay uses:
        - Basic Auth with key_id:key_secret
        - JSON requests
        - Base URL: https://api.razorpay.com/v1
        
        Respond in JSON format:
        {{
            "auth_method": "basic_auth|bearer_token|api_key|oauth",
            "auth_params": ["param1", "param2"],
            "request_format": "json|form-data|xml",
            "base_url": "https://api.example.com/v1",
            "headers": {{"Header-Name": "value"}},
            "pagination": "cursor|page|offset|none",
            "rate_limit": "details",
            "common_operations": ["operation1", "operation2"],
            "special_requirements": ["requirement1"],
            "example_auth_code": "Python code example"
        }}
        """
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1500,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            result = self._parse_json_response(response.content[0].text)
            
            if result:
                print(f"✅ Claude researched {api_name} API requirements:")
                print(f"   • Auth: {result.get('auth_method')}")
                print(f"   • Format: {result.get('request_format')}")
                print(f"   • Base URL: {result.get('base_url')}")
                print(f"   • Pagination: {result.get('pagination')}")
            
            return result or {}
            
        except Exception as e:
            print(f"⚠️ Claude API research error: {e}")
            return self._get_known_api_requirements(api_name)
    
    async def validate_complete_integration(self, api_name: str, generated_code: str) -> Dict[str, Any]:
        """
        Complete validation of generated integration code
        """
        print(f"\n🔍 Claude is validating {api_name} integration...")
        
        results = {
            'api_name': api_name,
            'validation_results': {},
            'fixes_applied': [],
            'is_valid': True
        }
        
        # 1. Validate authentication
        auth_result = await self.validate_authentication(api_name, generated_code)
        results['validation_results']['authentication'] = auth_result
        
        if auth_result and not auth_result.get('is_correct', True):
            results['is_valid'] = False
            results['fixes_applied'].append('Authentication method corrected')
            if 'fixed_code' in auth_result:
                generated_code = self._apply_auth_fix(generated_code, auth_result['fixed_code'])
        
        # 2. Fix f-string syntax
        fixed_code, fstring_errors = await self.fix_fstring_syntax(generated_code)
        if fstring_errors:
            results['fixes_applied'].extend(fstring_errors)
            generated_code = fixed_code
        
        # 3. Research API requirements
        api_requirements = await self.research_api_requirements(api_name)
        results['api_requirements'] = api_requirements
        
        # 4. Validate parameters for key operations
        operations = self._extract_operations(generated_code)
        param_issues = []
        
        for op in operations[:3]:  # Check first 3 operations
            param_result = await self.validate_parameters(api_name, op, generated_code)
            if param_result and not param_result.get('params_correct', True):
                param_issues.append({
                    'operation': op,
                    'issues': param_result.get('issues', [])
                })
        
        if param_issues:
            results['validation_results']['parameters'] = param_issues
            results['is_valid'] = False
        
        # 5. Generate summary
        results['summary'] = self._generate_validation_summary(results)
        results['fixed_code'] = generated_code
        
        return results
    
    def _parse_json_response(self, response: str) -> Optional[Dict]:
        """Parse JSON from Claude's response"""
        try:
            # Extract JSON from response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return None
    
    def _generate_auth_code(self, auth_type: str, params: List[str], api_name: str) -> str:
        """Generate correct authentication code"""
        templates = {
            'basic_auth': '''
# Basic Authentication for {api_name}
import base64
{param_0} = self.config.get('{param_0}', '')
{param_1} = self.config.get('{param_1}', '')

auth_string = f"{{{param_0}}}:{{{param_1}}}"
auth_bytes = auth_string.encode('ascii')
auth_b64 = base64.b64encode(auth_bytes).decode('ascii')

headers = {{
    'Authorization': f'Basic {{auth_b64}}',
    'Content-Type': 'application/json'
}}''',
            'bearer_token': '''
# Bearer Token Authentication for {api_name}
api_token = self.config.get('api_token', '')

headers = {{
    'Authorization': f'Bearer {{api_token}}',
    'Content-Type': 'application/json'
}}''',
            'api_key_header': '''
# API Key Header Authentication for {api_name}
api_key = self.config.get('api_key', '')

headers = {{
    'X-API-Key': api_key,
    'Content-Type': 'application/json'
}}'''
        }
        
        template = templates.get(auth_type, templates['bearer_token'])
        
        # Replace placeholders
        code = template.replace('{api_name}', api_name)
        for i, param in enumerate(params):
            code = code.replace(f'{{param_{i}}}', param)
        
        return code
    
    def _simple_fstring_fix(self, code: str) -> Tuple[str, List[str]]:
        """Simple f-string fixing without Claude"""
        errors = []
        
        # Fix common patterns
        patterns = [
            (r'f\'{{{{(\w+)}}}}\'', r"f'{\1}'"),
            (r'f"{{{{(\w+)}}}}"', r'f"{\1}"'),
            (r'{{str\(', '{str('),
            (r'{{base_url}}{{endpoint}}', '{base_url}{endpoint}'),
            (r'{{{{', '{{'),
            (r'}}}}', '}}')
        ]
        
        for pattern, replacement in patterns:
            if re.search(pattern, code):
                code = re.sub(pattern, replacement, code)
                errors.append(f"Fixed pattern: {pattern}")
        
        return code, errors
    
    def _fallback_auth_validation(self, api_name: str, code: str) -> Dict[str, Any]:
        """Fallback authentication validation without Claude"""
        api_name_lower = api_name.lower()
        
        # Known API auth methods
        known_auth = {
            'razorpay': ('basic_auth', ['key_id', 'key_secret']),
            'stripe': ('basic_auth', ['secret_key', '']),
            'openai': ('bearer_token', ['api_key']),
            'slack': ('bearer_token', ['bot_token']),
            'github': ('bearer_token', ['personal_access_token']),
            'notion': ('bearer_token', ['integration_token'])
        }
        
        if api_name_lower in known_auth:
            auth_type, params = known_auth[api_name_lower]
            
            # Check if code has correct auth
            is_correct = (
                (auth_type == 'basic_auth' and 'Basic' in code) or
                (auth_type == 'bearer_token' and 'Bearer' in code)
            )
            
            return {
                'auth_type': auth_type,
                'is_correct': is_correct,
                'required_params': params,
                'explanation': f"Based on known {api_name} requirements"
            }
        
        return {'is_correct': True, 'explanation': 'Could not validate without Claude'}
    
    def _fallback_param_validation(self, code: str) -> Dict[str, Any]:
        """Fallback parameter validation"""
        issues = []
        
        # Check for common issues
        if "operation = self.config.get('operation'" in code:
            issues.append("Operation should come from inputs, not config")
        
        if "{{str(e)}}" in code:
            issues.append("F-string syntax error with double braces")
        
        return {
            'params_correct': len(issues) == 0,
            'issues': issues
        }
    
    def _get_known_api_requirements(self, api_name: str) -> Dict[str, Any]:
        """Get known API requirements"""
        known_apis = {
            'razorpay': {
                'auth_method': 'basic_auth',
                'auth_params': ['key_id', 'key_secret'],
                'request_format': 'json',
                'base_url': 'https://api.razorpay.com/v1',
                'headers': {'Content-Type': 'application/json'}
            },
            'stripe': {
                'auth_method': 'basic_auth',
                'auth_params': ['secret_key', ''],
                'request_format': 'json',
                'base_url': 'https://api.stripe.com/v1',
                'headers': {'Content-Type': 'application/json'}
            },
            'openai': {
                'auth_method': 'bearer_token',
                'auth_params': ['api_key'],
                'request_format': 'json',
                'base_url': 'https://api.openai.com/v1',
                'headers': {'Content-Type': 'application/json'}
            }
        }
        
        return known_apis.get(api_name.lower(), {})
    
    def _extract_operations(self, code: str) -> List[str]:
        """Extract operation names from code"""
        operations = []
        pattern = r'async def _(\w+)\('
        matches = re.findall(pattern, code)
        return matches
    
    def _extract_operation_code(self, code: str, operation: str) -> str:
        """Extract specific operation code"""
        pattern = f'async def _{operation}\\([^{{]+{{[^{{]+{{.*?\\n    async def|$'
        match = re.search(pattern, code, re.DOTALL)
        if match:
            return match.group()
        return ""
    
    def _apply_auth_fix(self, code: str, fixed_auth: str) -> str:
        """Apply authentication fix to code"""
        # Find and replace auth section
        auth_pattern = r'# Setup headers.*?headers = \{[^}]+\}'
        if re.search(auth_pattern, code, re.DOTALL):
            code = re.sub(auth_pattern, fixed_auth, code, flags=re.DOTALL)
        return code
    
    def _generate_validation_summary(self, results: Dict) -> str:
        """Generate validation summary"""
        summary = []
        
        if results['is_valid']:
            summary.append(f"✅ {results['api_name']} integration validated successfully")
        else:
            summary.append(f"🔧 {results['api_name']} integration needs fixes:")
            
            auth = results['validation_results'].get('authentication', {})
            if auth and not auth.get('is_correct', True):
                summary.append(f"  • Authentication: Changed to {auth.get('auth_type')}")
            
            if results['fixes_applied']:
                summary.append(f"  • Fixed {len(results['fixes_applied'])} issues")
        
        return '\n'.join(summary)


# Convenience function for direct use
async def validate_integration(api_name: str, generated_code: str) -> Dict[str, Any]:
    """Validate and fix integration code using Claude"""
    validator = ClaudeIntegrationValidator()
    return await validator.validate_complete_integration(api_name, generated_code)


if __name__ == "__main__":
    # Test the validator
    import asyncio
    
    async def test():
        validator = ClaudeIntegrationValidator()
        
        # Test with sample code
        sample_code = '''
        api_token = self.config.get('api_token', '')
        headers = {
            'Authorization': f'Bearer {api_token}',
        }
        url = f'{{base_url}}{{endpoint}}'
        error = f'Error: {{str(e)}}'
        '''
        
        print("Testing Razorpay validation...")
        result = await validator.validate_complete_integration('Razorpay', sample_code)
        print(json.dumps(result, indent=2))
    
    asyncio.run(test())