"""
Universal Agent Builder Generator
Generates perfect Agent Builder Node code for any platform
"""

def generate_agent_builder_code(platform_name: str, operations: list) -> str:
    """Generate Agent Builder Node code for any platform with perfect format"""
    
    # Basic setup - no f-strings
    class_name = platform_name.replace(' ', '') + "IntegrationNode"
    ops_list = [op['name'] for op in operations]
    first_op = ops_list[0] if ops_list else 'default_operation'
    
    # Platform-specific base URL and auth
    if 'zoho' in platform_name.lower():
        if 'books' in platform_name.lower():
            base_url = 'https://books.zoho.com/api/v3'
            auth_type = 'Zoho-oauthtoken'
        else:
            base_url = 'https://desk.zoho.in/api/v1' 
            auth_type = 'Zoho-oauthtoken'
    elif 'notion' in platform_name.lower():
        base_url = 'https://api.notion.com/v1'
        auth_type = 'Bearer'
    elif 'slack' in platform_name.lower():
        base_url = 'https://slack.com/api'
        auth_type = 'Bearer'
    else:
        base_url = 'https://api.' + platform_name.lower().replace(' ', '') + '.com/v1'
        auth_type = 'Bearer'
    
    # Build operation enum for schema
    ops_enum_lines = []
    for i, op_name in enumerate(ops_list):
        if i < len(ops_list) - 1:
            ops_enum_lines.append('                                     "' + op_name + '",')
        else:
            ops_enum_lines.append('                                     "' + op_name + '"')
    ops_enum = '\n'.join(ops_enum_lines)
    
    # Build operation dispatcher
    dispatcher_lines = []
    for i, op in enumerate(operations):
        op_name = op['name']
        if i == 0:
            dispatcher_lines.append('        if operation == "' + op_name + '":')
        else:
            dispatcher_lines.append('        elif operation == "' + op_name + '":')
        dispatcher_lines.append('            return await self._' + op_name + '(session, headers, base_url, query_data, params)')
    dispatcher = '\n'.join(dispatcher_lines)
    
    # Build individual operation methods
    method_lines = []
    for op in operations:
        method_code = build_clean_method(op)
        method_lines.append(method_code)
    methods = '\n\n'.join(method_lines)
    
    # Build the complete template - using string concatenation only
    template = '"""' + '\n'
    template += platform_name + ' Integration Node' + '\n'
    template += '=======================' + '\n'
    template += platform_name + ' integration for AgentBuilder' + '\n'
    template += '"""' + '\n\n'
    
    template += 'from typing import Dict, Any, List, Optional' + '\n'
    template += 'import json' + '\n'
    template += 'import asyncio' + '\n'
    template += 'import aiohttp' + '\n'
    template += 'from datetime import datetime' + '\n'
    template += 'from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig' + '\n\n'
    
    template += 'class ' + class_name + '(BaseNode):' + '\n'
    template += '    """' + platform_name + ' integration node"""' + '\n\n'
    
    template += '    def get_definition(self) -> NodeDefinition:' + '\n'
    template += '      return NodeDefinition(' + '\n'
    template += '          id="' + platform_name.lower().replace(' ', '_') + '_integration",' + '\n'
    template += '          name="' + platform_name + ' Integration",' + '\n'
    template += '          category=NodeCategory.INTEGRATION,' + '\n'
    template += '          description="Interact with ' + platform_name + ' APIs",' + '\n'
    template += '          icon="' + platform_name.lower() + '",' + '\n'
    template += '          inputs=[' + '\n'
    template += '              NodePort(' + '\n'
    template += '                  id="trigger",' + '\n'
    template += '                  name="Trigger",' + '\n'
    template += '                  type="any",' + '\n'
    template += '                  required=True,' + '\n'
    template += '                  description="Trigger the ' + platform_name + ' operation"' + '\n'
    template += '              ),' + '\n'
    template += '              NodePort(' + '\n'
    template += '                  id="query_data",' + '\n'
    template += '                  name="Query Data",' + '\n'
    template += '                  type="object",' + '\n'
    template += '                  required=False,' + '\n'
    template += '                  description="Additional query parameters"' + '\n'
    template += '              )' + '\n'
    template += '          ],' + '\n'
    template += '          outputs=[' + '\n'
    template += '              NodePort(' + '\n'
    template += '                  id="result",' + '\n'
    template += '                  name="Result",' + '\n'
    template += '                  type="object",' + '\n'
    template += '                  description="' + platform_name + ' API response"' + '\n'
    template += '              ),' + '\n'
    template += '              NodePort(' + '\n'
    template += '                  id="error",' + '\n'
    template += '                  name="Error",' + '\n'
    template += '                  type="object",' + '\n'
    template += '                  description="Error information if operation fails"' + '\n'
    template += '              )' + '\n'
    template += '          ],' + '\n'
    template += '          config=NodeConfig(' + '\n'
    template += '              schema={' + '\n'
    template += '                  "type": "object",' + '\n'
    template += '                  "properties": {' + '\n'
    template += '                      "api_credentials": {' + '\n'
    template += '                          "type": "string",' + '\n'
    template += '                          "title": "' + platform_name + ' API Credentials",' + '\n'
    template += '                          "description": "Your ' + platform_name + ' credentials",' + '\n'
    template += '                          "format": "password"' + '\n'
    template += '                      },' + '\n'
    template += '                      "operation": {' + '\n'
    template += '                          "type": "string",' + '\n'
    template += '                          "enum": [' + '\n'
    template += ops_enum + '\n'
    template += '                                 ],' + '\n'
    template += '                          "default": "' + first_op + '",' + '\n'
    template += '                          "title": "Operation",' + '\n'
    template += '                          "description": "The ' + platform_name + ' API operation to perform"' + '\n'
    template += '                      },' + '\n'
    template += '                      "retry_attempts": {' + '\n'
    template += '                          "type": "integer",' + '\n'
    template += '                          "title": "Retry Attempts",' + '\n'
    template += '                          "description": "Number of retry attempts for failed requests",' + '\n'
    template += '                          "minimum": 0,' + '\n'
    template += '                          "maximum": 5,' + '\n'
    template += '                          "default": 3' + '\n'
    template += '                      },' + '\n'
    template += '                      "timeout_seconds": {' + '\n'
    template += '                          "type": "integer",' + '\n'
    template += '                          "title": "Request Timeout",' + '\n'
    template += '                          "description": "Request timeout in seconds",' + '\n'
    template += '                          "minimum": 1,' + '\n'
    template += '                          "maximum": 300,' + '\n'
    template += '                          "default": 30' + '\n'
    template += '                      }' + '\n'
    template += '                  },' + '\n'
    template += '                  "required": ["api_credentials", "operation"],' + '\n'
    template += '                  "additionalProperties": False' + '\n'
    template += '              },' + '\n'
    template += '              examples=[' + '\n'
    template += '                  {' + '\n'
    template += '                      "name": "Example ' + first_op + '",' + '\n'
    template += '                      "description": "Example ' + platform_name + ' operation",' + '\n'
    template += '                      "config": {' + '\n'
    template += '                          "operation": "' + first_op + '"' + '\n'
    template += '                      }' + '\n'
    template += '                  }' + '\n'
    template += '              ],' + '\n'
    template += '              defaults={' + '\n'
    template += '                  "operation": "' + first_op + '",' + '\n'
    template += '                  "retry_attempts": 3,' + '\n'
    template += '                  "timeout_seconds": 30' + '\n'
    template += '              }' + '\n'
    template += '          )' + '\n'
    template += '      )' + '\n\n'
    
    # Add execute method with retry logic
    template += '    async def execute(self, context: Dict[str, Any]) -> Any:' + '\n'
    template += '        """Execute ' + platform_name + ' API operation"""' + '\n'
    template += '        import asyncio' + '\n'
    template += '        import aiohttp' + '\n'
    template += '        from datetime import datetime' + '\n\n'
    template += '        try:' + '\n'
    template += '            # Get inputs' + '\n'
    template += '            inputs = context.get("inputs", {})' + '\n'
    template += '            query_data = inputs.get("query_data", {})' + '\n'
    template += '            params = query_data.get("parameters", {})' + '\n'
    template += '            ' + '\n'
    template += '            # Smart operation detection from user input or config' + '\n'
    template += '            operation = query_data.get("tool_name")' + '\n'
    template += '            if not operation:' + '\n'
    template += '                operation = self.config.get("operation", "' + first_op + '")' + '\n'
    template += '            ' + '\n'
    template += '            # Debug logging' + '\n'
    template += '            print("[' + platform_name.upper() + ' DEBUG] inputs: " + str(inputs))' + '\n'
    template += '            print("[' + platform_name.upper() + ' DEBUG] query_data: " + str(query_data))' + '\n'
    template += '            print("[' + platform_name.upper() + ' DEBUG] operation extracted: " + str(operation))' + '\n'
    template += '            print("[' + platform_name.upper() + ' DEBUG] config operation: " + str(self.config.get("operation", "N/A")))' + '\n'
    template += '            print("[' + platform_name.upper() + ' DEBUG] params: " + str(params))' + '\n\n'
    template += '            # Get configuration' + '\n'
    template += '            api_credentials = self.config.get("api_credentials", "")' + '\n'
    template += '            retry_attempts = self.config.get("retry_attempts", 3)' + '\n'
    template += '            timeout_seconds = self.config.get("timeout_seconds", 30)' + '\n'
    template += '            ' + '\n'
    template += '            if not api_credentials:' + '\n'
    template += '                return {' + '\n'
    template += '                    "success": False,' + '\n'
    template += '                    "error": "' + platform_name + ' API credentials required",' + '\n'
    template += '                    "operation": operation' + '\n'
    template += '                }' + '\n\n'
    
    # Add auth setup
    template += '            # Setup headers' + '\n'
    template += '            auth_token = api_credentials' + '\n'
    template += '            headers = {' + '\n'
    template += '                "Authorization": "' + auth_type + ' " + str(auth_token),' + '\n'
    template += '                "Content-Type": "application/json"'
    
    if 'notion' in platform_name.lower():
        template += ',' + '\n'
        template += '                "Notion-Version": "2022-06-28"'
    
    template += '\n'
    template += '            }' + '\n\n'
    
    # Add retry logic (exact Razorpay style)
    template += '            # Execute operation with retries' + '\n'
    template += '            for attempt in range(retry_attempts + 1):' + '\n'
    template += '                try:' + '\n'
    template += '                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:' + '\n'
    template += '                        result = await self._execute_operation(session, headers, operation, query_data, params)' + '\n'
    template += '                        print(result)' + '\n'
    template += '                        if result.get("success", False):' + '\n'
    template += '                            return {' + '\n'
    template += '                                "result": result,' + '\n'
    template += '                                "status": "success",' + '\n'
    template += '                                "execution_time": datetime.now().isoformat()' + '\n'
    template += '                            }' + '\n'
    template += '                        else:' + '\n'
    template += '                            return {' + '\n'
    template += '                                "error": result,' + '\n'
    template += '                                "status": "error",' + '\n'
    template += '                                "execution_time": datetime.now().isoformat()' + '\n'
    template += '                            }' + '\n\n'
    template += '                except asyncio.TimeoutError:' + '\n'
    template += '                    if attempt < retry_attempts:' + '\n'
    template += '                        await asyncio.sleep(2 ** attempt)' + '\n'
    template += '                        continue' + '\n'
    template += '                    return {' + '\n'
    template += '                        "success": False,' + '\n'
    template += '                        "error": "Request timeout after " + str(timeout_seconds) + " seconds",' + '\n'
    template += '                        "operation": operation' + '\n'
    template += '                    }' + '\n'
    template += '                except Exception as e:' + '\n'
    template += '                    if attempt < retry_attempts:' + '\n'
    template += '                        await asyncio.sleep(2 ** attempt)' + '\n'
    template += '                        continue' + '\n'
    template += '                    return {' + '\n'
    template += '                        "success": False,' + '\n'
    template += '                        "error": "Operation failed: " + str(e),' + '\n'
    template += '                        "operation": operation' + '\n'
    template += '                    }' + '\n\n'
    template += '        except Exception as e:' + '\n'
    template += '            return {' + '\n'
    template += '                "success": False,' + '\n'
    template += '                "error": "' + platform_name + ' integration failed: " + str(e),' + '\n'
    template += '                "operation": operation if "operation" in locals() else "unknown"' + '\n'
    template += '            }' + '\n\n'
    
    # Add operation dispatcher
    template += '    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:' + '\n'
    template += '        """Execute specific ' + platform_name + ' operation"""' + '\n'
    template += '        base_url = "' + base_url + '"' + '\n\n'
    template += dispatcher + '\n'
    template += '        else:' + '\n'
    template += '            return {' + '\n'
    template += '                "success": False,' + '\n'
    template += '                "error": "Unsupported operation: " + str(operation),' + '\n'
    template += '                "operation": operation' + '\n'
    template += '            }' + '\n\n'
    
    # Add all operation methods
    template += methods
    
    return template

def build_clean_method(operation: dict) -> str:
    """Build operation method in exact Razorpay style"""
    name = operation['name']
    method = operation['method']
    endpoint = operation['endpoint']
    
    # Ensure snake_case function names
    clean_name = name.lower().replace(' ', '_').replace('-', '_')
    
    lines = []
    lines.append('    async def _' + clean_name + '(')
    lines.append('        self, session, headers: dict, base_url: str, query_data: dict, params: dict')
    lines.append('    ) -> dict:')
    lines.append('        """Execute ' + name.replace('_', ' ').title() + ' operation"""')
    lines.append('        try:')
    lines.append('            # Use clean params directly')
    lines.append('            ')
    lines.append('            # Build endpoint URL')
    lines.append('            endpoint = "' + endpoint + '"')
    lines.append('            ')
    lines.append('            # Handle path parameters (replace {param} with actual values)')
    lines.append('            import re')
    lines.append('            path_params = re.findall(r"\\\\{([^}]+)\\\\}", endpoint)')
    lines.append('            for param_name in path_params:')
    lines.append('                if param_name in params:')
    lines.append('                    value = params.pop(param_name)')
    lines.append('                    endpoint = endpoint.replace("{" + param_name + "}", str(value))')
    lines.append('                else:')
    lines.append('                    return {')
    lines.append('                        "success": False,')
    lines.append('                        "error": "Required parameter " + param_name + " not provided for ' + name + '",')
    lines.append('                        "operation": "' + name + '",')
    lines.append('                        "required_parameters": path_params')
    lines.append('                    }')
    lines.append('            ')
    lines.append('            url = base_url + endpoint')
    lines.append('            ')
    lines.append('            # Make API request')
    lines.append('            request_kwargs = {')
    lines.append('                "url": url,')
    lines.append('                "headers": headers')
    lines.append('            }')
    lines.append('            ')
    lines.append('            if "' + method + '" in ["POST", "PUT", "PATCH"]:')
    lines.append('                request_kwargs["json"] = params')
    lines.append('            elif "' + method + '" == "GET" and params:')
    lines.append('                request_kwargs["params"] = params')
    lines.append('            ')
    lines.append('            async with session.' + method.lower() + '(**request_kwargs) as response:')
    lines.append('                if response.status < 400:')
    lines.append('                    try:')
    lines.append('                        data = await response.json()')
    lines.append('                    except:')
    lines.append('                        data = {"response": await response.text()}')
    lines.append('                    ')
    lines.append('                    return {')
    lines.append('                        "success": True,')
    lines.append('                        "operation": "' + name + '",')
    lines.append('                        "data": data,')
    lines.append('                        "status_code": response.status,')
    lines.append('                        "url": url,')
    lines.append('                        "method": "' + method + '"')
    lines.append('                    }')
    lines.append('                else:')
    lines.append('                    try:')
    lines.append('                        error_data = await response.json()')
    lines.append('                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))')
    lines.append('                    except:')
    lines.append('                        error_msg = await response.text()')
    lines.append('                    ')
    lines.append('                    return {')
    lines.append('                        "success": False,')
    lines.append('                        "error": "' + name + ' failed: " + str(error_msg),')
    lines.append('                        "status_code": response.status,')
    lines.append('                        "operation": "' + name + '",')
    lines.append('                        "url": url,')
    lines.append('                        "method": "' + method + '"')
    lines.append('                    }')
    lines.append('                    ')
    lines.append('        except Exception as e:')
    lines.append('            return {')
    lines.append('                "success": False,')
    lines.append('                "error": "' + name + ' error: " + str(e),')
    lines.append('                "operation": "' + name + '"')
    lines.append('            }')
    
    return '\n'.join(lines)

def generate_rich_json_docs(platform_name: str, capabilities: list) -> list:
    """Generate rich JSON documentation in the exact format you specified"""
    json_docs = []
    
    for cap in capabilities:
        cap_name = cap.get('name', cap.get('operation', 'unknown'))
        
        # Create rich, detailed descriptions based on operation type
        if 'list' in cap_name.lower():
            resource = cap_name.replace('list_', '').replace('List ', '')
            description = f"Retrieve all {resource.lower()} in the {platform_name} workspace with filtering and pagination support. Returns comprehensive {resource.lower()} data including metadata and relationships."
            action = f"Lists all {resource.lower()}"
            expected_output = f"Array of {resource.lower()} objects with IDs, names, metadata, timestamps, and relationship information"
        elif 'get' in cap_name.lower() and not 'list' in cap_name.lower():
            resource = cap_name.replace('get_', '').replace('Get ', '')
            description = f"Get detailed information for a specific {resource.lower()} including all properties, relationships, and metadata from {platform_name}."
            action = f"Fetches specific {resource.lower()} details"
            expected_output = f"{resource.title()} object with full properties, timestamps, permissions, and relationship data"
        elif 'create' in cap_name.lower():
            resource = cap_name.replace('create_', '').replace('Create ', '')
            description = f"Create new {resource.lower()} with custom properties and data. Generates new {resource.lower()} in {platform_name} with proper validation and structure."
            action = f"Creates new {resource.lower()}"
            expected_output = f"Created {resource.lower()} object with generated ID, properties, creation timestamps, and confirmation"
        elif 'update' in cap_name.lower():
            resource = cap_name.replace('update_', '').replace('Update ', '')
            description = f"Modify existing {resource.lower()} properties and data in {platform_name}. Updates {resource.lower()} while preserving relationships and history."
            action = f"Updates {resource.lower()} properties"
            expected_output = f"Updated {resource.lower()} object with modified properties, new timestamps, and change confirmation"
        elif 'delete' in cap_name.lower():
            resource = cap_name.replace('delete_', '').replace('Delete ', '')
            description = f"Remove {resource.lower()} from {platform_name} system. Permanently deletes {resource.lower()} and associated data with proper cleanup."
            action = f"Deletes {resource.lower()}"
            expected_output = f"Confirmation of {resource.lower()} deletion with status, timestamp, and cleanup details"
        else:
            description = f"{cap.get('description', cap_name)} operation with comprehensive {platform_name} functionality and proper data handling."
            action = f"Executes {cap_name.replace('_', ' ')}"
            expected_output = "API response with operation results, metadata, and status information"
        
        # Add rich parameters based on endpoint
        rich_parameters = {}
        endpoint = cap.get('endpoint', '')
        
        # Extract path parameters and make them rich
        import re
        path_params = re.findall(r'{([^}]+)}', endpoint)
        for param in path_params:
            if 'id' in param.lower():
                rich_parameters[param] = f"string - Unique {param.replace('_', ' ')} identifier (e.g., 24f9d11c-2d40-81ed-bdc7-c9e4e02cdaba)"
            elif 'user' in param.lower():
                rich_parameters[param] = f"string - User identifier for {platform_name} (e.g., 239d872b-594c-8154-93ad-00021ab2c466)"
            else:
                rich_parameters[param] = f"string - {param.replace('_', ' ').title()} identifier for {platform_name}"
        
        # Add operation-specific parameters
        if 'list' in cap_name.lower():
            rich_parameters.update({
                "page_size": "number - Number of items to retrieve per page (default: 100, max: 1000)",
                "start_cursor": "string - Pagination cursor for retrieving next page of results"
            })
        elif 'create' in cap_name.lower():
            if 'user' in cap_name.lower():
                rich_parameters.update({
                    "email": "string - User email address for account creation",
                    "name": "string - Full name of the user"
                })
            elif 'page' in cap_name.lower():
                rich_parameters.update({
                    "parent": "object - Parent page or database relationship",
                    "properties": "object - Page properties like title, tags, and custom fields"
                })
            else:
                rich_parameters.update({
                    "properties": "object - Properties and data for the new resource",
                    "title": "string - Title or name for the new resource"
                })
        elif 'update' in cap_name.lower():
            rich_parameters.update({
                "properties": "object - Properties to update on the resource"
            })
        
        json_docs.append({
            "name": cap_name.lower(),  # Use lowercase operation name
            "description": description,
            "action": action,
            "expected_output": expected_output,
            "parameters": rich_parameters
        })
    
    return json_docs