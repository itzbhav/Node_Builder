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
                      "api_credentials": {
                          "type": "string",
                          "title": "Notion API Credentials",
                          "description": "Your Notion credentials",
                          "format": "password"
                      },
                      "operation": {
                          "type": "string",
                          "enum": [
                                     "list_users",
                                     "get_user",
                                     "create_user",
                                     "update_user",
                                     "delete_user",
                                     "activate_user",
                                     "deactivate_user",
                                     "list_organizations",
                                     "get_organization",
                                     "create_organization",
                                     "update_organization",
                                     "delete_organization",
                                     "list_projects",
                                     "get_project",
                                     "create_project",
                                     "update_project",
                                     "delete_project",
                                     "clone_project",
                                     "list_teams",
                                     "get_team",
                                     "create_team",
                                     "update_team",
                                     "delete_team",
                                     "merge_teams",
                                     "list_pages",
                                     "get_page",
                                     "create_page",
                                     "update_page",
                                     "delete_page",
                                     "clone_page",
                                     "list_databases",
                                     "get_database",
                                     "create_database",
                                     "update_database",
                                     "delete_database",
                                     "list_page_blocks",
                                     "get_block",
                                     "create_block",
                                     "update_block",
                                     "delete_block"
                                 ],
                          "default": "list_users",
                          "title": "Operation",
                          "description": "The Notion API operation to perform"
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
                  "required": ["api_credentials", "operation"],
                  "additionalProperties": False
              },
              examples=[
                  {
                      "name": "Example list_users",
                      "description": "Example Notion operation",
                      "config": {
                          "operation": "list_users"
                      }
                  }
              ],
              defaults={
                  "operation": "list_users",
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
            params = query_data.get('parameters', {})
            
            # Smart operation detection from user input or config
            operation = query_data.get('tool_name')
            if not operation:
                operation = self.config.get('operation', 'list_users')
            
            # Debug logging
            print(f"[NOTION DEBUG] inputs: {inputs}")
            print(f"[NOTION DEBUG] query_data: {query_data}")
            print(f"[NOTION DEBUG] operation extracted: {operation}")
            print(f"[NOTION DEBUG] config operation: {self.config.get('operation', 'N/A')}")
            print(f"[NOTION DEBUG] params: {params}")

            # Get configuration
            api_credentials = self.config.get('api_credentials', '')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_credentials:
                return {
                    'success': False,
                    'error': 'Notion API credentials required',
                    'operation': operation
                }

            # Setup headers - platform specific
            auth_token = api_credentials
            headers = {
                "Authorization": "Bearer " + str(auth_token),
                "Content-Type": "application/json",
                "Notion-Version": "2022-06-28"
            }

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)
                        print(result)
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

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node (REQUIRED METHOD)"""
        operation = self.config.get('operation', 'list_users')
        return f"""
# Notion Integration - {operation}
import aiohttp

api_token = "{self.config.get('api_credentials', 'YOUR_API_TOKEN')}"
headers = {
    'Authorization': f'Bearer {api_token}',
    'Content-Type': 'application/json'
}

# Execute {operation} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {operation}
    pass
"""

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific Notion operation"""
        base_url = 'https://api.notion.com/v1'

        if operation == "list_users":
            return await self._list_users(session, headers, base_url, query_data, params)
        elif operation == "get_user":
            return await self._get_user(session, headers, base_url, query_data, params)
        elif operation == "create_user":
            return await self._create_user(session, headers, base_url, query_data, params)
        elif operation == "update_user":
            return await self._update_user(session, headers, base_url, query_data, params)
        elif operation == "delete_user":
            return await self._delete_user(session, headers, base_url, query_data, params)
        elif operation == "activate_user":
            return await self._activate_user(session, headers, base_url, query_data, params)
        elif operation == "deactivate_user":
            return await self._deactivate_user(session, headers, base_url, query_data, params)
        elif operation == "list_organizations":
            return await self._list_organizations(session, headers, base_url, query_data, params)
        elif operation == "get_organization":
            return await self._get_organization(session, headers, base_url, query_data, params)
        elif operation == "create_organization":
            return await self._create_organization(session, headers, base_url, query_data, params)
        elif operation == "update_organization":
            return await self._update_organization(session, headers, base_url, query_data, params)
        elif operation == "delete_organization":
            return await self._delete_organization(session, headers, base_url, query_data, params)
        elif operation == "list_projects":
            return await self._list_projects(session, headers, base_url, query_data, params)
        elif operation == "get_project":
            return await self._get_project(session, headers, base_url, query_data, params)
        elif operation == "create_project":
            return await self._create_project(session, headers, base_url, query_data, params)
        elif operation == "update_project":
            return await self._update_project(session, headers, base_url, query_data, params)
        elif operation == "delete_project":
            return await self._delete_project(session, headers, base_url, query_data, params)
        elif operation == "clone_project":
            return await self._clone_project(session, headers, base_url, query_data, params)
        elif operation == "list_teams":
            return await self._list_teams(session, headers, base_url, query_data, params)
        elif operation == "get_team":
            return await self._get_team(session, headers, base_url, query_data, params)
        elif operation == "create_team":
            return await self._create_team(session, headers, base_url, query_data, params)
        elif operation == "update_team":
            return await self._update_team(session, headers, base_url, query_data, params)
        elif operation == "delete_team":
            return await self._delete_team(session, headers, base_url, query_data, params)
        elif operation == "merge_teams":
            return await self._merge_teams(session, headers, base_url, query_data, params)
        elif operation == "list_pages":
            return await self._list_pages(session, headers, base_url, query_data, params)
        elif operation == "get_page":
            return await self._get_page(session, headers, base_url, query_data, params)
        elif operation == "create_page":
            return await self._create_page(session, headers, base_url, query_data, params)
        elif operation == "update_page":
            return await self._update_page(session, headers, base_url, query_data, params)
        elif operation == "delete_page":
            return await self._delete_page(session, headers, base_url, query_data, params)
        elif operation == "clone_page":
            return await self._clone_page(session, headers, base_url, query_data, params)
        elif operation == "list_databases":
            return await self._list_databases(session, headers, base_url, query_data, params)
        elif operation == "get_database":
            return await self._get_database(session, headers, base_url, query_data, params)
        elif operation == "create_database":
            return await self._create_database(session, headers, base_url, query_data, params)
        elif operation == "update_database":
            return await self._update_database(session, headers, base_url, query_data, params)
        elif operation == "delete_database":
            return await self._delete_database(session, headers, base_url, query_data, params)
        elif operation == "list_page_blocks":
            return await self._list_page_blocks(session, headers, base_url, query_data, params)
        elif operation == "get_block":
            return await self._get_block(session, headers, base_url, query_data, params)
        elif operation == "create_block":
            return await self._create_block(session, headers, base_url, query_data, params)
        elif operation == "update_block":
            return await self._update_block(session, headers, base_url, query_data, params)
        elif operation == "delete_block":
            return await self._delete_block(session, headers, base_url, query_data, params)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    async def _list_users(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Users operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_users",
                        "operation": "list_users",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_users",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_users failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_users",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_users error: " + str(e),
                "operation": "list_users"
            }

    async def _get_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_user",
                        "operation": "get_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_user",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_user error: " + str(e),
                "operation": "get_user"
            }

    async def _create_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_user",
                        "operation": "create_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_user",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_user error: " + str(e),
                "operation": "create_user"
            }

    async def _update_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_user",
                        "operation": "update_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PUT" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PUT" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PUT"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_user",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_user error: " + str(e),
                "operation": "update_user"
            }

    async def _delete_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_user",
                        "operation": "delete_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_user",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_user error: " + str(e),
                "operation": "delete_user"
            }

    async def _activate_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Activate User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users/{id}/activate"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for activate_user",
                        "operation": "activate_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "activate_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "activate_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "activate_user",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "activate_user error: " + str(e),
                "operation": "activate_user"
            }

    async def _deactivate_user(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Deactivate User operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/users/{id}/deactivate"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for deactivate_user",
                        "operation": "deactivate_user",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "deactivate_user",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "deactivate_user failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "deactivate_user",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "deactivate_user error: " + str(e),
                "operation": "deactivate_user"
            }

    async def _list_organizations(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Organizations operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/organizations"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_organizations",
                        "operation": "list_organizations",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_organizations",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_organizations failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_organizations",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_organizations error: " + str(e),
                "operation": "list_organizations"
            }

    async def _get_organization(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Organization operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/organizations/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_organization",
                        "operation": "get_organization",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_organization",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_organization",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_organization error: " + str(e),
                "operation": "get_organization"
            }

    async def _create_organization(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Organization operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/organizations"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_organization",
                        "operation": "create_organization",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_organization",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_organization",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_organization error: " + str(e),
                "operation": "create_organization"
            }

    async def _update_organization(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Organization operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/organizations/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_organization",
                        "operation": "update_organization",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PATCH" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PATCH" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_organization",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PATCH"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_organization",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_organization error: " + str(e),
                "operation": "update_organization"
            }

    async def _delete_organization(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Organization operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/organizations/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_organization",
                        "operation": "delete_organization",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_organization",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_organization",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_organization error: " + str(e),
                "operation": "delete_organization"
            }

    async def _list_projects(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Projects operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_projects",
                        "operation": "list_projects",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_projects",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_projects failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_projects",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_projects error: " + str(e),
                "operation": "list_projects"
            }

    async def _get_project(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Project operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_project",
                        "operation": "get_project",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_project",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_project",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_project error: " + str(e),
                "operation": "get_project"
            }

    async def _create_project(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Project operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_project",
                        "operation": "create_project",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_project",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_project",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_project error: " + str(e),
                "operation": "create_project"
            }

    async def _update_project(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Project operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_project",
                        "operation": "update_project",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PUT" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PUT" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_project",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PUT"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_project",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_project error: " + str(e),
                "operation": "update_project"
            }

    async def _delete_project(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Project operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_project",
                        "operation": "delete_project",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_project",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_project",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_project error: " + str(e),
                "operation": "delete_project"
            }

    async def _clone_project(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Clone Project operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/projects/{id}/clone"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for clone_project",
                        "operation": "clone_project",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "clone_project",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "clone_project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "clone_project",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "clone_project error: " + str(e),
                "operation": "clone_project"
            }

    async def _list_teams(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Teams operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_teams",
                        "operation": "list_teams",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_teams",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_teams failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_teams",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_teams error: " + str(e),
                "operation": "list_teams"
            }

    async def _get_team(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Team operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_team",
                        "operation": "get_team",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_team",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_team",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_team error: " + str(e),
                "operation": "get_team"
            }

    async def _create_team(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Team operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_team",
                        "operation": "create_team",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_team",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_team",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_team error: " + str(e),
                "operation": "create_team"
            }

    async def _update_team(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Team operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_team",
                        "operation": "update_team",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PATCH" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PATCH" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_team",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PATCH"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_team",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_team error: " + str(e),
                "operation": "update_team"
            }

    async def _delete_team(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Team operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_team",
                        "operation": "delete_team",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_team",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_team",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_team error: " + str(e),
                "operation": "delete_team"
            }

    async def _merge_teams(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Merge Teams operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/teams/{id}/merge"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for merge_teams",
                        "operation": "merge_teams",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "merge_teams",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "merge_teams failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "merge_teams",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "merge_teams error: " + str(e),
                "operation": "merge_teams"
            }

    async def _list_pages(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Pages operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_pages",
                        "operation": "list_pages",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_pages",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_pages failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_pages",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_pages error: " + str(e),
                "operation": "list_pages"
            }

    async def _get_page(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Page operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_page",
                        "operation": "get_page",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_page",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_page failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_page",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_page error: " + str(e),
                "operation": "get_page"
            }

    async def _create_page(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Page operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_page",
                        "operation": "create_page",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_page",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_page failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_page",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_page error: " + str(e),
                "operation": "create_page"
            }

    async def _update_page(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Page operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_page",
                        "operation": "update_page",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PUT" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PUT" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_page",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PUT"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_page failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_page",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_page error: " + str(e),
                "operation": "update_page"
            }

    async def _delete_page(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Page operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_page",
                        "operation": "delete_page",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_page",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_page failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_page",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_page error: " + str(e),
                "operation": "delete_page"
            }

    async def _clone_page(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Clone Page operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}/duplicate"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for clone_page",
                        "operation": "clone_page",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "clone_page",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "clone_page failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "clone_page",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "clone_page error: " + str(e),
                "operation": "clone_page"
            }

    async def _list_databases(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Databases operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/databases"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_databases",
                        "operation": "list_databases",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_databases",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_databases failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_databases",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_databases error: " + str(e),
                "operation": "list_databases"
            }

    async def _get_database(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Database operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/databases/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_database",
                        "operation": "get_database",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_database",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_database failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_database",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_database error: " + str(e),
                "operation": "get_database"
            }

    async def _create_database(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Database operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/databases"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_database",
                        "operation": "create_database",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_database",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_database failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_database",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_database error: " + str(e),
                "operation": "create_database"
            }

    async def _update_database(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Database operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/databases/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_database",
                        "operation": "update_database",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PUT" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PUT" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_database",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PUT"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_database failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_database",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_database error: " + str(e),
                "operation": "update_database"
            }

    async def _delete_database(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Database operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/databases/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_database",
                        "operation": "delete_database",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_database",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_database failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_database",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_database error: " + str(e),
                "operation": "delete_database"
            }

    async def _list_page_blocks(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Page Blocks operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}/blocks"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_page_blocks",
                        "operation": "list_page_blocks",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_page_blocks",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_page_blocks failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_page_blocks",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_page_blocks error: " + str(e),
                "operation": "list_page_blocks"
            }

    async def _get_block(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Block operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/blocks/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_block",
                        "operation": "get_block",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_block",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_block failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_block",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_block error: " + str(e),
                "operation": "get_block"
            }

    async def _create_block(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Block operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/pages/{id}/blocks"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_block",
                        "operation": "create_block",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_block",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_block failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_block",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_block error: " + str(e),
                "operation": "create_block"
            }

    async def _update_block(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Block operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/blocks/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for update_block",
                        "operation": "update_block",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "PUT" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "PUT" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "update_block",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "PUT"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "update_block failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "update_block",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "update_block error: " + str(e),
                "operation": "update_block"
            }

    async def _delete_block(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Block operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/blocks/{id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for delete_block",
                        "operation": "delete_block",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "DELETE" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "DELETE" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "delete_block",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "DELETE"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "delete_block failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "delete_block",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "delete_block error: " + str(e),
                "operation": "delete_block"
            }
