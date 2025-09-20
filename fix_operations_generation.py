#!/usr/bin/env python3
"""Fix the operations generation to use dynamic capabilities with proper structure"""

def generate_operation_method(op_name: str, cap_info: dict) -> str:
    """Generate a single operation method with the EXACT structure required"""
    
    # Get endpoint and method from capability info
    endpoint = cap_info.get('endpoint', f'/v1/{op_name}')
    method = cap_info.get('method', 'GET').lower()
    
    # Build the method template
    method_template = f'''    async def _{op_name}(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Execute {op_name.replace('_', ' ').title()} operation"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {{}}
            
            # Build endpoint URL
            endpoint = '{endpoint}'
            
            # Handle path parameters (replace {{param}} with actual values)
            import re
            path_params = re.findall(r'\\{{([^}}]+)\\}}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{{{param}}}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_parameters': path_params
                    }}
            
            url = f'{{base_url}}{{endpoint}}'
            
            # Make API request
            request_kwargs = {{
                'url': url,
                'headers': headers
            }}
            
            if '{method.upper()}' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif '{method.upper()}' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.{method}(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {{'response': await response.text()}}
                    
                    return {{
                        'success': True,
                        'operation': '{op_name}',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': '{method.upper()}'
                    }}
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {{
                        'success': False,
                        'error': f'{op_name} failed: {{error_msg}}',
                        'status_code': response.status,
                        'operation': '{op_name}',
                        'url': url,
                        'method': '{method.upper()}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} error: {{str(e)}}',
                'operation': '{op_name}'
            }}'''
    
    return method_template

# Test the generator
if __name__ == "__main__":
    test_cap = {
        'name': 'create_database',
        'endpoint': '/v1/databases',
        'method': 'POST'
    }
    
    print(generate_operation_method('create_database', test_cap))