"""
Integration Auto-Validator and Corrector
========================================
Automatically validates and fixes generated integration code to ensure it works properly.
This system runs 2-3 validation cycles until the code is production-ready.
"""

import os
import re
import ast
import json
import asyncio
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import anthropic


class IntegrationAutoValidator:
    """
    Auto-validation and correction system that ensures generated integrations
    follow the correct patterns and are production-ready.
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        
        if self.api_key:
            try:
                self.client = anthropic.Anthropic(api_key=self.api_key)
                print("✅ Auto-validator Claude API enabled")
            except Exception as e:
                print(f"⚠️ Auto-validator Claude API setup failed: {e}")
                self.client = None
        else:
            print("⚠️ No Claude API key for auto-validator")
    
    def validate_and_fix_integration(self, platform_name: str, generated_code: str, 
                                   max_cycles: int = 3) -> Dict[str, Any]:
        """
        Main validation method that runs multiple cycles until code is perfect
        """
        print(f"🔍 Starting auto-validation for {platform_name} integration...")
        
        current_code = generated_code
        validation_cycles = []
        
        for cycle in range(1, max_cycles + 1):
            print(f"\n🔄 Validation Cycle {cycle}/{max_cycles}")
            print("=" * 50)
            
            # Run comprehensive validation
            validation_result = self._run_comprehensive_validation(current_code, platform_name)
            validation_cycles.append({
                'cycle': cycle,
                'issues_found': len(validation_result['issues']),
                'critical_issues': len([i for i in validation_result['issues'] if i['severity'] == 'critical']),
                'validation_result': validation_result
            })
            
            if validation_result['is_valid']:
                print(f"✅ Validation passed in cycle {cycle}!")
                break
            
            print(f"❌ Found {len(validation_result['issues'])} issues, auto-fixing...")
            
            # Auto-fix the issues
            fixed_code = self._auto_fix_issues(current_code, validation_result['issues'], platform_name)
            
            if fixed_code == current_code:
                print(f"⚠️ No changes made in cycle {cycle}, stopping")
                break
                
            current_code = fixed_code
        
        # Final validation summary
        final_validation = self._run_comprehensive_validation(current_code, platform_name)
        
        return {
            'success': final_validation['is_valid'],
            'final_code': current_code,
            'validation_cycles': validation_cycles,
            'final_validation': final_validation,
            'cycles_completed': len(validation_cycles),
            'issues_resolved': sum(len(cycle['validation_result']['issues']) for cycle in validation_cycles[:-1]) if len(validation_cycles) > 1 else 0,
            'platform': platform_name
        }
    
    def _run_comprehensive_validation(self, code: str, platform_name: str) -> Dict[str, Any]:
        """
        Run comprehensive validation checks on the integration code
        """
        issues = []
        
        # 1. Check for duplicate function definitions
        duplicate_issues = self._check_duplicate_functions(code)
        issues.extend(duplicate_issues)
        
        # 2. Check parameter flow consistency
        param_issues = self._check_parameter_flow(code)
        issues.extend(param_issues)
        
        # 3. Check authentication patterns
        auth_issues = self._check_authentication_pattern(code, platform_name)
        issues.extend(auth_issues)
        
        # 4. Check method signatures consistency
        signature_issues = self._check_method_signatures(code)
        issues.extend(signature_issues)
        
        # 5. Check f-string formatting
        fstring_issues = self._check_fstring_formatting(code)
        issues.extend(fstring_issues)
        
        # 6. Check operation completeness
        operation_issues = self._check_operation_completeness(code)
        issues.extend(operation_issues)
        
        # 7. Check required imports and structure
        structure_issues = self._check_code_structure(code)
        issues.extend(structure_issues)
        
        # Calculate severity
        critical_issues = [i for i in issues if i['severity'] == 'critical']
        warning_issues = [i for i in issues if i['severity'] == 'warning']
        
        is_valid = len(critical_issues) == 0
        
        return {
            'is_valid': is_valid,
            'issues': issues,
            'critical_count': len(critical_issues),
            'warning_count': len(warning_issues),
            'total_issues': len(issues),
            'validation_timestamp': datetime.now().isoformat()
        }
    
    def _check_duplicate_functions(self, code: str) -> List[Dict]:
        """Check for duplicate function definitions"""
        issues = []
        
        # Parse AST to find function definitions
        try:
            tree = ast.parse(code)
            function_names = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    function_names.append(node.name)
            
            # Find duplicates
            seen = set()
            for name in function_names:
                if name in seen:
                    issues.append({
                        'type': 'duplicate_function',
                        'severity': 'critical',
                        'message': f'Duplicate function definition: {name}',
                        'function_name': name,
                        'fix_action': 'remove_duplicate'
                    })
                seen.add(name)
                
        except SyntaxError as e:
            issues.append({
                'type': 'syntax_error',
                'severity': 'critical', 
                'message': f'Syntax error in generated code: {str(e)}',
                'fix_action': 'regenerate_section'
            })
        
        return issues
    
    def _check_parameter_flow(self, code: str) -> List[Dict]:
        """Check if parameter flow follows the Razorpay pattern"""
        issues = []
        
        # Check if execute method extracts params properly
        if 'params = query_data.get(\'parameters\', {})' not in code:
            issues.append({
                'type': 'missing_params_extraction',
                'severity': 'critical',
                'message': 'Missing params extraction in execute method',
                'fix_action': 'add_params_extraction'
            })
        
        # Check if operation methods receive params parameter
        operation_methods = re.findall(r'async def _[^(]+\([^)]+\)', code)
        for method_sig in operation_methods:
            if 'params:' not in method_sig and 'params' not in method_sig:
                issues.append({
                    'type': 'missing_params_parameter',
                    'severity': 'critical',
                    'message': f'Method signature missing params parameter: {method_sig}',
                    'method_signature': method_sig,
                    'fix_action': 'add_params_parameter'
                })
        
        return issues
    
    def _check_authentication_pattern(self, code: str, platform_name: str) -> List[Dict]:
        """Check if authentication is appropriate for the platform"""
        issues = []
        
        platform_lower = platform_name.lower()
        
        # Check for hardcoded Bearer auth when platform needs Basic auth
        if any(word in platform_lower for word in ['razorpay', 'stripe', 'paypal']):
            if 'Bearer' in code and 'Basic' not in code:
                issues.append({
                    'type': 'wrong_auth_type',
                    'severity': 'critical',
                    'message': f'{platform_name} requires Basic Auth, not Bearer',
                    'expected_auth': 'Basic',
                    'current_auth': 'Bearer',
                    'fix_action': 'change_auth_type'
                })
        
        return issues
    
    def _check_method_signatures(self, code: str) -> List[Dict]:
        """Check if all method signatures are consistent"""
        issues = []
        
        # Find all operation method signatures
        methods = re.findall(r'async def (_[^(]+)\(([^)]+)\)', code)
        
        expected_params = ['self', 'session', 'headers', 'base_url', 'query_data', 'params']
        
        for method_name, params_str in methods:
            # Only check operation methods, not utility methods
            if (method_name.startswith('_execute_') or 
                (method_name.startswith('_') and 
                 any(op in method_name for op in ['create_', 'get_', 'update_', 'delete_', 'list_']))):
                
                # Skip utility methods
                utility_methods = ['_make_request', '_handle_response', '_validate_params', '_extract_params', 
                                 '_build_url', '_parse_response', '_handle_error', '_retry_request']
                if method_name in utility_methods:
                    continue
                
                # Parse parameters
                params_list = [p.strip().split(':')[0].strip() for p in params_str.split(',')]
                
                # Check if signature matches expected pattern
                missing_params = [p for p in expected_params if p not in params_list]
                if missing_params:
                    issues.append({
                        'type': 'inconsistent_method_signature',
                        'severity': 'critical',
                        'message': f'Method {method_name} missing parameters: {missing_params}',
                        'method_name': method_name,
                        'missing_params': missing_params,
                        'current_params': params_list,
                        'fix_action': 'fix_method_signature'
                    })
        
        return issues
    
    def _check_fstring_formatting(self, code: str) -> List[Dict]:
        """Check for f-string formatting issues"""
        issues = []
        
        # Check for 8-brace f-strings (should be 6)
        if '{{{{{{{{' in code:
            issues.append({
                'type': 'wrong_fstring_braces',
                'severity': 'critical',
                'message': 'Found 8-brace f-strings, should be 6 braces',
                'fix_action': 'fix_fstring_braces'
            })
        
        # Check for empty f-string literals like f''/api/v1/users''
        import re
        empty_fstring_pattern = r"f''[^']*''"
        if re.search(empty_fstring_pattern, code):
            issues.append({
                'type': 'empty_fstring_literal',
                'severity': 'critical',
                'message': 'Found empty f-string literals that should be regular strings',
                'fix_action': 'fix_empty_fstrings'
            })
        
        # Check for malformed f-string syntax
        malformed_patterns = [
            r"f\"\[.*\] Processing \{\{len\(params\)\}\} parameters\"",  # Double braces in runtime f-string
            r"f\"\[.*\] ✅ .*: \{\{.*\}\}\"",  # Double braces in success logging
        ]
        
        for pattern in malformed_patterns:
            if re.search(pattern, code):
                issues.append({
                    'type': 'malformed_fstring_syntax',
                    'severity': 'critical',
                    'message': 'Found malformed f-string syntax with incorrect braces',
                    'fix_action': 'fix_malformed_fstrings'
                })
                break
        
        return issues
    
    def _check_operation_completeness(self, code: str) -> List[Dict]:
        """Check if all operations are properly implemented"""
        issues = []
        
        # Extract operation enum
        enum_match = re.search(r'"enum":\s*\[(.*?)\]', code, re.DOTALL)
        if enum_match:
            enum_content = enum_match.group(1)
            operations = [op.strip().strip('"') for op in enum_content.split(',') if op.strip()]
            
            # Check if each operation has corresponding method
            for operation in operations:
                if f'async def _execute_{operation}(' not in code and f'async def _{operation}(' not in code:
                    issues.append({
                        'type': 'missing_operation_method',
                        'severity': 'critical',
                        'message': f'Operation {operation} declared in enum but method not found',
                        'operation': operation,
                        'fix_action': 'implement_missing_operation'
                    })
        
        return issues
    
    def _check_code_structure(self, code: str) -> List[Dict]:
        """Check basic code structure requirements"""
        issues = []
        
        required_imports = [
            'from typing import Dict, Any, List, Optional',
            'import json',
            'import asyncio', 
            'import aiohttp',
            'from ..base import BaseNode'
        ]
        
        for required_import in required_imports:
            if required_import not in code:
                issues.append({
                    'type': 'missing_import',
                    'severity': 'warning',
                    'message': f'Missing required import: {required_import}',
                    'import_statement': required_import,
                    'fix_action': 'add_import'
                })
        
        return issues
    
    def _auto_fix_issues(self, code: str, issues: List[Dict], platform_name: str) -> str:
        """
        Automatically fix detected issues using Claude and pattern matching
        """
        fixed_code = code
        
        for issue in issues:
            print(f"   🔧 Fixing: {issue['message']}")
            
            if issue['fix_action'] == 'remove_duplicate':
                fixed_code = self._fix_duplicate_functions(fixed_code, issue)
            elif issue['fix_action'] == 'add_params_extraction':
                fixed_code = self._fix_missing_params_extraction(fixed_code)
            elif issue['fix_action'] == 'add_params_parameter':
                fixed_code = self._fix_method_signature(fixed_code, issue)
            elif issue['fix_action'] == 'change_auth_type':
                fixed_code = self._fix_authentication_type(fixed_code, issue, platform_name)
            elif issue['fix_action'] == 'fix_fstring_braces':
                fixed_code = self._fix_fstring_braces(fixed_code)
            elif issue['fix_action'] == 'fix_empty_fstrings':
                fixed_code = self._fix_empty_fstrings(fixed_code)
            elif issue['fix_action'] == 'fix_malformed_fstrings':
                fixed_code = self._fix_malformed_fstrings(fixed_code)
            elif issue['fix_action'] == 'implement_missing_operation':
                fixed_code = self._implement_missing_operation(fixed_code, issue, platform_name)
            elif issue['fix_action'] == 'add_import':
                fixed_code = self._add_missing_import(fixed_code, issue)
        
        return fixed_code
    
    def _fix_duplicate_functions(self, code: str, issue: Dict) -> str:
        """Remove duplicate function definitions"""
        function_name = issue['function_name']
        
        # Find all occurrences of the function
        pattern = rf'(\s+async def {re.escape(function_name)}\([^{{]+\{{.*?\n\s+\}})'
        matches = list(re.finditer(pattern, code, re.DOTALL))
        
        if len(matches) > 1:
            # Keep the first occurrence, remove the others
            offset = 0
            for match in matches[1:]:
                start = match.start() - offset
                end = match.end() - offset
                code = code[:start] + code[end:]
                offset += (end - start)
        
        return code
    
    def _fix_missing_params_extraction(self, code: str) -> str:
        """Add params extraction to execute method"""
        
        # Find execute method and add params extraction
        execute_pattern = r'(async def execute\(self, context: Dict\[str, Any\]\) -> Any:.*?query_data = inputs\.get\(\'query_data\', \{\}\))'
        
        def add_params_extraction(match):
            return match.group(1) + '\n            \n            # CRITICAL: Extract clean parameters for operations\n            params = query_data.get(\'parameters\', {})'
        
        return re.sub(execute_pattern, add_params_extraction, code, flags=re.DOTALL)
    
    def _fix_method_signature(self, code: str, issue: Dict) -> str:
        """Fix method signature to include params parameter"""
        method_name = issue.get('method_name')
        
        if not method_name:
            # Extract method name from the message or signature
            if 'Method signature missing params parameter:' in issue['message']:
                # Extract method name from multiline signature
                signature_text = issue['message'].split('Method signature missing params parameter:')[1].strip()
                method_match = re.search(r'async def (_[^(]+)\(', signature_text)
                if method_match:
                    method_name = method_match.group(1)
                else:
                    return code  # Can't fix without method name
            else:
                return code  # Can't fix without method name
        
        # Pattern to match the method signature
        pattern = rf'(async def {re.escape(method_name)}\([^)]+)\)'
        
        def fix_signature(match):
            current_sig = match.group(1)
            if 'params:' not in current_sig and ', params' not in current_sig:
                return current_sig + ', params: Dict)'
            return match.group(0)
        
        return re.sub(pattern, fix_signature, code)
    
    def _fix_authentication_type(self, code: str, issue: Dict, platform_name: str) -> str:
        """Fix authentication type for platform"""
        platform_lower = platform_name.lower()
        
        if any(word in platform_lower for word in ['razorpay', 'stripe', 'paypal']):
            # Change to Basic Auth
            code = code.replace(
                "'Authorization': f'Bearer {api_token}'",
                "'Authorization': f'Basic {base64.b64encode(f\"{api_key}:{api_secret}\".encode()).decode()}'"
            )
            
            # Add import for base64
            if 'import base64' not in code:
                code = 'import base64\n' + code
        
        return code
    
    def _fix_fstring_braces(self, code: str) -> str:
        """Fix f-string brace count from 8 to 6"""
        # Fix 8-brace to 6-brace
        code = re.sub(r'\{\{\{\{\{\{\{\{([^}]+)\}\}\}\}\}\}\}\}', r'{{{{{\1}}}}}', code)
        return code
    
    def _fix_empty_fstrings(self, code: str) -> str:
        """Fix empty f-string literals like f''/api/v1/users''"""
        import re
        # Replace f''{content}'' with '{content}'
        code = re.sub(r"f''([^']*?)''", r"'\1'", code)
        return code
    
    def _fix_malformed_fstrings(self, code: str) -> str:
        """Fix malformed f-string syntax with incorrect braces"""
        import re
        
        # Fix double braces in runtime f-strings that should be single braces
        # f"[{op_name}] Processing {{len(params)}} parameters" -> f"[operation_name] Processing {len(params)} parameters"
        
        # Find all f-strings with double braces for len(params)
        pattern = r'print\(f"\[([^\]]+)\] Processing \{\{len\(params\)\}\} parameters"\)'
        def fix_processing_print(match):
            op_name = match.group(1)
            return f'print(f"[{op_name}] Processing {{len(params)}} parameters")'
        
        code = re.sub(pattern, fix_processing_print, code)
        
        # Fix double braces in success logging
        pattern = r'print\(f"\[([^\]]+)\] ✅ ([^:]+): \{\{([^}]+)\}\}"\)'
        def fix_success_logging(match):
            op_name = match.group(1)
            message = match.group(2)
            var_name = match.group(3)
            return f'print(f"[{op_name}] ✅ {message}: {{{var_name}}}")'
        
        code = re.sub(pattern, fix_success_logging, code)
        
        return code
    
    def _implement_missing_operation(self, code: str, issue: Dict, platform_name: str) -> str:
        """Implement missing operation method using Claude"""
        operation = issue['operation']
        
        if not self.client:
            # Fallback: Add basic method stub
            method_stub = f"""
    async def _execute_{operation}(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        \"\"\"Execute {operation} operation\"\"\"
        try:
            # Implementation needed for {operation}
            return {{'success': False, 'error': 'Operation not implemented: {operation}'}}
        except Exception as e:
            return {{'success': False, 'error': f'{operation} error: {{str(e)}}'}}
"""
            return code + method_stub
        
        # Use Claude to implement the operation
        prompt = f"""
        Implement the missing operation method for {operation} in {platform_name} integration.
        
        Follow this EXACT pattern:
        
        async def _execute_{operation}(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
            \"\"\"Operation description\"\"\"
            try:
                # Use params directly - already clean
                
                # Build endpoint URL for {operation}
                endpoint = '/appropriate/endpoint/path'
                method = 'GET'  # or POST, PUT, DELETE
                
                # Handle path parameters
                import re
                path_params = re.findall(r'\\{{([^}}]+)\\}}', endpoint)
                for param in path_params:
                    if param in params:
                        value = params.pop(param)
                        endpoint = endpoint.replace(f'{{{{{{param}}}}}}', str(value))
                    else:
                        return {{
                            'success': False,
                            'error': f'Required parameter {{param}} not provided for {operation}'
                        }}
                
                url = f'{{base_url}}{{endpoint}}'
                request_kwargs = {{'url': url, 'headers': headers}}
                
                if method in ['POST', 'PUT', 'PATCH']:
                    request_kwargs['json'] = params
                elif method == 'GET' and params:
                    request_kwargs['params'] = params
                
                async with session.request(method, **request_kwargs) as response:
                    if response.status < 400:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{operation}',
                            'data': data,
                            'status_code': response.status
                        }}
                    else:
                        error_data = await response.json()
                        return {{
                            'success': False,
                            'error': f'{operation} failed: {{error_data}}',
                            'status_code': response.status
                        }}
            except Exception as e:
                return {{'success': False, 'error': f'{operation} error: {{str(e)}}'}}
        
        Return ONLY the method implementation, no explanation.
        """
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0,
                messages=[{"role": "user", "content": prompt}]
            )
            
            implementation = response.content[0].text.strip()
            
            # Clean the response
            if '```python' in implementation:
                implementation = implementation.split('```python')[1].split('```')[0]
            elif '```' in implementation:
                implementation = implementation.split('```')[1].split('```')[0]
            
            return code + '\n' + implementation
            
        except Exception as e:
            print(f"   ⚠️ Claude implementation failed: {e}")
            return code
    
    def _add_missing_import(self, code: str, issue: Dict) -> str:
        """Add missing import statement"""
        import_statement = issue['import_statement']
        
        # Add at the top after existing imports
        lines = code.split('\n')
        import_section_end = 0
        
        for i, line in enumerate(lines):
            if line.strip().startswith('import ') or line.strip().startswith('from '):
                import_section_end = i + 1
        
        lines.insert(import_section_end, import_statement)
        return '\n'.join(lines)
    
    def is_claude_available(self) -> bool:
        """Check if Claude API is available for advanced fixes"""
        return self.client is not None


class IntegrationTester:
    """
    Tests generated integrations to ensure they work correctly
    """
    
    def __init__(self):
        pass
    
    def test_integration_syntax(self, code: str) -> Dict[str, Any]:
        """Test if the integration code has valid Python syntax"""
        try:
            ast.parse(code)
            return {'success': True, 'syntax_valid': True}
        except SyntaxError as e:
            return {
                'success': False,
                'syntax_valid': False,
                'error': str(e),
                'line_number': e.lineno,
                'text': e.text
            }
    
    def test_integration_structure(self, code: str) -> Dict[str, Any]:
        """Test if integration has required structure"""
        required_elements = [
            'class.*IntegrationNode.*BaseNode',
            'def get_definition.*NodeDefinition',
            'async def execute.*context.*Dict',
            'async def _execute_operation'
        ]
        
        missing_elements = []
        for element in required_elements:
            if not re.search(element, code):
                missing_elements.append(element)
        
        return {
            'success': len(missing_elements) == 0,
            'structure_valid': len(missing_elements) == 0,
            'missing_elements': missing_elements
        }


# Test function
def test_auto_validator():
    """Test the auto-validator with sample code"""
    validator = IntegrationAutoValidator()
    
    # Sample problematic code
    sample_code = '''
    async def execute(self, context):
        query_data = inputs.get('query_data', {})
        # Missing params extraction
        
    async def _create_invoice(self, session, headers, base_url, query_data):  # Missing params
        # Wrong signature
        pass
        
    async def _create_invoice(self, session, headers, base_url, query_data):  # Duplicate!
        pass
    '''
    
    result = validator.validate_and_fix_integration("Test Platform", sample_code, max_cycles=2)
    
    print(f"Validation result: {result['success']}")
    print(f"Cycles: {result['cycles_completed']}")
    print(f"Issues resolved: {result['issues_resolved']}")


if __name__ == "__main__":
    test_auto_validator()