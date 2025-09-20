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
try:
    from .claude_api_extractor import ClaudeAPIExtractor
    from .complete_integration_builder import CompleteIntegrationBuilder
    from .api_documentation_parser import APIDocumentationParser
except ImportError:
    # For standalone testing
    from claude_api_extractor import ClaudeAPIExtractor
    from complete_integration_builder import CompleteIntegrationBuilder
    from api_documentation_parser import APIDocumentationParser
import re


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

        # Initialize the Claude API extractor and documentation parser
        self.api_extractor = ClaudeAPIExtractor()
        self.api_parser = APIDocumentationParser()
        
        # Initialize improved Claude extractor for comprehensive endpoint discovery
        try:
            from .improved_claude_extractor import ImprovedClaudeExtractor
            self.improved_extractor = ImprovedClaudeExtractor()
            print("✅ Improved endpoint extraction enabled")
        except ImportError:
            from improved_claude_extractor import ImprovedClaudeExtractor
            self.improved_extractor = ImprovedClaudeExtractor()
            print("✅ Improved endpoint extraction enabled")
        
        # Initialize the Complete Integration Builder (the NEW system)
        self.complete_builder = CompleteIntegrationBuilder()
        
        # Initialize auto-validation and auth detection systems
        try:
            from .integration_auto_validator import IntegrationAutoValidator
            from .platform_auth_detector import PlatformAuthDetector
            self.auto_validator = IntegrationAutoValidator()
            self.auth_detector = PlatformAuthDetector()
            print("✅ Auto-validation and auth detection enabled")
        except ImportError:
            from integration_auto_validator import IntegrationAutoValidator
            from platform_auth_detector import PlatformAuthDetector
            self.auto_validator = IntegrationAutoValidator()
            self.auth_detector = PlatformAuthDetector()
            print("✅ Auto-validation and auth detection enabled")

    def is_claude_available(self) -> bool:
        """Check if Claude API is available"""
        return self.client is not None

    async def generate_integration(self, platform_name: str, documentation_url: Optional[str] = None, 
                           selected_capabilities: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Generate integration code using the NEW Complete Integration Builder
        This uses the EXACT user template format they specified.
        """
        print(f"🚀 Generating {platform_name} integration...")
        
        # If selected_capabilities are provided, use the direct template method
        if selected_capabilities and len(selected_capabilities) > 0:
            print(f"📋 Using {len(selected_capabilities)} provided capabilities")
            return self._generate_with_validation_and_json_WORKING(platform_name, selected_capabilities)
        
        # NEW: Use SMART API Documentation Parser for automatic discovery
        print(f"🚀 Using SMART API Documentation Parser for {platform_name}")
        return await self._generate_with_smart_parser(platform_name, documentation_url)
        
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
                print(f"🔄 Falling back to validation method...")
                return self._generate_with_validation_and_json(platform_name, [])
                
        except Exception as e:
            print(f"❌ NEW Complete Integration Builder error: {str(e)}")
            print(f"🔄 Falling back to validation method...")
            return self._generate_with_validation_and_json(platform_name, [])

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
          # Get inputs with proper hierarchy
          inputs = context.get('inputs', {{}})
          query_data = inputs.get('query_data', {{}})
          trigger_data = context.get('trigger', {{}})

          # FIXED: Operation Priority Order (Intent Router Compatible)
          operation = None
          
          # 1. trigger_data['operation'] ← Intent router output (HIGHEST PRIORITY)
          if trigger_data and trigger_data.get('operation'):
              operation = trigger_data.get('operation')
              print(f"🎯 Using intent router operation: {operation}")
              
          # 2. trigger_data['tool_name'] ← LLM router output
          elif trigger_data and trigger_data.get('tool_name'):
              operation = trigger_data.get('tool_name')
              print(f"🤖 Using LLM router tool_name: {operation}")
              
          # 3. trigger_data['parameters']['operation'] ← Nested parameters
          elif trigger_data and isinstance(trigger_data.get('parameters'), dict) and trigger_data['parameters'].get('operation'):
              operation = trigger_data['parameters']['operation']
              print(f"📋 Using nested parameters operation: {operation}")
              
          # 4. self.config.get('operation') ← Node configuration
          elif self.config.get('operation'):
              operation = self.config.get('operation')
              print(f"⚙️ Using node config operation: {operation}")
              
          # 5. query_data.get('operation') ← Legacy fallback
          elif query_data.get('operation'):
              operation = query_data.get('operation')
              print(f"📄 Using query_data operation: {operation}")
              
          # 6. Safe default ← Final fallback to read operation
          else:
              operation = 'default_operation'
              print(f"🛡️ Using safe default operation: {operation}")

          # Get configuration
          api_token = self.config.get('api_token', '')
          retry_attempts = self.config.get('retry_attempts', 3)
          timeout_seconds = self.config.get('timeout_seconds', 30)

          # Validate inputs
          if not api_token:
              return {{
                  'success': False,
                  'error': '{PLATFORM_NAME} API token is required',
                  'operation': operation
              }}
              
          # Validate operation is supported
          supported_operations = {operation_names}
          if operation not in supported_operations:
              return {{
                  'success': False,
                  'error': f'Unsupported operation: {{operation}}. Supported operations: {{list(supported_operations)}}',
                  'operation': operation,
                  'supported_operations': list(supported_operations)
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

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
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
        """Get base URL for platform - FIXED (no spaces!)"""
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
            'trello': 'https://api.trello.com',
            'razorpay': 'https://api.razorpay.com/v1',
            'zoho': 'https://books.zoho.com/api/v3',
            'zohobooks': 'https://books.zoho.com/api/v3'
        }

        platform_lower = platform_name.lower()
        for key, url in urls.items():
            if key in platform_lower:
                return url

        return f'https://api.{platform_lower}.com'

    def _get_platform_headers(self, platform_name: str) -> str:
        """Get platform-specific headers with CORRECT AUTH"""
        platform_lower = platform_name.lower()

        if platform_lower == "notion":
            return ',\n                \'Notion-Version\': \'2022-06-28\''
        elif platform_lower == "github":
            return ',\n                \'Accept\': \'application/vnd.github.v3+json\''
        elif platform_lower == "slack":
            return ''
        elif 'zoho' in platform_lower:
            return ''  # Zoho uses Zoho-oauthtoken in Authorization header
        elif platform_lower == "razorpay":
            return ''  # Razorpay uses Basic Auth in Authorization header
        else:
            return ''
    
    def _get_auth_template(self, platform_name: str) -> str:
        """Get correct authentication template based on platform"""
        platform_lower = platform_name.lower()
        
        if 'zoho' in platform_lower:
            return "'Authorization': f'Zoho-oauthtoken {api_token}'"
        elif platform_lower == 'razorpay':
            return '''# Basic Auth for Razorpay
            import base64
            auth_string = f'{api_key}:{api_secret}'
            encoded_auth = base64.b64encode(auth_string.encode()).decode()
            'Authorization': f'Basic {encoded_auth}' '''
        else:
            return "'Authorization': f'Bearer {api_token}'"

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
            operation_routing.append(f'            return await self._{op_name}(session, headers, base_url, query_data, params)')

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
                        "api_credentials": {{
                            "type": "string", 
                            "title": "{platform_name} API Credentials",
                            "description": "Your {platform_name} API credentials",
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
                    "required": ["api_credentials", "operation"],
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
                        result = await self._execute_operation(session, headers, operation, query_data, params)
                          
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
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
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
            for param_name in path_params:
                if param_name in params:
                    endpoint_with_params = endpoint_with_params.replace(f'{{{{param_name}}}}', str(params.pop(param_name)))
            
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
    'Authorization': f'Bearer {{{{{api_token}}}}}',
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
            operation_dispatcher.append(f'            return await self._{op_name}(session, headers, base_url, query_data, params)')
            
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
                    endpoint = endpoint.replace(f'{{{{{param_key}}}}}', str(param_value))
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
                        "api_credentials": {{
                            "type": "string", 
                            "title": "{platform_name} API Credentials",
                            "description": "Your {platform_name} API credentials",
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
                    "required": ["api_credentials", "operation"],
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
                        result = await self._execute_operation(session, headers, operation, query_data, params)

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

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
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

    def _generate_with_validation_and_json_WORKING(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """SIMPLE WORKING VERSION - Generate exact Razorpay pattern"""
        
        # If no capabilities provided, get real ones for common platforms
        if not capabilities or len(capabilities) < 3:
            capabilities = self._get_real_platform_capabilities(platform_name)
        
        # Generate simple, clean operations
        operations = []
        for cap in capabilities[:20]:  # Limit to 20 operations
            method = cap.get('method', 'GET')
            endpoint = cap.get('endpoint', '/api/resource')
            
            # Generate clean operation name
            op_name = self._simple_operation_name(method, endpoint)
            operations.append({
                'name': op_name,
                'method': method,
                'endpoint': endpoint,
                'description': f"{method} {endpoint}"
            })
        
        # Remove duplicates
        seen = set()
        unique_ops = []
        for op in operations:
            if op['name'] not in seen:
                unique_ops.append(op)
                seen.add(op['name'])
        
        # Generate code using CLEAN template generator  
        from .clean_template_generator import generate_razorpay_format_code
        py_code = generate_razorpay_format_code(platform_name, unique_ops)
        json_doc = self._generate_simple_json(unique_ops)
        
        return {
            'success': True,
            'platform': platform_name,
            'total_operations': len(unique_ops),
            'files': {
                f'{platform_name.lower().replace(" ", "_")}_integration.py': py_code,
                f'{platform_name.lower().replace(" ", "_")}.json': json.dumps(json_doc, indent=2),
                'requirements.txt': 'aiohttp>=3.8.0\\nrequests>=2.28.0',
                'README.md': f'# {platform_name} Integration\\n\\nOperations: {[op["name"] for op in unique_ops]}'
            },
            'generated_at': datetime.now().isoformat()
        }
    
    def _get_real_platform_capabilities(self, platform_name: str) -> List[Dict]:
        """Get real capabilities for known platforms"""
        platform_lower = platform_name.lower()
        
        if 'zoho books' in platform_lower or 'zoho_books' in platform_lower:
            return [
                {'method': 'GET', 'endpoint': '/v3/contacts', 'description': 'List contacts'},
                {'method': 'POST', 'endpoint': '/v3/contacts', 'description': 'Create contact'},
                {'method': 'GET', 'endpoint': '/v3/invoices', 'description': 'List invoices'},
                {'method': 'POST', 'endpoint': '/v3/invoices', 'description': 'Create invoice'},
                {'method': 'GET', 'endpoint': '/v3/items', 'description': 'List items'},
                {'method': 'POST', 'endpoint': '/v3/items', 'description': 'Create item'},
                {'method': 'GET', 'endpoint': '/v3/expenses', 'description': 'List expenses'},
                {'method': 'POST', 'endpoint': '/v3/expenses', 'description': 'Create expense'}
            ]
        elif 'notion' in platform_lower:
            return [
                {'method': 'GET', 'endpoint': '/v1/users', 'description': 'List users'},
                {'method': 'GET', 'endpoint': '/v1/pages', 'description': 'List pages'}, 
                {'method': 'POST', 'endpoint': '/v1/pages', 'description': 'Create page'},
                {'method': 'GET', 'endpoint': '/v1/databases', 'description': 'List databases'},
                {'method': 'POST', 'endpoint': '/v1/databases', 'description': 'Create database'}
            ]
        elif 'razorpay' in platform_lower:
            return [
                {'method': 'POST', 'endpoint': '/v1/orders', 'description': 'Create orders'},
                {'method': 'GET', 'endpoint': '/v1/orders/{order_id}', 'description': 'Get orders'},
                {'method': 'GET', 'endpoint': '/v1/payments', 'description': 'List payments'},
                {'method': 'POST', 'endpoint': '/v1/customers', 'description': 'Create customers'}
            ]
        else:
            # Generic operations
            return [
                {'method': 'GET', 'endpoint': '/v1/users', 'description': 'List users'},
                {'method': 'POST', 'endpoint': '/v1/users', 'description': 'Create user'},
                {'method': 'GET', 'endpoint': '/v1/data', 'description': 'List data'}
            ]
    
    def _simple_operation_name(self, method: str, endpoint: str) -> str:
        """Simple operation name generation"""
        parts = endpoint.strip('/').split('/')
        resource = [p for p in parts if not p.startswith('v') and not p.startswith('{') and p != 'api'][-1]
        
        if method == 'GET' and '{' in endpoint:
            return f"get_{resource}"
        elif method == 'GET':
            return f"list_{resource}"
        elif method == 'POST':
            return f"create_{resource}"
        elif method == 'PUT':
            return f"update_{resource}"
        elif method == 'DELETE':
            return f"delete_{resource}"
        else:
            return f"{method.lower()}_{resource}"
    
    def _generate_simple_working_code_DISABLED(self, platform_name: str, operations: List[Dict]) -> str:
        """Generate EXACT Razorpay format - NO F-STRINGS to avoid scope issues"""
        
        # Use string concatenation and .format() ONLY - NO f-strings
        class_name = platform_name.replace(' ', '') + "IntegrationNode"
        ops_list = [op['name'] for op in operations]
        first_op = ops_list[0] if ops_list else 'default_operation'
        
        # Platform-specific setup
        if 'notion' in platform_name.lower():
            base_url = 'https://api.notion.com/v1'
            auth_setup = self._get_clean_auth_setup('notion')
        elif 'zoho' in platform_name.lower():
            base_url = 'https://books.zoho.com/api/v3' if 'books' in platform_name.lower() else 'https://desk.zoho.in/api/v1'
            auth_setup = self._get_clean_auth_setup('zoho')
        elif 'slack' in platform_name.lower():
            base_url = 'https://slack.com/api'
            auth_setup = self._get_clean_auth_setup('slack')
        else:
            base_url = 'https://api.' + platform_name.lower().replace(' ', '') + '.com/v1'
            auth_setup = self._get_clean_auth_setup('default')
        
        # Build operation enum - NO f-strings
        ops_enum_lines = []
        for i, op_name in enumerate(ops_list):
            if i < len(ops_list) - 1:
                ops_enum_lines.append('                                     "' + op_name + '",')
            else:
                ops_enum_lines.append('                                     "' + op_name + '"')
        ops_enum_formatted = '\\n'.join(ops_enum_lines)
        
        # Build dispatcher - NO f-strings
        dispatcher_lines = []
        for i, op in enumerate(operations):
            op_name = op['name']
            if i == 0:
                dispatcher_lines.append('        if operation == "' + op_name + '":')
            else:
                dispatcher_lines.append('        elif operation == "' + op_name + '":')
            dispatcher_lines.append('            return await self._' + op_name + '(session, headers, base_url, query_data, params)')
        dispatcher_code = '\\n'.join(dispatcher_lines)
        
        # Build operation methods - NO f-strings
        operation_methods = []
        for op in operations:
            method_code = self._generate_clean_method(op)
            operation_methods.append(method_code)
        methods_code = '\\n\\n'.join(operation_methods)
        
        # Build complete template using string concatenation and format()
        template = '''"""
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
          icon="{icon}",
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
{ops_enum_formatted}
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
            print("[{platform_upper} DEBUG] inputs: " + str(inputs))
            print("[{platform_upper} DEBUG] query_data: " + str(query_data))
            print("[{platform_upper} DEBUG] operation extracted: " + str(operation))
            print("[{platform_upper} DEBUG] config operation: " + str(self.config.get('operation', 'N/A')))
            print("[{platform_upper} DEBUG] params: " + str(params))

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

            # Setup headers
{auth_setup}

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
                        'error': 'Request timeout after ' + str(timeout_seconds) + ' seconds',
                        'operation': operation
                    }}
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {{
                        'success': False,
                        'error': 'Operation failed: ' + str(e),
                        'operation': operation
                    }}

        except Exception as e:
            return {{
                'success': False,
                'error': '{platform_name} integration failed: ' + str(e),
                'operation': operation if 'operation' in locals() else 'unknown'
            }}

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific {platform_name} operation"""
        base_url = '{base_url}'

{dispatcher_code}
        else:
            return {{
                'success': False,
                'error': 'Unsupported operation: ' + str(operation),
                'operation': operation
            }}

{methods_code}'''
        
        return template.format(
            platform_name=platform_name,
            class_name=class_name,
            platform_id=platform_name.lower().replace(' ', '_') + '_integration',
            icon=platform_name.lower(),
            platform_upper=platform_name.upper(),
            first_op=first_op,
            base_url=base_url,
            ops_enum_formatted=ops_enum_formatted,
            auth_setup=auth_setup,
            dispatcher_code=dispatcher_code,
            methods_code=methods_code
        )
    
    def _generate_simple_json(self, operations: List[Dict]) -> List[Dict]:
        """Generate enhanced JSON with improved format matching sample requirements"""
        json_doc = []
        
        for op in operations:
            # Generate comprehensive descriptions based on operation type
            if op['name'].startswith('list'):
                resource = op['name'].replace('list_', '')
                description = f"Retrieve all {resource} in the workspace including detailed metadata and relationships. Returns comprehensive {resource} data with filtering and pagination support."
                action = f"Lists all {resource} with filtering options"
                expected_output = f"Array of {resource} objects with IDs, names, metadata, timestamps, and relationship information"
            elif op['name'].startswith('get'):
                resource = op['name'].replace('get_', '')
                description = f"Get detailed information for a specific {resource} including all properties, metadata, and related data from the platform."
                action = f"Fetches specific {resource} details and metadata"
                expected_output = f"{resource.title()} object with full properties, timestamps, relationships, and configuration data"
            elif op['name'].startswith('create'):
                resource = op['name'].replace('create_', '')
                description = f"Create a new {resource} with the provided data and configuration. Generates structured {resource} with unique identifier and initial settings."
                action = f"Creates new {resource} with configuration"
                expected_output = f"Created {resource} object with generated ID, confirmation status, and initial configuration"
            elif op['name'].startswith('update'):
                resource = op['name'].replace('update_', '')
                description = f"Modify existing {resource} properties, configuration, and metadata. Updates {resource} information while preserving data integrity."
                action = f"Updates {resource} properties and metadata"
                expected_output = f"Updated {resource} object with modified fields, new timestamps, and change confirmation"
            elif op['name'].startswith('delete'):
                resource = op['name'].replace('delete_', '')
                description = f"Archive or permanently delete {resource} from the system. Removes {resource} while maintaining data integrity and relationships."
                action = f"Archives or deletes {resource}"
                expected_output = f"Deleted {resource} object with removal status, timestamps, and confirmation details"
            elif 'query' in op['name'] or 'search' in op['name']:
                resource = op['name'].replace('query_', '').replace('search_', '')
                description = f"Search and filter {resource} records with complex queries, sorting, and pagination. Returns matching records based on specified criteria."
                action = f"Queries {resource} records with filters"
                expected_output = f"Array of matching {resource} objects with filter results, pagination info, and total count"
            else:
                # Handle special cases and generic operations
                description = op.get('description', f"Execute {op['name'].replace('_', ' ')} operation with the provided parameters and configuration.")
                action = f"Executes {op['name'].replace('_', ' ')} operation"
                expected_output = "Operation response object with results, status, and relevant data"
            
            # Generate detailed parameters with realistic examples
            parameters = {}
            
            # Extract path parameters from endpoint
            path_params = re.findall(r'\\{([^}]+)\\}', op.get('endpoint', ''))
            for param in path_params:
                if 'id' in param.lower():
                    # Generate realistic ID examples based on parameter name
                    if 'user' in param.lower():
                        parameters[param] = "string - Unique user identifier (e.g., 239d872b-594c-8154-93ad-00021ab2c466)"
                    elif 'page' in param.lower():
                        parameters[param] = "string - Unique page identifier (e.g., 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                    elif 'database' in param.lower():
                        parameters[param] = "string - Unique database identifier (e.g., 2399d11c2d4080e88a50df9278cd4991)"
                    elif 'block' in param.lower():
                        parameters[param] = "string - Unique block identifier (can use page ID: 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                    elif 'customer' in param.lower():
                        parameters[param] = "string - Unique customer identifier (e.g., cust_RB7f9dt779CF8x)"
                    elif 'order' in param.lower():
                        parameters[param] = "string - Unique order identifier (e.g., order_R76yQ5ldhSqVn1)"
                    elif 'payment' in param.lower():
                        parameters[param] = "string - Unique payment identifier (e.g., pay_R772aPWBCDVgK0)"
                    else:
                        parameters[param] = f"string - Unique {param.replace('_', ' ')} identifier (e.g., {param.lower()}_ABC123XYZ456)"
                else:
                    parameters[param] = f"string - {param.replace('_', ' ').title()} parameter"
            
            # Add common parameters based on operation type
            if op['name'].startswith('create'):
                if 'customer' in op['name']:
                    parameters.update({
                        "name": "string - Customer's full name",
                        "email": "string - Customer's email address",
                        "contact": "string - Customer's phone number with country code"
                    })
                elif 'order' in op['name']:
                    parameters.update({
                        "amount": "number - Payment amount in smallest currency unit (paise for INR)",
                        "currency": "string - Currency code (INR, USD, etc.)",
                        "receipt": "string - Your internal receipt/reference number"
                    })
                elif 'page' in op['name']:
                    parameters.update({
                        "parent": "object - Parent relationship: {\"page_id\": \"24f9d11c2d4081edbdc7c9e4e02cdaba\"} or {\"database_id\": \"database_id_here\"}",
                        "properties": "object - Page properties: {\"title\": {\"title\": [{\"text\": {\"content\": \"Page Title\"}}]}}"
                    })
            
            json_doc.append({
                "name": op['name'],
                "description": description,
                "action": action,
                "expected_output": expected_output,
                "parameters": parameters
            })
        
        return json_doc

    def _generate_with_validation_and_json(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate integration with validation and JSON documentation"""
        print(f"🎯 Generating {platform_name} integration with validation and JSON...")
        
        try:
            # Ensure capabilities is a list
            if not isinstance(capabilities, list):
                capabilities = []
            
            if not capabilities:
                print("⚠️ No capabilities provided, using default operations")
                capabilities = [
                    {
                        'operation': 'default_get',
                        'method': 'GET',
                        'endpoint': '/api/default',
                        'description': f'{platform_name} default operation'
                    }
                ]
            
            # STEP 1: Validate and clean operations to prevent duplicates
            validated = self._validate_and_clean_operations(capabilities)
            
            if not validated['valid']:
                return {
                    'success': False,
                    'error': f"Validation failed: {validated['errors']}",
                    'duplicates_found': validated.get('duplicates', [])
                }
        except Exception as e:
            print(f"❌ Error in validation step: {str(e)}")
            return {
                'success': False,
                'error': f"Validation error: {str(e)}"
            }
        
        try:
            clean_capabilities = validated['operations']
            
            # STEP 2: Create uniform operation registry
            operation_registry = self._create_uniform_operation_registry(clean_capabilities)
            
            # STEP 3: Generate BOTH Python code and JSON documentation
            py_code = self._build_validated_python_code(platform_name, operation_registry)
            json_doc = self._generate_json_documentation(operation_registry)
            
            # STEP 4: Final validation
            final_validation = self._final_validation(py_code, json_doc, operation_registry)
            
            # STEP 5: AUTO-VALIDATION AND CORRECTION
            print(f"🔍 Running auto-validation for {platform_name} integration...")
            try:
                validation_result = self.auto_validator.validate_and_fix_integration(
                    platform_name, py_code, max_cycles=3
                )
                
                if validation_result['success']:
                    print(f"✅ Auto-validation passed after {validation_result['cycles_completed']} cycles")
                    py_code = validation_result['final_code']  # Use the corrected code
                    final_validation['auto_validation'] = validation_result['final_validation']
                    final_validation['validation_cycles'] = validation_result['cycles_completed']
                    final_validation['issues_resolved'] = validation_result['issues_resolved']
                else:
                    print(f"⚠️ Auto-validation found unresolved issues after {validation_result['cycles_completed']} cycles")
                    final_validation['auto_validation'] = validation_result['final_validation']
                    final_validation['validation_cycles'] = validation_result['cycles_completed']
                    final_validation['unresolved_issues'] = len(validation_result['final_validation']['issues'])
            except Exception as e:
                print(f"⚠️ Auto-validation failed: {e}")
                final_validation['auto_validation_error'] = str(e)
                
        except Exception as e:
            print(f"❌ Error in generation step: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': f"Generation error: {str(e)}"
            }
        
        # Package the response
        import os
        output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
        os.makedirs(output_dir, exist_ok=True)
        
        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_operations': len(operation_registry),
            'capabilities': list(operation_registry.values()),
            'files': {
                f'{platform_name.lower()}_integration.py': py_code,
                f'{platform_name.lower()}.json': json.dumps(json_doc, indent=2),
                'requirements.txt': self._generate_requirements(),
                'README.md': self._generate_readme(platform_name, list(operation_registry.values())),
                'test_integration.py': self._generate_test_code(platform_name),
                'config.example.json': self._generate_config_example(platform_name)
            },
            'output_path': output_dir,
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'validated_with_json',
            'validation': final_validation,
            'message': f'✅ Generated {platform_name} integration with {len(operation_registry)} validated operations'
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
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace(f'{{{{{{param_name}}}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{{{param_name}}}} not provided for {op_name}',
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
            dispatcher_lines.append(f"            return await self._{op}(session, headers, base_url, query_data, params)")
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
                        result = await self._execute_operation(session, headers, operation, query_data, params)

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

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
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
        """Generate helper methods for specific operations - FIXED VERSION"""
        methods = []

        # Remove duplicates from operations
        unique_operations = list(dict.fromkeys(operations[:20]))  # Keep order, remove duplicates

        for op in unique_operations:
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
        # Handle path parameters - FIXED substitution
        import re
        path_params = re.findall(r'{{(\\w+)}}', endpoint)
        for param_key in path_params:
            if param_key in params:
                param_value = params.pop(param_key)
                # CORRECT parameter substitution - no f-string issues
                endpoint = endpoint.replace('{' + param_key + '}', str(param_value))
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
            for ep in endpoints[:20]:
                # Use clean operation name instead of long descriptive name
                operation = ep.get('operation', ep.get('name', 'operation'))
                method = ep.get('method', 'GET')
                endpoint = ep.get('endpoint', '/api')
                
                # Create clean description from method + endpoint (like Razorpay style)
                clean_desc = f"{method} {endpoint}"
                endpoints_doc += f"- **{operation}**: {clean_desc}\n"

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
    print(f"Node ID: {definition.id}")
    print(f"Operations: {definition.config.schema['properties']['operation']['enum']}")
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
    
    def _validate_and_clean_operations(self, capabilities: List[Dict]) -> Dict:
        """IMPROVED validation with better deduplication and unique key generation"""
        operation_registry = {}
        duplicates = []
        errors = []
        
        for i, cap in enumerate(capabilities):
            if not isinstance(cap, dict):
                errors.append(f"Invalid capability at index {i}")
                continue
            
            # Extract key fields
            method = cap.get('method', 'GET').upper()
            endpoint = cap.get('endpoint', cap.get('path', '')).strip()
            name = cap.get('name', '').strip()
            operation = cap.get('operation', '').strip()
            
            if not endpoint:
                errors.append(f"Missing endpoint for capability {i}")
                continue
            
            # Create unique key based on method + endpoint
            unique_key = f"{method}:{endpoint}"
            
            # Check for duplicates
            if unique_key in operation_registry:
                duplicates.append({
                    'new': f"{operation or name}",
                    'existing': operation_registry[unique_key]['operation'],
                    'endpoint': endpoint,
                    'method': method
                })
                continue
            
            # Always generate clean operation name from method + endpoint
            # Don't use provided operation name as it might be too descriptive
            operation = self._generate_smart_operation_name(method, endpoint)
            
            # Ensure operation name is unique
            base_operation = operation
            counter = 1
            used_operations = {op['operation'] for op in operation_registry.values()}
            while operation in used_operations:
                operation = f"{base_operation}_{counter}"
                counter += 1
            
            # Add to registry
            operation_registry[unique_key] = {
                'operation': operation,
                'method': method,
                'endpoint': endpoint,
                'description': cap.get('description', f'{operation} operation'),
                'parameters': cap.get('parameters', {}),
                'category': cap.get('category', 'General')
            }
        
        clean_operations = list(operation_registry.values())
        
        if duplicates:
            print(f"⚠️ Removed {len(duplicates)} duplicate endpoints")
        print(f"✅ Validation complete: {len(clean_operations)} unique operations")
        
        return {
            'valid': len(errors) == 0,
            'operations': clean_operations,
            'duplicates': duplicates,
            'errors': errors
        }
    
    def _generate_smart_operation_name(self, method: str, endpoint: str, name: str = '') -> str:
        """Generate a meaningful operation name based on method and endpoint"""
        # Always generate clean operation names from method + endpoint
        # Don't use the provided name as it might be too descriptive
        
        # Parse endpoint to create operation name
        parts = endpoint.strip('/').split('/')
        clean_parts = [p for p in parts if not p.startswith('{')]
        
        if not clean_parts:
            return f"{method.lower()}_operation"
        
        resource = clean_parts[-1] if clean_parts else 'resource'
        
        # Detect operation type based on method and endpoint pattern
        if method == 'GET':
            if '{' in endpoint and endpoint.count('/') > 1:
                return f"get_{resource}"
            else:
                return f"list_{resource}"
        elif method == 'POST':
            return f"create_{resource}"
        elif method == 'PUT':
            return f"update_{resource}"
        elif method == 'PATCH':
            return f"patch_{resource}"
        elif method == 'DELETE':
            return f"delete_{resource}"
        else:
            return f"{method.lower()}_{resource}"
    
    def _create_uniform_operation_registry(self, operations: List[Dict]) -> Dict:
        """Ensure uniform operation naming everywhere"""
        registry = {}
        
        for op in operations:
            op_name = op['operation']
            # Generate clean description for README (like Razorpay pattern)
            clean_description = f"{op['method']} {op['endpoint']}"
            
            registry[op_name] = {
                'name': op_name,
                'method': op['method'],
                'endpoint': op['endpoint'],
                'description': clean_description,  # Use clean description
                'parameters': self._extract_parameters_for_json(op),
                'category': op['category']
            }
        
        return registry
    
    def _get_zoho_auth_setup(self) -> str:
        """Get Zoho-specific auth setup code"""
        return '''            auth_token = api_credentials
            headers = {
                'Authorization': f'Zoho-oauthtoken {auth_token}',
                'Content-Type': 'application/json'
            }'''
    
    def _get_notion_auth_setup(self) -> str:
        """Get Notion-specific auth setup code"""
        return '''            auth_token = api_credentials
            headers = {
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
            }'''
    
    def _get_slack_auth_setup(self) -> str:
        """Get Slack-specific auth setup code"""
        return '''            auth_token = api_credentials
            headers = {
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json'
            }'''
    
    def _get_default_auth_setup(self, platform_name: str) -> str:
        """Get default auth setup code"""
        return f'''            auth_token = api_credentials
            headers = {{
                'Authorization': f'Bearer {{auth_token}}',
                'Content-Type': 'application/json'
            }}'''
    
    def _generate_razorpay_style_method(self, operation: Dict, platform_name: str) -> str:
        """Generate operation method in exact Razorpay style"""
        op_name = operation['name']
        op_method = operation['method']
        op_endpoint = operation['endpoint']
        
        return f'''    async def _{op_name}(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute {op_name.replace('_', ' ').title()} operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = '{op_endpoint}'
            
            # Handle path parameters (replace {{param}} with actual values)
            import re
            path_params = re.findall(r'\\{{([^}}]+)\\}}', endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace(f'{{{{{{param_name}}}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{{{param_name}}}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_parameters': path_params
                    }}
            
            url = f'{{base_url}}{{endpoint}}'
            
            # Make API request
            request_kwargs = {{
                'url': url,
                'headers': headers
            }}
            
            if '{op_method}' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif '{op_method}' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.{op_method.lower()}(**request_kwargs) as response:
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
                        'method': '{op_method}'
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
                        'method': '{op_method}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} error: {{str(e)}}',
                'operation': '{op_name}'
            }}'''
    
    def _get_clean_auth_setup(self, platform_type: str) -> str:
        """Get clean auth setup without f-string issues"""
        if platform_type == 'notion':
            return '''            auth_token = api_credentials
            headers = {
                'Authorization': 'Bearer ' + str(auth_token),
                'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
            }'''
        elif platform_type == 'zoho':
            return '''            auth_token = api_credentials
            headers = {
                'Authorization': 'Zoho-oauthtoken ' + str(auth_token),
                'Content-Type': 'application/json'
            }'''
        elif platform_type == 'slack':
            return '''            auth_token = api_credentials
            headers = {
                'Authorization': 'Bearer ' + str(auth_token),
                'Content-Type': 'application/json'
            }'''
        else:
            return '''            auth_token = api_credentials
            headers = {
                'Authorization': 'Bearer ' + str(auth_token),
                'Content-Type': 'application/json'
            }'''
    
    def _generate_clean_method_DISABLED(self, operation: Dict) -> str:
        """DISABLED - Generate method in exact Razorpay style with NO f-string scope issues"""
        return "# Method disabled due to syntax errors"
    
    def _create_razorpay_format_code_DISABLED(self, platform_name: str, operations: list) -> str:
        """DISABLED - Generate code in EXACT format of your Razorpay example"""
        return "# Disabled method"
        
        # Basic setup
        class_name = platform_name.replace(' ', '') + "IntegrationNode"
        ops_list = [op['name'] for op in operations]
        
        # Platform-specific base URL
        if 'notion' in platform_name.lower():
            base_url = 'https://api.notion.com/v1'
        elif 'zoho' in platform_name.lower():
            base_url = 'https://books.zoho.com/api/v3' if 'books' in platform_name.lower() else 'https://desk.zoho.in/api/v1'
        elif 'slack' in platform_name.lower():
            base_url = 'https://slack.com/api'
        else:
            base_url = 'https://api.' + platform_name.lower().replace(' ', '') + '.com/v1'
        
        # Build the exact template structure
        template_lines = []
        
        # Header
        template_lines.extend([
            '"""',
            platform_name + ' Integration Node',
            '=======================',
            platform_name + ' integration for AgentBuilder',
            '"""',
            '',
            'from typing import Dict, Any, List, Optional',
            'import json',
            'import asyncio', 
            'import aiohttp',
            'from datetime import datetime',
            'from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig',
            '',
            'class ' + class_name + '(BaseNode):',
            '    """' + platform_name + ' integration node"""',
            '',
            '    def get_definition(self) -> NodeDefinition:',
            '      return NodeDefinition(',
            '          id="' + platform_name.lower().replace(' ', '_') + '_integration",',
            '          name="' + platform_name + ' Integration",', 
            '          category=NodeCategory.INTEGRATION,',
            '          description="Interact with ' + platform_name + ' APIs",',
            '          icon="' + platform_name.lower() + '",',
            '          inputs=[',
            '              NodePort(',
            '                  id="trigger",',
            '                  name="Trigger",',
            '                  type="any",',
            '                  required=True,',
            '                  description="Trigger the ' + platform_name + ' operation"',
            '              ),',
            '              NodePort(',
            '                  id="query_data",',
            '                  name="Query Data",', 
            '                  type="object",',
            '                  required=False,',
            '                  description="Additional query parameters"',
            '              )',
            '          ],',
            '          outputs=[',
            '              NodePort(',
            '                  id="result",',
            '                  name="Result",',
            '                  type="object",', 
            '                  description="' + platform_name + ' API response"',
            '              ),',
            '              NodePort(',
            '                  id="error",',
            '                  name="Error",',
            '                  type="object",',
            '                  description="Error information if operation fails"',
            '              )',
            '          ],',
            '          config=NodeConfig(',
            '              schema={',
            '                  "type": "object",',
            '                  "properties": {',
            '                      "api_credentials": {',
            '                          "type": "string",',
            '                          "title": "' + platform_name + ' API Credentials",',
            '                          "description": "Your ' + platform_name + ' credentials",',
            '                          "format": "password"',
            '                      },',
            '                      "operation": {',
            '                          "type": "string",',
            '                          "enum": ['
        ])
        
        # Add operation enum
        for i, op_name in enumerate(ops_list):
            if i < len(ops_list) - 1:
                template_lines.append('                                                                     "' + op_name + '",')
            else:
                template_lines.append('                                                                     "' + op_name + '"')
        
        template_lines.extend([
            '                                 ],',
            '                          "default": "' + ops_list[0] + '",',
            '                          "title": "Operation",',
            '                          "description": "The ' + platform_name + ' API operation to perform"',
            '                      },',
            '                      "retry_attempts": {',
            '                          "type": "integer",',
            '                          "title": "Retry Attempts",',
            '                          "description": "Number of retry attempts for failed requests",',
            '                          "minimum": 0,',
            '                          "maximum": 5,',
            '                          "default": 3',
            '                      },',
            '                      "timeout_seconds": {',
            '                          "type": "integer",',
            '                          "title": "Request Timeout",',
            '                          "description": "Request timeout in seconds",',
            '                          "minimum": 1,',
            '                          "maximum": 300,',
            '                          "default": 30',
            '                      }',
            '                  },',
            '                  "required": ["api_credentials", "operation"],',
            '                  "additionalProperties": False',
            '              },',
            '              examples=[',
            '                  {',
            '                      "name": "Example ' + ops_list[0] + '",',
            '                      "description": "Example ' + platform_name + ' operation",',
            '                      "config": {',
            '                          "operation": "' + ops_list[0] + '"',
            '                      }',
            '                  }',
            '              ],',
            '              defaults={',
            '                  "operation": "' + ops_list[0] + '",',
            '                  "retry_attempts": 3,',
            '                  "timeout_seconds": 30',
            '              }',
            '          )',
            '      )',
            '',
            '    async def execute(self, context: Dict[str, Any]) -> Any:',
            '        """Execute ' + platform_name + ' API operation"""',
            '        import asyncio',
            '        import aiohttp', 
            '        from datetime import datetime',
            '',
            '        try:',
            '            # Get inputs',
            '            inputs = context.get(\'inputs\', {})',
            '            query_data = inputs.get(\'query_data\', {})', 
            '            params = query_data.get(\'parameters\', {})',
            '            ',
            '            # Smart operation detection from user input or config',
            '            operation = query_data.get(\'tool_name\')',
            '            if not operation:',
            '                operation = self.config.get(\\'operation\\', \\'' + ops_list[0] + '\\')',
            '            ',
            '            # Debug logging',
            '            print("[' + platform_name.upper() + ' DEBUG] inputs: " + str(inputs))',
            '            print("[' + platform_name.upper() + ' DEBUG] query_data: " + str(query_data))',
            '            print("[' + platform_name.upper() + ' DEBUG] operation extracted: " + str(operation))',
            '            print("[' + platform_name.upper() + ' DEBUG] config operation: " + str(self.config.get(\\'operation\\', \\'N/A\\')))',
            '            print("[' + platform_name.upper() + ' DEBUG] params: " + str(params))',
            '',
            '            # Get configuration',
            '            api_credentials = self.config.get(\\'api_credentials\\', \\'\\')',
            '            retry_attempts = self.config.get(\\'retry_attempts\\', 3)',
            '            timeout_seconds = self.config.get(\\'timeout_seconds\\', 30)',
            '            ',
            '            if not api_credentials:',
            '                return {',
            '                    \\'success\\': False,',
            '                    \\'error\\': \\'' + platform_name + ' API credentials required\\',',
            '                    \\'operation\\': operation',
            '                }',
            ''
        ])
        
        # Add platform-specific auth
        if 'notion' in platform_name.lower():
            template_lines.extend([
                '            # Setup headers',
                '            auth_token = api_credentials',
                '            headers = {',
                '                \\'Authorization\\': \\'Bearer \\' + str(auth_token),',
                '                \\'Content-Type\\': \\'application/json\\',',
                '                \\'Notion-Version\\': \\'2022-06-28\\'',
                '            }'
            ])
        elif 'zoho' in platform_name.lower():
            template_lines.extend([
                '            # Setup headers', 
                '            auth_token = api_credentials',
                '            headers = {',
                '                \\'Authorization\\': \\'Zoho-oauthtoken \\' + str(auth_token),',
                '                \\'Content-Type\\': \\'application/json\\'',
                '            }'
            ])
        else:
            template_lines.extend([
                '            # Setup headers',
                '            auth_token = api_credentials', 
                '            headers = {',
                '                \\'Authorization\\': \\'Bearer \\' + str(auth_token),',
                '                \\'Content-Type\\': \\'application/json\\'',
                '            }'
            ])
        
        # Add retry logic (Razorpay style)
        template_lines.extend([
            '',
            '            # Execute operation with retries',
            '            for attempt in range(retry_attempts + 1):',
            '                try:',
            '                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:',
            '                        result = await self._execute_operation(session, headers, operation, query_data, params)',
            '                        print(result)',
            '                        if result.get(\\'success\\', False):',
            '                            return {',
            '                                \\'result\\': result,',
            '                                \\'status\\': \\'success\\',',
            '                                \\'execution_time\\': datetime.now().isoformat()',
            '                            }',
            '                        else:',
            '                            return {',
            '                                \\'error\\': result,',
            '                                \\'status\\': \\'error\\',', 
            '                                \\'execution_time\\': datetime.now().isoformat()',
            '                            }',
            '',
            '                except asyncio.TimeoutError:',
            '                    if attempt < retry_attempts:',
            '                        await asyncio.sleep(2 ** attempt)',
            '                        continue',
            '                    return {',
            '                        \\'success\\': False,',
            '                        \\'error\\': \\'Request timeout after \\' + str(timeout_seconds) + \\' seconds\\',',
            '                        \\'operation\\': operation',
            '                    }',
            '                except Exception as e:',
            '                    if attempt < retry_attempts:',
            '                        await asyncio.sleep(2 ** attempt)',
            '                        continue',
            '                    return {',
            '                        \\'success\\': False,',
            '                        \\'error\\': \\'Operation failed: \\' + str(e),',
            '                        \\'operation\\': operation',
            '                    }',
            '',
            '        except Exception as e:',
            '            return {',
            '                \\'success\\': False,',
            '                \\'error\\': \\'' + platform_name + ' integration failed: \\' + str(e),',
            '                \\'operation\\': operation if \\'operation\\' in locals() else \\'unknown\\'',
            '            }',
            '',
            '    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:',
            '        """Execute specific ' + platform_name + ' operation"""',
            '        base_url = \\'' + base_url + '\\''
        ])
        
        # Add dispatcher
        template_lines.append('')
        for i, op in enumerate(operations):
            op_name = op['name']
            if i == 0:
                template_lines.append('        if operation == "' + op_name + '":')
            else:
                template_lines.append('        elif operation == "' + op_name + '":')')
            template_lines.append('            return await self._' + op_name + '(session, headers, base_url, query_data, params)')
        
        template_lines.extend([
            '        else:',
            '            return {',
            '                \\'success\\': False,',
            '                \\'error\\': \\'Unsupported operation: \\' + str(operation),',
            '                \\'operation\\': operation',
            '            }',
            ''
        ])
        
        # Add operation methods in exact Razorpay style
        for op in operations:
            template_lines.extend(self._build_clean_operation_method(op))
            template_lines.append('')
        
        return '\\n'.join(template_lines)
    
    def _build_clean_operation_method(self, operation: dict) -> list:
        """Build operation method lines in exact Razorpay format"""
        op_name = operation['name']
        op_method = operation['method']
        op_endpoint = operation['endpoint']
        
        lines = [
            '    async def _' + op_name + '(',
            '        self, session, headers: dict, base_url: str, query_data: dict, params: dict',
            '    ) -> dict:',
            '        """Execute ' + op_name.replace('_', ' ').title() + ' operation"""',
            '        try:',
            '            # Use clean params directly',
            '            ',
            '            # Build endpoint URL',
            '            endpoint = "' + op_endpoint + '"',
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
            '                        \\'success\\': False,',
            '                        \\'error\\': \\'Required parameter \\' + param_name + \\' not provided for ' + op_name + '\\',',
            '                        \\'operation\\': \\'' + op_name + '\\',',
            '                        \\'required_parameters\\': path_params',
            '                    }',
            '            ',
            '            url = base_url + endpoint',
            '            ',
            '            # Make API request',
            '            request_kwargs = {',
            '                \\'url\\': url,',
            '                \\'headers\\': headers',
            '            }',
            '            ',
            '            if \\'' + op_method + '\\' in [\\'POST\\', \\'PUT\\', \\'PATCH\\']:',
            '                request_kwargs[\\'json\\'] = params',
            '            elif \\'' + op_method + '\\' == \\'GET\\' and params:',
            '                request_kwargs[\\'params\\'] = params',
            '            ',
            '            async with session.' + op_method.lower() + '(**request_kwargs) as response:',
            '                if response.status < 400:',
            '                    try:',
            '                        data = await response.json()',
            '                    except:',
            '                        data = {\\'response\\': await response.text()}',
            '                    ',
            '                    return {',
            '                        \\'success\\': True,',
            '                        \\'operation\\': \\'' + op_name + '\\',',
            '                        \\'data\\': data,',
            '                        \\'status_code\\': response.status,',
            '                        \\'url\\': url,',
            '                        \\'method\\': \\'' + op_method + '\\'',
            '                    }',
            '                else:',
            '                    try:',
            '                        error_data = await response.json()',
            '                        error_msg = error_data.get(\\'message\\', error_data.get(\\'error\\', str(error_data)))',
            '                    except:',
            '                        error_msg = await response.text()',
            '                    ',
            '                    return {',
            '                        \\'success\\': False,',
            '                        \\'error\\': \\'' + op_name + ' failed: \\' + str(error_msg),',
            '                        \\'status_code\\': response.status,',
            '                        \\'operation\\': \\'' + op_name + '\\',',
            '                        \\'url\\': url,',
            '                        \\'method\\': \\'' + op_method + '\\'',
            '                    }',
            '                    ',
            '        except Exception as e:',
            '            return {',
            '                \\'success\\': False,',
            '                \\'error\\': \\'' + op_name + ' error: \\' + str(e),',
            '                \\'operation\\': \\'' + op_name + '\\'',
            '            }'
        ]
        
        return lines
    
    def _extract_parameters_for_json(self, operation: Dict) -> Dict:
        """
        Extract parameters in the EXACT format needed:
        "param_name": "type - description"
        """
        params_dict = {}
        
        # Extract from endpoint path
        endpoint = operation.get('endpoint', '')
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        
        for param in path_params:
            # Add examples for common parameters
            if 'user' in param:
                example = " (e.g., 239d872b-594c-8154-93ad-00021ab2c466)"
            elif 'page' in param:
                example = " (e.g., 59833787-2cf9-4fdf-8782-e53db20768a5)"  
            elif 'database' in param:
                example = " (e.g., 668d797c-76fa-4934-9b05-ad288df2d136)"
            else:
                example = ""
            
            params_dict[param] = f"string - {param.replace('_', ' ').title()} identifier{example}"
        
        # Add from existing parameters if provided in correct format
        if 'parameters' in operation:
            if isinstance(operation['parameters'], dict):
                # Already in correct format
                params_dict.update(operation['parameters'])
            elif isinstance(operation['parameters'], list):
                # Convert from list format
                for param in operation['parameters']:
                    if isinstance(param, dict):
                        name = param.get('name', '')
                        param_type = param.get('type', 'string')
                        required = param.get('required', False)
                        desc = param.get('description', name)
                        req_text = " (required)" if required else ""
                        params_dict[name] = f"{param_type} - {desc}{req_text}"
        
        # Add common parameters based on operation type
        if operation['method'] == 'GET' and 'list' in operation['operation']:
            if 'page_size' not in params_dict:
                params_dict['page_size'] = "number - Number of items to retrieve"
            if 'start_cursor' not in params_dict:
                params_dict['start_cursor'] = "string - Pagination cursor"
        
        if operation['method'] in ['POST', 'PUT', 'PATCH']:
            # Add body parameters based on operation name
            if 'create' in operation['operation']:
                if 'properties' not in params_dict:
                    params_dict['properties'] = "object - Properties to set"
            elif 'update' in operation['operation']:
                if 'properties' not in params_dict:
                    params_dict['properties'] = "object - Properties to update"
        
        return params_dict
    
    def _generate_json_documentation(self, registry: Dict) -> List[Dict]:
        """
        Generate JSON in EXACT required format - Array of operations
        WITH ELABORATE DESCRIPTIONS matching sample format
        """
        json_array = []
        
        for op_name, op_info in registry.items():
            # Use the same improved logic from _generate_simple_json
            if op_name.startswith('list'):
                resource = op_name.replace('list_', '')
                description = f"Retrieve all {resource} in the workspace including detailed metadata and relationships. Returns comprehensive {resource} data with filtering and pagination support."
                action = f"Lists all {resource} with filtering options"
                expected_output = f"Array of {resource} objects with IDs, names, metadata, timestamps, and relationship information"
            elif op_name.startswith('get'):
                resource = op_name.replace('get_', '')
                description = f"Get detailed information for a specific {resource} including all properties, metadata, and related data from the platform."
                action = f"Fetches specific {resource} details and metadata"
                expected_output = f"{resource.title()} object with full properties, timestamps, relationships, and configuration data"
            elif op_name.startswith('create'):
                resource = op_name.replace('create_', '')
                description = f"Create a new {resource} with the provided data and configuration. Generates structured {resource} with unique identifier and initial settings."
                action = f"Creates new {resource} with configuration"
                expected_output = f"Created {resource} object with generated ID, confirmation status, and initial configuration"
            elif op_name.startswith('update'):
                resource = op_name.replace('update_', '')
                description = f"Modify existing {resource} properties, configuration, and metadata. Updates {resource} information while preserving data integrity."
                action = f"Updates {resource} properties and metadata"
                expected_output = f"Updated {resource} object with modified fields, new timestamps, and change confirmation"
            elif op_name.startswith('delete'):
                resource = op_name.replace('delete_', '')
                description = f"Archive or permanently delete {resource} from the system. Removes {resource} while maintaining data integrity and relationships."
                action = f"Archives or deletes {resource}"
                expected_output = f"Deleted {resource} object with removal status, timestamps, and confirmation details"
            elif 'query' in op_name or 'search' in op_name:
                resource = op_name.replace('query_', '').replace('search_', '')
                description = f"Search and filter {resource} records with complex queries, sorting, and pagination. Returns matching records based on specified criteria."
                action = f"Queries {resource} records with filters"
                expected_output = f"Array of matching {resource} objects with filter results, pagination info, and total count"
            else:
                # Handle special cases and generic operations
                description = op_info.get('description', f"Execute {op_name.replace('_', ' ')} operation with the provided parameters and configuration.")
                action = f"Executes {op_name.replace('_', ' ')} operation"
                expected_output = "Operation response object with results, status, and relevant data"
            
            # Enhance parameters with realistic examples
            enhanced_parameters = {}
            endpoint = op_info.get('endpoint', '')
            
            # Extract path parameters and add realistic examples
            path_params = re.findall(r'\\{([^}]+)\\}', endpoint)
            for param in path_params:
                if 'id' in param.lower():
                    # Generate realistic ID examples based on parameter name
                    if 'user' in param.lower():
                        enhanced_parameters[param] = "string - Unique user identifier (e.g., 239d872b-594c-8154-93ad-00021ab2c466)"
                    elif 'page' in param.lower():
                        enhanced_parameters[param] = "string - Unique page identifier (e.g., 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                    elif 'database' in param.lower():
                        enhanced_parameters[param] = "string - Unique database identifier (e.g., 2399d11c2d4080e88a50df9278cd4991)"
                    elif 'block' in param.lower():
                        enhanced_parameters[param] = "string - Unique block identifier (can use page ID: 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                    elif 'customer' in param.lower():
                        enhanced_parameters[param] = "string - Unique customer identifier (e.g., cust_RB7f9dt779CF8x)"
                    elif 'order' in param.lower():
                        enhanced_parameters[param] = "string - Unique order identifier (e.g., order_R76yQ5ldhSqVn1)"
                    elif 'payment' in param.lower():
                        enhanced_parameters[param] = "string - Unique payment identifier (e.g., pay_R772aPWBCDVgK0)"
                    else:
                        enhanced_parameters[param] = f"string - Unique {param.replace('_', ' ')} identifier (e.g., {param.lower()}_ABC123XYZ456)"
                else:
                    enhanced_parameters[param] = f"string - {param.replace('_', ' ').title()} parameter"
            
            # Add existing parameters
            if isinstance(op_info.get('parameters'), dict):
                enhanced_parameters.update(op_info['parameters'])
            
            # Add common parameters based on operation type
            if op_name.startswith('create'):
                if 'customer' in op_name:
                    enhanced_parameters.update({
                        "name": "string - Customer's full name",
                        "email": "string - Customer's email address",
                        "contact": "string - Customer's phone number with country code"
                    })
                elif 'order' in op_name:
                    enhanced_parameters.update({
                        "amount": "number - Payment amount in smallest currency unit (paise for INR)",
                        "currency": "string - Currency code (INR, USD, etc.)",
                        "receipt": "string - Your internal receipt/reference number"
                    })
                elif 'page' in op_name:
                    enhanced_parameters.update({
                        "parent": "object - Parent relationship: {\"page_id\": \"24f9d11c2d4081edbdc7c9e4e02cdaba\"} or {\"database_id\": \"database_id_here\"}",
                        "properties": "object - Page properties: {\"title\": {\"title\": [{\"text\": {\"content\": \"Page Title\"}}]}}"
                    })
            
            json_array.append({
                "name": op_name,
                "description": description,
                "action": action,
                "expected_output": expected_output,
                "parameters": enhanced_parameters
            })
        
        return json_array
    
    def _generate_action_description(self, op_name: str, method: str) -> str:
        """Generate action description for JSON"""
        action_map = {
            'list': 'Lists all',
            'get': 'Fetches specific',
            'create': 'Creates new',
            'update': 'Updates existing', 
            'patch': 'Modifies existing',
            'delete': 'Removes existing'
        }
        
        # Extract action type from operation name
        for action_type, action_desc in action_map.items():
            if op_name.startswith(action_type):
                resource = op_name.replace(f'{action_type}_', '').replace('_', ' ')
                return f"{action_desc} {resource}"
        
        return f"Executes {op_name.replace('_', ' ')} operation"
    
    def _generate_expected_output(self, op_name: str, method: str, endpoint: str) -> str:
        """Generate expected output description"""
        if op_name.startswith('list'):
            resource = op_name.replace('list_', '')
            return f"Array of {resource} objects with IDs, names, and metadata"
        elif op_name.startswith('get'):
            resource = op_name.replace('get_', '').rstrip('s')
            return f"{resource.title()} object with full details, properties, and timestamps"
        elif op_name.startswith('create'):
            resource = op_name.replace('create_', '').rstrip('s')
            return f"Created {resource} object with generated ID and confirmation details"
        elif op_name.startswith('update') or op_name.startswith('patch'):
            resource = op_name.replace('update_', '').replace('patch_', '').rstrip('s')
            return f"Updated {resource} object with modified properties and timestamps"
        elif op_name.startswith('delete'):
            return "Confirmation object with deletion status and timestamp"
        else:
            return "API response object with operation results"
    
    def _generate_elaborate_description(self, op_name: str, method: str, endpoint: str, 
                                       basic_desc: str, category: str, parameters: dict) -> str:
        """Generate elaborate, detailed description for each operation"""
        
        # Parse operation name for context
        action = op_name.split('_')[0] if '_' in op_name else op_name
        resource = '_'.join(op_name.split('_')[1:]) if '_' in op_name else 'resource'
        
        # Build elaborate description
        elaborate_parts = []
        
        # Main description
        if basic_desc:
            elaborate_parts.append(basic_desc)
        else:
            # Generate default based on operation name
            if action in ['create', 'add', 'post']:
                elaborate_parts.append(f"Creates a new {resource.replace('_', ' ')} in the system")
            elif action in ['get', 'fetch', 'retrieve']:
                elaborate_parts.append(f"Retrieves {resource.replace('_', ' ')} information from the system")
            elif action in ['list', 'search']:
                elaborate_parts.append(f"Returns a list of {resource.replace('_', ' ')} records matching the specified criteria")
            elif action in ['update', 'patch', 'modify']:
                elaborate_parts.append(f"Updates existing {resource.replace('_', ' ')} with new information")
            elif action in ['delete', 'remove']:
                elaborate_parts.append(f"Permanently removes {resource.replace('_', ' ')} from the system")
            else:
                elaborate_parts.append(f"Performs {action} operation on {resource.replace('_', ' ')}")
        
        # Add method and endpoint context
        elaborate_parts.append(f"This operation uses {method} method on endpoint {endpoint}")
        
        # Add parameter context
        if parameters:
            required_params = [k for k, v in parameters.items() if 'required' in str(v).lower()]
            optional_params = [k for k, v in parameters.items() if 'required' not in str(v).lower()]
            
            if required_params:
                elaborate_parts.append(f"Required parameters: {', '.join(required_params)}")
            if optional_params:
                elaborate_parts.append(f"Optional parameters: {', '.join(optional_params)}")
        
        # Add category context
        elaborate_parts.append(f"Category: {category}")
        
        # Add usage hints
        if action in ['create', 'update']:
            elaborate_parts.append("Ensure all required fields are provided in the request body")
        elif action in ['list', 'search']:
            elaborate_parts.append("Use pagination parameters for large result sets")
        elif action == 'delete':
            elaborate_parts.append("This action cannot be undone - use with caution")
        
        return ". ".join(elaborate_parts)
    
    def _get_operation_purpose(self, op_name: str, op_info: dict) -> str:
        """Get detailed purpose of the operation"""
        action = op_name.split('_')[0] if '_' in op_name else op_name
        resource = '_'.join(op_name.split('_')[1:]) if '_' in op_name else 'resource'
        
        purpose_map = {
            'create': f"To add new {resource} entries to your workspace or organization",
            'get': f"To fetch detailed information about a specific {resource}",
            'list': f"To retrieve multiple {resource} records for analysis or display",
            'update': f"To modify existing {resource} data with new values",
            'delete': f"To remove {resource} that are no longer needed",
            'search': f"To find specific {resource} based on search criteria",
            'sync': f"To synchronize {resource} data between systems",
            'export': f"To export {resource} data for external use",
            'import': f"To import {resource} data from external sources"
        }
        
        return purpose_map.get(action, f"To perform {action} operations on {resource}")
    
    def _get_use_cases(self, op_name: str, op_info: dict) -> List[str]:
        """Get common use cases for the operation"""
        action = op_name.split('_')[0] if '_' in op_name else op_name
        resource = '_'.join(op_name.split('_')[1:]) if '_' in op_name else 'resource'
        
        use_case_map = {
            'create': [
                f"Adding new {resource} from user input",
                f"Bulk importing {resource} data",
                f"Duplicating existing {resource} with modifications"
            ],
            'get': [
                f"Displaying {resource} details to users",
                f"Validating {resource} existence",
                f"Fetching {resource} for editing"
            ],
            'list': [
                f"Building {resource} dashboards",
                f"Generating {resource} reports",
                f"Populating dropdown selections"
            ],
            'update': [
                f"Saving user edits to {resource}",
                f"Bulk updating {resource} properties",
                f"Syncing {resource} changes"
            ],
            'delete': [
                f"Removing obsolete {resource}",
                f"Cleaning up test {resource}",
                f"User-requested {resource} deletion"
            ]
        }
        
        return use_case_map.get(action, [f"General {action} operations on {resource}"])
    
    def _get_response_format(self, op_info: dict) -> str:
        """Get expected response format"""
        method = op_info.get('method', 'GET')
        
        if method == 'GET':
            if 'list' in op_info.get('operation', ''):
                return "Array of objects with pagination metadata"
            else:
                return "Single object with resource details"
        elif method == 'POST':
            return "Created resource object with generated ID"
        elif method in ['PUT', 'PATCH']:
            return "Updated resource object with all current values"
        elif method == 'DELETE':
            return "Success confirmation or deletion receipt"
        else:
            return "JSON response with operation results"
    
    def _get_auth_requirements(self, op_info: dict) -> str:
        """Get authentication requirements"""
        # This could be enhanced based on platform-specific requirements
        return "Requires valid API token in Authorization header"
    
    def _get_rate_limit_info(self, op_info: dict) -> str:
        """Get rate limiting information"""
        # This could be enhanced based on platform-specific limits
        method = op_info.get('method', 'GET')
        
        if method == 'GET':
            return "Standard rate limits apply (typically 1000 requests/hour)"
        elif method in ['POST', 'PUT', 'PATCH']:
            return "Write operations may have lower rate limits (typically 100 requests/hour)"
        elif method == 'DELETE':
            return "Delete operations may have strict rate limits (typically 50 requests/hour)"
        else:
            return "Check platform documentation for specific rate limits"
    
    def _get_safe_default_operation(self, registry: Dict) -> str:
        """Choose the safest default operation - prioritize GET/list operations"""
        if not registry:
            return 'default_operation'
        
        # Priority order for safe operations
        operation_priorities = {
            'list': 1,  # Highest priority - list operations
            'get': 2,   # Second priority - get single item
            'search': 3, # Third priority - search operations
            'fetch': 4,  # Fourth priority - fetch operations
            'retrieve': 5, # Fifth priority - retrieve operations
        }
        
        safe_operations = []
        
        for op_name, op_info in registry.items():
            method = op_info.get('method', 'GET')
            
            # Only consider GET operations as safe defaults
            if method == 'GET':
                # Check operation name for safe keywords
                for safe_keyword, priority in operation_priorities.items():
                    if safe_keyword in op_name.lower():
                        safe_operations.append((priority, op_name))
                        break
                else:
                    # If no safe keyword found, add with lower priority
                    safe_operations.append((10, op_name))
        
        # If no GET operations found, use the first operation
        if not safe_operations:
            return list(registry.keys())[0]
        
        # Sort by priority (lower number = higher priority) and return the safest
        safe_operations.sort(key=lambda x: x[0])
        return safe_operations[0][1]
    
    def _build_validated_python_code(self, platform_name: str, registry: Dict) -> str:
        """Generate Python code with uniform operation names and fixed f-strings"""
        
        # Get operation names for enum - NO DUPLICATES
        operation_names = list(registry.keys())
        
        # Choose SAFE default operation (prefer GET/list operations)
        safe_default_operation = self._get_safe_default_operation(registry)
        
        # Generate operation dispatcher
        dispatcher_lines = []
        for i, op_name in enumerate(operation_names):
            if i == 0:
                dispatcher_lines.append(f"        if operation == '{op_name}':")
            else:
                dispatcher_lines.append(f"        elif operation == '{op_name}':")
            dispatcher_lines.append(f"            return await self._execute_{op_name}(session, headers, base_url, query_data, params)")
        
        dispatcher_code = '\n'.join(dispatcher_lines)
        
        # Generate operation methods with FIXED f-string formatting
        operation_methods = []
        for op_name, op_info in registry.items():
            method_code = self._generate_fixed_operation_method(
                op_name, op_info['method'], op_info['endpoint'], op_info['description']
            )
            operation_methods.append(method_code)
        
        methods_code = '\n\n'.join(operation_methods)
        
        # Get platform-specific configurations
        base_url = self._get_platform_base_url(platform_name)
        platform_headers = self._get_platform_headers(platform_name)
        auth_code = self._get_auth_code(platform_name)
        
        # Build complete code
        ops_enum = json.dumps(operation_names, indent=36).replace('\n', '\n                                 ')
        
        code = f'''"""
{platform_name} Integration Node
=======================
{platform_name} integration for AgentBuilder
Generated with {len(registry)} validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class {platform_name.title().replace(" ", "")}IntegrationNode(BaseNode):
    """{platform_name} integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = '{base_url}'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_name.lower()}_integration",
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
                        "api_credentials": {{
                            "type": "string", 
                            "title": "{platform_name} API Credentials",
                            "description": "Your {platform_name} API credentials",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": {ops_enum},
                            "default": "{safe_default_operation}",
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
                        "name": "Example {safe_default_operation}",
                        "description": "Example {platform_name} operation",
                        "config": {{
                            "operation": "{safe_default_operation}"
                        }}
                    }}
                ],
                defaults={{
                    "operation": "{safe_default_operation}",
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
            
            # Smart operation detection from user input or config (Razorpay pattern)
            operation = query_data.get('tool_name') or self.config.get('operation', 'default_operation')
            if not operation:
                user_input = query_data.get('user_input', '').lower()
                # Platform-specific operation detection can be added here
                operation = 'default_operation'

            # Get configuration  
            api_token = self.config.get('api_token', '')
            api_credentials = self.config.get('api_credentials', '')
            
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            # Validate inputs (support both formats for compatibility)
            if not api_token and not api_credentials:
                return {{
                    'success': False,
                    'error': '{platform_name} API credentials are required',
                    'operation': operation
                }}
                
            # Validate operation is supported
            supported_operations = {operation_names}
            if operation not in supported_operations:
                return {{
                    'success': False,
                    'error': f'Unsupported operation: {{operation}}. Supported operations: {{list(supported_operations)}}',
                    'operation': operation,
                    'supported_operations': list(supported_operations)
                }}

            # Setup headers with proper authentication
            {auth_code}

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)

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

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:


        """Execute specific {platform_name} operation"""
        base_url = '{base_url}'

{dispatcher_code}
        else:
            return {{

                
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation
            }}

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'default_operation')




        # Generate smart examples based on operation type
        
        return f"""
# {platform_name} Integration - {{operation}} (with Smart Business Logic)
import aiohttp

api_token = "{{self.config.get('api_token', 'YOUR_API_TOKEN')}}"
{auth_code}

# Execute {{operation}} operation with smart features
async with aiohttp.ClientSession() as session:
    # Smart parameters with business logic
    params = {{
        # The integration automatically handles:
        # - AgentBuilder workspace creation (for databases)
        # - Parent page relationships  
        # - Parameter format conversion
        # - Success/error logging
    }}
    
    result = await execute_operation(session, headers, '{{operation}}', params)
    print(f"Result: {result}")
"""

{methods_code}'''
        
        return code
    
    def _generate_fixed_operation_method(self, op_name: str, method: str, endpoint: str, description: str) -> str:
        """Generate operation method with SMART BUSINESS LOGIC"""
        
        # Add smart business logic based on operation type
        smart_logic = self._get_smart_business_logic(op_name, method, endpoint)
        
        # Ensure smart_logic substitutes {op_name} with actual operation name
        if smart_logic and '{op_name}' in smart_logic:
            smart_logic = smart_logic.replace('{op_name}', op_name)
        
        return f"""    async def _execute_{op_name}(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        \"\"\"{description}\"\"\"
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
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
                        'error': f'Required parameter {{{{param}}}} not provided for {op_name}',
                        'operation': '{op_name}',
                        'required_parameters': path_params
                    }}
            
            url = f'{{base_url}}{{endpoint}}'
            
            # Make API request
            request_kwargs = {{'url': url, 'headers': headers}}
            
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
                    
                    # Add success logging for important operations
                    {self._get_success_logging(op_name)}
                    
                    return {{
                        'success': True,
                        'operation': '{op_name}',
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
                        'error': f'{op_name} failed: {{error_msg}}',
                        'status_code': response.status,
                        'operation': '{op_name}',
                        'url': url,
                        'method': '{method}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} error: {{str(e)}}',
                'operation': '{op_name}'
            }}"""
    
    def _get_platform_base_url(self, platform_name: str) -> str:
        """Get base URL for a specific platform"""
        platform_lower = platform_name.lower()
        
        if 'notion' in platform_lower:
            return 'https://api.notion.com'
        elif 'zoho' in platform_lower or 'books' in platform_lower:
            return 'https://books.zoho.com/api/v3'
        elif 'razorpay' in platform_lower:
            return 'https://api.razorpay.com'
        else:
            return f'https://api.{platform_lower}.com'
    
    def _get_auth_code(self, platform_name: str) -> str:
        """Get platform-specific authentication code using auto-detector"""
        try:
            # Use the new auth detector for accurate authentication
            auth_code = self.auth_detector.generate_auth_code(platform_name)
            return auth_code
        except Exception as e:
            print(f"⚠️ Auth detector failed, using fallback: {e}")
            # Fallback to basic patterns
            platform_lower = platform_name.lower()
            
            if 'zoho' in platform_lower:
                return """# Use api_credentials or fallback to api_token
            auth_token = api_credentials or api_token
            headers = {
                'Authorization': f'Zoho-oauthtoken {{auth_token}}',
                'Content-Type': 'application/json'
            }"""
            elif any(word in platform_lower for word in ['razorpay', 'stripe', 'paypal']):
                return """# Basic Auth for payment platforms
            import base64
            auth_creds = api_credentials or api_token
            if ':' in auth_creds:
                api_key, api_secret = auth_creds.split(':', 1)
                auth_string = base64.b64encode(f"{api_key}:{api_secret}".encode()).decode()
                headers = {{
                    'Authorization': f'Basic {{auth_string}}',
                    'Content-Type': 'application/json'
                }}
            else:
                return {{
                    'success': False,
                    'error': f'{platform_name} requires API credentials in format: key:secret'
                }}"""
            else:
                return """# Use api_credentials or fallback to api_token
            auth_token = api_credentials or api_token
            headers = {{
                'Authorization': f'Bearer {{auth_token}}',
                'Content-Type': 'application/json'
            }}"""
    
    def _final_validation(self, py_code: str, json_doc: List, registry: Dict) -> Dict:
        """Final validation to ensure everything is correct"""
        validation = {
            'valid': True,
            'checks': {},
            'errors': []
        }
        
        # Check all operations are in code
        for op_name in registry.keys():
            if f"_execute_{op_name}" not in py_code:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} missing in code")
        
        # Check JSON has all operations
        json_ops = [op['name'] for op in json_doc]
        for op_name in registry.keys():
            if op_name not in json_ops:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} missing in JSON")
        
        # Check for duplicates in enum
        import re
        enum_match = re.search(r'"enum":\s*\[(.*?)\]', py_code, re.DOTALL)
        if enum_match:
            enum_content = enum_match.group(1)
            operations_in_enum = re.findall(r'"([^"]+)"', enum_content)
            if len(operations_in_enum) != len(set(operations_in_enum)):
                validation['valid'] = False
                validation['errors'].append("Duplicate operations found in enum")
        
        validation['checks'] = {
            'operations_in_registry': len(registry),
            'operations_in_json': len(json_doc),
            'operations_in_code': py_code.count("async def _execute_"),
            'all_uniform': validation['valid'],
            'no_duplicates': len(set(json_ops)) == len(json_ops)
        }
        
        return validation
    
    def _get_smart_business_logic(self, op_name: str, method: str, endpoint: str) -> str:
        """Generate smart business logic based on operation type"""
        
        if 'create_pages' in op_name:
            return f"""            # Smart page creation logic
            page_parent_id = params.pop('parent_page_id', None)
            database_id = params.pop('database_id', None) or self.config.get('database_id')
            
            if page_parent_id:
                params['parent'] = {{'page_id': page_parent_id}}
                print(f"[{op_name}] Creating page under specified parent page: {{page_parent_id}}")
            elif database_id:
                params['parent'] = {{'database_id': database_id}}
                print(f"[{op_name}] Creating page in database: {{database_id}}")
            else:
                print(f"[{op_name}] WARNING: No parent specified for page creation")
            
            # Add title formatting
            if 'title' in params:
                title = params.pop('title')
                params['properties'] = {{{{
                    'Page': {{{{
                        'title': [{{{{
                            'text': {{'content': title}}
                        }}}}]
                    }}}}
                }}}}"""
        
        elif 'create_databases' in op_name:
            return f"""            # Smart database creation with AgentBuilder workspace
            if 'parent' not in params and 'parent_page_id' not in params:
                parent_page_id = self.config.get('parent_page_id')
                if not parent_page_id:
                    print(f"[{op_name}] No parent specified. Creating/finding AgentBuilder workspace...")
                    
                    # Search for existing AgentBuilder Workspace
                    search_url = f'{{base_url}}/search'
                    search_params = {{
                        'query': 'AgentBuilder',
                        'filter': {{'value': 'page', 'property': 'object'}}
                    }}
                    
                    async with session.post(search_url, headers=headers, json=search_params) as search_resp:
                        if search_resp.status < 400:
                            search_data = await search_resp.json()
                            results = search_data.get('results', [])
                            
                            agentbuilder_page_id = None
                            for page in results:
                                page_props = page.get('properties', {{}})
                                for prop_name, prop_data in page_props.items():
                                    if prop_data.get('type') == 'title':
                                        title_array = prop_data.get('title', [])
                                        if title_array:
                                            title = title_array[0].get('plain_text', '')
                                            if title == 'AgentBuilder Workspace':
                                                agentbuilder_page_id = page.get('id')
                                                print(f"[{op_name}] ✅ Found existing AgentBuilder Workspace")
                                                break
                                if agentbuilder_page_id:
                                    break
                            
                            if not agentbuilder_page_id:
                                print(f"[{op_name}] 🔨 Creating AgentBuilder Workspace...")
                                # Create workspace logic would go here
                                
                            if agentbuilder_page_id:
                                params['parent'] = {{'type': 'page_id', 'page_id': agentbuilder_page_id}}
                                print(f"[{op_name}] 📍 Database will be created in AgentBuilder Workspace")
            
            elif 'parent_page_id' in params:
                parent_page_id = params.pop('parent_page_id')
                params['parent'] = {{'type': 'page_id', 'page_id': parent_page_id}}
            
            # Handle database title
            if 'title' in params and 'title' not in params:
                title = params.pop('title', 'New Database')
                params['title'] = [{{'type': 'text', 'text': {{'content': title}}}}]
            elif 'database_name' in params:
                db_name = params.pop('database_name')
                params['title'] = [{{'type': 'text', 'text': {{'content': db_name}}}}]
            
            # Ensure basic properties
            if 'properties' not in params:
                params['properties'] = {{'Name': {{'title': {{}}}}}}"""
        
        elif 'create_comments' in op_name:
            return """            # Smart comment creation
            if 'page_id' in params and 'parent' not in params:
                params['parent'] = {{'page_id': params.pop('page_id')}}
                print(f"[{op_name}] Using page_id as parent")
            
            if 'text' in params and 'rich_text' not in params:
                params['rich_text'] = [{{
                    'type': 'text',
                    'text': {{'content': params.pop('text')}}
                }}]
                print(f"[{op_name}] Formatted text as rich_text")"""
        
        elif 'create_search' in op_name:
            return """            # Smart search with fallback
            if 'query' not in params and 'title' in params:
                params['query'] = params.pop('title')
                print(f"[{op_name}] Using title as query: {{params['query']}}")"""
        
        elif 'create_query' in op_name:
            return """            # Smart database query
            if 'database_id' not in params:
                database_id = self.config.get('database_id')
                if database_id:
                    params['database_id'] = database_id
                    print(f"[{op_name}] Using database_id from config: {{database_id}}")"""
        
        else:
            return f"""            # Standard parameter processing
            print(f"[{op_name}] Processing {len(params)} parameters")"""
    
    def _get_success_logging(self, op_name: str) -> str:
        """Generate success logging based on operation type"""
        
        if 'create_pages' in op_name:
            return f"""page_id = data.get('id')
                    page_url = data.get('url')
                    if page_id:
                        print(f"[{op_name}] ✅ Page created successfully: {{page_id}}")
                        print(f"[{op_name}] 📄 Page URL: {{page_url}}")"""
        
        elif 'create_databases' in op_name:
            return f"""db_id = data.get('id')
                    db_url = data.get('url')
                    if db_id:
                        print(f"[{op_name}] ✅ Database created successfully: {{db_id}}")
                        print(f"[{op_name}] 📊 Database URL: {{db_url}}")
                        print(f"[{op_name}] 🔖 Bookmark this database for easy access!")"""
        
        else:
            return f"""print(f"[{op_name}] ✅ Operation completed successfully")"""
    
    async def _generate_with_smart_parser(self, platform_name: str, documentation_url: Optional[str] = None) -> Dict[str, Any]:
        """
        NEW: Generate integration using SMART API Documentation Parser
        
        This method:
        1. Automatically discovers API endpoints from documentation
        2. Extracts correct URLs and required fields
        3. Detects authentication patterns
        4. Generates working integration with 60%+ success rate
        """
        print(f"🧠 SMART GENERATION: Analyzing {platform_name} API documentation...")
        
        try:
            # Use smart parser instance
            parser = self.api_parser
            
            # Parse API documentation automatically
            api_info = await parser.parse_api_documentation(
                platform_name=platform_name,
                doc_url=documentation_url
            )
            
            if not api_info.get('success'):
                print(f"⚠️ Smart parsing failed: {api_info.get('error')}")
                # Fallback to existing method
                return await self._fallback_to_existing_method(platform_name, documentation_url)
            
            print(f"✅ SMART PARSING SUCCESS:")
            print(f"   📊 Found {api_info['total_endpoints']} endpoints")
            print(f"   🔗 Base URL: {api_info.get('base_url', 'auto-detected')}")
            print(f"   🔐 Auth: {api_info.get('authentication', {}).get('type', 'auto-detected')}")
            
            # Convert parsed endpoints to our capabilities format
            smart_capabilities = self._convert_api_info_to_capabilities(api_info)
            
            # Generate integration with enhanced information
            result = self._generate_with_validation_and_json(platform_name, smart_capabilities)
            
            # Enhance result with smart parser information
            if result.get('success'):
                result['smart_parsing'] = {
                    'source': api_info.get('source'),
                    'base_url': api_info.get('base_url'),
                    'authentication': api_info.get('authentication'),
                    'total_endpoints_discovered': api_info['total_endpoints'],
                    'success_rate_expected': '60%+'
                }
                
                result['message'] = f'🚀 Generated {platform_name} integration using SMART PARSER with {len(smart_capabilities)} auto-discovered operations'
            
            return result
            
        except Exception as e:
            print(f"❌ Smart generation error: {str(e)}")
            return await self._fallback_to_existing_method(platform_name, documentation_url)
    
    def _convert_api_info_to_capabilities(self, api_info: Dict) -> List[Dict]:
        """Convert smart parser output to capabilities format"""
        capabilities = []
        
        for endpoint in api_info.get('endpoints', []):
            capability = {
                'operation': endpoint.get('operation', 'unknown_operation'),
                'method': endpoint.get('method', 'GET'),
                'endpoint': endpoint.get('endpoint', '/'),
                'description': endpoint.get('description', f"{endpoint.get('operation', 'Operation')} for {api_info.get('title', 'API')}"),
                'parameters': endpoint.get('parameters', {}),
                'category': self._categorize_endpoint(endpoint),
                'source': 'smart_parser'
            }
            
            # Add request body parameters if available
            if endpoint.get('request_body'):
                capability['parameters'].update(endpoint['request_body'])
            
            # Add metadata for enhanced generation
            capability['_metadata'] = {
                'operation_id': endpoint.get('operation_id'),
                'summary': endpoint.get('summary'),
                'tags': endpoint.get('tags', []),
                'responses': endpoint.get('responses', {}),
                'auth_required': api_info.get('authentication', {}).get('type') != 'none'
            }
            
            capabilities.append(capability)
        
        print(f"🔄 Converted {len(capabilities)} endpoints to capabilities")
        return capabilities
    
    def _categorize_endpoint(self, endpoint: Dict) -> str:
        """Categorize endpoint based on method and path"""
        method = endpoint.get('method', 'GET')
        path = endpoint.get('endpoint', '')
        operation = endpoint.get('operation', '')
        
        # Determine category based on operation patterns
        if any(word in operation.lower() for word in ['create', 'add', 'new']):
            return 'Create Operations'
        elif any(word in operation.lower() for word in ['update', 'edit', 'modify', 'patch']):
            return 'Update Operations'
        elif any(word in operation.lower() for word in ['delete', 'remove']):
            return 'Delete Operations'
        elif any(word in operation.lower() for word in ['list', 'get', 'fetch', 'retrieve']):
            return 'Read Operations'
        elif any(word in operation.lower() for word in ['search', 'query', 'find']):
            return 'Search Operations'
        else:
            return 'General Operations'
    
    async def _fallback_to_existing_method(self, platform_name: str, documentation_url: Optional[str] = None) -> Dict[str, Any]:
        """Fallback to existing generation method if smart parser fails"""
        print(f"🔄 Falling back to existing method for {platform_name}")
        
        try:
            # Use existing Complete Integration Builder
            builder = CompleteIntegrationBuilder()
            result = builder.build_complete_integration(
                platform_name=platform_name,
                documentation_url=documentation_url,
                enable_validation=True,
                enable_testing=True
            )
            
            if result.get('success'):
                print(f"✅ Fallback method succeeded!")
                return result
            else:
                print(f"❌ Fallback method failed: {result.get('error')}")
                
        except Exception as e:
            print(f"❌ Fallback method error: {str(e)}")
        
        # Final fallback - create basic integration
        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_operations': 1,
            'files': {
                f'{platform_name.lower()}_integration.py': self._generate_basic_integration(platform_name),
                f'{platform_name.lower()}.json': json.dumps([{
                    "name": "default_operation",
                    "description": f"Default {platform_name} operation",
                    "parameters": {}
                }], indent=2),
                'requirements.txt': 'aiohttp>=3.8.0\npython-dateutil>=2.8.0'
            },
            'output_path': f"generated_agents/{platform_name.lower()}",
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'basic_fallback',
            'message': f'Generated basic {platform_name} integration (fallback mode)'
        }
    
    def _generate_basic_integration(self, platform_name: str) -> str:
        """Generate basic integration as final fallback"""
        return f'''"""
{platform_name} Integration Node - Basic Version
===============================================
Basic integration generated as fallback
"""

from typing import Dict, Any
import aiohttp
import json
from datetime import datetime

class {platform_name.title()}IntegrationNode:
    """{platform_name} integration node"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get base URL for {platform_name}"""
        return f"https://api.{{platform_name.lower()}}.com"
    
    async def execute(self, operation: str, params: Dict = None) -> Dict:
        """Execute {platform_name} operation"""
        try:
            params = params or {{}}
            headers = {{
                'Authorization': f'Bearer {{self.config.get("api_token", "")}}',
                'Content-Type': 'application/json'
            }}
            
            # Basic operation handling
            if operation == 'default_operation':
                url = f"{{self.base_url}}/default"
                
                async with aiohttp.ClientSession() as session:
                    async with session.get(url, headers=headers) as response:
                        if response.status < 400:
                            data = await response.json()
                            return {{'success': True, 'data': data}}
                        else:
                            error = await response.text()
                            return {{'success': False, 'error': error}}
            
            return {{'success': False, 'error': f'Unknown operation: {{operation}}'}}
            
        except Exception as e:
            return {{'success': False, 'error': str(e)}}
'''

    def _create_perfect_razorpay_template_DISABLED(self, platform_name: str, operations: list) -> str:
        """Create PERFECT Razorpay-style template with NO syntax issues"""
        
        class_name = platform_name.replace(' ', '') + "IntegrationNode"
        ops_list = [op['name'] for op in operations]
        first_op = ops_list[0] if ops_list else 'default_op'
        
        # Platform-specific base URL
        if 'zoho' in platform_name.lower():
            if 'books' in platform_name.lower():
                base_url = 'https://books.zoho.com/api/v3'
            else:
                base_url = 'https://desk.zoho.in/api/v1'
        elif 'notion' in platform_name.lower():
            base_url = 'https://api.notion.com/v1'  
        elif 'slack' in platform_name.lower():
            base_url = 'https://slack.com/api'
        else:
            base_url = 'https://api.' + platform_name.lower().replace(' ', '') + '.com/v1'
        
        # Build ops enum
        ops_enum = '\\n'.join(['                                     "' + op + '",' for op in ops_list[:-1]]) + '\\n                                     "' + ops_list[-1] + '"'
        
        # Build dispatcher
        dispatcher_parts = []
        for i, op in enumerate(operations):
            if i == 0:
                dispatcher_parts.append('        if operation == "' + op['name'] + '":')
            else:
                dispatcher_parts.append('        elif operation == "' + op['name'] + '":')
            dispatcher_parts.append('            return await self._' + op['name'] + '(session, headers, base_url, query_data, params)')
        dispatcher = '\\n'.join(dispatcher_parts)
        
        # Build methods
        methods = []
        for op in operations:
            method = self._build_perfect_method(op)
            methods.append(method)
        all_methods = '\\n\\n'.join(methods)
        
        # Use triple quotes to avoid escaping issues
        return f'''"""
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
            print(f"[{platform_name.upper()} DEBUG] inputs: {inputs}")
            print(f"[{platform_name.upper()} DEBUG] query_data: {query_data}")
            print(f"[{platform_name.upper()} DEBUG] operation extracted: {operation}")
            print(f"[{platform_name.upper()} DEBUG] config operation: {self.config.get('operation', 'N/A')}")
            print(f"[{platform_name.upper()} DEBUG] params: {params}")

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
            if 'zoho' in '{platform_name}'.lower():
                auth_token = api_credentials
                headers = {{
                    'Authorization': f'Zoho-oauthtoken {{auth_token}}',
                    'Content-Type': 'application/json'
                }}
            elif 'notion' in '{platform_name}'.lower():
                auth_token = api_credentials
                headers = {{
                    'Authorization': f'Bearer {{auth_token}}',
                    'Content-Type': 'application/json',
                    'Notion-Version': '2022-06-28'
                }}
            else:
                auth_token = api_credentials
                headers = {{
                    'Authorization': f'Bearer {{auth_token}}',
                    'Content-Type': 'application/json'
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

{all_methods}
'''

    def _build_perfect_method(self, operation: dict) -> str:
        """Build perfect operation method"""
        name = operation['name']
        method = operation['method']
        endpoint = operation['endpoint']
        
        return f'''    async def _{name}(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute {name.replace('_', ' ').title()} operation"""
        try:
            # Build endpoint URL
            endpoint = '{endpoint}'
            
            # Handle path parameters
            import re
            path_params = re.findall(r'\\{{([^}}]+)\\}}', endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace(f'{{{{{{param_name}}}}}}', str(value))
                else:
                    return {{
                        'success': False,
                        'error': f'Required parameter {{param_name}} not provided for {name}',
                        'operation': '{name}',
                        'required_parameters': path_params
                    }}
            
            url = base_url + endpoint
            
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
                        'operation': '{name}',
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
                        'error': f'{name} failed: {{error_msg}}',
                        'status_code': response.status,
                        'operation': '{name}',
                        'url': url,
                        'method': '{method}'
                    }}
                    
        except Exception as e:
            return {{
                'success': False,
                'error': f'{name} error: {{str(e)}}',
                'operation': '{name}'
            }}'''
