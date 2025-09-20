"""
Notion Integration Node
=======================
Notion integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class NotionIntegrationNode(BaseNode):
    """Notion integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="notion_integration",
          name="Notion Integration", 
          category=NodeCategory.INTEGRATION,
          description="Interact with Notion APIs",
          icon="notion",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the Notion operation"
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
                  description="Notion API response"
              ),
              NodePort(
                  id="error",
                  name="Error",
                  type="object",
                  description="Error information if operation fails"
              )
          ],
          config=NodeConfig(
              schema={
                  "type": "object",
                  "properties": {
                      "api_token": {
                          "type": "string",
                          "title": "Notion API Token",
                          "description": "Your Notion API token",
                          "format": "password"
                      },
                      "operation": {
                          "type": "string",
                          "enum": [
                                                                     "list_databases",
                                                                     "create_database",
                                                                     "retrieve_database",
                                                                     "query_database",
                                                                     "update_database",
                                                                     "create_page",
                                                                     "retrieve_page",
                                                                     "update_page",
                                                                     "retrieve_page_property",
                                                                     "create_block",
                                                                     "retrieve_block",
                                                                     "update_block",
                                                                     "delete_block",
                                                                     "list_block_children",
                                                                     "append_block_children",
                                                                     "list_users",
                                                                     "retrieve_user",
                                                                     "search",
                                                                     "create_comment",
                                                                     "list_comments"
                                 ],
                          "default": "list_databases",
                          "title": "Operation",
                          "description": "The Notion API operation to perform"
                      },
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
                      },
                      "retry_attempts": {
                          "type": "integer",
                          "title": "Retry Attempts",
                          "description": "Number of retry attempts for failed requests",
                          "minimum": 0,
                          "maximum": 5,
                          "default": 3
                      },
                      "timeout_seconds": {
                          "type": "integer",
                          "title": "Request Timeout",
                          "description": "Request timeout in seconds",
                          "minimum": 1,
                          "maximum": 300,
                          "default": 30
                      }
                  },
                  "required": ["api_token", "operation"],
                  "additionalProperties": False
              },
              examples=[
                  {
                      "name": "Example list_databases",
                      "description": "Example Notion operation",
                      "config": {
                          "operation": "list_databases"
                      }
                  }
              ],
              defaults={
                  "operation": "list_databases",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Notion API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})

            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'list_databases')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            if not api_token:
                return {
                    'success': False,
                    'error': 'Notion API token is required',
                    'operation': operation
                }

            # Setup headers
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json', 'Notion-Version': '2022-06-28'
            }

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)

                        if result.get('success', False):
                            return {
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }
                        else:
                            return {
                                'error': result,
                                'status': 'error', 
                                'execution_time': datetime.now().isoformat()
                            }

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'success': False,
                        'error': f'Request timeout after {timeout_seconds} seconds',
                        'operation': operation
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'success': False,
                        'error': f'Operation failed: {str(e)}',
                        'operation': operation
                    }

        except Exception as e:
            return {
                'success': False,
                'error': f'Notion integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Notion operation"""
        base_url = 'https://api.notion.com'

        if operation == 'list_databases':
            return await self._list_databases(session, headers, base_url, query_data)
        elif operation == 'create_database':
            return await self._create_database(session, headers, base_url, query_data)
        elif operation == 'retrieve_database':
            return await self._retrieve_database(session, headers, base_url, query_data)
        elif operation == 'query_database':
            return await self._query_database(session, headers, base_url, query_data)
        elif operation == 'update_database':
            return await self._update_database(session, headers, base_url, query_data)
        elif operation == 'create_page':
            return await self._create_page(session, headers, base_url, query_data)
        elif operation == 'retrieve_page':
            return await self._retrieve_page(session, headers, base_url, query_data)
        elif operation == 'update_page':
            return await self._update_page(session, headers, base_url, query_data)
        elif operation == 'retrieve_page_property':
            return await self._retrieve_page_property(session, headers, base_url, query_data)
        elif operation == 'create_block':
            return await self._create_block(session, headers, base_url, query_data)
        elif operation == 'retrieve_block':
            return await self._retrieve_block(session, headers, base_url, query_data)
        elif operation == 'update_block':
            return await self._update_block(session, headers, base_url, query_data)
        elif operation == 'delete_block':
            return await self._delete_block(session, headers, base_url, query_data)
        elif operation == 'list_block_children':
            return await self._list_block_children(session, headers, base_url, query_data)
        elif operation == 'append_block_children':
            return await self._append_block_children(session, headers, base_url, query_data)
        elif operation == 'list_users':
            return await self._list_users(session, headers, base_url, query_data)
        elif operation == 'retrieve_user':
            return await self._retrieve_user(session, headers, base_url, query_data)
        elif operation == 'search':
            return await self._search(session, headers, base_url, query_data)
        elif operation == 'create_comment':
            return await self._create_comment(session, headers, base_url, query_data)
        elif operation == 'list_comments':
            return await self._list_comments(session, headers, base_url, query_data)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node"""
        operation = self.config.get('operation', 'list_databases')
        return f'''
# Notion Integration - {operation}
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
headers = {{
    'Authorization': f'Bearer {{api_token}}',
    'Content-Type': 'application/json', 'Notion-Version': '2022-06-28'
}}

# Execute {operation} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {operation}
    pass
'''

    async def _list_databases(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.get(f"{base_url}/v1/databases", headers=headers) as response:
            return await response.json()

    async def _create_database(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.post(f"{base_url}/v1/databases", headers=headers, json=query_data) as response:
            return await response.json()

    async def _retrieve_database(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        database_id = query_data.get('database_id')
        async with session.get(f"{base_url}/v1/databases/{database_id}", headers=headers) as response:
            return await response.json()

    async def _query_database(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        database_id = query_data.get('database_id')
        async with session.post(f"{base_url}/v1/databases/{database_id}/query", headers=headers, json=query_data) as response:
            return await response.json()

    async def _update_database(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        database_id = query_data.get('database_id')
        async with session.patch(f"{base_url}/v1/databases/{database_id}", headers=headers, json=query_data) as response:
            return await response.json()

    async def _create_page(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.post(f"{base_url}/v1/pages", headers=headers, json=query_data) as response:
            return await response.json()

    async def _retrieve_page(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        page_id = query_data.get('page_id')
        async with session.get(f"{base_url}/v1/pages/{page_id}", headers=headers) as response:
            return await response.json()

    async def _update_page(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        page_id = query_data.get('page_id')
        async with session.patch(f"{base_url}/v1/pages/{page_id}", headers=headers, json=query_data) as response:
            return await response.json()

    async def _retrieve_page_property(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        page_id = query_data.get('page_id')
        property_id = query_data.get('property_id')
        async with session.get(f"{base_url}/v1/pages/{page_id}/properties/{property_id}", headers=headers) as response:
            return await response.json()

    async def _create_block(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.post(f"{base_url}/v1/blocks", headers=headers, json=query_data) as response:
            return await response.json()

    async def _retrieve_block(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        block_id = query_data.get('block_id')
        async with session.get(f"{base_url}/v1/blocks/{block_id}", headers=headers) as response:
            return await response.json()

    async def _update_block(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        block_id = query_data.get('block_id')
        async with session.patch(f"{base_url}/v1/blocks/{block_id}", headers=headers, json=query_data) as response:
            return await response.json()

    async def _delete_block(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        block_id = query_data.get('block_id')
        async with session.delete(f"{base_url}/v1/blocks/{block_id}", headers=headers) as response:
            return await response.json()

    async def _list_block_children(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        block_id = query_data.get('block_id')
        async with session.get(f"{base_url}/v1/blocks/{block_id}/children", headers=headers) as response:
            return await response.json()

    async def _append_block_children(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        block_id = query_data.get('block_id')
        async with session.patch(f"{base_url}/v1/blocks/{block_id}/children", headers=headers, json=query_data) as response:
            return await response.json()

    async def _list_users(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.get(f"{base_url}/v1/users", headers=headers) as response:
            return await response.json()

    async def _retrieve_user(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        user_id = query_data.get('user_id')
        async with session.get(f"{base_url}/v1/users/{user_id}", headers=headers) as response:
            return await response.json()

    async def _search(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.post(f"{base_url}/v1/search", headers=headers, json=query_data) as response:
            return await response.json()

    async def _create_comment(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.post(f"{base_url}/v1/comments", headers=headers, json=query_data) as response:
            return await response.json()

    async def _list_comments(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        async with session.get(f"{base_url}/v1/comments", headers=headers) as response:
            return await response.json()