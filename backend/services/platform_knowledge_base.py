"""
Platform Knowledge Base
========================
Centralized repository of platform-specific knowledge, configurations, and business logic
for generating high-quality integrations.
"""

from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from backend.models.integration_config import (
    NodeIntegrationConfig, ToolConfig, AuthConfig, AuthType, HttpMethod,
    ParameterConfig, ParameterType, NodePortConfig, NodePortType, 
    NodeExampleConfig, BusinessLogicConfig, NodeCategory
)

@dataclass
class PlatformKnowledge:
    """Complete knowledge about a platform"""
    platform_id: str
    display_name: str
    description: str
    base_url: str
    icon: str
    category: NodeCategory
    auth_config: AuthConfig
    business_logic: BusinessLogicConfig
    common_operations: List[ToolConfig]
    examples: List[NodeExampleConfig]
    documentation_url: Optional[str] = None
    developer_portal_url: Optional[str] = None

class PlatformKnowledgeBase:
    """Centralized knowledge base for all supported platforms"""
    
    def __init__(self):
        self._platforms: Dict[str, PlatformKnowledge] = {}
        self._load_platform_knowledge()
    
    def _load_platform_knowledge(self):
        """Load all platform knowledge"""
        # We'll load these one by one as we create them
        self._load_notion_knowledge()
        # Future platforms will be added here
        
    def get_platform_knowledge(self, platform_id: str) -> Optional[PlatformKnowledge]:
        """Get knowledge for a specific platform"""
        return self._platforms.get(platform_id)
    
    def list_supported_platforms(self) -> List[str]:
        """Get list of all supported platform IDs"""
        return list(self._platforms.keys())
    
    def generate_node_config(self, platform_id: str) -> Optional[NodeIntegrationConfig]:
        """Generate a complete NodeIntegrationConfig from platform knowledge"""
        knowledge = self.get_platform_knowledge(platform_id)
        if not knowledge:
            return None
        
        # Standard input and output ports for all integrations
        input_ports = [
            NodePortConfig(
                id="trigger",
                name="Trigger",
                type=NodePortType.ANY,
                required=True,
                description="Trigger the operation"
            ),
            NodePortConfig(
                id="query_data",
                name="Query Data", 
                type=NodePortType.OBJECT,
                required=False,
                description="Additional query parameters"
            )
        ]
        
        output_ports = [
            NodePortConfig(
                id="result",
                name="Result",
                type=NodePortType.OBJECT,
                required=False,
                description="Operation result"
            ),
            NodePortConfig(
                id="error",
                name="Error",
                type=NodePortType.OBJECT,
                required=False,
                description="Error information if operation fails"
            )
        ]
        
        return NodeIntegrationConfig(
            platform=knowledge.platform_id,
            name=knowledge.display_name,
            description=knowledge.description,
            base_url=knowledge.base_url,
            auth=knowledge.auth_config,
            tools=knowledge.common_operations,
            node_category=knowledge.category,
            node_icon=knowledge.icon,
            input_ports=input_ports,
            output_ports=output_ports,
            examples=knowledge.examples,
            business_logic=knowledge.business_logic,
            version="1.0.0"
        )
    
    def _load_notion_knowledge(self):
        """Load Notion platform knowledge"""
        
        # Notion authentication
        auth_config = AuthConfig(
            type=AuthType.BEARER,
            token_var="NOTION_TOKEN",
            custom_config={
                "token_prefix": "Bearer",
                "required_headers": {
                    "Notion-Version": "2022-06-28"
                }
            }
        )
        
        # Notion business logic
        business_logic = BusinessLogicConfig(
            id_cleaning=True,  # Remove hyphens from UUIDs
            pagination={
                "max_page_size": 100,
                "cursor_field": "next_cursor",
                "has_more_field": "has_more"
            },
            retry_config={
                "max_attempts": 3,
                "backoff_factor": 2,
                "retry_status_codes": [429, 502, 503, 504]
            },
            error_mapping={
                "400": "Invalid request - check your parameters",
                "401": "Unauthorized - check your API token",
                "403": "Forbidden - integration may not have required permissions",
                "404": "Not found - database or page may not exist or be inaccessible",
                "429": "Rate limited - request will be retried automatically",
                "500": "Notion server error - request will be retried",
                "503": "Notion service unavailable - request will be retried"
            },
            custom_headers={
                "Content-Type": "application/json",
                "Notion-Version": "2022-06-28"
            },
            rate_limits={
                "requests_per_second": 3,
                "burst_limit": 10
            },
            data_transformations={
                "uuid_cleaning": "remove_hyphens",
                "property_formats": {
                    "title": "rich_text_array",
                    "rich_text": "rich_text_array", 
                    "select": "select_object",
                    "multi_select": "multi_select_array",
                    "date": "date_object",
                    "number": "number_value",
                    "checkbox": "boolean_value"
                }
            }
        )
        
        # Common Notion operations
        operations = [
            ToolConfig(
                name="query_database",
                description="Query a Notion database with filters and sorting",
                method=HttpMethod.POST,
                endpoint="/v1/databases/{database_id}/query",
                parameters=[
                    ParameterConfig(
                        name="database_id",
                        type=ParameterType.STRING,
                        description="Notion database ID",
                        required=True,
                        example="abc123-def456-ghi789"
                    ),
                    ParameterConfig(
                        name="filter",
                        type=ParameterType.OBJECT,
                        description="Filter criteria for database query",
                        required=False,
                        default_value={},
                        example={
                            "property": "Status",
                            "select": {"equals": "In Progress"}
                        }
                    ),
                    ParameterConfig(
                        name="sorts",
                        type=ParameterType.ARRAY,
                        description="Sort criteria for results",
                        required=False,
                        default_value=[],
                        example=[{
                            "property": "Created",
                            "direction": "descending"
                        }]
                    ),
                    ParameterConfig(
                        name="page_size",
                        type=ParameterType.INTEGER,
                        description="Number of results to return (max 100)",
                        required=False,
                        default_value=100,
                        minimum=1,
                        maximum=100
                    )
                ],
                business_logic=BusinessLogicConfig(
                    id_cleaning=True,
                    pagination={"max_page_size": 100}
                ),
                sample_prompts=[
                    "Get all tasks from the project database",
                    "Find pages where status is 'In Progress'",
                    "Query the database for items created this week"
                ]
            ),
            
            ToolConfig(
                name="create_page",
                description="Create a new page in a Notion database",
                method=HttpMethod.POST,
                endpoint="/v1/pages",
                parameters=[
                    ParameterConfig(
                        name="database_id",
                        type=ParameterType.STRING,
                        description="Parent database ID",
                        required=True,
                        example="abc123-def456-ghi789"
                    ),
                    ParameterConfig(
                        name="properties",
                        type=ParameterType.OBJECT,
                        description="Page properties to set",
                        required=True,
                        example={
                            "Name": {
                                "title": [{"text": {"content": "New Task"}}]
                            },
                            "Status": {
                                "select": {"name": "Not Started"}
                            }
                        }
                    ),
                    ParameterConfig(
                        name="content",
                        type=ParameterType.ARRAY,
                        description="Page content blocks",
                        required=False,
                        default_value=[],
                        example=[{
                            "object": "block",
                            "type": "paragraph",
                            "paragraph": {
                                "rich_text": [{"text": {"content": "Task description"}}]
                            }
                        }]
                    )
                ],
                business_logic=BusinessLogicConfig(
                    id_cleaning=True,
                    data_transformations={
                        "property_validation": True,
                        "content_blocks": True
                    }
                ),
                sample_prompts=[
                    "Create a new task page with title 'Launch Meeting'",
                    "Add a page to the database with status 'In Progress'",
                    "Create a new entry in the projects database"
                ]
            ),
            
            ToolConfig(
                name="update_page",
                description="Update properties of an existing Notion page",
                method=HttpMethod.PATCH,
                endpoint="/v1/pages/{page_id}",
                parameters=[
                    ParameterConfig(
                        name="page_id",
                        type=ParameterType.STRING,
                        description="Page ID to update",
                        required=True,
                        example="abc123-def456-ghi789"
                    ),
                    ParameterConfig(
                        name="properties",
                        type=ParameterType.OBJECT,
                        description="Properties to update",
                        required=True,
                        example={
                            "Status": {"select": {"name": "Complete"}},
                            "Due Date": {"date": {"start": "2024-12-31"}}
                        }
                    )
                ],
                business_logic=BusinessLogicConfig(
                    id_cleaning=True
                ),
                sample_prompts=[
                    "Mark the task as complete",
                    "Update the status to 'In Progress'",
                    "Change the due date to next Friday"
                ]
            ),
            
            ToolConfig(
                name="get_page",
                description="Retrieve a Notion page by ID",
                method=HttpMethod.GET,
                endpoint="/v1/pages/{page_id}",
                parameters=[
                    ParameterConfig(
                        name="page_id",
                        type=ParameterType.STRING,
                        description="Page ID to retrieve",
                        required=True,
                        example="abc123-def456-ghi789"
                    )
                ],
                business_logic=BusinessLogicConfig(
                    id_cleaning=True
                ),
                sample_prompts=[
                    "Get the details of the task page",
                    "Retrieve information about this page",
                    "Show me the page contents"
                ]
            ),
            
            ToolConfig(
                name="search",
                description="Search across the Notion workspace",
                method=HttpMethod.POST,
                endpoint="/v1/search",
                parameters=[
                    ParameterConfig(
                        name="query",
                        type=ParameterType.STRING,
                        description="Search query text",
                        required=False,
                        example="meeting notes"
                    ),
                    ParameterConfig(
                        name="filter",
                        type=ParameterType.OBJECT,
                        description="Filter search results",
                        required=False,
                        example={
                            "value": "page",
                            "property": "object"
                        }
                    ),
                    ParameterConfig(
                        name="page_size",
                        type=ParameterType.INTEGER,
                        description="Number of results to return",
                        required=False,
                        default_value=100,
                        minimum=1,
                        maximum=100
                    )
                ],
                business_logic=BusinessLogicConfig(
                    pagination={"max_page_size": 100}
                ),
                sample_prompts=[
                    "Search for pages containing 'project plan'",
                    "Find all database entries",
                    "Search for meeting notes from last week"
                ]
            )
        ]
        
        # Usage examples
        examples = [
            NodeExampleConfig(
                name="Query Project Tasks",
                description="Query a project database for tasks with specific status",
                config={
                    "operation": "query_database",
                    "database_id": "your-database-id",
                    "filter": {
                        "and": [
                            {
                                "property": "Status",
                                "select": {"equals": "In Progress"}
                            },
                            {
                                "property": "Assignee",
                                "people": {"is_not_empty": True}
                            }
                        ]
                    },
                    "sorts": [
                        {
                            "property": "Due Date",
                            "direction": "ascending"
                        }
                    ]
                }
            ),
            
            NodeExampleConfig(
                name="Create Task Page",
                description="Create a new task in a project database",
                config={
                    "operation": "create_page",
                    "database_id": "your-database-id",
                    "properties": {
                        "Name": {
                            "title": [{"text": {"content": "Review Marketing Strategy"}}]
                        },
                        "Status": {
                            "select": {"name": "Not Started"}
                        },
                        "Priority": {
                            "select": {"name": "High"}
                        },
                        "Due Date": {
                            "date": {"start": "2024-01-15"}
                        },
                        "Assignee": {
                            "people": [{"id": "user-id-here"}]
                        }
                    },
                    "content": [
                        {
                            "object": "block",
                            "type": "paragraph",
                            "paragraph": {
                                "rich_text": [
                                    {
                                        "type": "text",
                                        "text": {"content": "Review and update our marketing strategy for Q1. Focus on digital channels and customer acquisition."}
                                    }
                                ]
                            }
                        },
                        {
                            "object": "block",
                            "type": "to_do",
                            "to_do": {
                                "rich_text": [{"text": {"content": "Analyze current performance metrics"}}],
                                "checked": False
                            }
                        }
                    ]
                }
            ),
            
            NodeExampleConfig(
                name="Search and Update",
                description="Search for pages and update their status",
                config={
                    "operation": "search",
                    "query": "weekly report",
                    "filter": {
                        "value": "page",
                        "property": "object"
                    }
                }
            )
        ]
        
        # Create the platform knowledge
        notion_knowledge = PlatformKnowledge(
            platform_id="notion",
            display_name="Notion Integration",
            description="Comprehensive Notion API integration for database operations, page management, and content manipulation",
            base_url="https://api.notion.com/v1",
            icon="📝",
            category=NodeCategory.INTEGRATION,
            auth_config=auth_config,
            business_logic=business_logic,
            common_operations=operations,
            examples=examples,
            documentation_url="https://developers.notion.com/",
            developer_portal_url="https://www.notion.so/my-integrations"
        )
        
        self._platforms["notion"] = notion_knowledge

# Global instance
platform_kb = PlatformKnowledgeBase()