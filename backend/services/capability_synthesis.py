#!/usr/bin/env python3
"""
COMPONENT 6: CAPABILITY SYNTHESIS ENGINE (MEDIUM-HIGH IMPORTANCE)
Convert raw endpoints into user-friendly capabilities for agent builders
"""

import json
import re
from typing import Dict, List, Any, Optional
from datetime import datetime
import os

class CapabilitySynthesisEngine:
    """COMPONENT 6: CAPABILITY SYNTHESIS ENGINE - Convert raw endpoints into user-friendly capabilities"""
    
    def __init__(self):
        self.business_function_mapping = self._load_business_function_mapping()
        self.agent_builder_templates = self._load_agent_builder_templates()
        
    def synthesize_capabilities(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> List[Dict[str, Any]]:
        """Synthesize raw endpoints into user-friendly capabilities"""
        try:
            print(f"🎯 Starting capability synthesis for {len(endpoints)} endpoints...")
            start_time = datetime.now()
            
            # STEP 1: ENDPOINT CLUSTERING
            print(f"🔗 Step 1: Endpoint clustering")
            clustered_endpoints = self._cluster_endpoints(endpoints)
            print(f"✅ Clustered into {len(clustered_endpoints)} groups")
            
            # STEP 2: BUSINESS FUNCTION MAPPING
            print(f"💼 Step 2: Business function mapping")
            business_capabilities = self._map_business_functions(clustered_endpoints, platform_name)
            print(f"✅ Mapped {len(business_capabilities)} business functions")
            
            # STEP 3: AGENT BUILDER NODE SPECIFICATION
            print(f"🎛️ Step 3: Agent builder node specification")
            agent_builder_nodes = self._generate_agent_builder_nodes(business_capabilities)
            print(f"✅ Generated {len(agent_builder_nodes)} agent builder nodes")
            
            # STEP 4: IMPLEMENTATION CODE GENERATION
            print(f"💻 Step 4: Implementation code generation")
            implementation_code = self._generate_implementation_code(agent_builder_nodes, platform_name)
            print(f"✅ Generated implementation code for {len(implementation_code)} capabilities")
            
            # STEP 5: DOCUMENTATION GENERATION
            print(f"📚 Step 5: Documentation generation")
            documentation = self._generate_documentation(agent_builder_nodes, platform_name)
            print(f"✅ Generated documentation")
            
            total_time = (datetime.now() - start_time).total_seconds()
            print(f"🎯 Capability synthesis completed in {total_time:.1f} seconds")
            
            return {
                "capabilities": agent_builder_nodes,
                "implementation_code": implementation_code,
                "documentation": documentation,
                "platform": platform_name,
                "total_capabilities": len(agent_builder_nodes),
                "processing_time": total_time
            }
            
        except Exception as e:
            print(f"❌ Capability synthesis error: {str(e)}")
            return {
                "capabilities": [],
                "implementation_code": {},
                "documentation": {},
                "platform": platform_name,
                "total_capabilities": 0,
                "error": str(e)
            }
    
    def _cluster_endpoints(self, endpoints: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Cluster related endpoints into logical groups"""
        clusters = {}
        
        for endpoint in endpoints:
            # Extract resource type from path
            resource_type = self._extract_resource_type(endpoint['path'])
            
            if resource_type not in clusters:
                clusters[resource_type] = {
                    "resource_type": resource_type,
                    "endpoints": [],
                    "methods": set(),
                    "categories": set()
                }
            
            clusters[resource_type]["endpoints"].append(endpoint)
            clusters[resource_type]["methods"].add(endpoint['method'])
            clusters[resource_type]["categories"].add(endpoint.get('category', 'general'))
        
        # Convert to list and add metadata
        clustered_endpoints = []
        for cluster in clusters.values():
            cluster["methods"] = list(cluster["methods"])
            cluster["categories"] = list(cluster["categories"])
            cluster["total_endpoints"] = len(cluster["endpoints"])
            clustered_endpoints.append(cluster)
        
        return clustered_endpoints
    
    def _extract_resource_type(self, path: str) -> str:
        """Extract resource type from endpoint path"""
        # Remove common prefixes
        clean_path = path.replace('/api/', '/').replace('/v1/', '/').replace('/v2/', '/').replace('/v3/', '/')
        
        # Split by slashes and get meaningful parts
        parts = [part for part in clean_path.split('/') if part and not part.startswith('{')]
        
        if parts:
            # Get the first meaningful part as resource type
            resource_type = parts[0].lower()
            
            # Clean up common variations
            resource_type = re.sub(r'[^a-zA-Z0-9_]', '_', resource_type)
            resource_type = re.sub(r'_+', '_', resource_type).strip('_')
            
            return resource_type
        else:
            return "general"
    
    def _map_business_functions(self, clustered_endpoints: List[Dict[str, Any]], platform_name: str = None) -> List[Dict[str, Any]]:
        """Map clustered endpoints to business functions"""
        business_capabilities = []
        
        for cluster in clustered_endpoints:
            business_function = self._determine_business_function(cluster, platform_name)
            
            capability = {
                "id": f"capability_{cluster['resource_type']}",
                "name": self._generate_capability_name(cluster, business_function),
                "description": self._generate_capability_description(cluster, business_function),
                "category": business_function['category'],
                "resource_type": cluster['resource_type'],
                "endpoints": cluster['endpoints'],
                "methods": cluster['methods'],
                "business_function": business_function['name'],
                "use_cases": business_function['use_cases'],
                "complexity": self._calculate_complexity(cluster),
                "platform": platform_name
            }
            
            business_capabilities.append(capability)
        
        return business_capabilities
    
    def _determine_business_function(self, cluster: Dict[str, Any], platform_name: str = None) -> Dict[str, Any]:
        """Determine business function for a cluster of endpoints"""
        resource_type = cluster['resource_type']
        methods = cluster['methods']
        
        # Check platform-specific mappings
        if platform_name:
            platform_mapping = self.business_function_mapping.get(platform_name.lower(), {})
            if resource_type in platform_mapping:
                return platform_mapping[resource_type]
        
        # Check general mappings
        general_mapping = self.business_function_mapping.get('general', {})
        if resource_type in general_mapping:
            return general_mapping[resource_type]
        
        # Default business function based on resource type and methods
        return self._create_default_business_function(resource_type, methods)
    
    def _create_default_business_function(self, resource_type: str, methods: List[str]) -> Dict[str, Any]:
        """Create default business function based on resource type and methods"""
        if "user" in resource_type or "member" in resource_type:
            return {
                "name": "User Management",
                "category": "user_management",
                "use_cases": ["List users", "Get user details", "Update user information"],
                "description": f"Manage {resource_type} data and operations"
            }
        elif "message" in resource_type or "chat" in resource_type:
            return {
                "name": "Messaging",
                "category": "communication",
                "use_cases": ["Send messages", "List messages", "Manage conversations"],
                "description": f"Handle {resource_type} operations"
            }
        elif "file" in resource_type or "document" in resource_type:
            return {
                "name": "File Management",
                "category": "file_storage",
                "use_cases": ["Upload files", "Download files", "List files"],
                "description": f"Manage {resource_type} operations"
            }
        elif "project" in resource_type or "task" in resource_type:
            return {
                "name": "Project Management",
                "category": "project_management",
                "use_cases": ["Create projects", "Update tasks", "Track progress"],
                "description": f"Manage {resource_type} operations"
            }
        else:
            return {
                "name": f"{resource_type.title()} Operations",
                "category": "general",
                "use_cases": [f"Manage {resource_type}"],
                "description": f"Handle {resource_type} operations"
            }
    
    def _generate_capability_name(self, cluster: Dict[str, Any], business_function: Dict[str, Any]) -> str:
        """Generate user-friendly capability name"""
        resource_type = cluster['resource_type']
        methods = cluster['methods']
        
        # Create descriptive name
        if len(methods) == 1:
            method = methods[0]
            return f"{method} {resource_type.title()}"
        else:
            return f"Manage {resource_type.title()}"
    
    def _generate_capability_description(self, cluster: Dict[str, Any], business_function: Dict[str, Any]) -> str:
        """Generate capability description"""
        resource_type = cluster['resource_type']
        total_endpoints = cluster['total_endpoints']
        methods = cluster['methods']
        
        description = f"Manage {resource_type} operations with {total_endpoints} available endpoints"
        
        if methods:
            method_list = ", ".join(methods)
            description += f" supporting {method_list} operations"
        
        description += f". {business_function['description']}"
        
        return description
    
    def _calculate_complexity(self, cluster: Dict[str, Any]) -> str:
        """Calculate complexity level of capability"""
        total_endpoints = cluster['total_endpoints']
        methods = cluster['methods']
        
        if total_endpoints <= 2 and len(methods) <= 2:
            return "simple"
        elif total_endpoints <= 5 and len(methods) <= 3:
            return "medium"
        else:
            return "complex"
    
    def _generate_agent_builder_nodes(self, business_capabilities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate Agent Builder compatible node specifications"""
        agent_builder_nodes = []
        
        for capability in business_capabilities:
            node = {
                "id": capability['id'],
                "name": capability['name'],
                "description": capability['description'],
                "category": capability['category'],
                "type": "action",
                "inputs": self._generate_node_inputs(capability),
                "outputs": self._generate_node_outputs(capability),
                "configuration": self._generate_node_configuration(capability),
                "metadata": {
                    "platform": capability['platform'],
                    "resource_type": capability['resource_type'],
                    "business_function": capability['business_function'],
                    "complexity": capability['complexity'],
                    "use_cases": capability['use_cases']
                }
            }
            
            agent_builder_nodes.append(node)
        
        return agent_builder_nodes
    
    def _generate_node_inputs(self, capability: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate node inputs for Agent Builder"""
        inputs = []
        
        # Add common inputs
        inputs.append({
            "name": "api_key",
            "type": "string",
            "required": True,
            "description": "API key for authentication"
        })
        
        # Add resource-specific inputs
        resource_type = capability['resource_type']
        if "user" in resource_type:
            inputs.append({
                "name": "user_id",
                "type": "string",
                "required": False,
                "description": "User ID for specific operations"
            })
        elif "message" in resource_type or "chat" in resource_type:
            inputs.append({
                "name": "channel",
                "type": "string",
                "required": False,
                "description": "Channel or conversation ID"
            })
        elif "file" in resource_type:
            inputs.append({
                "name": "file_path",
                "type": "string",
                "required": False,
                "description": "Path to file for upload/download"
            })
        
        return inputs
    
    def _generate_node_outputs(self, capability: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate node outputs for Agent Builder"""
        outputs = [
            {
                "name": "success",
                "type": "boolean",
                "description": "Whether the operation was successful"
            },
            {
                "name": "data",
                "type": "object",
                "description": "Response data from the operation"
            },
            {
                "name": "error",
                "type": "string",
                "description": "Error message if operation failed"
            }
        ]
        
        return outputs
    
    def _generate_node_configuration(self, capability: Dict[str, Any]) -> Dict[str, Any]:
        """Generate node configuration for Agent Builder"""
        return {
            "endpoints": capability['endpoints'],
            "methods": capability['methods'],
            "resource_type": capability['resource_type'],
            "business_function": capability['business_function'],
            "complexity": capability['complexity']
        }
    
    def _generate_implementation_code(self, agent_builder_nodes: List[Dict[str, Any]], platform_name: str = None) -> Dict[str, Any]:
        """Generate implementation code for capabilities"""
        implementation_code = {}
        
        for node in agent_builder_nodes:
            capability_id = node['id']
            
            # Generate Python implementation
            python_code = self._generate_python_implementation(node, platform_name)
            implementation_code[f"{capability_id}.py"] = python_code
            
            # Generate JavaScript implementation
            js_code = self._generate_javascript_implementation(node, platform_name)
            implementation_code[f"{capability_id}.js"] = js_code
            
            # Generate configuration
            config_code = self._generate_configuration(node, platform_name)
            implementation_code[f"{capability_id}_config.json"] = config_code
        
        return implementation_code
    
    def _generate_python_implementation(self, node: Dict[str, Any], platform_name: str = None) -> str:
        """Generate Python implementation for capability"""
        capability_id = node['id']
        resource_type = node['metadata']['resource_type']
        
        template = f'''"""
{node['name']} - {platform_name.title()} Integration
"""

import requests
import json
from typing import Dict, Any, Optional

class {capability_id.title()}Capability:
    """{node['description']}"""
    
    def __init__(self, api_key: str, base_url: str = None):
        self.api_key = api_key
        self.base_url = base_url or "https://api.{platform_name.lower()}.com"
        self.session = requests.Session()
        self.session.headers.update({{
            "Authorization": f"Bearer {{self.api_key}}",
            "Content-Type": "application/json"
        }})
    
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the capability"""
        try:
            # Extract parameters
            method = kwargs.get('method', 'GET')
            endpoint = kwargs.get('endpoint', '/api/{resource_type}')
            params = kwargs.get('params', {{}})
            data = kwargs.get('data', {{}})
            
            # Make request
            url = f"{{self.base_url}}{{endpoint}}"
            response = self.session.request(method, url, params=params, json=data)
            response.raise_for_status()
            
            return {{
                "success": True,
                "data": response.json(),
                "error": None
            }}
            
        except Exception as e:
            return {{
                "success": False,
                "data": None,
                "error": str(e)
            }}
    
    def get_metadata(self) -> Dict[str, Any]:
        """Get capability metadata"""
        return {{
            "id": "{capability_id}",
            "name": "{node['name']}",
            "description": "{node['description']}",
            "category": "{node['category']}",
            "platform": "{platform_name}",
            "resource_type": "{resource_type}"
        }}
'''
        
        return template
    
    def _generate_javascript_implementation(self, node: Dict[str, Any], platform_name: str = None) -> str:
        """Generate JavaScript implementation for capability"""
        capability_id = node['id']
        resource_type = node['metadata']['resource_type']
        
        template = f'''/**
 * {node['name']} - {platform_name.title()} Integration
 */

class {capability_id.charAt(0).toUpperCase() + capability_id.slice(1)}Capability {{
    constructor(apiKey, baseUrl = null) {{
        this.apiKey = apiKey;
        this.baseUrl = baseUrl || "https://api.{platform_name.toLowerCase()}.com";
        this.headers = {{
            "Authorization": `Bearer ${{this.apiKey}}`,
            "Content-Type": "application/json"
        }};
    }}
    
    async execute(params = {{}}) {{
        try {{
            const {{
                method = "GET",
                endpoint = "/api/{resource_type}",
                requestParams = {{}},
                data = {{}}
            }} = params;
            
            const url = `${{this.baseUrl}}${{endpoint}}`;
            const response = await fetch(url, {{
                method,
                headers: this.headers,
                body: method !== "GET" ? JSON.stringify(data) : undefined,
                ...(method === "GET" && {{ params: requestParams }})
            }});
            
            if (!response.ok) {{
                throw new Error(`HTTP ${{response.status}}: ${{response.statusText}}`);
            }}
            
            const responseData = await response.json();
            
            return {{
                success: true,
                data: responseData,
                error: null
            }};
            
        }} catch (error) {{
            return {{
                success: false,
                data: null,
                error: error.message
            }};
        }}
    }}
    
    getMetadata() {{
        return {{
            id: "{capability_id}",
            name: "{node['name']}",
            description: "{node['description']}",
            category: "{node['category']}",
            platform: "{platform_name}",
            resourceType: "{resource_type}"
        }};
    }}
}}

module.exports = {capability_id.charAt(0).toUpperCase() + capability_id.slice(1)}Capability;
'''
        
        return template
    
    def _generate_configuration(self, node: Dict[str, Any], platform_name: str = None) -> str:
        """Generate configuration for capability"""
        config = {
            "id": node['id'],
            "name": node['name'],
            "description": node['description'],
            "category": node['category'],
            "type": node['type'],
            "inputs": node['inputs'],
            "outputs": node['outputs'],
            "configuration": node['configuration'],
            "metadata": node['metadata'],
            "platform": platform_name,
            "version": "1.0.0",
            "created_at": datetime.now().isoformat()
        }
        
        return json.dumps(config, indent=2)
    
    def _generate_documentation(self, agent_builder_nodes: List[Dict[str, Any]], platform_name: str = None) -> Dict[str, Any]:
        """Generate documentation for capabilities"""
        documentation = {
            "platform": platform_name,
            "total_capabilities": len(agent_builder_nodes),
            "categories": {},
            "capabilities": {},
            "usage_examples": {},
            "setup_instructions": self._generate_setup_instructions(platform_name)
        }
        
        # Group by categories
        for node in agent_builder_nodes:
            category = node['category']
            if category not in documentation['categories']:
                documentation['categories'][category] = []
            documentation['categories'][category].append(node['id'])
        
        # Generate capability documentation
        for node in agent_builder_nodes:
            capability_id = node['id']
            documentation['capabilities'][capability_id] = {
                "name": node['name'],
                "description": node['description'],
                "category": node['category'],
                "inputs": node['inputs'],
                "outputs": node['outputs'],
                "use_cases": node['metadata']['use_cases'],
                "complexity": node['metadata']['complexity']
            }
        
        # Generate usage examples
        for node in agent_builder_nodes:
            capability_id = node['id']
            documentation['usage_examples'][capability_id] = self._generate_usage_example(node)
        
        return documentation
    
    def _generate_setup_instructions(self, platform_name: str = None) -> str:
        """Generate setup instructions"""
        if not platform_name:
            return "Setup instructions not available for this platform."
        
        return f"""
# {platform_name.title()} Integration Setup

## Prerequisites
1. {platform_name.title()} account
2. API key or access token
3. Python 3.7+ or Node.js 14+

## Installation
```bash
pip install requests  # For Python
npm install node-fetch  # For JavaScript
```

## Configuration
1. Set your API key as environment variable:
   ```bash
   export {platform_name.upper()}_API_KEY="your_api_key_here"
   ```

2. Initialize the capability:
   ```python
   from {platform_name.lower()}_capability import {platform_name.title()}Capability
   
   capability = {platform_name.title()}Capability(api_key="your_api_key")
   ```

## Usage
Each capability provides a simple interface for common operations.
See individual capability documentation for specific usage examples.
"""
    
    def _generate_usage_example(self, node: Dict[str, Any]) -> Dict[str, Any]:
        """Generate usage example for capability"""
        capability_id = node['id']
        resource_type = node['metadata']['resource_type']
        
        return {
            "python": f"""
# Python usage example
from {capability_id} import {capability_id.title()}Capability

capability = {capability_id.title()}Capability(api_key="your_api_key")

# Execute the capability
result = capability.execute(
    method="GET",
    endpoint="/api/{resource_type}",
    params={{"limit": 10}}
)

if result["success"]:
    print("Data:", result["data"])
else:
    print("Error:", result["error"])
""",
            "javascript": f"""
// JavaScript usage example
const {capability_id.charAt(0).toUpperCase() + capability_id.slice(1)}Capability = require('./{capability_id}');

const capability = new {capability_id.charAt(0).toUpperCase() + capability_id.slice(1)}Capability('your_api_key');

// Execute the capability
const result = await capability.execute({{
    method: 'GET',
    endpoint: '/api/{resource_type}',
    requestParams: {{ limit: 10 }}
}});

if (result.success) {{
    console.log('Data:', result.data);
}} else {{
    console.log('Error:', result.error);
}}
"""
        }
    
    def _load_business_function_mapping(self) -> Dict[str, Any]:
        """Load business function mapping configuration"""
        return {
            "slack": {
                "chat": {
                    "name": "Messaging",
                    "category": "communication",
                    "use_cases": ["Send messages", "List conversations", "Manage channels"],
                    "description": "Handle Slack messaging operations"
                },
                "users": {
                    "name": "User Management",
                    "category": "user_management",
                    "use_cases": ["List users", "Get user info", "Update user status"],
                    "description": "Manage Slack user operations"
                }
            },
            "github": {
                "repos": {
                    "name": "Repository Management",
                    "category": "development",
                    "use_cases": ["List repositories", "Create repos", "Manage issues"],
                    "description": "Handle GitHub repository operations"
                },
                "issues": {
                    "name": "Issue Management",
                    "category": "project_management",
                    "use_cases": ["Create issues", "Update issues", "List issues"],
                    "description": "Manage GitHub issues"
                }
            },
            "general": {
                "users": {
                    "name": "User Management",
                    "category": "user_management",
                    "use_cases": ["List users", "Get user details", "Update users"],
                    "description": "Manage user operations"
                },
                "files": {
                    "name": "File Management",
                    "category": "file_storage",
                    "use_cases": ["Upload files", "Download files", "List files"],
                    "description": "Handle file operations"
                }
            }
        }
    
    def _load_agent_builder_templates(self) -> Dict[str, Any]:
        """Load Agent Builder templates"""
        return {
            "node_template": {
                "type": "action",
                "inputs": [],
                "outputs": [],
                "configuration": {}
            },
            "python_template": {
                "class_name": "Capability",
                "methods": ["execute", "get_metadata"]
            },
            "javascript_template": {
                "class_name": "Capability",
                "methods": ["execute", "getMetadata"]
            }
        } 