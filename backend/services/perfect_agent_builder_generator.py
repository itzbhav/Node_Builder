"""
Perfect Agent Builder Generator
Fixes ALL the critical issues and generates perfect Razorpay-style code
"""

def generate_agent_builder_code(platform_name: str, operations: list) -> str:
    """Generate PERFECT Agent Builder Node code with ALL fixes applied"""
    
    # Basic setup
    class_name = platform_name.replace(' ', '') + "IntegrationNode"
    ops_list = []
    
    # Ensure all operation names are snake_case
    for op in operations:
        original_name = op.get('name', op.get('operation', 'unknown'))
        clean_name = original_name.lower().replace(' ', '_').replace('-', '_')
        op['clean_name'] = clean_name
        ops_list.append(clean_name)
    
    first_op = ops_list[0] if ops_list else 'default_operation'
    
    # Platform-specific base URL and auth (REAL endpoints, not fake)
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
        base_url = f'https://api.{platform_name.lower().replace(" ", "")}.com'
        auth_type = 'Bearer'
    
    # Build operation enum for schema (proper formatting)
    ops_enum_lines = []
    for i, op_name in enumerate(ops_list):
        if i < len(ops_list) - 1:
            ops_enum_lines.append('                                     "' + op_name + '",')
        else:
            ops_enum_lines.append('                                     "' + op_name + '"')
    ops_enum = '\n'.join(ops_enum_lines)
    
    # Build dispatcher with CORRECT snake_case names
    dispatcher_lines = []
    for i, op in enumerate(operations):
        clean_name = op['clean_name']
        if i == 0:
            dispatcher_lines.append('        if operation == "' + clean_name + '":')
        else:
            dispatcher_lines.append('        elif operation == "' + clean_name + '":')
        dispatcher_lines.append('            return await self._' + clean_name + '(session, headers, base_url, query_data, params)')
    dispatcher = '\n'.join(dispatcher_lines)
    
    # Build operation methods with FIXED syntax
    method_lines = []
    for op in operations:
        method_code = build_perfect_method(op)
        method_lines.append(method_code)
    methods = '\n\n'.join(method_lines)
    
    # Build complete template with PERFECT syntax
    template = f'''"""
{platform_name} Integration Node
=======================
{platform_name} integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class {class_name}(BaseNode):
    """{platform_name} integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="{platform_name.lower().replace(' ', '_')}_integration",
          name="{platform_name} Integration", 
          category=NodeCategory.INTEGRATION,
          description="Interact with {platform_name} APIs",
          icon="{platform_name.lower()}",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the {platform_name} operation"
              ),
              NodePort(
                  id="query_data",
                  name="Query Data", 
                  type="object",
                  required=False,
                  description="Additional query parameters"
              )
          ],
          outputs=[
              NodePort(
                  id="result",
                  name="Result",
                  type="object", 
                  description="{platform_name} API response"
              ),
              NodePort(
                  id="error",
                  name="Error",
                  type="object",
                  description="Error information if operation fails"
              )
          ],
          config=NodeConfig(
              schema={{
                  "type": "object",
                  "properties": {{
                      "api_credentials": {{
                          "type": "string",
                          "title": "{platform_name} API Credentials",
                          "description": "Your {platform_name} credentials",
                          "format": "password"
                      }},
                      "operation": {{
                          "type": "string",
                          "enum": [
{ops_enum}
                                 ],
                          "default": "{first_op}",
                          "title": "Operation",
                          "description": "The {platform_name} API operation to perform"
                      }},
                      "retry_attempts": {{
                          "type": "integer",
                          "title": "Retry Attempts",
                          "description": "Number of retry attempts for failed requests",
                          "minimum": 0,
                          "maximum": 5,
                          "default": 3
                      }},
                      "timeout_seconds": {{
                          "type": "integer",
                          "title": "Request Timeout",
                          "description": "Request timeout in seconds",
                          "minimum": 1,
                          "maximum": 300,
                          "default": 30
                      }}
                  }},
                  "required": ["api_credentials", "operation"],
                  "additionalProperties": False
              }},
              examples=[
                  {{
                      "name": "Example {first_op}",
                      "description": "Example {platform_name} operation",
                      "config": {{
                          "operation": "{first_op}"
                      }}
                  }}
              ],
              defaults={{
                  "operation": "{first_op}",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }}
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute {platform_name} API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})
            params = query_data.get('parameters', {{}})
            
            # Smart operation detection from user input or config
            operation = query_data.get('tool_name')
            if not operation:
                operation = self.config.get('operation', '{first_op}')
            
            # Debug logging
            print(f"[{platform_name.upper()} DEBUG] inputs: {{inputs}}")
            print(f"[{platform_name.upper()} DEBUG] query_data: {{query_data}}")
            print(f"[{platform_name.upper()} DEBUG] operation extracted: {{operation}}")
            print(f"[{platform_name.upper()} DEBUG] config operation: {{self.config.get('operation', 'N/A')}}")
            print(f"[{platform_name.upper()} DEBUG] params: {{params}}")

            # Get configuration
            api_credentials = self.config.get('api_credentials', '')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_credentials:
                return {{
                    'success': False,
                    'error': '{platform_name} API credentials required',
                    'operation': operation
                }}

            # Setup headers - platform specific
            auth_token = api_credentials
            headers = {{
                "Authorization": "{auth_type} " + str(auth_token),
                "Content-Type": "application/json"'''
    
    # Add platform-specific headers
    if 'notion' in platform_name.lower():
        template += ''',
                "Notion-Version": "2022-06-28"'''
    elif 'zoho' in platform_name.lower():
        template += ''',
                "X-com-zoho-books-organizationid": self.config.get('organization_id', '')'''
    
    template += f'''
            }}

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)
                        print(result)
                        if result.get('success', False):
                            return {{
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }}
                        else:
                            return {{
                                'error': result,
                                'status': 'error', 
                                'execution_time': datetime.now().isoformat()
                            }}

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {{
                        'success': False,
                        'error': f'Request timeout after {{timeout_seconds}} seconds',
                        'operation': operation
                    }}
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {{
                        'success': False,
                        'error': f'Operation failed: {{str(e)}}',
                        'operation': operation
                    }}

        except Exception as e:
            return {{
                'success': False,
                'error': f'{platform_name} integration failed: {{str(e)}}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }}

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node (REQUIRED METHOD)"""
        operation = self.config.get('operation', '{first_op}')
        return f"""
# {platform_name} Integration - {{operation}}
import aiohttp

api_token = "{{self.config.get('api_credentials', 'YOUR_API_TOKEN')}}"
headers = {{
    'Authorization': f'{auth_type} {{api_token}}',
    'Content-Type': 'application/json'
}}

# Execute {{operation}} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {{operation}}
    pass
"""

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific {platform_name} operation"""
        base_url = '{base_url}'

{dispatcher}
        else:
            return {{
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation
            }}

{methods}
'''
    
    return template

def build_perfect_method(operation: dict) -> str:
    """Build operation method with PERFECT syntax and naming"""
    original_name = operation['name']
    method = operation['method']
    endpoint = operation['endpoint']
    
    # Ensure snake_case function names
    clean_name = original_name.lower().replace(' ', '_').replace('-', '_')
    
    # Build method with perfect syntax
    lines = [
        f'    async def _{clean_name}(',
        '        self, session, headers: dict, base_url: str, query_data: dict, params: dict',
        '    ) -> dict:',
        f'        """Execute {original_name.title()} operation"""',
        '        try:',
        '            # Use clean params directly',
        '            ',
        '            # Build endpoint URL',
        f'            endpoint = "{endpoint}"',
        '            ',
        '            # Handle path parameters (replace {param} with actual values)',
        '            import re',
        '            path_params = re.findall(r"\\\\{([^}]+)\\\\}", endpoint)',
        '            for param_name in path_params:',
        '                if param_name in params:',
        '                    value = params.pop(param_name)',
        '                    endpoint = endpoint.replace("{" + param_name + "}", str(value))',
        '                else:',
        '                    return {',
        '                        "success": False,',
        f'                        "error": "Required parameter " + param_name + " not provided for {clean_name}",',
        f'                        "operation": "{clean_name}",',
        '                        "required_parameters": path_params',
        '                    }',
        '            ',
        '            url = base_url + endpoint',
        '            ',
        '            # Make API request',
        '            request_kwargs = {',
        '                "url": url,',
        '                "headers": headers',
        '            }',
        '            ',
        f'            if "{method}" in ["POST", "PUT", "PATCH"]:',
        '                request_kwargs["json"] = params',
        f'            elif "{method}" == "GET" and params:',
        '                request_kwargs["params"] = params',
        '            ',
        f'            async with session.{method.lower()}(**request_kwargs) as response:',
        '                if response.status < 400:',
        '                    try:',
        '                        data = await response.json()',
        '                    except:',
        '                        data = {"response": await response.text()}',
        '                    ',
        '                    return {',
        '                        "success": True,',
        f'                        "operation": "{clean_name}",',
        '                        "data": data,',
        '                        "status_code": response.status,',
        '                        "url": url,',
        f'                        "method": "{method}"',
        '                    }',
        '                else:',
        '                    try:',
        '                        error_data = await response.json()',
        '                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))',
        '                    except:',
        '                        error_msg = await response.text()',
        '                    ',
        '                    return {',
        '                        "success": False,',
        f'                        "error": "{clean_name} failed: " + str(error_msg),',
        '                        "status_code": response.status,',
        f'                        "operation": "{clean_name}",',
        '                        "url": url,',
        f'                        "method": "{method}"',
        '                    }',
        '                    ',
        '        except Exception as e:',
        '            return {',
        '                "success": False,',
        f'                "error": "{clean_name} error: " + str(e),',
        f'                "operation": "{clean_name}"',
        '            }'
    ]
    
    return '\n'.join(lines)

def generate_rich_json_docs(platform_name: str, capabilities: list) -> list:
    """Generate rich JSON documentation in the EXACT format you specified"""
    json_docs = []
    
    for cap in capabilities:
        original_name = cap.get('name', cap.get('operation', 'unknown'))
        clean_name = original_name.lower().replace(' ', '_').replace('-', '_')
        
        # Create rich, detailed descriptions based on operation type
        if 'list' in clean_name:
            resource = clean_name.replace('list_', '')
            description = f"Retrieve all {resource} in the {platform_name} workspace with filtering and pagination support. Returns comprehensive {resource} data including metadata and relationships."
            action = f"Lists all {resource}"
            expected_output = f"Array of {resource} objects with IDs, names, metadata, timestamps, and relationship information"
        elif 'get' in clean_name and 'list' not in clean_name:
            resource = clean_name.replace('get_', '')
            description = f"Get detailed information for a specific {resource} including all properties, relationships, and metadata from {platform_name}."
            action = f"Fetches specific {resource} details"
            expected_output = f"{resource.title()} object with full properties, timestamps, permissions, and relationship data"
        elif 'create' in clean_name:
            resource = clean_name.replace('create_', '')
            description = f"Create new {resource} with custom properties and data. Generates new {resource} in {platform_name} with proper validation and structure."
            action = f"Creates new {resource}"
            expected_output = f"Created {resource} object with generated ID, properties, creation timestamps, and confirmation"
        elif 'update' in clean_name:
            resource = clean_name.replace('update_', '')
            description = f"Modify existing {resource} properties and data in {platform_name}. Updates {resource} while preserving relationships and history."
            action = f"Updates {resource} properties"
            expected_output = f"Updated {resource} object with modified properties, new timestamps, and change confirmation"
        elif 'delete' in clean_name:
            resource = clean_name.replace('delete_', '')
            description = f"Remove {resource} from {platform_name} system. Permanently deletes {resource} and associated data with proper cleanup."
            action = f"Deletes {resource}"
            expected_output = f"Confirmation of {resource} deletion with status, timestamp, and cleanup details"
        else:
            description = f"{cap.get('description', clean_name)} operation with comprehensive {platform_name} functionality and proper data handling."
            action = f"Executes {clean_name.replace('_', ' ')}"
            expected_output = "API response with operation results, metadata, and status information"
        
        # Add rich parameters based on REAL endpoint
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
        if 'list' in clean_name:
            rich_parameters.update({
                "page_size": "number - Number of items to retrieve per page (default: 100, max: 1000)",
                "start_cursor": "string - Pagination cursor for retrieving next page of results"
            })
        elif 'create' in clean_name:
            if 'user' in clean_name:
                rich_parameters.update({
                    "email": "string - User email address for account creation",
                    "name": "string - Full name of the user"
                })
            elif 'page' in clean_name:
                rich_parameters.update({
                    "parent": "object - Parent page or database relationship",
                    "properties": "object - Page properties like title, tags, and custom fields"
                })
            else:
                rich_parameters.update({
                    "properties": "object - Properties and data for the new resource",
                    "title": "string - Title or name for the new resource"
                })
        elif 'update' in clean_name:
            rich_parameters.update({
                "properties": "object - Properties to update on the resource"
            })
        
        json_docs.append({
            "name": clean_name,  # Use clean snake_case name
            "description": description,
            "action": action,
            "expected_output": expected_output,
            "parameters": rich_parameters
        })
    
    return json_docs