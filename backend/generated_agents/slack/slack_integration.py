"""
Slack Integration Node
=======================
Slack integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class SlackIntegrationNode(BaseNode):
    """Slack integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="slack_integration",
          name="Slack Integration",
          category=NodeCategory.INTEGRATION,
          description="Interact with Slack APIs",
          icon="slack",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the Slack operation"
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
                  description="Slack API response"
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
                          "title": "Slack API Credentials",
                          "description": "Your Slack credentials",
                          "format": "password"
                      },
                      "operation": {
                          "type": "string",
                          "enum": [

                                 ],
                          "default": "default_operation",
                          "title": "Operation",
                          "description": "The Slack API operation to perform"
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
                      "name": "Example default_operation",
                      "description": "Example Slack operation",
                      "config": {
                          "operation": "default_operation"
                      }
                  }
              ],
              defaults={
                  "operation": "default_operation",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Slack API operation"""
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
                operation = self.config.get("operation", "default_operation")
            
            # Debug logging
            print("[SLACK DEBUG] inputs: " + str(inputs))
            print("[SLACK DEBUG] query_data: " + str(query_data))
            print("[SLACK DEBUG] operation extracted: " + str(operation))
            print("[SLACK DEBUG] config operation: " + str(self.config.get("operation", "N/A")))
            print("[SLACK DEBUG] params: " + str(params))

            # Get configuration
            api_credentials = self.config.get("api_credentials", "")
            retry_attempts = self.config.get("retry_attempts", 3)
            timeout_seconds = self.config.get("timeout_seconds", 30)
            
            if not api_credentials:
                return {
                    "success": False,
                    "error": "Slack API credentials required",
                    "operation": operation
                }

            # Setup headers
            auth_token = api_credentials
            headers = {
                "Authorization": "Bearer " + str(auth_token),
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
                "error": "Slack integration failed: " + str(e),
                "operation": operation if "operation" in locals() else "unknown"
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific Slack operation"""
        base_url = "https://slack.com/api"


        else:
            return {
                "success": False,
                "error": "Unsupported operation: " + str(operation),
                "operation": operation
            }

