
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Literal, Union
from enum import Enum

class AuthType(str, Enum):
    BEARER = "bearer"
    OAUTH2 = "oauth2"
    API_KEY = "api_key"
    BASIC = "basic"
    CUSTOM = "custom"

class HttpMethod(str, Enum):
    GET = "GET"
    
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"

class ParameterType(str, Enum):
    STRING = "string"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    OBJECT = "object"
    ARRAY = "array"

class NodeCategory(str, Enum):
    INTEGRATION = "INTEGRATION"
    TRANSFORMATION = "TRANSFORMATION"
    LOGIC = "LOGIC"
    DATA = "DATA"

class NodePortType(str, Enum):
    ANY = "any"
    STRING = "string"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    OBJECT = "object"
    ARRAY = "array"

class ParameterConfig(BaseModel):
    name: str = Field(..., description="Parameter name")
    type: ParameterType = Field(..., description="Parameter type")
    description: Optional[str] = Field(None, description="Parameter description")
    required: bool = Field(True, description="Whether parameter is required")
    default_value: Optional[Any] = Field(None, description="Default value")
    example: Optional[Any] = Field(None, description="Example value")
    enum_values: Optional[List[str]] = Field(None, description="Valid enum values")
    format: Optional[str] = Field(None, description="Parameter format (e.g., 'password', 'date')")
    minimum: Optional[Union[int, float]] = Field(None, description="Minimum value for numbers")
    maximum: Optional[Union[int, float]] = Field(None, description="Maximum value for numbers")

class NodePortConfig(BaseModel):
    id: str = Field(..., description="Port identifier")
    name: str = Field(..., description="Port display name")
    type: NodePortType = Field(..., description="Port data type") 
    required: bool = Field(True, description="Whether port is required")
    description: Optional[str] = Field(None, description="Port description")

class NodeExampleConfig(BaseModel):
    name: str = Field(..., description="Example name")
    description: str = Field(..., description="Example description")
    config: Dict[str, Any] = Field(..., description="Example configuration")

class BusinessLogicConfig(BaseModel):
    id_cleaning: Optional[bool] = Field(False, description="Whether to clean IDs (remove hyphens, etc.)")
    pagination: Optional[Dict[str, Any]] = Field(None, description="Pagination configuration")
    retry_config: Optional[Dict[str, Any]] = Field(None, description="Retry configuration")
    error_mapping: Optional[Dict[str, str]] = Field(None, description="Error code to message mapping")
    custom_headers: Optional[Dict[str, str]] = Field(None, description="Custom headers required")
    rate_limits: Optional[Dict[str, Any]] = Field(None, description="Rate limiting configuration")
    data_transformations: Optional[Dict[str, Any]] = Field(None, description="Data transformation rules")

class ToolConfig(BaseModel):
    name: str = Field(..., description="Tool name (must be valid Python function name)")
    description: str = Field(..., description="What this tool does")
    method: HttpMethod = Field(..., description="HTTP method")
    endpoint: str = Field(..., description="API endpoint path")
    parameters: List[ParameterConfig] = Field(default=[], description="Tool parameters")
    sample_prompts: List[str] = Field(default=[], description="Sample natural language prompts")
    response_description: Optional[str] = Field(None, description="Description of expected response")
    business_logic: Optional[BusinessLogicConfig] = Field(None, description="Platform-specific business logic")
    request_transform: Optional[str] = Field(None, description="Python code to transform request data")
    response_transform: Optional[str] = Field(None, description="Python code to transform response data")
    
class AuthConfig(BaseModel):
    type: AuthType = Field(..., description="Authentication type")
    token_var: Optional[str] = Field(None, description="Environment variable name for token")
    header_name: Optional[str] = Field(None, description="Custom header name for auth")
    oauth_config: Optional[Dict[str, Any]] = Field(None, description="OAuth2 configuration")
    custom_config: Optional[Dict[str, Any]] = Field(None, description="Custom auth configuration")

class IntegrationConfig(BaseModel):
    platform: str = Field(..., description="Platform identifier (e.g., 'notion')")
    name: str = Field(..., description="Human-readable name for the integration")
    description: Optional[str] = Field(None, description="Integration description")
    base_url: str = Field(..., description="API base URL")
    auth: AuthConfig = Field(..., description="Authentication configuration")
    tools: List[ToolConfig] = Field(..., description="Available tools/capabilities")
    headers: Optional[Dict[str, str]] = Field(default={}, description="Default headers to include")
    version: str = Field(default="1.0.0", description="Integration version")

class NodeIntegrationConfig(IntegrationConfig):
    """Enhanced integration config for node-based integrations"""
    node_category: NodeCategory = Field(default=NodeCategory.INTEGRATION, description="Node category")
    node_icon: str = Field(default="🔗", description="Node icon")
    input_ports: List[NodePortConfig] = Field(default=[], description="Node input ports")
    output_ports: List[NodePortConfig] = Field(default=[], description="Node output ports") 
    examples: List[NodeExampleConfig] = Field(default=[], description="Usage examples")
    business_logic: Optional[BusinessLogicConfig] = Field(None, description="Platform-specific business logic")
    config_schema: Optional[Dict[str, Any]] = Field(None, description="JSON schema for configuration")
    defaults: Optional[Dict[str, Any]] = Field(None, description="Default configuration values")
    
    class Config:
        schema_extra = {
            "example": {
                "platform": "notion",
                "name": "Notion Integration",
                "description": "Manage Notion pages and databases",
                "base_url": "https://api.notion.com",
                "auth": {
                    "type": "bearer",
                    "token_var": "NOTION_TOKEN"
                },
                "tools": [
                    {
                        "name": "create_page",
                        "description": "Create a new page in a database",
                        "method": "POST",
                        "endpoint": "/v1/pages",
                        "parameters": [
                            {
                                "name": "title",
                                "type": "string",
                                "description": "Page title",
                                "required": True
                            },
                            {
                                "name": "parent_id",
                                "type": "string", 
                                "description": "Parent database ID",
                                "required": True
                            }
                        ],
                        "sample_prompts": [
                            "Create a page titled 'Launch Plan' in the Marketing database",
                            "Add a new task page for the project"
                        ]
                    }
                ],
                "headers": {
                    "Content-Type": "application/json",
                    "Notion-Version": "2022-06-28"
                }
            }
        }

class GenerationOptions(BaseModel):
    include_tests: bool = Field(default=True, description="Include test files")
    include_docker: bool = Field(default=False, description="Include Dockerfile")
    include_readme: bool = Field(default=True, description="Include README.md")
    python_version: str = Field(default="3.9", description="Target Python version")
    framework: Literal["flask", "fastapi"] = Field(default="flask", description="Web framework to use")
    output_format: Literal["agent", "node", "sdk", "api_client"] = Field(default="agent", description="Output format to generate")

class IntegrationRequest(BaseModel):
    config: Union[IntegrationConfig, NodeIntegrationConfig]
    options: Optional[GenerationOptions] = Field(default=GenerationOptions())

class NodeIntegrationRequest(BaseModel):
    config: NodeIntegrationConfig
    options: Optional[GenerationOptions] = Field(default=GenerationOptions())

class TestRequest(BaseModel):
    prompt: str = Field(..., description="Natural language prompt to test")
    context: Optional[Dict[str, Any]] = Field(default={}, description="Additional context") 