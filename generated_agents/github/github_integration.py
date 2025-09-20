"""
Platform Integration Node Template
===================================
This is the master template for creating integration nodes compatible with AgentBuilder.
Replace all {{PLACEHOLDERS}} with actual values for your specific platform.
"""

from typing import Dict, Any, List, Optional
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig


class GitHubIntegrationNode(BaseNode):
    """Complete GitHub API integration with full operation support"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="github_integration",
            name="GitHub Integration",
            category=NodeCategory.INTEGRATION,
            description="Complete GitHub API integration with support for 18 operations including data retrieval, creation, updates, and management",
            icon="🐙",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the GitHub operation"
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
                    description="GitHub API response"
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
                            "title": "GitHub API Token",
                            "description": "Your GitHub API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "list_repositories",
                                "get_repository",
                                "create_repository"
                                # Add more operations as needed
                            ],
                            "default": "list_repositories",
                            "title": "Operation",
                            "description": "The GitHub API operation to perform"
                        },
                        # Add platform-specific configuration fields
                        "repository_id": {
                            "type": "string",
                            "title": "Repository Id",
                            "description": "The ID of the GitHub repository to interact with"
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
                        "name": "Example List Repositories",
                        "description": "Example GitHub list repositories operation",
                        "config": {
                            "operation": "list_repositories",
                            "repository_id": "octocat/Hello-World"
                        }
                    }
                ],
                defaults={
                    "operation": "list_repositories",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute GitHub API operation"""
        import asyncio
        import aiohttp
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'list_repositories')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'error': {
                        'success': False,
                        'error': 'GitHub API token is required',
                        'operation': operation
                    }
                }
            
            # Setup headers - CUSTOMIZE FOR YOUR PLATFORM
            headers = {
                'Authorization': f'Bearer {api_token}',  # Or use 'X-API-Key': api_token
                'Content-Type': 'application/json',
                # Add platform-specific headers
                # 'GitHub-Version': '{{api_version}}'
            }
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(
                        timeout=aiohttp.ClientTimeout(total=timeout_seconds)
                    ) as session:
                        result = await self._execute_operation(
                            session, headers, operation, query_data
                        )
                        
                        # Return result based on success/failure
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
                        'error': {
                            'success': False,
                            'error': f'Request timeout after {timeout_seconds} seconds',
                            'operation': operation
                        }
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'error': {
                            'success': False,
                            'error': f'Operation failed: {str(e)}',
                            'operation': operation
                        }
                    }
            
        except Exception as e:
            return {
                'error': {
                    'success': False,
                    'error': f'GitHub integration failed: {str(e)}',
                    'operation': operation if 'operation' in locals() else 'unknown'
                }
            }
    
    async def _execute_operation(
        self, session, headers: dict, operation: str, query_data: dict
    ) -> dict:
        """Execute specific GitHub operation"""
        base_url = 'https://api.github.com'
        
        # Route to specific operation handler
        if operation == 'list_repositories':
            return await self._list_repositories(session, headers, base_url, query_data)
        
        elif operation == 'get_repository':
            return await self._get_repository(session, headers, base_url, query_data)
        
        elif operation == 'create_repository':
            return await self._create_repository(session, headers, base_url, query_data)
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _list_repositories(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List user repositories"""
        # Get required parameters
        resource_id = self.config.get('repository_id', '')
        if not resource_id:
            return {
                'success': False,
                'error': 'Repository Id is required for list_repositories operation'
            }
        
        # Build URL
        url = f'{base_url}/userrepos/{resource_id}'
        
        # Build request payload if needed
        payload = {}
        # Add any additional parameters from config or query_data
        
        # Make API request
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'list_repositories',
                    'data': data,
                    # Add any extracted/processed data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List Repositories failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _get_repository(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get repository details"""
        # Implement operation 2
        url = f'{base_url}/repos{owner}{repo}'
        
        # Build payload
        payload = {
            # Add operation-specific payload
        }
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status in [200, 201]:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'get_repository',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'{{Operation 2}} failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _create_repository(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a repository"""
        # Implement operation 3
        url = f'{base_url}/userrepos'
        
        async with session.post(url, headers=headers) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'create_repository',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'{{Operation 3}} failed: {error_text}',
                    'status_code': response.status
                }
    
    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node (used in agent generation)"""
        operation = self.config.get('operation', 'list_repositories')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """GitHub integration - {operation}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
    operation = "{operation}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = '{{{{base_api_url}}}}'
    
    try:
        async with aiohttp.ClientSession() as session:
            # Add operation-specific code generation
            if operation == "{{list_repositories}}":
                url = f'{{base_url}}/{{{{endpoint_1}}}}'
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {{'success': True, 'data': data}}
                    else:
                        return {{'success': False, 'error': f'Request failed: {{response.status}}'}}
            
            else:
                return {{'success': False, 'error': f'Unsupported operation: {{operation}}'}}
                
    except Exception as e:
        return {{'success': False, 'error': str(e)}}
'''


    async def _list_repositories(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List user repositories"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/user/repos'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_repositories',
                        'operation': 'list_repositories',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_repositories',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_repositories failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_repositories',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_repositories error: {str(e)}',
                'operation': 'list_repositories'
            }

    async def _get_repository(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get repository details"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for get_repository',
                        'operation': 'get_repository',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'get_repository',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_repository failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_repository',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_repository error: {str(e)}',
                'operation': 'get_repository'
            }

    async def _create_repository(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a repository"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/user/repos'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_repository',
                        'operation': 'create_repository',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_repository',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_repository failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_repository',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_repository error: {str(e)}',
                'operation': 'create_repository'
            }

    async def _update_repository(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update repository"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_repository',
                        'operation': 'update_repository',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'update_repository',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_repository failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_repository',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_repository error: {str(e)}',
                'operation': 'update_repository'
            }

    async def _list_issues(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List repository issues"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/issues'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_issues',
                        'operation': 'list_issues',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_issues',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_issues failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_issues',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_issues error: {str(e)}',
                'operation': 'list_issues'
            }

    async def _get_issue(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get issue details"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/issues/{issue_number}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for get_issue',
                        'operation': 'get_issue',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'get_issue',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_issue failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_issue',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_issue error: {str(e)}',
                'operation': 'get_issue'
            }

    async def _create_issue(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create an issue"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/issues'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_issue',
                        'operation': 'create_issue',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_issue',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_issue failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_issue',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_issue error: {str(e)}',
                'operation': 'create_issue'
            }

    async def _update_issue(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update an issue"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/issues/{issue_number}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_issue',
                        'operation': 'update_issue',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'update_issue',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_issue failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_issue',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_issue error: {str(e)}',
                'operation': 'update_issue'
            }

    async def _close_issue(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Close an issue"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/issues/{issue_number}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for close_issue',
                        'operation': 'close_issue',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'close_issue',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'close_issue failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'close_issue',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'close_issue error: {str(e)}',
                'operation': 'close_issue'
            }

    async def _list_pull_requests(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List pull requests"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/pulls'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_pull_requests',
                        'operation': 'list_pull_requests',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_pull_requests',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_pull_requests failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_pull_requests',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_pull_requests error: {str(e)}',
                'operation': 'list_pull_requests'
            }

    async def _get_pull_request(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get pull request"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/pulls/{pull_number}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for get_pull_request',
                        'operation': 'get_pull_request',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'get_pull_request',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_pull_request failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_pull_request',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_pull_request error: {str(e)}',
                'operation': 'get_pull_request'
            }

    async def _create_pull_request(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create pull request"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/pulls'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_pull_request',
                        'operation': 'create_pull_request',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_pull_request',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_pull_request failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_pull_request',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_pull_request error: {str(e)}',
                'operation': 'create_pull_request'
            }

    async def _update_pull_request(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update pull request"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/pulls/{pull_number}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_pull_request',
                        'operation': 'update_pull_request',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'update_pull_request',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_pull_request failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_pull_request',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_pull_request error: {str(e)}',
                'operation': 'update_pull_request'
            }

    async def _list_commits(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List repository commits"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/commits'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_commits',
                        'operation': 'list_commits',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_commits',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_commits failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_commits',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_commits error: {str(e)}',
                'operation': 'list_commits'
            }

    async def _get_commit(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get commit details"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/commits/{sha}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for get_commit',
                        'operation': 'get_commit',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'get_commit',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_commit failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_commit',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_commit error: {str(e)}',
                'operation': 'get_commit'
            }

    async def _create_commit(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a commit"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/repos/{owner}/{repo}/git/commits'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_commit',
                        'operation': 'create_commit',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_commit',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_commit failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_commit',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_commit error: {str(e)}',
                'operation': 'create_commit'
            }

    async def _get_user(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get authenticated user"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/user'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for get_user',
                        'operation': 'get_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'get_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_user',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_user error: {str(e)}',
                'operation': 'get_user'
            }

    async def _list_organizations(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List user organizations"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/user/orgs'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_organizations',
                        'operation': 'list_organizations',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_organizations',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_organizations failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_organizations',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_organizations error: {str(e)}',
                'operation': 'list_organizations'
            }