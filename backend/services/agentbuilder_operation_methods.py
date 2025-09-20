def generate_agentbuilder_operation_methods(operations, operation_details):
    """Generate operation methods with CORRECT f-string syntax for AgentBuilder compliance"""
    
    methods = []
    
    for op in operations:
        details = operation_details[op]
        method = details['method']
        endpoint = details['endpoint']
        description = details['description']
        
        # Generate method with CORRECT f-string syntax (no double braces!)
        method_code = f'''    async def _{op}(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """{description}"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {{}}
            
            # Build endpoint URL
            endpoint = '{endpoint}'
            
            # Handle path parameters - FIXED f-string syntax
            import re
            path_params = re.findall(r'\\{{([^}}]+)\\}}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    # FIXED: Use single braces in f-string
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for {op}',
                        'operation': '{op}',
                        'required_parameters': path_params
                    }}
            
            # FIXED: Correct f-string syntax - no double braces
            url = f'{{base_url}}{{endpoint}}'
            
            # Make API request
            request_kwargs = {{
                'url': url,
                'headers': headers
            }}
            
            if '{method}' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif '{method}' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.{method.lower()}(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {{'response': await response.text()}}
                    
                    return {{
                        'success': True,
                        'operation': '{op}',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': '{method}'
                    }}
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {{
                        'success': False,
                        'error': f'{op} failed: {{error_msg}}',
                        'status_code': response.status,
                        'operation': '{op}',
                        'url': url,
                        'method': '{method}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op} error: {{str(e)}}',
                'operation': '{op}'
            }}'''
        
        methods.append(method_code)
    
    return '\n\n'.join(methods)