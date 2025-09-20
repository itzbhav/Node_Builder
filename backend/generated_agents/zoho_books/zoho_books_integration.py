"""
Zoho Books Integration Node
=======================
Zoho Books integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class ZohoBooksIntegrationNode(BaseNode):
    """Zoho Books integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="zoho_books_integration",
          name="Zoho Books Integration",
          category=NodeCategory.INTEGRATION,
          description="Interact with Zoho Books APIs",
          icon="zoho books",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the Zoho Books operation"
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
                  description="Zoho Books API response"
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
                          "title": "Zoho Books API Credentials",
                          "description": "Your Zoho Books credentials",
                          "format": "password"
                      },
                      "operation": {
                          "type": "string",
                          "enum": [
                                     "List Users",
                                     "Get User",
                                     "Create User",
                                     "Update User",
                                     "Delete User",
                                     "Activate User",
                                     "Deactivate User",
                                     "List Organizations",
                                     "Get Organization",
                                     "Create Organization",
                                     "Update Organization",
                                     "Delete Organization",
                                     "List Projects",
                                     "Get Project",
                                     "Create Project",
                                     "Update Project",
                                     "Delete Project",
                                     "List Teams",
                                     "Get Team",
                                     "Create Team",
                                     "Update Team",
                                     "Delete Team",
                                     "List Contacts",
                                     "Get Contact",
                                     "Create Contact",
                                     "Update Contact",
                                     "Delete Contact",
                                     "Activate Contact",
                                     "Deactivate Contact",
                                     "Get Contact Invoices",
                                     "Get Contact Estimates",
                                     "List Invoices",
                                     "Get Invoice",
                                     "Create Invoice",
                                     "Update Invoice",
                                     "Delete Invoice",
                                     "Send Invoice",
                                     "Clone Invoice"
                                 ],
                          "default": "List Users",
                          "title": "Operation",
                          "description": "The Zoho Books API operation to perform"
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
                      "name": "Example List Users",
                      "description": "Example Zoho Books operation",
                      "config": {
                          "operation": "List Users"
                      }
                  }
              ],
              defaults={
                  "operation": "List Users",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Zoho Books API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get("inputs", {})
            query_data = inputs.get("query_data", {})
            params = query_data.get("parameters", {})
            
            # Smart operation detection from user input or config
            operation = query_data.get("tool_name")
            if not operation:
                operation = self.config.get("operation", "List Users")
            
            # Debug logging
            print("[ZOHO BOOKS DEBUG] inputs: " + str(inputs))
            print("[ZOHO BOOKS DEBUG] query_data: " + str(query_data))
            print("[ZOHO BOOKS DEBUG] operation extracted: " + str(operation))
            print("[ZOHO BOOKS DEBUG] config operation: " + str(self.config.get("operation", "N/A")))
            print("[ZOHO BOOKS DEBUG] params: " + str(params))

            # Get configuration
            api_credentials = self.config.get("api_credentials", "")
            retry_attempts = self.config.get("retry_attempts", 3)
            timeout_seconds = self.config.get("timeout_seconds", 30)
            
            if not api_credentials:
                return {
                    "success": False,
                    "error": "Zoho Books API credentials required",
                    "operation": operation
                }

            # Setup headers
            auth_token = api_credentials
            headers = {
                "Authorization": "Zoho-oauthtoken " + str(auth_token),
                "Content-Type": "application/json"
            }

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)
                        print(result)
                        if result.get("success", False):
                            return {
                                "result": result,
                                "status": "success",
                                "execution_time": datetime.now().isoformat()
                            }
                        else:
                            return {
                                "error": result,
                                "status": "error",
                                "execution_time": datetime.now().isoformat()
                            }

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        "success": False,
                        "error": "Request timeout after " + str(timeout_seconds) + " seconds",
                        "operation": operation
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        "success": False,
                        "error": "Operation failed: " + str(e),
                        "operation": operation
                    }

        except Exception as e:
            return {
                "success": False,
                "error": "Zoho Books integration failed: " + str(e),
                "operation": operation if "operation" in locals() else "unknown"
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific Zoho Books operation"""
        base_url = "https://books.zoho.com/api/v3"

        if operation == "List Users":
            return await self._List Users(session, headers, base_url, query_data, params)
        elif operation == "Get User":
            return await self._Get User(session, headers, base_url, query_data, params)
        elif operation == "Create User":
            return await self._Create User(session, headers, base_url, query_data, params)
        elif operation == "Update User":
            return await self._Update User(session, headers, base_url, query_data, params)
        elif operation == "Delete User":
            return await self._Delete User(session, headers, base_url, query_data, params)
        elif operation == "Activate User":
            return await self._Activate User(session, headers, base_url, query_data, params)
        elif operation == "Deactivate User":
            return await self._Deactivate User(session, headers, base_url, query_data, params)
        elif operation == "List Organizations":
            return await self._List Organizations(session, headers, base_url, query_data, params)
        elif operation == "Get Organization":
            return await self._Get Organization(session, headers, base_url, query_data, params)
        elif operation == "Create Organization":
            return await self._Create Organization(session, headers, base_url, query_data, params)
        elif operation == "Update Organization":
            return await self._Update Organization(session, headers, base_url, query_data, params)
        elif operation == "Delete Organization":
            return await self._Delete Organization(session, headers, base_url, query_data, params)
        elif operation == "List Projects":
            return await self._List Projects(session, headers, base_url, query_data, params)
        elif operation == "Get Project":
            return await self._Get Project(session, headers, base_url, query_data, params)
        elif operation == "Create Project":
            return await self._Create Project(session, headers, base_url, query_data, params)
        elif operation == "Update Project":
            return await self._Update Project(session, headers, base_url, query_data, params)
        elif operation == "Delete Project":
            return await self._Delete Project(session, headers, base_url, query_data, params)
        elif operation == "List Teams":
            return await self._List Teams(session, headers, base_url, query_data, params)
        elif operation == "Get Team":
            return await self._Get Team(session, headers, base_url, query_data, params)
        elif operation == "Create Team":
            return await self._Create Team(session, headers, base_url, query_data, params)
        elif operation == "Update Team":
            return await self._Update Team(session, headers, base_url, query_data, params)
        elif operation == "Delete Team":
            return await self._Delete Team(session, headers, base_url, query_data, params)
        elif operation == "List Contacts":
            return await self._List Contacts(session, headers, base_url, query_data, params)
        elif operation == "Get Contact":
            return await self._Get Contact(session, headers, base_url, query_data, params)
        elif operation == "Create Contact":
            return await self._Create Contact(session, headers, base_url, query_data, params)
        elif operation == "Update Contact":
            return await self._Update Contact(session, headers, base_url, query_data, params)
        elif operation == "Delete Contact":
            return await self._Delete Contact(session, headers, base_url, query_data, params)
        elif operation == "Activate Contact":
            return await self._Activate Contact(session, headers, base_url, query_data, params)
        elif operation == "Deactivate Contact":
            return await self._Deactivate Contact(session, headers, base_url, query_data, params)
        elif operation == "Get Contact Invoices":
            return await self._Get Contact Invoices(session, headers, base_url, query_data, params)
        elif operation == "Get Contact Estimates":
            return await self._Get Contact Estimates(session, headers, base_url, query_data, params)
        elif operation == "List Invoices":
            return await self._List Invoices(session, headers, base_url, query_data, params)
        elif operation == "Get Invoice":
            return await self._Get Invoice(session, headers, base_url, query_data, params)
        elif operation == "Create Invoice":
            return await self._Create Invoice(session, headers, base_url, query_data, params)
        elif operation == "Update Invoice":
            return await self._Update Invoice(session, headers, base_url, query_data, params)
        elif operation == "Delete Invoice":
            return await self._Delete Invoice(session, headers, base_url, query_data, params)
        elif operation == "Send Invoice":
            return await self._Send Invoice(session, headers, base_url, query_data, params)
        elif operation == "Clone Invoice":
            return await self._Clone Invoice(session, headers, base_url, query_data, params)
        else:
            return {
                "success": False,
                "error": "Unsupported operation: " + str(operation),
                "operation": operation
            }

    async def _List Users(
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
                        "error": "Required parameter " + param_name + " not provided for List Users",
                        "operation": "List Users",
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
                        "operation": "List Users",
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
                        "error": "List Users failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Users",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Users error: " + str(e),
                "operation": "List Users"
            }

    async def _Get User(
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
                        "error": "Required parameter " + param_name + " not provided for Get User",
                        "operation": "Get User",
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
                        "operation": "Get User",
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
                        "error": "Get User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get User",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get User error: " + str(e),
                "operation": "Get User"
            }

    async def _Create User(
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
                        "error": "Required parameter " + param_name + " not provided for Create User",
                        "operation": "Create User",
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
                        "operation": "Create User",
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
                        "error": "Create User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create User",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create User error: " + str(e),
                "operation": "Create User"
            }

    async def _Update User(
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
                        "error": "Required parameter " + param_name + " not provided for Update User",
                        "operation": "Update User",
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
                        "operation": "Update User",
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
                        "error": "Update User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update User",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update User error: " + str(e),
                "operation": "Update User"
            }

    async def _Delete User(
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
                        "error": "Required parameter " + param_name + " not provided for Delete User",
                        "operation": "Delete User",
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
                        "operation": "Delete User",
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
                        "error": "Delete User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete User",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete User error: " + str(e),
                "operation": "Delete User"
            }

    async def _Activate User(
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
                        "error": "Required parameter " + param_name + " not provided for Activate User",
                        "operation": "Activate User",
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
                        "operation": "Activate User",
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
                        "error": "Activate User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Activate User",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Activate User error: " + str(e),
                "operation": "Activate User"
            }

    async def _Deactivate User(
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
                        "error": "Required parameter " + param_name + " not provided for Deactivate User",
                        "operation": "Deactivate User",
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
                        "operation": "Deactivate User",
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
                        "error": "Deactivate User failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Deactivate User",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Deactivate User error: " + str(e),
                "operation": "Deactivate User"
            }

    async def _List Organizations(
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
                        "error": "Required parameter " + param_name + " not provided for List Organizations",
                        "operation": "List Organizations",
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
                        "operation": "List Organizations",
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
                        "error": "List Organizations failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Organizations",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Organizations error: " + str(e),
                "operation": "List Organizations"
            }

    async def _Get Organization(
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
                        "error": "Required parameter " + param_name + " not provided for Get Organization",
                        "operation": "Get Organization",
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
                        "operation": "Get Organization",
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
                        "error": "Get Organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Organization",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Organization error: " + str(e),
                "operation": "Get Organization"
            }

    async def _Create Organization(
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
                        "error": "Required parameter " + param_name + " not provided for Create Organization",
                        "operation": "Create Organization",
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
                        "operation": "Create Organization",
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
                        "error": "Create Organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create Organization",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create Organization error: " + str(e),
                "operation": "Create Organization"
            }

    async def _Update Organization(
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
                        "error": "Required parameter " + param_name + " not provided for Update Organization",
                        "operation": "Update Organization",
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
                        "operation": "Update Organization",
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
                        "error": "Update Organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update Organization",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update Organization error: " + str(e),
                "operation": "Update Organization"
            }

    async def _Delete Organization(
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
                        "error": "Required parameter " + param_name + " not provided for Delete Organization",
                        "operation": "Delete Organization",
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
                        "operation": "Delete Organization",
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
                        "error": "Delete Organization failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete Organization",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete Organization error: " + str(e),
                "operation": "Delete Organization"
            }

    async def _List Projects(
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
                        "error": "Required parameter " + param_name + " not provided for List Projects",
                        "operation": "List Projects",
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
                        "operation": "List Projects",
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
                        "error": "List Projects failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Projects",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Projects error: " + str(e),
                "operation": "List Projects"
            }

    async def _Get Project(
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
                        "error": "Required parameter " + param_name + " not provided for Get Project",
                        "operation": "Get Project",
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
                        "operation": "Get Project",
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
                        "error": "Get Project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Project",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Project error: " + str(e),
                "operation": "Get Project"
            }

    async def _Create Project(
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
                        "error": "Required parameter " + param_name + " not provided for Create Project",
                        "operation": "Create Project",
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
                        "operation": "Create Project",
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
                        "error": "Create Project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create Project",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create Project error: " + str(e),
                "operation": "Create Project"
            }

    async def _Update Project(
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
                        "error": "Required parameter " + param_name + " not provided for Update Project",
                        "operation": "Update Project",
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
                        "operation": "Update Project",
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
                        "error": "Update Project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update Project",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update Project error: " + str(e),
                "operation": "Update Project"
            }

    async def _Delete Project(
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
                        "error": "Required parameter " + param_name + " not provided for Delete Project",
                        "operation": "Delete Project",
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
                        "operation": "Delete Project",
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
                        "error": "Delete Project failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete Project",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete Project error: " + str(e),
                "operation": "Delete Project"
            }

    async def _List Teams(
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
                        "error": "Required parameter " + param_name + " not provided for List Teams",
                        "operation": "List Teams",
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
                        "operation": "List Teams",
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
                        "error": "List Teams failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Teams",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Teams error: " + str(e),
                "operation": "List Teams"
            }

    async def _Get Team(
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
                        "error": "Required parameter " + param_name + " not provided for Get Team",
                        "operation": "Get Team",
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
                        "operation": "Get Team",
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
                        "error": "Get Team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Team",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Team error: " + str(e),
                "operation": "Get Team"
            }

    async def _Create Team(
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
                        "error": "Required parameter " + param_name + " not provided for Create Team",
                        "operation": "Create Team",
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
                        "operation": "Create Team",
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
                        "error": "Create Team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create Team",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create Team error: " + str(e),
                "operation": "Create Team"
            }

    async def _Update Team(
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
                        "error": "Required parameter " + param_name + " not provided for Update Team",
                        "operation": "Update Team",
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
                        "operation": "Update Team",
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
                        "error": "Update Team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update Team",
                        "url": url,
                        "method": "PATCH"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update Team error: " + str(e),
                "operation": "Update Team"
            }

    async def _Delete Team(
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
                        "error": "Required parameter " + param_name + " not provided for Delete Team",
                        "operation": "Delete Team",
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
                        "operation": "Delete Team",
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
                        "error": "Delete Team failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete Team",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete Team error: " + str(e),
                "operation": "Delete Team"
            }

    async def _List Contacts(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Contacts operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts"
            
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
                        "error": "Required parameter " + param_name + " not provided for List Contacts",
                        "operation": "List Contacts",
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
                        "operation": "List Contacts",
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
                        "error": "List Contacts failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Contacts",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Contacts error: " + str(e),
                "operation": "List Contacts"
            }

    async def _Get Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Get Contact",
                        "operation": "Get Contact",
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
                        "operation": "Get Contact",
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
                        "error": "Get Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Contact",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Contact error: " + str(e),
                "operation": "Get Contact"
            }

    async def _Create Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts"
            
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
                        "error": "Required parameter " + param_name + " not provided for Create Contact",
                        "operation": "Create Contact",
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
                        "operation": "Create Contact",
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
                        "error": "Create Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create Contact",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create Contact error: " + str(e),
                "operation": "Create Contact"
            }

    async def _Update Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Update Contact",
                        "operation": "Update Contact",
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
                        "operation": "Update Contact",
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
                        "error": "Update Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update Contact",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update Contact error: " + str(e),
                "operation": "Update Contact"
            }

    async def _Delete Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Delete Contact",
                        "operation": "Delete Contact",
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
                        "operation": "Delete Contact",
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
                        "error": "Delete Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete Contact",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete Contact error: " + str(e),
                "operation": "Delete Contact"
            }

    async def _Activate Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Activate Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}/activate"
            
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
                        "error": "Required parameter " + param_name + " not provided for Activate Contact",
                        "operation": "Activate Contact",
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
                        "operation": "Activate Contact",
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
                        "error": "Activate Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Activate Contact",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Activate Contact error: " + str(e),
                "operation": "Activate Contact"
            }

    async def _Deactivate Contact(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Deactivate Contact operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}/deactivate"
            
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
                        "error": "Required parameter " + param_name + " not provided for Deactivate Contact",
                        "operation": "Deactivate Contact",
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
                        "operation": "Deactivate Contact",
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
                        "error": "Deactivate Contact failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Deactivate Contact",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Deactivate Contact error: " + str(e),
                "operation": "Deactivate Contact"
            }

    async def _Get Contact Invoices(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Contact Invoices operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}/invoices"
            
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
                        "error": "Required parameter " + param_name + " not provided for Get Contact Invoices",
                        "operation": "Get Contact Invoices",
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
                        "operation": "Get Contact Invoices",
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
                        "error": "Get Contact Invoices failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Contact Invoices",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Contact Invoices error: " + str(e),
                "operation": "Get Contact Invoices"
            }

    async def _Get Contact Estimates(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Contact Estimates operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/contacts/{id}/estimates"
            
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
                        "error": "Required parameter " + param_name + " not provided for Get Contact Estimates",
                        "operation": "Get Contact Estimates",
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
                        "operation": "Get Contact Estimates",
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
                        "error": "Get Contact Estimates failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Contact Estimates",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Contact Estimates error: " + str(e),
                "operation": "Get Contact Estimates"
            }

    async def _List Invoices(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Invoices operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices"
            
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
                        "error": "Required parameter " + param_name + " not provided for List Invoices",
                        "operation": "List Invoices",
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
                        "operation": "List Invoices",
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
                        "error": "List Invoices failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "List Invoices",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "List Invoices error: " + str(e),
                "operation": "List Invoices"
            }

    async def _Get Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Get Invoice",
                        "operation": "Get Invoice",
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
                        "operation": "Get Invoice",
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
                        "error": "Get Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Get Invoice",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Get Invoice error: " + str(e),
                "operation": "Get Invoice"
            }

    async def _Create Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices"
            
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
                        "error": "Required parameter " + param_name + " not provided for Create Invoice",
                        "operation": "Create Invoice",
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
                        "operation": "Create Invoice",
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
                        "error": "Create Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Create Invoice",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Create Invoice error: " + str(e),
                "operation": "Create Invoice"
            }

    async def _Update Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Update Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Update Invoice",
                        "operation": "Update Invoice",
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
                        "operation": "Update Invoice",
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
                        "error": "Update Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Update Invoice",
                        "url": url,
                        "method": "PUT"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Update Invoice error: " + str(e),
                "operation": "Update Invoice"
            }

    async def _Delete Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Delete Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices/{id}"
            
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
                        "error": "Required parameter " + param_name + " not provided for Delete Invoice",
                        "operation": "Delete Invoice",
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
                        "operation": "Delete Invoice",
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
                        "error": "Delete Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Delete Invoice",
                        "url": url,
                        "method": "DELETE"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Delete Invoice error: " + str(e),
                "operation": "Delete Invoice"
            }

    async def _Send Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Send Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices/{id}/send"
            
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
                        "error": "Required parameter " + param_name + " not provided for Send Invoice",
                        "operation": "Send Invoice",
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
                        "operation": "Send Invoice",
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
                        "error": "Send Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Send Invoice",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Send Invoice error: " + str(e),
                "operation": "Send Invoice"
            }

    async def _Clone Invoice(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Clone Invoice operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/api/v1/invoices/{id}/clone"
            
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
                        "error": "Required parameter " + param_name + " not provided for Clone Invoice",
                        "operation": "Clone Invoice",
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
                        "operation": "Clone Invoice",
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
                        "error": "Clone Invoice failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "Clone Invoice",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "Clone Invoice error: " + str(e),
                "operation": "Clone Invoice"
            }