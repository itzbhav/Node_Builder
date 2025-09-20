"""
Master Claude Generator
=======================
The ONE generator that produces high-quality integration code for ANY platform
using Claude's intelligence to extract and implement real API endpoints.
"""

import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from .claude_api_extractor import ClaudeAPIExtractor
from .complete_integration_builder import CompleteIntegrationBuilder


class MasterClaudeGenerator:
    """
    Master generator that uses Claude API to produce high-quality integration code
    for ANY platform, exactly like Claude web does.
    """

    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None

        if self.api_key:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=self.api_key)
                print("🤖 Claude API enabled - will generate high-quality code")
            except Exception as e:
                print(f"⚠️ Claude API setup failed: {e}")
                self.client = None
        else:
            print("⚠️ No Claude API key - using intelligent fallback")

        # Initialize the Claude API extractor
        self.api_extractor = ClaudeAPIExtractor()
        
        # Initialize the Complete Integration Builder (the NEW system)
        self.complete_builder = CompleteIntegrationBuilder()

    def is_claude_available(self) -> bool:
        """Check if Claude API is available"""
        return self.client is not None

    def generate_integration(self, platform_name: str, documentation_url: Optional[str] = None, 
                           selected_capabilities: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Generate integration code using the NEW Complete Integration Builder
        This uses the EXACT user template format they specified.
        """
        print(f"🚀 Generating {platform_name} integration...")
        
        # If selected_capabilities are provided, use the direct template method
        if selected_capabilities and len(selected_capabilities) > 0:
            print(f"📋 Using {len(selected_capabilities)} provided capabilities")
            return self._generate_exact_user_template(platform_name, selected_capabilities)
        
        # Otherwise, use the Complete Integration Builder for discovery
        print(f"🔍 Using Complete Integration Builder for capability discovery...")
        
        try:
            # Use the new Complete Integration Builder (async call needs to be handled)
            import asyncio
            
            # Check if we're already in an async context
            try:
                # Try to get the current event loop
                loop = asyncio.get_running_loop()
                # If we get here, we're in an async context, so we need to use run_coroutine_threadsafe
                import concurrent.futures
                import threading
                
                def run_in_thread():
                    # Create a new event loop for this thread
                    new_loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(new_loop)
                    try:
                        return new_loop.run_until_complete(
                            self.complete_builder.build_complete_integration(platform_name, documentation_url)
                        )
                    finally:
                        new_loop.close()
                
                # Run in a separate thread to avoid event loop conflicts
                with concurrent.futures.ThreadPoolExecutor() as executor:
                    future = executor.submit(run_in_thread)
                    result = future.result(timeout=120)  # 2 minute timeout
                    
            except RuntimeError:
                # No event loop running, we can use asyncio.run directly
                result = asyncio.run(
                    self.complete_builder.build_complete_integration(platform_name, documentation_url)
                )
            
            if result['success']:
                print(f"✅ NEW Complete Integration Builder succeeded!")
                return result
            else:
                print(f"❌ NEW Complete Integration Builder failed: {result.get('error')}")
                print(f"🔄 Falling back to original template method...")
                return self._generate_exact_user_template(platform_name, [])
                
        except Exception as e:
            print(f"❌ NEW Complete Integration Builder error: {str(e)}")
            print(f"🔄 Falling back to original template method...")
            return self._generate_exact_user_template(platform_name, [])

    def _generate_with_claude_template(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate code using Claude API with the exact template format
        """
        print(f"🤖 Generating {platform_name} integration using Claude AI with template...")

        # Get the template
        template = self._get_integration_template()

        # Prepare the prompt
        prompt = f"""Generate integration code for {platform_name} using this EXACT template format:

{template}

Platform Information:
- Platform Name: {platform_name}
- Base URL: {self._get_base_url(platform_name)}
- Available Endpoints: {json.dumps(capabilities, indent=2)}

Instructions:
1. Replace ALL template variables like {{PLATFORM_NAME}}, {{PLATFORM_CLASS}}, etc.
2. Generate the {{OPERATIONS_LIST}} from the provided endpoints
3. Create the {{OPERATION_DISPATCHER}} with if/elif statements for each operation
4. Generate {{INDIVIDUAL_OPERATION_METHODS}} - one async method for each operation
5. Add {{PLATFORM_HEADERS}} specific to {platform_name} (e.g., Notion-Version for Notion)
6. Include {{PLATFORM_SPECIFIC_FIELDS}} if needed (e.g., database_id for Notion)

Generate the COMPLETE working Python code following this template EXACTLY. Return ONLY the Python code, no explanations."""

        try:
            # Call Claude API
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=8000,
                messages=[{"role": "user", "content": prompt}]
            )

            generated_code = response.content[0].text

            # Extract Python code if wrapped in markdown
            if "```python" in generated_code:
                code = generated_code.split("```python")[1].split("```")[0]
            elif "```" in generated_code:
                code = generated_code.split("```")[1].split("```")[0]
            else:
                code = generated_code

            # Package the response
            import os
            output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
            os.makedirs(output_dir, exist_ok=True)

            return {
                'success': True,
                'platform': platform_name,
                'class_name': f"{platform_name.title()}IntegrationNode",
                'total_capabilities': len(capabilities),
                'capabilities': capabilities,  # Include the actual capabilities list
                'files': {
                    f'{platform_name.lower()}_integration.py': code,
                    'requirements.txt': self._generate_requirements(),
                    'README.md': self._generate_readme(platform_name, capabilities),
                    'test_integration.py': self._generate_test_code(platform_name),
                    'config.example.json': self._generate_config_example(platform_name)
                },
                'output_path': output_dir,
                'generated_at': datetime.now().isoformat(),
                'generation_method': 'claude_template',
                'message': f'🎉 Successfully generated {platform_name} integration using Claude AI'
            }

        except Exception as e:
            print(f"❌ Claude API generation failed: {e}")
            raise e

    def _get_integration_template(self) -> str:
        """Return the exact integration template format"""
        return '''"""
{PLATFORM_NAME} Integration Node
=======================
{PLATFORM_NAME} integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class {PLATFORM_CLASS}IntegrationNode(BaseNode):
    \"\"\"{PLATFORM_NAME} integration node\"\"\"

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="{PLATFORM_ID}_integration",
          name="{PLATFORM_NAME} Integration",
          category=NodeCategory.INTEGRATION,
          description="Interact with {PLATFORM_NAME} APIs",
          icon="{ICON}",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the {PLATFORM_NAME} operation"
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
                  description="{PLATFORM_NAME} API response"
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
                      "api_token": {{
                          "type": "string",
                          "title": "{PLATFORM_NAME} API Token",
                          "description": "Your {PLATFORM_NAME} API token",
                          "format": "password"
                      }},
                      "operation": {{
                          "type": "string",
                          "enum": {OPERATIONS_LIST},
                          "default": "{FIRST_OPERATION}",
                          "title": "Operation",
                          "description": "The {PLATFORM_NAME} API operation to perform"
                      }},
                      {PLATFORM_SPECIFIC_FIELDS}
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
                  "required": ["api_token", "operation"],
                  "additionalProperties": False
              }},
              examples=[
                  {{
                      "name": "Example {FIRST_OPERATION}",
                      "description": "Example {PLATFORM_NAME} operation",
                      "config": {{
                          "operation": "{FIRST_OPERATION}"
                      }}
                  }}
              ],
              defaults={{
                  "operation": "{FIRST_OPERATION}",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }}
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
      \"\"\"Execute {PLATFORM_NAME} API operation\"\"\"
      import asyncio
      import aiohttp
      from datetime import datetime

      try:
          # Get inputs
          inputs = context.get('inputs', {{}})
          query_data = inputs.get('query_data', {{}})

          # Get configuration
          api_token = self.config.get('api_token', '')
          operation = self.config.get('operation', '{FIRST_OPERATION}')
          retry_attempts = self.config.get('retry_attempts', 3)
          timeout_seconds = self.config.get('timeout_seconds', 30)

          if not api_token:
              return {{
                  'success': False,
                  'error': '{PLATFORM_NAME} API token is required',
                  'operation': operation
              }}

          # Setup headers
          headers = {{
              'Authorization': f'Bearer {api_token}',
              'Content-Type': 'application/json',
              {PLATFORM_HEADERS}
          }}

          # Execute operation with retries
          for attempt in range(retry_attempts + 1):
              try:
                  async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                      result = await self._execute_operation(session, headers, operation, query_data)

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
              'error': f'{PLATFORM_NAME} integration failed: {{str(e)}}',
              'operation': operation if 'operation' in locals() else 'unknown'
          }}

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
      \"\"\"Execute specific {PLATFORM_NAME} operation\"\"\"
      base_url = '{BASE_URL}'

      {OPERATION_DISPATCHER}

      else:
          return {{
              'success': False,
              'error': f'Unsupported operation: {{operation}}',
              'operation': operation
          }}

    def generate_code(self, language: str = "python") -> str:
      \"\"\"Generate code for this node\"\"\"
      operation = self.config.get('operation', '{FIRST_OPERATION}')
      return f\'\'\'
# {PLATFORM_NAME} Integration - {{operation}}
import aiohttp

api_token = "{{self.config.get('api_token', 'YOUR_API_TOKEN')}}"
headers = {{
    'Authorization': f'Bearer {{{{api_token}}}}',
    'Content-Type': 'application/json'
}}

# Execute {{operation}} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {{operation}}
    pass
\'\'\'

{INDIVIDUAL_OPERATION_METHODS}'''

    def _generate_intelligent_fallback(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate code without Claude API (fallback)
        """
        print(f"⚠️ Generating {platform_name} integration using intelligent fallback...")

        # Use provided capabilities first, fallback to known endpoints
        if not capabilities or len(capabilities) == 0:
            print(f"⚠️ No capabilities provided, using known endpoints for {platform_name}")
            known_endpoints = self._get_known_endpoints(platform_name)
            capabilities = known_endpoints or []
        else:
            print(f"✅ Using {len(capabilities)} provided capabilities for fallback")

        # Generate template-based code in exact AgentBuilder format
        code = self._generate_agentbuilder_format(platform_name, capabilities)

        import os
        output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
        os.makedirs(output_dir, exist_ok=True)

        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_capabilities': len(capabilities),
            'capabilities': capabilities,  # Include the actual capabilities list
            'files': {
                f'{platform_name.lower()}_integration.py': code,
                'requirements.txt': self._generate_requirements(),
                'README.md': self._generate_readme(platform_name, capabilities),
                'test_integration.py': self._generate_test_code(platform_name),
                'config.example.json': self._generate_config_example(platform_name)
            },
            'output_path': output_dir,
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'intelligent_fallback',
            'message': f'Generated {platform_name} integration using intelligent fallback'
        }

    def _create_clean_operation_name(self, endpoint: str, method: str) -> str:
        """Create a clean operation name from endpoint"""
        # Remove leading slash and API prefixes
        path = endpoint.strip('/').replace('api/', '').replace('v1/', '').replace('v2/', '')

        # Handle Slack-style endpoints
        if '.' in path:
            parts = path.split('.')
            if len(parts) == 2:
                resource, action = parts
                # Map common actions
                action_map = {
                    'postMessage': 'send_message',
                    'list': f'list_{resource}s',
                    'create': f'create_{resource}',
                    'update': f'update_{resource}',
                    'delete': f'delete_{resource}',
                    'info': f'get_{resource}_info'
                }
                return action_map.get(action, f"{resource}_{action}")

        # Handle RESTful paths
        parts = path.split('/')
        clean_parts = [p for p in parts if not p.startswith('{') and p]
        if clean_parts:
            resource = clean_parts[-1]
            method_map = {
                'GET': f'get_{resource}' if '{' in endpoint else f'list_{resource}',
                'POST': f'create_{resource}',
                'PUT': f'update_{resource}',
                'PATCH': f'update_{resource}',
                'DELETE': f'delete_{resource}'
            }
            return method_map.get(method.upper(), f'{method.lower()}_{resource}')

        return path.replace('/', '_').replace('.', '_')

    def _get_known_endpoints(self, platform_name: str) -> List[Dict[str, Any]]:
        """
        Return known good endpoints for common platforms
        """
        known_endpoints = {
            'slack': [
                {'name': 'send_message', 'path': '/api/chat.postMessage', 'method': 'POST', 'description': 'Send a message'},
                {'name': 'list_conversations', 'path': '/api/conversations.list', 'method': 'GET', 'description': 'List conversations'},
                {'name': 'list_users', 'path': '/api/users.list', 'method': 'GET', 'description': 'List users'},
                {'name': 'upload_file', 'path': '/api/files.upload', 'method': 'POST', 'description': 'Upload a file'},
            ],
            'notion': [
                {'name': 'create_page', 'path': '/v1/pages', 'method': 'POST', 'description': 'Create a page'},
                {'name': 'query_database', 'path': '/v1/databases/{database_id}/query', 'method': 'POST', 'description': 'Query database'},
                {'name': 'get_page', 'path': '/v1/pages/{page_id}', 'method': 'GET', 'description': 'Get page'},
                {'name': 'update_page', 'path': '/v1/pages/{page_id}', 'method': 'PATCH', 'description': 'Update page'},
            ]
        }

        return known_endpoints.get(platform_name.lower(), [])

    def _get_base_url(self, platform_name: str) -> str:
        """Get base URL for platform"""
        urls = {
            'slack': 'https://slack.com/api',
            'notion': 'https://api.notion.com',
            'github': 'https://api.github.com',
            'gmail': 'https://gmail.googleapis.com',
            'calendar': 'https://www.googleapis.com',
            'drive': 'https://www.googleapis.com',
            'sheets': 'https://sheets.googleapis.com',
            'stripe': 'https://api.stripe.com',
            'twilio': 'https://api.twilio.com',
            'discord': 'https://discord.com/api',
            'twitter': 'https://api.twitter.com',
            'dropbox': 'https://api.dropboxapi.com',
            'trello': 'https://api.trello.com'
        }

        platform_lower = platform_name.lower()
        for key, url in urls.items():
            if key in platform_lower:
                return url

        return f'https://api.{platform_lower}.com'

    def _get_platform_headers(self, platform_name: str) -> str:
        """Get platform-specific headers"""
        platform_lower = platform_name.lower()

        if platform_lower == "notion":
            return ',\n                \'Notion-Version\': \'2022-06-28\''
        elif platform_lower == "github":
            return ',\n                \'Accept\': \'application/vnd.github.v3+json\''
        elif platform_lower == "slack":
            return ''
        else:
            return ''

    def _generate_agentbuilder_format(self, platform_name: str, endpoints: List[Dict[str, Any]]) -> str:
        """Generate code in the EXACT AgentBuilder format"""

        # Create clean operation names from endpoints
        operations = []
        operation_map = {}

        for ep in endpoints[:30]:
            # Get the endpoint path
            path = ep.get('path', ep.get('endpoint', '/api'))
            method = ep.get('method', 'POST')
            desc = ep.get('description', 'API operation')

            # Create clean operation name
            name = self._create_clean_operation_name(path, method)
            operations.append(name)
            operation_map[name] = (method, path)

        # Ensure we have at least one operation
        if not operations:
            operations = ["default_operation"]
            operation_map = {"default_operation": ("POST", "/api/default")}

        # Create operations list
        operations_list = json.dumps(operations, indent=20)

        # Create operation_map entries
        operation_map_entries = []
        for op_name, (method, endpoint) in list(operation_map.items())[:20]:
            entry = f'                "{op_name}": ("{method}", "{endpoint}"),'
            operation_map_entries.append(entry)
        operation_map_str = "\n".join(operation_map_entries) if operation_map_entries else '                "default_operation": ("POST", "/api/default")'

        # Get platform-specific base URL
        base_url = self._get_base_url(platform_name)

        # Create operation routing for _execute_operation method
        operation_routing = []
        for op_name in operations[:10]:
            operation_routing.append(f'        if operation == "{op_name}":')
            operation_routing.append(f'            return await self._{op_name}(session, headers, base_url, query_data)')

        operation_routing_str = "\n".join(operation_routing) if operation_routing else '        # No specific operation handlers'

        # Generate helper methods for specific operations
        helper_methods = self._generate_operation_methods(operations[:10], platform_name, operation_map)

        # Platform-specific headers
        platform_headers = self._get_platform_headers(platform_name)

        # Define all variables needed for the template
        platform_lower = platform_name.lower()
        platform_title = platform_name.title()
        class_name = f"{platform_title}IntegrationNode"
        platform_id = f"{platform_lower}_integration"
        default_operation = operations[0] if operations else "default_operation"

        # Build the complete code
        code = f'''"""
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
            id="{platform_id}",
            name="{platform_name} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {platform_name} APIs",
            icon="🔗",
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
                        "api_token": {{
                            "type": "string",
                            "title": "{platform_name} API Token",
                            "description": "Your {platform_name} API token",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": {operations_list},
                            "default": "{default_operation}",
                            "title": "Operation",
                            "description": "The {platform_name} operation to perform"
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
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                }},
                examples=[
                    {{
                        "name": "Example {default_operation}",
                        "description": "Example {platform_name} operation",
                        "config": {{
                            "operation": "{default_operation}"
                        }}
                    }}
                ],
                defaults={{
                    "operation": "{default_operation}",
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
              
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '{default_operation}')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
              
            if not api_token:
                return {{
                    'success': False,
                    'error': '{platform_name} API token is required',
                    'operation': operation
                }}
              
            # Setup headers
            headers = {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'{platform_headers}
            }}
              
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)
                          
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
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific {platform_name} operation"""
        base_url = '{base_url}'
        
{operation_routing_str}
        
        # Fallback to operation map
        operation_map = {{
{operation_map_str}
        }}
        
        if operation in operation_map:
            method, endpoint = operation_map[operation]
            
            # Handle path parameters
            endpoint_with_params = endpoint
            params = query_data.copy() if query_data else {{}}
            
            # Replace path parameters
            import re
            path_params = re.findall(r'\\{{(\\w+)\\}}', endpoint)
            for param in path_params:
                if param in params:
                    endpoint_with_params = endpoint_with_params.replace(f'{{{param}}}', str(params.pop(param)))
            
            url = f'{base_url}{endpoint_with_params}'
            
            async with session.request(
                method=method,
                url=url,
                headers=headers,
                json=params if method in ["POST", "PATCH", "PUT"] else None,
                params=params if method == "GET" else None
            ) as response:
                if response.status < 400:
                    data = await response.json()
                    return {{
                        'success': True,
                        'operation': operation,
                        'data': data
                    }}
                else:
                    error_text = await response.text()
                    return {{
                        'success': False,
                        'error': f'Operation failed: {{error_text}}',
                        'status_code': response.status
                    }}
        
        return {{
            'success': False,
            'error': f'Unsupported operation: {{operation}}',
            'operation': operation
        }}
    
    def generate_code(self, language: str = "python") -> str:
        \"\"\"Generate code for this node\"\"\"
        operation = self.config.get('operation', '{default_operation}')
        return f\"\"\"
# {platform_name} Integration - {{{{operation}}}}
import aiohttp

api_token = "{{{{self.config.get('api_token', 'YOUR_API_TOKEN')}}}}"
headers = {{{{
    'Authorization': f'Bearer {{{{{{{{api_token}}}}}}}}',
    'Content-Type': 'application/json'
}}}}

# Execute {{{{operation}}}} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {{{{operation}}}}
    pass
\"\"\"

{helper_methods}'''

        return code

    def _generate_enhanced_template(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate enhanced template with proper error handling and structure
        """
        print(f"🔧 Generating enhanced template for {platform_name}...")
        
        # Process capabilities
        operations = []
        operation_details = {}
        
        for cap in capabilities[:30]:
            op_name = cap.get('name', cap.get('operation', 'unknown')).lower().replace(' ', '_')
            operations.append(op_name)
            operation_details[op_name] = {
                'method': cap.get('method', 'GET'),
                'endpoint': cap.get('endpoint', cap.get('path', '/api')),
                'description': cap.get('description', f'{platform_name} operation')
            }
        
        # Ensure we have at least one operation
        if not operations:
            operations = ['default_operation']
            operation_details = {'default_operation': {'method': 'GET', 'endpoint': '/api', 'description': 'Default operation'}}
        
        # Generate the enhanced code
        enhanced_code = self._build_enhanced_integration_code(platform_name, operations, operation_details)
        
        # Package the response
        import os
        output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
        os.makedirs(output_dir, exist_ok=True)
        
        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_capabilities': len(capabilities),
            'files': {
                f'{platform_name.lower()}_integration.py': enhanced_code,
                'requirements.txt': self._generate_requirements(),
                'README.md': self._generate_readme(platform_name, capabilities),
                'test_integration.py': self._generate_test_code(platform_name),
                'config.example.json': self._generate_config_example(platform_name)
            },
            'output_path': output_dir,
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'enhanced_template',
            'message': f'🎉 Generated enhanced {platform_name} integration with robust error handling'
        }

    def _build_enhanced_integration_code(self, platform_name: str, operations: List[str], operation_details: Dict) -> str:
        """Build the enhanced integration code with proper error handling"""
        
        # Generate operation enum
        operations_list = json.dumps(operations, indent=20)
        
        # Generate operation methods
        operation_methods = []
        operation_dispatcher = []
        
        for op_name in operations:
            details = operation_details[op_name]
            method = details['method']
            endpoint = details['endpoint']
            
            # Add to dispatcher
            operation_dispatcher.append(f'        if operation == "{op_name}":')
            operation_dispatcher.append(f'            return await self._{op_name}(session, headers, base_url, query_data)')
            
            # Generate enhanced method
            enhanced_method = f'''    async def _{op_name}(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute {op_name} operation - {details['description']}"""
        import asyncio
        import aiohttp
        import re
        
        try:
            params = query_data.copy() if query_data else {{}}
            endpoint = '{endpoint}'
            
            # Handle path parameters
            path_params = re.findall(r'\\{{(\\w+)\\}}', endpoint)
            for param_key in path_params:
                if param_key in params:
                    param_value = params.pop(param_key)
                    endpoint = endpoint.replace(f'{{{{{{{{param_key}}}}}}}}', str(param_value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{param_key}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_params': path_params
                    }}
            
            url = f'{base_url}{endpoint}'
            
            # Make request with appropriate method
            request_kwargs = {{
                'method': '{method}',
                'url': url,
                'headers': headers
            }}
            
            if '{method}' in ['POST', 'PATCH', 'PUT'] and params:
                request_kwargs['json'] = params
            elif '{method}' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.request(**request_kwargs) as response:
                # Handle response
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{op_name}',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': '{method}',
                            'execution_time': datetime.now().isoformat()
                        }}
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {{
                            'success': True,
                            'operation': '{op_name}',
                            'data': {{'response': text}},
                            'status_code': response.status,
                            'url': url,
                            'method': '{method}',
                            'execution_time': datetime.now().isoformat()
                        }}
                else:
                    # Handle error responses
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {{
                        'success': False,
                        'error': f'{op_name} failed: {{error_message}}',
                        'status_code': response.status,
                        'url': url,
                        'method': '{method}',
                        'operation': '{op_name}',
                        'execution_time': datetime.now().isoformat()
                    }}
                    
        except asyncio.TimeoutError:
            return {{
                'success': False,
                'error': f'{op_name} request timed out',
                'operation': '{op_name}',
                'url': url if 'url' in locals() else 'unknown',
                'method': '{method}',
                'execution_time': datetime.now().isoformat()
            }}
        except aiohttp.ClientError as e:
            return {{
                'success': False,
                'error': f'{op_name} client error: {{str(e)}}',
                'operation': '{op_name}',
                'url': url if 'url' in locals() else 'unknown',
                'method': '{method}',
                'execution_time': datetime.now().isoformat()
            }}
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} unexpected error: {{str(e)}}',
                'operation': '{op_name}',
                'url': url if 'url' in locals() else 'unknown',
                'method': '{method}',
                'execution_time': datetime.now().isoformat()
            }}'''
            
            operation_methods.append(enhanced_method)
        
        # Build the complete enhanced code
        operations_dispatcher_str = '\\n'.join(operation_dispatcher)
        operations_methods_str = '\\n\\n'.join(operation_methods)
        base_url = self._get_base_url(platform_name)
        platform_headers = self._get_platform_headers(platform_name)
        
        enhanced_code = f'''"""
{platform_name} Integration Node
=======================
{platform_name} integration for AgentBuilder - Enhanced Version
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class {platform_name.title()}IntegrationNode(BaseNode):
    """{platform_name} integration node with enhanced error handling"""

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_name.lower()}_integration",
            name="{platform_name} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {platform_name} APIs with comprehensive error handling",
            icon="🔗",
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
                    description="Additional query parameters and data"
                )
            ],
            outputs=[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="{platform_name} API response with detailed information"
                ),
                NodePort(
                    id="error",
                    name="Error",
                    type="object",
                    description="Comprehensive error information if operation fails"
                )
            ],
            config=NodeConfig(
                schema={{
                    "type": "object",
                    "properties": {{
                        "api_token": {{
                            "type": "string",
                            "title": "{platform_name} API Token",
                            "description": "Your {platform_name} API token",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": {operations_list},
                            "default": "{operations[0]}",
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
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                }},
                examples=[
                    {{
                        "name": "Example {operations[0]}",
                        "description": "Example {platform_name} operation",
                        "config": {{
                            "operation": "{operations[0]}"
                        }}
                    }}
                ],
                defaults={{
                    "operation": "{operations[0]}",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }}
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute {platform_name} API operation with enhanced error handling"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})

            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '{operations[0]}')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            if not api_token:
                return {{
                    'success': False,
                    'error': '{platform_name} API token is required',
                    'operation': operation,
                    'execution_time': datetime.now().isoformat()
                }}

            # Setup headers with platform-specific requirements
            headers = {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'{platform_headers}
            }}

            # Execute operation with exponential backoff retry
            for attempt in range(retry_attempts + 1):
                try:
                    timeout_config = aiohttp.ClientTimeout(total=timeout_seconds)
                    async with aiohttp.ClientSession(timeout=timeout_config) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)

                        if result.get('success', False):
                            return {{
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat(),
                                'attempt': attempt + 1,
                                'total_attempts': retry_attempts + 1
                            }}
                        else:
                            # If it's a client error (4xx), don't retry
                            if result.get('status_code', 0) >= 400 and result.get('status_code', 0) < 500:
                                return {{
                                    'error': result,
                                    'status': 'error',
                                    'execution_time': datetime.now().isoformat(),
                                    'attempt': attempt + 1,
                                    'no_retry_reason': 'Client error (4xx status code)'
                                }}
                            
                            # For server errors (5xx) or other issues, continue retrying
                            if attempt < retry_attempts:
                                wait_time = 2 ** attempt
                                await asyncio.sleep(wait_time)
                                continue
                            else:
                                return {{
                                    'error': result,
                                    'status': 'error',
                                    'execution_time': datetime.now().isoformat(),
                                    'attempt': attempt + 1,
                                    'total_attempts': retry_attempts + 1,
                                    'retry_exhausted': True
                                }}

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        wait_time = 2 ** attempt
                        await asyncio.sleep(wait_time)
                        continue
                    return {{
                        'success': False,
                        'error': f'Request timeout after {{timeout_seconds}} seconds',
                        'operation': operation,
                        'execution_time': datetime.now().isoformat(),
                        'total_attempts': retry_attempts + 1,
                        'timeout_seconds': timeout_seconds
                    }}
                except Exception as e:
                    if attempt < retry_attempts:
                        wait_time = 2 ** attempt
                        await asyncio.sleep(wait_time)
                        continue
                    return {{
                        'success': False,
                        'error': f'Operation failed after {{retry_attempts + 1}} attempts: {{str(e)}}',
                        'operation': operation,
                        'execution_time': datetime.now().isoformat(),
                        'total_attempts': retry_attempts + 1
                    }}

        except Exception as e:
            return {{
                'success': False,
                'error': f'{platform_name} integration failed: {{str(e)}}',
                'operation': operation if 'operation' in locals() else 'unknown',
                'execution_time': datetime.now().isoformat()
            }}

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific {platform_name} operation with comprehensive error handling"""
        base_url = '{base_url}'

{operations_dispatcher_str}
        else:
            return {{
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation,
                'supported_operations': {json.dumps(operations)},
                'execution_time': datetime.now().isoformat()
            }}

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node"""
        operation = self.config.get('operation', '{operations[0]}')
        return f"""
# {platform_name} Integration - {{operation}}
import aiohttp
import asyncio
from datetime import datetime

api_token = "{{self.config.get('api_token', 'YOUR_API_TOKEN')}}"
headers = {{
    'Authorization': f'Bearer {{{{api_token}}}}',
    'Content-Type': 'application/json'{platform_headers}
}}

async def execute_{operations[0]}():
    async with aiohttp.ClientSession() as session:
        # Enhanced implementation for {{operation}}
        try:
            # Your {platform_name} API call here
            async with session.request(
                method='GET',
                url='{base_url}/api/endpoint',
                headers=headers
            ) as response:
                if response.status < 400:
                    return await response.json()
                else:
                    raise Exception(f'API error: {{response.status}}')
        except Exception as e:
            print(f'Error: {{e}}')
            return None

# Execute the operation
result = asyncio.run(execute_{operations[0]}())
print(result)
"""

{operations_methods_str}'''
        
        return enhanced_code

    def _generate_exact_user_template(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate code using the EXACT template format the user provided"""
        print(f"🎯 Generating EXACT user template for {platform_name}...")
        
        # Generate the exact code the user wants
        exact_code = self._build_exact_user_code(platform_name, capabilities)
        
        # Package the response
        import os
        output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
        os.makedirs(output_dir, exist_ok=True)
        
        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_capabilities': len(capabilities),
            'capabilities': capabilities,  # Include the actual capabilities list
            'files': {
                f'{platform_name.lower()}_integration.py': exact_code,
                'requirements.txt': self._generate_requirements(),
                'README.md': self._generate_readme(platform_name, capabilities),
                'test_integration.py': self._generate_test_code(platform_name),
                'config.example.json': self._generate_config_example(platform_name)
            },
            'output_path': output_dir,
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'exact_user_template',
            'message': f'🎉 Generated {platform_name} integration using EXACT user template'
        }

    def _generate_operation_method(self, op_name: str, endpoint: str, method: str) -> str:
        """Generate a single operation method with proper error handling"""
        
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
                    endpoint = endpoint.replace(f'{{{{{{{{param}}}}}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{{{param}}}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_parameters': path_params
                    }}
            
            url = f'{{{{base_url}}}}{{{{endpoint}}}}'
            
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
                        'error': f'{op_name} failed: {{{{error_msg}}}}',
                        'status_code': response.status,
                        'operation': '{op_name}',
                        'url': url,
                        'method': '{method.upper()}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} error: {{{{str(e)}}}}',
                'operation': '{op_name}'
            }}'''
        
        return method_template
    
    def _build_exact_user_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Build the EXACT code format the user specified"""
        
        # Extract operations from capabilities or use defaults
        if capabilities and len(capabilities) > 0:
            operations = []
            for cap in capabilities:
                op_name = cap.get('name', cap.get('operation', 'default_operation'))
                # Convert to snake_case
                op_name = op_name.lower().replace(' ', '_').replace('-', '_')
                operations.append(op_name)
        else:
            # Use Notion operations as default fallback
            operations = ["list_databases", "create_database", "retrieve_database", 
                         "query_database", "update_database", "create_page",
                         "retrieve_page", "update_page", "retrieve_page_property",
                         "create_block", "retrieve_block", "update_block",
                         "delete_block", "list_block_children", "append_block_children",
                         "list_users", "retrieve_user", "search", "create_comment",
                         "list_comments"]
        
        # Platform-specific configurations
        platform_configs = {
            'notion': {
                'base_url': 'https://api.notion.com',
                'headers': "'Notion-Version': '2022-06-28'",
                'icon': 'notion',
                'extra_fields': '''
                      "database_id": {
                          "type": "string",
                          "title": "Database ID",
                          "description": "ID of the Notion database to interact with"
                      },
                      "page_id": {
                          "type": "string", 
                          "title": "Page ID",
                          "description": "ID of the Notion page to interact with"
                      },
                      "block_id": {
                          "type": "string",
                          "title": "Block ID", 
                          "description": "ID of the Notion block to interact with"
                      },'''
            }
        }
        
        config = platform_configs.get(platform_name.lower(), {
            'base_url': f'https://api.{platform_name.lower()}.com',
            'headers': '',
            'icon': platform_name.lower(),
            'extra_fields': ''
        })
        
        # Build operations enum
        ops_enum = json.dumps(operations, indent=36).replace('\n', '\n                                 ')
        
        # Build operation dispatcher dynamically based on operations list
        dispatcher_lines = []
        for i, op in enumerate(operations):
            if i == 0:
                dispatcher_lines.append(f"        if operation == '{op}':")
            else:
                dispatcher_lines.append(f"        elif operation == '{op}':")
            dispatcher_lines.append(f"            return await self._{op}(session, headers, base_url, query_data)")
        dispatcher = '\n'.join(dispatcher_lines)
        
        # Build individual operation methods with PROPER error handling structure
        operations_methods = []
        for i, op in enumerate(operations):
            # Get capability info if available
            cap_info = capabilities[i] if i < len(capabilities) else {}
            endpoint = cap_info.get('endpoint', f'/v1/{op}')
            method = cap_info.get('method', 'GET').lower()
            
            # Generate method with full error handling
            method_code = self._generate_operation_method(op, endpoint, method)
            operations_methods.append(method_code)
        
        operations_methods_str = '\n\n'.join(operations_methods)
        
        # Generate the EXACT code format
        exact_code = f'''"""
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

class {platform_name}IntegrationNode(BaseNode):
    """{platform_name} integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="{platform_name.lower()}_integration",
          name="{platform_name} Integration", 
          category=NodeCategory.INTEGRATION,
          description="Interact with {platform_name} APIs",
          icon="{config['icon']}",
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
                      "api_token": {{
                          "type": "string",
                          "title": "{platform_name} API Token",
                          "description": "Your {platform_name} API token",
                          "format": "password"
                      }},
                      "operation": {{
                          "type": "string",
                          "enum": {ops_enum},
                          "default": "{operations[0]}",
                          "title": "Operation",
                          "description": "The {platform_name} API operation to perform"
                      }},{config['extra_fields']}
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
                  "required": ["api_token", "operation"],
                  "additionalProperties": False
              }},
              examples=[
                  {{
                      "name": "Example {operations[0]}",
                      "description": "Example {platform_name} operation",
                      "config": {{
                          "operation": "{operations[0]}"
                      }}
                  }}
              ],
              defaults={{
                  "operation": "{operations[0]}",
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

            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '{operations[0]}')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            if not api_token:
                return {{
                    'success': False,
                    'error': '{platform_name} API token is required',
                    'operation': operation
                }}

            # Setup headers
            headers = {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'{', ' + config['headers'] if config['headers'] else ''}
            }}

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)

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

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific {platform_name} operation"""
        base_url = '{config['base_url']}'

{dispatcher}
        else:
            return {{
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation
            }}

    def generate_code(self, language: str = "python") -> str:
        \"\"\"Generate code for this node\"\"\"
        operation = self.config.get('operation', '{operations[0]}')
        return f\'\'\'
# {platform_name} Integration - {{operation}}
import aiohttp

api_token = "{{self.config.get('api_token', 'YOUR_API_TOKEN')}}"
headers = {{{{
    'Authorization': f'Bearer {{{{api_token}}}}',
    'Content-Type': 'application/json'{', ' + config['headers'] if config['headers'] else ''}
}}}}

# Execute {{operation}} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {{operation}}
    pass
\'\'\'

{operations_methods_str}'''

        return exact_code

    def _generate_operation_methods(self, operations: List[str], platform_name: str, operation_map: Dict) -> str:
        """Generate helper methods for specific operations"""
        methods = []

        for op in operations[:10]:
            if op in operation_map:
                method, endpoint = operation_map[op]

                # Determine if endpoint has path parameters
                has_params = '{' in endpoint
                
                method_code = f'''    async def _{op}(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute {op} operation"""
        params = query_data.copy() if query_data else {{}}
        
        # Build URL
        endpoint = '{endpoint}'
        '''
                
                if has_params:
                    method_code += f'''
        # Handle path parameters
        import re
        path_params = re.findall(r'\\{{(\\w+)\\}}', endpoint)
        for param_key in path_params:
            if param_key in params:
                param_value = params.pop(param_key)
                endpoint = endpoint.replace(f'{{{param_key}}}', str(param_value))
        '''
                
                method_code += f'''
        url = f'{base_url}{endpoint}'
        
        try:
            async with session.request(
                method='{method}',
                url=url,
                headers=headers,
                json=params if '{method}' in ["POST", "PATCH", "PUT"] else None,
                params=params if '{method}' == "GET" else None
            ) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{op}',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': '{method}'
                        }}
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {{
                            'success': True,
                            'operation': '{op}',
                            'data': {{'response': text}},
                            'status_code': response.status,
                            'url': url,
                            'method': '{method}'
                        }}
                else:
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {{
                        'success': False,
                        'error': f'{op} failed: {error_message}',
                        'status_code': response.status,
                        'url': url,
                        'method': '{method}',
                        'operation': '{op}'
                    }}
        except asyncio.TimeoutError:
            return {{
                'success': False,
                'error': f'{op} request timed out',
                'operation': '{op}',
                'url': url,
                'method': '{method}'
            }}
        except aiohttp.ClientError as e:
            return {{
                'success': False,
                'error': f'{op} client error: {{str(e)}}',
                'operation': '{op}',
                'url': url,
                'method': '{method}'
            }}
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op} unexpected error: {{str(e)}}',
                'operation': '{op}',
                'url': url,
                'method': '{method}'
            }}'''
                methods.append(method_code)

        return '\n\n'.join(methods)

    def _generate_requirements(self) -> str:
        """Generate requirements.txt content"""
        return """aiohttp>=3.8.0
requests>=2.28.0
python-dotenv>=0.19.0
pydantic>=1.9.0"""

    def _generate_readme(self, platform_name: str, endpoints: List[Dict[str, Any]]) -> str:
        """Generate README with endpoint documentation"""

        platform_lower = platform_name.lower()
        class_name = f"{platform_name.title()}IntegrationNode"

        endpoints_doc = ""
        if endpoints:
            endpoints_doc = "\n## Available Operations\n\n"
            for ep in endpoints[:10]:
                name = ep.get('name', 'operation')
                desc = ep.get('description', 'API operation')
                endpoints_doc += f"- **{name}**: {desc}\n"

        return f"""# {platform_name} Integration

This integration provides access to the {platform_name} API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from {platform_lower}_integration import {class_name}
   
   node = {class_name}('node_id', {{'api_token': 'your_token'}})
   result = await node.execute(context)
   ```
{endpoints_doc}
## Authentication

This integration uses API token authentication. Set your API key in the configuration.
"""

    def _generate_test_code(self, platform_name: str) -> str:
        """Generate test code"""
        platform_lower = platform_name.lower()
        class_name = f"{platform_name.title()}IntegrationNode"
        platform_id = f"{platform_lower}_integration"

        return f"""import pytest
import asyncio
from {platform_lower}_integration import {class_name}

@pytest.fixture
def integration_node():
    return {class_name}('test_node', {{'api_token': 'test_token'}})

@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    definition = integration_node.get_definition()
    assert definition.id == "{platform_id}"

@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "{platform_id}"
    assert definition.name == "{platform_name} Integration"
    assert len(definition.inputs) > 0
    assert len(definition.outputs) > 0

if __name__ == "__main__":
    node = {class_name}('test', {{'api_token': 'test'}})
    print(f"Node initialized successfully")
    definition = node.get_definition()
    print(f"Node ID: {{definition.id}}")
    print(f"Operations: {{definition.config.schema['properties']['operation']['enum']}}")
"""

    def _generate_config_example(self, platform_name: str) -> str:
        """Generate example configuration"""
        platform_lower = platform_name.lower()
        return json.dumps({
            "api_token": f"your_{platform_lower}_api_token_here",
            "environment": "production",
            "timeout": 30,
            "retry_attempts": 3
        }, indent=2)
