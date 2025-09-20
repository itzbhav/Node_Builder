"""
Notion Integration Node
=======================
Comprehensive Notion API integration for automated operations.
Generated on 2025-08-13 06:28:07
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class NotionIntegrationNode(BaseNode):
    """Comprehensive Notion API integration node"""
    
def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="notion_integration",
            name="Notion Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Notion API",
            icon="📊",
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
                    description="Operation data and parameters"
                )
            ],
            outputs=[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="Operation result"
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
                                                "operation": {
                                                                "type": "string",
                                                                "title": "Operation",
                                                                "enum": [],
                                                                "default": "list",
                                                                "description": "The Notion API operation to perform"
                                                },
                                                "database_id": {
                                                                "type": "string",
                                                                "title": "Database ID",
                                                                "description": "Default database ID"
                                                },
                                                "timeout_seconds": {
                                                                "type": "integer",
                                                                "title": "Request Timeout",
                                                                "description": "Request timeout in seconds",
                                                                "minimum": 1,
                                                                "maximum": 300,
                                                                "default": 30
                                                },
                                                "retry_attempts": {
                                                                "type": "integer",
                                                                "title": "Retry Attempts",
                                                                "description": "Number of retry attempts for failed requests",
                                                                "minimum": 0,
                                                                "maximum": 5,
                                                                "default": 3
                                                }
                                },
                                "required": [
                                                "operation"
                                ],
                                "additionalProperties": false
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
            trigger = inputs.get('trigger')
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            operation = self.config.get('operation', 'list')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            # Setup headers (no auth detected)
            headers = {
                'Content-Type': 'application/json'
            }
            
            # Setup base URL
            base_url = 'https://api.notion.com'
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(
                            session, headers, operation, query_data, base_url
                        )
                        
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
                        await asyncio.sleep(2 ** attempt)  # Exponential backoff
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
        """Generate code for this node"""
        operation = self.config.get('operation', 'list')
        
        return f'''
# Generated code for {operation}
import requests

def execute_{operation}(data):
    # Implementation here
    pass
'''
    
    def validate_config(self) -> bool:
        """Validate node configuration"""
        required = self.get_definition().config.schema.get('required', [])
        
        for field in required:
            if field not in self.config or not self.config[field]:
                return False
        
        return True
