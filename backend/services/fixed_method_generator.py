def _generate_fixed_operation_method(self, op_name: str, method: str, endpoint: str, description: str) -> str:
    """Generate operation method with SMART BUSINESS LOGIC - CORRECTED VERSION"""
    
    # Add smart business logic based on operation type
    smart_logic = self._get_smart_business_logic(op_name, method, endpoint)
    
    return f"""    async def _execute_{op_name}(self, session, headers: Dict, query_data: Dict) -> Dict:
        \"\"\"{description}\"\"\"
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {{}}
            
{smart_logic}
            
            # Build endpoint URL
            endpoint = '{endpoint}'
            method = '{method}'
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{{(\\w+)}}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace('{' + param + '}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_parameters': path_params
                    }}
            
            url = f'{{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}}{{endpoint}}'
            
            # Make API request
            request_kwargs = {{'url': url, 'headers': headers}}
            
            if '{method}' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            else:
                request_kwargs['params'] = params
            
            async with session.request('{method}', **request_kwargs) as response:
                if response.status == 200:
                    result = await response.json()
                    return {{'success': True, 'data': result, 'operation': '{op_name}'}}
                else:
                    error_text = await response.text()
                    return {{
                        'success': False,
                        'error': f'{method} {endpoint} failed: {{response.status}} - {{error_text}}',
                        'operation': '{op_name}',
                        'status': response.status
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'Exception in {op_name}: {{str(e)}}',
                'operation': '{op_name}'
            }}"""