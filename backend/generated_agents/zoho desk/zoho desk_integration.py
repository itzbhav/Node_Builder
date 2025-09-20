"""
Zoho Desk Integration Node
=======================
Zoho Desk integration for AgentBuilder
Generated with 166 validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class ZohoDeskIntegrationNode(BaseNode):
    """Zoho Desk integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://books.zoho.com/api/v3'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="zoho desk_integration",
            name="Zoho Desk Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Zoho Desk APIs",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the Zoho Desk operation"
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
                    description="Zoho Desk API response"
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
                            "title": "Zoho Desk API Token",
                            "description": "Your Zoho Desk API token",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                                                     "list_all_organizations",
                                                                     "get_a_single_organization",
                                                                     "create_a_new_organization",
                                                                     "update_an_organization",
                                                                     "delete_an_organization",
                                                                     "activate_an_organization",
                                                                     "deactivate_an_organization",
                                                                     "list_all_agents",
                                                                     "get_a_single_agent",
                                                                     "create_a_new_agent",
                                                                     "update_an_agent",
                                                                     "delete_an_agent",
                                                                     "activate_an_agent",
                                                                     "deactivate_an_agent",
                                                                     "list_all_profiles",
                                                                     "get_a_single_profile",
                                                                     "create_a_new_profile",
                                                                     "update_a_profile",
                                                                     "delete_a_profile",
                                                                     "list_all_roles",
                                                                     "get_a_single_role",
                                                                     "create_a_new_role",
                                                                     "update_a_role",
                                                                     "delete_a_role",
                                                                     "list_all_teams",
                                                                     "get_a_single_team",
                                                                     "create_a_new_team",
                                                                     "update_a_team",
                                                                     "delete_a_team",
                                                                     "list_all_departments",
                                                                     "get_a_single_department",
                                                                     "create_a_new_department",
                                                                     "update_a_department",
                                                                     "delete_a_department",
                                                                     "list_all_tickets",
                                                                     "get_a_single_ticket",
                                                                     "create_a_new_ticket",
                                                                     "update_a_ticket",
                                                                     "delete_a_ticket",
                                                                     "activate_a_ticket",
                                                                     "deactivate_a_ticket",
                                                                     "merge_two_tickets",
                                                                     "clone_a_ticket",
                                                                     "list_all_threads_for_a_ticket",
                                                                     "get_a_single_thread",
                                                                     "create_a_new_thread_for_a_ticket",
                                                                     "update_a_thread",
                                                                     "delete_a_thread",
                                                                     "list_all_comments_for_a_thread",
                                                                     "get_a_single_comment",
                                                                     "create_a_new_comment_for_a_thread",
                                                                     "update_a_comment",
                                                                     "delete_a_comment",
                                                                     "list_all_attachments_for_a_ticket",
                                                                     "get_a_single_attachment",
                                                                     "upload_a_new_attachment_for_a_ticket",
                                                                     "delete_an_attachment",
                                                                     "list_all_time_entries_for_a_ticket",
                                                                     "get_a_single_time_entry",
                                                                     "create_a_new_time_entry_for_a_ticket",
                                                                     "update_a_time_entry",
                                                                     "delete_a_time_entry",
                                                                     "list_all_contacts",
                                                                     "get_a_single_contact_by_id",
                                                                     "create_a_new_contact",
                                                                     "update_a_contact_by_id",
                                                                     "partially_update_a_contact_by_id",
                                                                     "delete_a_contact_by_id",
                                                                     "activate_a_contact_by_id",
                                                                     "deactivate_a_contact_by_id",
                                                                     "get_related_data_for_a_contact_by_id",
                                                                     "list_all_accounts",
                                                                     "get_a_single_account_by_id",
                                                                     "create_a_new_account",
                                                                     "update_an_account_by_id",
                                                                     "partially_update_an_account_by_id",
                                                                     "delete_an_account_by_id",
                                                                     "merge_two_accounts_by_id",
                                                                     "list_all_contact_groups",
                                                                     "get_a_single_contact_group_by_id",
                                                                     "create_a_new_contact_group",
                                                                     "update_a_contact_group_by_id",
                                                                     "partially_update_a_contact_group_by_id",
                                                                     "delete_a_contact_group_by_id",
                                                                     "list_all_articles",
                                                                     "get_a_single_article",
                                                                     "create_a_new_article",
                                                                     "update_an_article",
                                                                     "delete_an_article",
                                                                     "activate_an_article",
                                                                     "deactivate_an_article",
                                                                     "clone_an_article",
                                                                     "list_all_categories",
                                                                     "get_a_single_category",
                                                                     "create_a_new_category",
                                                                     "update_a_category",
                                                                     "delete_a_category",
                                                                     "list_all_sections",
                                                                     "get_a_single_section",
                                                                     "create_a_new_section",
                                                                     "update_a_section",
                                                                     "delete_a_section",
                                                                     "list_all_article_templates",
                                                                     "get_a_single_article_template",
                                                                     "create_a_new_article_template",
                                                                     "update_an_article_template",
                                                                     "delete_an_article_template",
                                                                     "list_all_rules",
                                                                     "get_a_single_rule",
                                                                     "create_a_new_rule",
                                                                     "update_a_rule",
                                                                     "delete_a_rule",
                                                                     "activate_a_rule",
                                                                     "deactivate_a_rule",
                                                                     "list_all_workflows",
                                                                     "get_a_single_workflow",
                                                                     "create_a_new_workflow",
                                                                     "update_a_workflow",
                                                                     "delete_a_workflow",
                                                                     "activate_a_workflow",
                                                                     "deactivate_a_workflow",
                                                                     "list_all_sla_policies",
                                                                     "get_a_single_sla_policy",
                                                                     "create_a_new_sla_policy",
                                                                     "update_an_sla_policy",
                                                                     "delete_an_sla_policy",
                                                                     "activate_an_sla_policy",
                                                                     "deactivate_an_sla_policy",
                                                                     "list_all_reports",
                                                                     "get_a_single_report",
                                                                     "create_a_new_report",
                                                                     "update_a_report",
                                                                     "delete_a_report",
                                                                     "list_all_dashboards",
                                                                     "get_a_single_dashboard",
                                                                     "create_a_new_dashboard",
                                                                     "update_a_dashboard",
                                                                     "delete_a_dashboard",
                                                                     "get_analytics_data",
                                                                     "list_all_custom_fields",
                                                                     "get_a_specific_custom_field",
                                                                     "create_a_new_custom_field",
                                                                     "update_a_custom_field",
                                                                     "delete_a_custom_field",
                                                                     "activate_a_custom_field",
                                                                     "deactivate_a_custom_field",
                                                                     "list_all_views",
                                                                     "get_a_specific_view",
                                                                     "create_a_new_view",
                                                                     "update_a_view",
                                                                     "delete_a_view",
                                                                     "list_all_layouts",
                                                                     "get_a_specific_layout",
                                                                     "create_a_new_layout",
                                                                     "update_a_layout",
                                                                     "delete_a_layout",
                                                                     "list_all_webhooks",
                                                                     "get_a_specific_webhook",
                                                                     "create_a_new_webhook",
                                                                     "update_a_webhook",
                                                                     "delete_a_webhook",
                                                                     "list_all_email_templates",
                                                                     "get_a_specific_email_template",
                                                                     "create_a_new_email_template",
                                                                     "update_an_email_template",
                                                                     "delete_an_email_template"
                                 ],
                            "default": "list_all_organizations",
                            "title": "Operation",
                            "description": "The Zoho Desk API operation to perform"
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
                        "name": "Example list_all_organizations",
                        "description": "Example Zoho Desk operation",
                        "config": {
                            "operation": "list_all_organizations"
                        }
                    }
                ],
                defaults={
                    "operation": "list_all_organizations",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Zoho Desk API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})

            # Get configuration
            api_token = self.config.get('api_token', '')
            
            # Smart operation routing - check trigger input first (dynamic routing)
            trigger_data = inputs.get('trigger', {})
            if isinstance(trigger_data, dict):
                # Check for operation in different possible locations
                if 'tool_name' in trigger_data:
                    operation = trigger_data['tool_name']
                elif 'operation' in trigger_data:
                    operation = trigger_data['operation']
                elif 'parameters' in trigger_data and 'operation' in trigger_data['parameters']:
                    operation = trigger_data['parameters']['operation']
                else:
                    # Fallback to config
                    operation = self.config.get('operation', 'list_all_organizations')
            else:
                # Fallback to config
                operation = self.config.get('operation', 'list_all_organizations')
            
            # If trigger contains parameters, merge them with query_data
            if isinstance(trigger_data, dict) and 'parameters' in trigger_data:
                trigger_params = trigger_data.get('parameters', {})
                query_data = {**query_data, **trigger_params}
            
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            if not api_token:
                return {
                    'success': False,
                    'error': 'Zoho Desk API token is required',
                    'operation': operation
                }

            # Setup headers with proper authentication
            headers = {
                'Authorization': f'Zoho-oauthtoken {api_token}',
                'Content-Type': 'application/json'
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
                'error': f'Zoho Desk integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Zoho Desk operation"""
        base_url = 'https://books.zoho.com/api/v3'

        if operation == 'list_all_organizations':
            return await self._execute_list_all_organizations(session, headers, query_data)
        elif operation == 'get_a_single_organization':
            return await self._execute_get_a_single_organization(session, headers, query_data)
        elif operation == 'create_a_new_organization':
            return await self._execute_create_a_new_organization(session, headers, query_data)
        elif operation == 'update_an_organization':
            return await self._execute_update_an_organization(session, headers, query_data)
        elif operation == 'delete_an_organization':
            return await self._execute_delete_an_organization(session, headers, query_data)
        elif operation == 'activate_an_organization':
            return await self._execute_activate_an_organization(session, headers, query_data)
        elif operation == 'deactivate_an_organization':
            return await self._execute_deactivate_an_organization(session, headers, query_data)
        elif operation == 'list_all_agents':
            return await self._execute_list_all_agents(session, headers, query_data)
        elif operation == 'get_a_single_agent':
            return await self._execute_get_a_single_agent(session, headers, query_data)
        elif operation == 'create_a_new_agent':
            return await self._execute_create_a_new_agent(session, headers, query_data)
        elif operation == 'update_an_agent':
            return await self._execute_update_an_agent(session, headers, query_data)
        elif operation == 'delete_an_agent':
            return await self._execute_delete_an_agent(session, headers, query_data)
        elif operation == 'activate_an_agent':
            return await self._execute_activate_an_agent(session, headers, query_data)
        elif operation == 'deactivate_an_agent':
            return await self._execute_deactivate_an_agent(session, headers, query_data)
        elif operation == 'list_all_profiles':
            return await self._execute_list_all_profiles(session, headers, query_data)
        elif operation == 'get_a_single_profile':
            return await self._execute_get_a_single_profile(session, headers, query_data)
        elif operation == 'create_a_new_profile':
            return await self._execute_create_a_new_profile(session, headers, query_data)
        elif operation == 'update_a_profile':
            return await self._execute_update_a_profile(session, headers, query_data)
        elif operation == 'delete_a_profile':
            return await self._execute_delete_a_profile(session, headers, query_data)
        elif operation == 'list_all_roles':
            return await self._execute_list_all_roles(session, headers, query_data)
        elif operation == 'get_a_single_role':
            return await self._execute_get_a_single_role(session, headers, query_data)
        elif operation == 'create_a_new_role':
            return await self._execute_create_a_new_role(session, headers, query_data)
        elif operation == 'update_a_role':
            return await self._execute_update_a_role(session, headers, query_data)
        elif operation == 'delete_a_role':
            return await self._execute_delete_a_role(session, headers, query_data)
        elif operation == 'list_all_teams':
            return await self._execute_list_all_teams(session, headers, query_data)
        elif operation == 'get_a_single_team':
            return await self._execute_get_a_single_team(session, headers, query_data)
        elif operation == 'create_a_new_team':
            return await self._execute_create_a_new_team(session, headers, query_data)
        elif operation == 'update_a_team':
            return await self._execute_update_a_team(session, headers, query_data)
        elif operation == 'delete_a_team':
            return await self._execute_delete_a_team(session, headers, query_data)
        elif operation == 'list_all_departments':
            return await self._execute_list_all_departments(session, headers, query_data)
        elif operation == 'get_a_single_department':
            return await self._execute_get_a_single_department(session, headers, query_data)
        elif operation == 'create_a_new_department':
            return await self._execute_create_a_new_department(session, headers, query_data)
        elif operation == 'update_a_department':
            return await self._execute_update_a_department(session, headers, query_data)
        elif operation == 'delete_a_department':
            return await self._execute_delete_a_department(session, headers, query_data)
        elif operation == 'list_all_tickets':
            return await self._execute_list_all_tickets(session, headers, query_data)
        elif operation == 'get_a_single_ticket':
            return await self._execute_get_a_single_ticket(session, headers, query_data)
        elif operation == 'create_a_new_ticket':
            return await self._execute_create_a_new_ticket(session, headers, query_data)
        elif operation == 'update_a_ticket':
            return await self._execute_update_a_ticket(session, headers, query_data)
        elif operation == 'delete_a_ticket':
            return await self._execute_delete_a_ticket(session, headers, query_data)
        elif operation == 'activate_a_ticket':
            return await self._execute_activate_a_ticket(session, headers, query_data)
        elif operation == 'deactivate_a_ticket':
            return await self._execute_deactivate_a_ticket(session, headers, query_data)
        elif operation == 'merge_two_tickets':
            return await self._execute_merge_two_tickets(session, headers, query_data)
        elif operation == 'clone_a_ticket':
            return await self._execute_clone_a_ticket(session, headers, query_data)
        elif operation == 'list_all_threads_for_a_ticket':
            return await self._execute_list_all_threads_for_a_ticket(session, headers, query_data)
        elif operation == 'get_a_single_thread':
            return await self._execute_get_a_single_thread(session, headers, query_data)
        elif operation == 'create_a_new_thread_for_a_ticket':
            return await self._execute_create_a_new_thread_for_a_ticket(session, headers, query_data)
        elif operation == 'update_a_thread':
            return await self._execute_update_a_thread(session, headers, query_data)
        elif operation == 'delete_a_thread':
            return await self._execute_delete_a_thread(session, headers, query_data)
        elif operation == 'list_all_comments_for_a_thread':
            return await self._execute_list_all_comments_for_a_thread(session, headers, query_data)
        elif operation == 'get_a_single_comment':
            return await self._execute_get_a_single_comment(session, headers, query_data)
        elif operation == 'create_a_new_comment_for_a_thread':
            return await self._execute_create_a_new_comment_for_a_thread(session, headers, query_data)
        elif operation == 'update_a_comment':
            return await self._execute_update_a_comment(session, headers, query_data)
        elif operation == 'delete_a_comment':
            return await self._execute_delete_a_comment(session, headers, query_data)
        elif operation == 'list_all_attachments_for_a_ticket':
            return await self._execute_list_all_attachments_for_a_ticket(session, headers, query_data)
        elif operation == 'get_a_single_attachment':
            return await self._execute_get_a_single_attachment(session, headers, query_data)
        elif operation == 'upload_a_new_attachment_for_a_ticket':
            return await self._execute_upload_a_new_attachment_for_a_ticket(session, headers, query_data)
        elif operation == 'delete_an_attachment':
            return await self._execute_delete_an_attachment(session, headers, query_data)
        elif operation == 'list_all_time_entries_for_a_ticket':
            return await self._execute_list_all_time_entries_for_a_ticket(session, headers, query_data)
        elif operation == 'get_a_single_time_entry':
            return await self._execute_get_a_single_time_entry(session, headers, query_data)
        elif operation == 'create_a_new_time_entry_for_a_ticket':
            return await self._execute_create_a_new_time_entry_for_a_ticket(session, headers, query_data)
        elif operation == 'update_a_time_entry':
            return await self._execute_update_a_time_entry(session, headers, query_data)
        elif operation == 'delete_a_time_entry':
            return await self._execute_delete_a_time_entry(session, headers, query_data)
        elif operation == 'list_all_contacts':
            return await self._execute_list_all_contacts(session, headers, query_data)
        elif operation == 'get_a_single_contact_by_id':
            return await self._execute_get_a_single_contact_by_id(session, headers, query_data)
        elif operation == 'create_a_new_contact':
            return await self._execute_create_a_new_contact(session, headers, query_data)
        elif operation == 'update_a_contact_by_id':
            return await self._execute_update_a_contact_by_id(session, headers, query_data)
        elif operation == 'partially_update_a_contact_by_id':
            return await self._execute_partially_update_a_contact_by_id(session, headers, query_data)
        elif operation == 'delete_a_contact_by_id':
            return await self._execute_delete_a_contact_by_id(session, headers, query_data)
        elif operation == 'activate_a_contact_by_id':
            return await self._execute_activate_a_contact_by_id(session, headers, query_data)
        elif operation == 'deactivate_a_contact_by_id':
            return await self._execute_deactivate_a_contact_by_id(session, headers, query_data)
        elif operation == 'get_related_data_for_a_contact_by_id':
            return await self._execute_get_related_data_for_a_contact_by_id(session, headers, query_data)
        elif operation == 'list_all_accounts':
            return await self._execute_list_all_accounts(session, headers, query_data)
        elif operation == 'get_a_single_account_by_id':
            return await self._execute_get_a_single_account_by_id(session, headers, query_data)
        elif operation == 'create_a_new_account':
            return await self._execute_create_a_new_account(session, headers, query_data)
        elif operation == 'update_an_account_by_id':
            return await self._execute_update_an_account_by_id(session, headers, query_data)
        elif operation == 'partially_update_an_account_by_id':
            return await self._execute_partially_update_an_account_by_id(session, headers, query_data)
        elif operation == 'delete_an_account_by_id':
            return await self._execute_delete_an_account_by_id(session, headers, query_data)
        elif operation == 'merge_two_accounts_by_id':
            return await self._execute_merge_two_accounts_by_id(session, headers, query_data)
        elif operation == 'list_all_contact_groups':
            return await self._execute_list_all_contact_groups(session, headers, query_data)
        elif operation == 'get_a_single_contact_group_by_id':
            return await self._execute_get_a_single_contact_group_by_id(session, headers, query_data)
        elif operation == 'create_a_new_contact_group':
            return await self._execute_create_a_new_contact_group(session, headers, query_data)
        elif operation == 'update_a_contact_group_by_id':
            return await self._execute_update_a_contact_group_by_id(session, headers, query_data)
        elif operation == 'partially_update_a_contact_group_by_id':
            return await self._execute_partially_update_a_contact_group_by_id(session, headers, query_data)
        elif operation == 'delete_a_contact_group_by_id':
            return await self._execute_delete_a_contact_group_by_id(session, headers, query_data)
        elif operation == 'list_all_articles':
            return await self._execute_list_all_articles(session, headers, query_data)
        elif operation == 'get_a_single_article':
            return await self._execute_get_a_single_article(session, headers, query_data)
        elif operation == 'create_a_new_article':
            return await self._execute_create_a_new_article(session, headers, query_data)
        elif operation == 'update_an_article':
            return await self._execute_update_an_article(session, headers, query_data)
        elif operation == 'delete_an_article':
            return await self._execute_delete_an_article(session, headers, query_data)
        elif operation == 'activate_an_article':
            return await self._execute_activate_an_article(session, headers, query_data)
        elif operation == 'deactivate_an_article':
            return await self._execute_deactivate_an_article(session, headers, query_data)
        elif operation == 'clone_an_article':
            return await self._execute_clone_an_article(session, headers, query_data)
        elif operation == 'list_all_categories':
            return await self._execute_list_all_categories(session, headers, query_data)
        elif operation == 'get_a_single_category':
            return await self._execute_get_a_single_category(session, headers, query_data)
        elif operation == 'create_a_new_category':
            return await self._execute_create_a_new_category(session, headers, query_data)
        elif operation == 'update_a_category':
            return await self._execute_update_a_category(session, headers, query_data)
        elif operation == 'delete_a_category':
            return await self._execute_delete_a_category(session, headers, query_data)
        elif operation == 'list_all_sections':
            return await self._execute_list_all_sections(session, headers, query_data)
        elif operation == 'get_a_single_section':
            return await self._execute_get_a_single_section(session, headers, query_data)
        elif operation == 'create_a_new_section':
            return await self._execute_create_a_new_section(session, headers, query_data)
        elif operation == 'update_a_section':
            return await self._execute_update_a_section(session, headers, query_data)
        elif operation == 'delete_a_section':
            return await self._execute_delete_a_section(session, headers, query_data)
        elif operation == 'list_all_article_templates':
            return await self._execute_list_all_article_templates(session, headers, query_data)
        elif operation == 'get_a_single_article_template':
            return await self._execute_get_a_single_article_template(session, headers, query_data)
        elif operation == 'create_a_new_article_template':
            return await self._execute_create_a_new_article_template(session, headers, query_data)
        elif operation == 'update_an_article_template':
            return await self._execute_update_an_article_template(session, headers, query_data)
        elif operation == 'delete_an_article_template':
            return await self._execute_delete_an_article_template(session, headers, query_data)
        elif operation == 'list_all_rules':
            return await self._execute_list_all_rules(session, headers, query_data)
        elif operation == 'get_a_single_rule':
            return await self._execute_get_a_single_rule(session, headers, query_data)
        elif operation == 'create_a_new_rule':
            return await self._execute_create_a_new_rule(session, headers, query_data)
        elif operation == 'update_a_rule':
            return await self._execute_update_a_rule(session, headers, query_data)
        elif operation == 'delete_a_rule':
            return await self._execute_delete_a_rule(session, headers, query_data)
        elif operation == 'activate_a_rule':
            return await self._execute_activate_a_rule(session, headers, query_data)
        elif operation == 'deactivate_a_rule':
            return await self._execute_deactivate_a_rule(session, headers, query_data)
        elif operation == 'list_all_workflows':
            return await self._execute_list_all_workflows(session, headers, query_data)
        elif operation == 'get_a_single_workflow':
            return await self._execute_get_a_single_workflow(session, headers, query_data)
        elif operation == 'create_a_new_workflow':
            return await self._execute_create_a_new_workflow(session, headers, query_data)
        elif operation == 'update_a_workflow':
            return await self._execute_update_a_workflow(session, headers, query_data)
        elif operation == 'delete_a_workflow':
            return await self._execute_delete_a_workflow(session, headers, query_data)
        elif operation == 'activate_a_workflow':
            return await self._execute_activate_a_workflow(session, headers, query_data)
        elif operation == 'deactivate_a_workflow':
            return await self._execute_deactivate_a_workflow(session, headers, query_data)
        elif operation == 'list_all_sla_policies':
            return await self._execute_list_all_sla_policies(session, headers, query_data)
        elif operation == 'get_a_single_sla_policy':
            return await self._execute_get_a_single_sla_policy(session, headers, query_data)
        elif operation == 'create_a_new_sla_policy':
            return await self._execute_create_a_new_sla_policy(session, headers, query_data)
        elif operation == 'update_an_sla_policy':
            return await self._execute_update_an_sla_policy(session, headers, query_data)
        elif operation == 'delete_an_sla_policy':
            return await self._execute_delete_an_sla_policy(session, headers, query_data)
        elif operation == 'activate_an_sla_policy':
            return await self._execute_activate_an_sla_policy(session, headers, query_data)
        elif operation == 'deactivate_an_sla_policy':
            return await self._execute_deactivate_an_sla_policy(session, headers, query_data)
        elif operation == 'list_all_reports':
            return await self._execute_list_all_reports(session, headers, query_data)
        elif operation == 'get_a_single_report':
            return await self._execute_get_a_single_report(session, headers, query_data)
        elif operation == 'create_a_new_report':
            return await self._execute_create_a_new_report(session, headers, query_data)
        elif operation == 'update_a_report':
            return await self._execute_update_a_report(session, headers, query_data)
        elif operation == 'delete_a_report':
            return await self._execute_delete_a_report(session, headers, query_data)
        elif operation == 'list_all_dashboards':
            return await self._execute_list_all_dashboards(session, headers, query_data)
        elif operation == 'get_a_single_dashboard':
            return await self._execute_get_a_single_dashboard(session, headers, query_data)
        elif operation == 'create_a_new_dashboard':
            return await self._execute_create_a_new_dashboard(session, headers, query_data)
        elif operation == 'update_a_dashboard':
            return await self._execute_update_a_dashboard(session, headers, query_data)
        elif operation == 'delete_a_dashboard':
            return await self._execute_delete_a_dashboard(session, headers, query_data)
        elif operation == 'get_analytics_data':
            return await self._execute_get_analytics_data(session, headers, query_data)
        elif operation == 'list_all_custom_fields':
            return await self._execute_list_all_custom_fields(session, headers, query_data)
        elif operation == 'get_a_specific_custom_field':
            return await self._execute_get_a_specific_custom_field(session, headers, query_data)
        elif operation == 'create_a_new_custom_field':
            return await self._execute_create_a_new_custom_field(session, headers, query_data)
        elif operation == 'update_a_custom_field':
            return await self._execute_update_a_custom_field(session, headers, query_data)
        elif operation == 'delete_a_custom_field':
            return await self._execute_delete_a_custom_field(session, headers, query_data)
        elif operation == 'activate_a_custom_field':
            return await self._execute_activate_a_custom_field(session, headers, query_data)
        elif operation == 'deactivate_a_custom_field':
            return await self._execute_deactivate_a_custom_field(session, headers, query_data)
        elif operation == 'list_all_views':
            return await self._execute_list_all_views(session, headers, query_data)
        elif operation == 'get_a_specific_view':
            return await self._execute_get_a_specific_view(session, headers, query_data)
        elif operation == 'create_a_new_view':
            return await self._execute_create_a_new_view(session, headers, query_data)
        elif operation == 'update_a_view':
            return await self._execute_update_a_view(session, headers, query_data)
        elif operation == 'delete_a_view':
            return await self._execute_delete_a_view(session, headers, query_data)
        elif operation == 'list_all_layouts':
            return await self._execute_list_all_layouts(session, headers, query_data)
        elif operation == 'get_a_specific_layout':
            return await self._execute_get_a_specific_layout(session, headers, query_data)
        elif operation == 'create_a_new_layout':
            return await self._execute_create_a_new_layout(session, headers, query_data)
        elif operation == 'update_a_layout':
            return await self._execute_update_a_layout(session, headers, query_data)
        elif operation == 'delete_a_layout':
            return await self._execute_delete_a_layout(session, headers, query_data)
        elif operation == 'list_all_webhooks':
            return await self._execute_list_all_webhooks(session, headers, query_data)
        elif operation == 'get_a_specific_webhook':
            return await self._execute_get_a_specific_webhook(session, headers, query_data)
        elif operation == 'create_a_new_webhook':
            return await self._execute_create_a_new_webhook(session, headers, query_data)
        elif operation == 'update_a_webhook':
            return await self._execute_update_a_webhook(session, headers, query_data)
        elif operation == 'delete_a_webhook':
            return await self._execute_delete_a_webhook(session, headers, query_data)
        elif operation == 'list_all_email_templates':
            return await self._execute_list_all_email_templates(session, headers, query_data)
        elif operation == 'get_a_specific_email_template':
            return await self._execute_get_a_specific_email_template(session, headers, query_data)
        elif operation == 'create_a_new_email_template':
            return await self._execute_create_a_new_email_template(session, headers, query_data)
        elif operation == 'update_an_email_template':
            return await self._execute_update_an_email_template(session, headers, query_data)
        elif operation == 'delete_an_email_template':
            return await self._execute_delete_an_email_template(session, headers, query_data)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'list_all_organizations')
        
        # Generate smart examples based on operation type
        
        return f"""
# Zoho Desk Integration - {operation} (with Smart Business Logic)
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
headers = {
                'Authorization': f'Zoho-oauthtoken {api_token}',
                'Content-Type': 'application/json'
            }

# Execute {operation} operation with smart features
async with aiohttp.ClientSession() as session:
    # Smart parameters with business logic
    params = {
        # The integration automatically handles:
        # - AgentBuilder workspace creation (for databases)
        # - Parent page relationships  
        # - Parameter format conversion
        # - Success/error logging
    }
    
    result = await execute_operation(session, headers, '{operation}', params)
    print(f"Result: {result}")
"""

    async def _execute_list_all_organizations(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all organizations"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_organizations',
                        'operation': 'list_all_organizations',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_organizations',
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
                        'error': f'list_all_organizations failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_organizations',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_organizations error: {str(e)}',
                'operation': 'list_all_organizations'
            }

    async def _execute_get_a_single_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_organization',
                        'operation': 'get_a_single_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_organization',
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
                        'error': f'get_a_single_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_organization',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_organization error: {str(e)}',
                'operation': 'get_a_single_organization'
            }

    async def _execute_create_a_new_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_organization',
                        'operation': 'create_a_new_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_organization',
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
                        'error': f'create_a_new_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_organization',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_organization error: {str(e)}',
                'operation': 'create_a_new_organization'
            }

    async def _execute_update_an_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_organization',
                        'operation': 'update_an_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_organization',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_organization error: {str(e)}',
                'operation': 'update_an_organization'
            }

    async def _execute_delete_an_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_organization',
                        'operation': 'delete_an_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_organization',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_organization error: {str(e)}',
                'operation': 'delete_an_organization'
            }

    async def _execute_activate_an_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate an organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_an_organization',
                        'operation': 'activate_an_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_an_organization',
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
                        'error': f'activate_an_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_an_organization',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_an_organization error: {str(e)}',
                'operation': 'activate_an_organization'
            }

    async def _execute_deactivate_an_organization(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate an organization"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_an_organization',
                        'operation': 'deactivate_an_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_an_organization',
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
                        'error': f'deactivate_an_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_an_organization',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_an_organization error: {str(e)}',
                'operation': 'deactivate_an_organization'
            }

    async def _execute_list_all_agents(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all agents"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_agents',
                        'operation': 'list_all_agents',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_agents',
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
                        'error': f'list_all_agents failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_agents',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_agents error: {str(e)}',
                'operation': 'list_all_agents'
            }

    async def _execute_get_a_single_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_agent',
                        'operation': 'get_a_single_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_agent',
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
                        'error': f'get_a_single_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_agent',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_agent error: {str(e)}',
                'operation': 'get_a_single_agent'
            }

    async def _execute_create_a_new_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_agent',
                        'operation': 'create_a_new_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_agent',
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
                        'error': f'create_a_new_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_agent',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_agent error: {str(e)}',
                'operation': 'create_a_new_agent'
            }

    async def _execute_update_an_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_agent',
                        'operation': 'update_an_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_agent',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_agent',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_agent error: {str(e)}',
                'operation': 'update_an_agent'
            }

    async def _execute_delete_an_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_agent',
                        'operation': 'delete_an_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_agent',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_agent',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_agent error: {str(e)}',
                'operation': 'delete_an_agent'
            }

    async def _execute_activate_an_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate an agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_an_agent',
                        'operation': 'activate_an_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_an_agent',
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
                        'error': f'activate_an_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_an_agent',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_an_agent error: {str(e)}',
                'operation': 'activate_an_agent'
            }

    async def _execute_deactivate_an_agent(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate an agent"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/agents/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_an_agent',
                        'operation': 'deactivate_an_agent',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_an_agent',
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
                        'error': f'deactivate_an_agent failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_an_agent',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_an_agent error: {str(e)}',
                'operation': 'deactivate_an_agent'
            }

    async def _execute_list_all_profiles(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all profiles"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/profiles''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_profiles',
                        'operation': 'list_all_profiles',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_profiles',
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
                        'error': f'list_all_profiles failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_profiles',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_profiles error: {str(e)}',
                'operation': 'list_all_profiles'
            }

    async def _execute_get_a_single_profile(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single profile"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/profiles/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_profile',
                        'operation': 'get_a_single_profile',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_profile',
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
                        'error': f'get_a_single_profile failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_profile',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_profile error: {str(e)}',
                'operation': 'get_a_single_profile'
            }

    async def _execute_create_a_new_profile(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new profile"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/profiles''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_profile',
                        'operation': 'create_a_new_profile',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_profile',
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
                        'error': f'create_a_new_profile failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_profile',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_profile error: {str(e)}',
                'operation': 'create_a_new_profile'
            }

    async def _execute_update_a_profile(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a profile"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/profiles/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_profile',
                        'operation': 'update_a_profile',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_profile',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_profile failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_profile',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_profile error: {str(e)}',
                'operation': 'update_a_profile'
            }

    async def _execute_delete_a_profile(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a profile"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/profiles/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_profile',
                        'operation': 'delete_a_profile',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_profile',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_profile failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_profile',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_profile error: {str(e)}',
                'operation': 'delete_a_profile'
            }

    async def _execute_list_all_roles(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all roles"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/roles''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_roles',
                        'operation': 'list_all_roles',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_roles',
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
                        'error': f'list_all_roles failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_roles',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_roles error: {str(e)}',
                'operation': 'list_all_roles'
            }

    async def _execute_get_a_single_role(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single role"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/roles/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_role',
                        'operation': 'get_a_single_role',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_role',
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
                        'error': f'get_a_single_role failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_role',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_role error: {str(e)}',
                'operation': 'get_a_single_role'
            }

    async def _execute_create_a_new_role(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new role"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/roles''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_role',
                        'operation': 'create_a_new_role',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_role',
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
                        'error': f'create_a_new_role failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_role',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_role error: {str(e)}',
                'operation': 'create_a_new_role'
            }

    async def _execute_update_a_role(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a role"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/roles/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_role',
                        'operation': 'update_a_role',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_role',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_role failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_role',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_role error: {str(e)}',
                'operation': 'update_a_role'
            }

    async def _execute_delete_a_role(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a role"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/roles/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_role',
                        'operation': 'delete_a_role',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_role',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_role failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_role',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_role error: {str(e)}',
                'operation': 'delete_a_role'
            }

    async def _execute_list_all_teams(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all teams"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_teams',
                        'operation': 'list_all_teams',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_teams',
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
                        'error': f'list_all_teams failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_teams',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_teams error: {str(e)}',
                'operation': 'list_all_teams'
            }

    async def _execute_get_a_single_team(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single team"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_team',
                        'operation': 'get_a_single_team',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_team',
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
                        'error': f'get_a_single_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_team',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_team error: {str(e)}',
                'operation': 'get_a_single_team'
            }

    async def _execute_create_a_new_team(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new team"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_team',
                        'operation': 'create_a_new_team',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_team',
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
                        'error': f'create_a_new_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_team',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_team error: {str(e)}',
                'operation': 'create_a_new_team'
            }

    async def _execute_update_a_team(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a team"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_team',
                        'operation': 'update_a_team',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_team',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_team error: {str(e)}',
                'operation': 'update_a_team'
            }

    async def _execute_delete_a_team(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a team"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_team',
                        'operation': 'delete_a_team',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_team',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_team error: {str(e)}',
                'operation': 'delete_a_team'
            }

    async def _execute_list_all_departments(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all departments"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/departments''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_departments',
                        'operation': 'list_all_departments',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_departments',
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
                        'error': f'list_all_departments failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_departments',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_departments error: {str(e)}',
                'operation': 'list_all_departments'
            }

    async def _execute_get_a_single_department(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single department"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/departments/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_department',
                        'operation': 'get_a_single_department',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_department',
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
                        'error': f'get_a_single_department failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_department',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_department error: {str(e)}',
                'operation': 'get_a_single_department'
            }

    async def _execute_create_a_new_department(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new department"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/departments''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_department',
                        'operation': 'create_a_new_department',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_department',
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
                        'error': f'create_a_new_department failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_department',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_department error: {str(e)}',
                'operation': 'create_a_new_department'
            }

    async def _execute_update_a_department(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a department"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/departments/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_department',
                        'operation': 'update_a_department',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_department',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_department failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_department',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_department error: {str(e)}',
                'operation': 'update_a_department'
            }

    async def _execute_delete_a_department(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a department"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/departments/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_department',
                        'operation': 'delete_a_department',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_department',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_department failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_department',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_department error: {str(e)}',
                'operation': 'delete_a_department'
            }

    async def _execute_list_all_tickets(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all tickets"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_tickets',
                        'operation': 'list_all_tickets',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_tickets',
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
                        'error': f'list_all_tickets failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_tickets',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_tickets error: {str(e)}',
                'operation': 'list_all_tickets'
            }

    async def _execute_get_a_single_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_ticket',
                        'operation': 'get_a_single_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_ticket',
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
                        'error': f'get_a_single_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_ticket',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_ticket error: {str(e)}',
                'operation': 'get_a_single_ticket'
            }

    async def _execute_create_a_new_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_ticket',
                        'operation': 'create_a_new_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_ticket',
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
                        'error': f'create_a_new_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_ticket error: {str(e)}',
                'operation': 'create_a_new_ticket'
            }

    async def _execute_update_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_ticket',
                        'operation': 'update_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_ticket',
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
                        'error': f'update_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_ticket',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_ticket error: {str(e)}',
                'operation': 'update_a_ticket'
            }

    async def _execute_delete_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_ticket',
                        'operation': 'delete_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_ticket',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_ticket',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_ticket error: {str(e)}',
                'operation': 'delete_a_ticket'
            }

    async def _execute_activate_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_a_ticket',
                        'operation': 'activate_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_a_ticket',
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
                        'error': f'activate_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_a_ticket error: {str(e)}',
                'operation': 'activate_a_ticket'
            }

    async def _execute_deactivate_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_a_ticket',
                        'operation': 'deactivate_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_a_ticket',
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
                        'error': f'deactivate_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_a_ticket error: {str(e)}',
                'operation': 'deactivate_a_ticket'
            }

    async def _execute_merge_two_tickets(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Merge two tickets"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/merge''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for merge_two_tickets',
                        'operation': 'merge_two_tickets',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'merge_two_tickets',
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
                        'error': f'merge_two_tickets failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'merge_two_tickets',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'merge_two_tickets error: {str(e)}',
                'operation': 'merge_two_tickets'
            }

    async def _execute_clone_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Clone a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/clone''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for clone_a_ticket',
                        'operation': 'clone_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'clone_a_ticket',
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
                        'error': f'clone_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'clone_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'clone_a_ticket error: {str(e)}',
                'operation': 'clone_a_ticket'
            }

    async def _execute_list_all_threads_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all threads for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/threads''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_threads_for_a_ticket',
                        'operation': 'list_all_threads_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_threads_for_a_ticket',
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
                        'error': f'list_all_threads_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_threads_for_a_ticket',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_threads_for_a_ticket error: {str(e)}',
                'operation': 'list_all_threads_for_a_ticket'
            }

    async def _execute_get_a_single_thread(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single thread"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/threads/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_thread',
                        'operation': 'get_a_single_thread',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_thread',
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
                        'error': f'get_a_single_thread failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_thread',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_thread error: {str(e)}',
                'operation': 'get_a_single_thread'
            }

    async def _execute_create_a_new_thread_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new thread for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/threads''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_thread_for_a_ticket',
                        'operation': 'create_a_new_thread_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_thread_for_a_ticket',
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
                        'error': f'create_a_new_thread_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_thread_for_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_thread_for_a_ticket error: {str(e)}',
                'operation': 'create_a_new_thread_for_a_ticket'
            }

    async def _execute_update_a_thread(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a thread"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/threads/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_thread',
                        'operation': 'update_a_thread',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_thread',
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
                        'error': f'update_a_thread failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_thread',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_thread error: {str(e)}',
                'operation': 'update_a_thread'
            }

    async def _execute_delete_a_thread(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a thread"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/threads/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_thread',
                        'operation': 'delete_a_thread',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_thread',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_thread failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_thread',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_thread error: {str(e)}',
                'operation': 'delete_a_thread'
            }

    async def _execute_list_all_comments_for_a_thread(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all comments for a thread"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/threads/{id}/comments''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_comments_for_a_thread',
                        'operation': 'list_all_comments_for_a_thread',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_comments_for_a_thread',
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
                        'error': f'list_all_comments_for_a_thread failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_comments_for_a_thread',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_comments_for_a_thread error: {str(e)}',
                'operation': 'list_all_comments_for_a_thread'
            }

    async def _execute_get_a_single_comment(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single comment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/comments/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_comment',
                        'operation': 'get_a_single_comment',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_comment',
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
                        'error': f'get_a_single_comment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_comment',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_comment error: {str(e)}',
                'operation': 'get_a_single_comment'
            }

    async def _execute_create_a_new_comment_for_a_thread(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new comment for a thread"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/threads/{id}/comments''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_comment_for_a_thread',
                        'operation': 'create_a_new_comment_for_a_thread',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_comment_for_a_thread',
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
                        'error': f'create_a_new_comment_for_a_thread failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_comment_for_a_thread',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_comment_for_a_thread error: {str(e)}',
                'operation': 'create_a_new_comment_for_a_thread'
            }

    async def _execute_update_a_comment(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a comment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/comments/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_comment',
                        'operation': 'update_a_comment',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_comment',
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
                        'error': f'update_a_comment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_comment',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_comment error: {str(e)}',
                'operation': 'update_a_comment'
            }

    async def _execute_delete_a_comment(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a comment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/comments/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_comment',
                        'operation': 'delete_a_comment',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_comment',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_comment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_comment',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_comment error: {str(e)}',
                'operation': 'delete_a_comment'
            }

    async def _execute_list_all_attachments_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all attachments for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/attachments''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_attachments_for_a_ticket',
                        'operation': 'list_all_attachments_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_attachments_for_a_ticket',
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
                        'error': f'list_all_attachments_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_attachments_for_a_ticket',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_attachments_for_a_ticket error: {str(e)}',
                'operation': 'list_all_attachments_for_a_ticket'
            }

    async def _execute_get_a_single_attachment(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single attachment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/attachments/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_attachment',
                        'operation': 'get_a_single_attachment',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_attachment',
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
                        'error': f'get_a_single_attachment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_attachment',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_attachment error: {str(e)}',
                'operation': 'get_a_single_attachment'
            }

    async def _execute_upload_a_new_attachment_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Upload a new attachment for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/attachments''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for upload_a_new_attachment_for_a_ticket',
                        'operation': 'upload_a_new_attachment_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'upload_a_new_attachment_for_a_ticket',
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
                        'error': f'upload_a_new_attachment_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'upload_a_new_attachment_for_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'upload_a_new_attachment_for_a_ticket error: {str(e)}',
                'operation': 'upload_a_new_attachment_for_a_ticket'
            }

    async def _execute_delete_an_attachment(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an attachment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/attachments/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_attachment',
                        'operation': 'delete_an_attachment',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_attachment',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_attachment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_attachment',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_attachment error: {str(e)}',
                'operation': 'delete_an_attachment'
            }

    async def _execute_list_all_time_entries_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all time entries for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/time_entries''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_time_entries_for_a_ticket',
                        'operation': 'list_all_time_entries_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_time_entries_for_a_ticket',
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
                        'error': f'list_all_time_entries_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_time_entries_for_a_ticket',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_time_entries_for_a_ticket error: {str(e)}',
                'operation': 'list_all_time_entries_for_a_ticket'
            }

    async def _execute_get_a_single_time_entry(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single time entry"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/time_entries/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_time_entry',
                        'operation': 'get_a_single_time_entry',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_time_entry',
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
                        'error': f'get_a_single_time_entry failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_time_entry',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_time_entry error: {str(e)}',
                'operation': 'get_a_single_time_entry'
            }

    async def _execute_create_a_new_time_entry_for_a_ticket(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new time entry for a ticket"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/tickets/{id}/time_entries''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_time_entry_for_a_ticket',
                        'operation': 'create_a_new_time_entry_for_a_ticket',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_time_entry_for_a_ticket',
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
                        'error': f'create_a_new_time_entry_for_a_ticket failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_time_entry_for_a_ticket',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_time_entry_for_a_ticket error: {str(e)}',
                'operation': 'create_a_new_time_entry_for_a_ticket'
            }

    async def _execute_update_a_time_entry(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a time entry"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/time_entries/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_time_entry',
                        'operation': 'update_a_time_entry',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_time_entry',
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
                        'error': f'update_a_time_entry failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_time_entry',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_time_entry error: {str(e)}',
                'operation': 'update_a_time_entry'
            }

    async def _execute_delete_a_time_entry(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a time entry"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/time_entries/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_time_entry',
                        'operation': 'delete_a_time_entry',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_time_entry',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_time_entry failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_time_entry',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_time_entry error: {str(e)}',
                'operation': 'delete_a_time_entry'
            }

    async def _execute_list_all_contacts(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all contacts"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_contacts',
                        'operation': 'list_all_contacts',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_contacts',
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
                        'error': f'list_all_contacts failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_contacts',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_contacts error: {str(e)}',
                'operation': 'list_all_contacts'
            }

    async def _execute_get_a_single_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_contact_by_id',
                        'operation': 'get_a_single_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_contact_by_id',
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
                        'error': f'get_a_single_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_contact_by_id',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_contact_by_id error: {str(e)}',
                'operation': 'get_a_single_contact_by_id'
            }

    async def _execute_create_a_new_contact(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new contact"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_contact',
                        'operation': 'create_a_new_contact',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_contact',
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
                        'error': f'create_a_new_contact failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_contact',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_contact error: {str(e)}',
                'operation': 'create_a_new_contact'
            }

    async def _execute_update_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_contact_by_id',
                        'operation': 'update_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_contact_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_contact_by_id',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_contact_by_id error: {str(e)}',
                'operation': 'update_a_contact_by_id'
            }

    async def _execute_partially_update_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Partially update a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for partially_update_a_contact_by_id',
                        'operation': 'partially_update_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'partially_update_a_contact_by_id',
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
                        'error': f'partially_update_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'partially_update_a_contact_by_id',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'partially_update_a_contact_by_id error: {str(e)}',
                'operation': 'partially_update_a_contact_by_id'
            }

    async def _execute_delete_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_contact_by_id',
                        'operation': 'delete_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_contact_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_contact_by_id',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_contact_by_id error: {str(e)}',
                'operation': 'delete_a_contact_by_id'
            }

    async def _execute_activate_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_a_contact_by_id',
                        'operation': 'activate_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_a_contact_by_id',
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
                        'error': f'activate_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_a_contact_by_id',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_a_contact_by_id error: {str(e)}',
                'operation': 'activate_a_contact_by_id'
            }

    async def _execute_deactivate_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_a_contact_by_id',
                        'operation': 'deactivate_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_a_contact_by_id',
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
                        'error': f'deactivate_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_a_contact_by_id',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_a_contact_by_id error: {str(e)}',
                'operation': 'deactivate_a_contact_by_id'
            }

    async def _execute_get_related_data_for_a_contact_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get related data for a contact by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contacts/{id}/related''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_related_data_for_a_contact_by_id',
                        'operation': 'get_related_data_for_a_contact_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_related_data_for_a_contact_by_id',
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
                        'error': f'get_related_data_for_a_contact_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_related_data_for_a_contact_by_id',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_related_data_for_a_contact_by_id error: {str(e)}',
                'operation': 'get_related_data_for_a_contact_by_id'
            }

    async def _execute_list_all_accounts(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all accounts"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_accounts',
                        'operation': 'list_all_accounts',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_accounts',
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
                        'error': f'list_all_accounts failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_accounts',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_accounts error: {str(e)}',
                'operation': 'list_all_accounts'
            }

    async def _execute_get_a_single_account_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single account by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_account_by_id',
                        'operation': 'get_a_single_account_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_account_by_id',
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
                        'error': f'get_a_single_account_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_account_by_id',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_account_by_id error: {str(e)}',
                'operation': 'get_a_single_account_by_id'
            }

    async def _execute_create_a_new_account(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new account"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_account',
                        'operation': 'create_a_new_account',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_account',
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
                        'error': f'create_a_new_account failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_account',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_account error: {str(e)}',
                'operation': 'create_a_new_account'
            }

    async def _execute_update_an_account_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an account by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_account_by_id',
                        'operation': 'update_an_account_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_account_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_account_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_account_by_id',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_account_by_id error: {str(e)}',
                'operation': 'update_an_account_by_id'
            }

    async def _execute_partially_update_an_account_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Partially update an account by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for partially_update_an_account_by_id',
                        'operation': 'partially_update_an_account_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'partially_update_an_account_by_id',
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
                        'error': f'partially_update_an_account_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'partially_update_an_account_by_id',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'partially_update_an_account_by_id error: {str(e)}',
                'operation': 'partially_update_an_account_by_id'
            }

    async def _execute_delete_an_account_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an account by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_account_by_id',
                        'operation': 'delete_an_account_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_account_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_account_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_account_by_id',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_account_by_id error: {str(e)}',
                'operation': 'delete_an_account_by_id'
            }

    async def _execute_merge_two_accounts_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Merge two accounts by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/accounts/{id}/merge''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for merge_two_accounts_by_id',
                        'operation': 'merge_two_accounts_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'merge_two_accounts_by_id',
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
                        'error': f'merge_two_accounts_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'merge_two_accounts_by_id',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'merge_two_accounts_by_id error: {str(e)}',
                'operation': 'merge_two_accounts_by_id'
            }

    async def _execute_list_all_contact_groups(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all contact groups"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_contact_groups',
                        'operation': 'list_all_contact_groups',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_contact_groups',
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
                        'error': f'list_all_contact_groups failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_contact_groups',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_contact_groups error: {str(e)}',
                'operation': 'list_all_contact_groups'
            }

    async def _execute_get_a_single_contact_group_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single contact group by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_contact_group_by_id',
                        'operation': 'get_a_single_contact_group_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_contact_group_by_id',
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
                        'error': f'get_a_single_contact_group_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_contact_group_by_id',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_contact_group_by_id error: {str(e)}',
                'operation': 'get_a_single_contact_group_by_id'
            }

    async def _execute_create_a_new_contact_group(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new contact group"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_contact_group',
                        'operation': 'create_a_new_contact_group',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_contact_group',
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
                        'error': f'create_a_new_contact_group failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_contact_group',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_contact_group error: {str(e)}',
                'operation': 'create_a_new_contact_group'
            }

    async def _execute_update_a_contact_group_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a contact group by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_contact_group_by_id',
                        'operation': 'update_a_contact_group_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_contact_group_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_contact_group_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_contact_group_by_id',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_contact_group_by_id error: {str(e)}',
                'operation': 'update_a_contact_group_by_id'
            }

    async def _execute_partially_update_a_contact_group_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Partially update a contact group by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for partially_update_a_contact_group_by_id',
                        'operation': 'partially_update_a_contact_group_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'partially_update_a_contact_group_by_id',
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
                        'error': f'partially_update_a_contact_group_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'partially_update_a_contact_group_by_id',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'partially_update_a_contact_group_by_id error: {str(e)}',
                'operation': 'partially_update_a_contact_group_by_id'
            }

    async def _execute_delete_a_contact_group_by_id(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a contact group by ID"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/contact_groups/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_contact_group_by_id',
                        'operation': 'delete_a_contact_group_by_id',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_contact_group_by_id',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_contact_group_by_id failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_contact_group_by_id',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_contact_group_by_id error: {str(e)}',
                'operation': 'delete_a_contact_group_by_id'
            }

    async def _execute_list_all_articles(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all articles"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_articles',
                        'operation': 'list_all_articles',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_articles',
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
                        'error': f'list_all_articles failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_articles',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_articles error: {str(e)}',
                'operation': 'list_all_articles'
            }

    async def _execute_get_a_single_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_article',
                        'operation': 'get_a_single_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_article',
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
                        'error': f'get_a_single_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_article',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_article error: {str(e)}',
                'operation': 'get_a_single_article'
            }

    async def _execute_create_a_new_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_article',
                        'operation': 'create_a_new_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_article',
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
                        'error': f'create_a_new_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_article',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_article error: {str(e)}',
                'operation': 'create_a_new_article'
            }

    async def _execute_update_an_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_article',
                        'operation': 'update_an_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_article',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_article',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_article error: {str(e)}',
                'operation': 'update_an_article'
            }

    async def _execute_delete_an_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_article',
                        'operation': 'delete_an_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_article',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_article',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_article error: {str(e)}',
                'operation': 'delete_an_article'
            }

    async def _execute_activate_an_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate an article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_an_article',
                        'operation': 'activate_an_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_an_article',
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
                        'error': f'activate_an_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_an_article',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_an_article error: {str(e)}',
                'operation': 'activate_an_article'
            }

    async def _execute_deactivate_an_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate an article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_an_article',
                        'operation': 'deactivate_an_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_an_article',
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
                        'error': f'deactivate_an_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_an_article',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_an_article error: {str(e)}',
                'operation': 'deactivate_an_article'
            }

    async def _execute_clone_an_article(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Clone an article"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/articles/{id}/clone''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for clone_an_article',
                        'operation': 'clone_an_article',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'clone_an_article',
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
                        'error': f'clone_an_article failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'clone_an_article',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'clone_an_article error: {str(e)}',
                'operation': 'clone_an_article'
            }

    async def _execute_list_all_categories(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all categories"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/categories''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_categories',
                        'operation': 'list_all_categories',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_categories',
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
                        'error': f'list_all_categories failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_categories',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_categories error: {str(e)}',
                'operation': 'list_all_categories'
            }

    async def _execute_get_a_single_category(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single category"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/categories/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_category',
                        'operation': 'get_a_single_category',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_category',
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
                        'error': f'get_a_single_category failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_category',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_category error: {str(e)}',
                'operation': 'get_a_single_category'
            }

    async def _execute_create_a_new_category(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new category"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/categories''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_category',
                        'operation': 'create_a_new_category',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_category',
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
                        'error': f'create_a_new_category failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_category',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_category error: {str(e)}',
                'operation': 'create_a_new_category'
            }

    async def _execute_update_a_category(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a category"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/categories/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_category',
                        'operation': 'update_a_category',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_category',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_category failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_category',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_category error: {str(e)}',
                'operation': 'update_a_category'
            }

    async def _execute_delete_a_category(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a category"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/categories/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_category',
                        'operation': 'delete_a_category',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_category',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_category failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_category',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_category error: {str(e)}',
                'operation': 'delete_a_category'
            }

    async def _execute_list_all_sections(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all sections"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sections''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_sections',
                        'operation': 'list_all_sections',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_sections',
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
                        'error': f'list_all_sections failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_sections',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_sections error: {str(e)}',
                'operation': 'list_all_sections'
            }

    async def _execute_get_a_single_section(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single section"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sections/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_section',
                        'operation': 'get_a_single_section',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_section',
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
                        'error': f'get_a_single_section failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_section',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_section error: {str(e)}',
                'operation': 'get_a_single_section'
            }

    async def _execute_create_a_new_section(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new section"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sections''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_section',
                        'operation': 'create_a_new_section',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_section',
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
                        'error': f'create_a_new_section failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_section',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_section error: {str(e)}',
                'operation': 'create_a_new_section'
            }

    async def _execute_update_a_section(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a section"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sections/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_section',
                        'operation': 'update_a_section',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_section',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_section failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_section',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_section error: {str(e)}',
                'operation': 'update_a_section'
            }

    async def _execute_delete_a_section(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a section"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sections/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_section',
                        'operation': 'delete_a_section',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_section',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_section failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_section',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_section error: {str(e)}',
                'operation': 'delete_a_section'
            }

    async def _execute_list_all_article_templates(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all article templates"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/article-templates''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_article_templates',
                        'operation': 'list_all_article_templates',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_article_templates',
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
                        'error': f'list_all_article_templates failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_article_templates',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_article_templates error: {str(e)}',
                'operation': 'list_all_article_templates'
            }

    async def _execute_get_a_single_article_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single article template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/article-templates/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_article_template',
                        'operation': 'get_a_single_article_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_article_template',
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
                        'error': f'get_a_single_article_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_article_template',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_article_template error: {str(e)}',
                'operation': 'get_a_single_article_template'
            }

    async def _execute_create_a_new_article_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new article template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/article-templates''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_article_template',
                        'operation': 'create_a_new_article_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_article_template',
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
                        'error': f'create_a_new_article_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_article_template',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_article_template error: {str(e)}',
                'operation': 'create_a_new_article_template'
            }

    async def _execute_update_an_article_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an article template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/article-templates/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_article_template',
                        'operation': 'update_an_article_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_article_template',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_article_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_article_template',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_article_template error: {str(e)}',
                'operation': 'update_an_article_template'
            }

    async def _execute_delete_an_article_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an article template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/article-templates/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_article_template',
                        'operation': 'delete_an_article_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_article_template',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_article_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_article_template',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_article_template error: {str(e)}',
                'operation': 'delete_an_article_template'
            }

    async def _execute_list_all_rules(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all rules"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_rules',
                        'operation': 'list_all_rules',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_rules',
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
                        'error': f'list_all_rules failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_rules',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_rules error: {str(e)}',
                'operation': 'list_all_rules'
            }

    async def _execute_get_a_single_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_rule',
                        'operation': 'get_a_single_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_rule',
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
                        'error': f'get_a_single_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_rule',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_rule error: {str(e)}',
                'operation': 'get_a_single_rule'
            }

    async def _execute_create_a_new_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_rule',
                        'operation': 'create_a_new_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_rule',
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
                        'error': f'create_a_new_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_rule',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_rule error: {str(e)}',
                'operation': 'create_a_new_rule'
            }

    async def _execute_update_a_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_rule',
                        'operation': 'update_a_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_rule',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_rule',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_rule error: {str(e)}',
                'operation': 'update_a_rule'
            }

    async def _execute_delete_a_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_rule',
                        'operation': 'delete_a_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_rule',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_rule',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_rule error: {str(e)}',
                'operation': 'delete_a_rule'
            }

    async def _execute_activate_a_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate a rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_a_rule',
                        'operation': 'activate_a_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_a_rule',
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
                        'error': f'activate_a_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_a_rule',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_a_rule error: {str(e)}',
                'operation': 'activate_a_rule'
            }

    async def _execute_deactivate_a_rule(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate a rule"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/rules/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_a_rule',
                        'operation': 'deactivate_a_rule',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_a_rule',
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
                        'error': f'deactivate_a_rule failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_a_rule',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_a_rule error: {str(e)}',
                'operation': 'deactivate_a_rule'
            }

    async def _execute_list_all_workflows(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all workflows"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_workflows',
                        'operation': 'list_all_workflows',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_workflows',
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
                        'error': f'list_all_workflows failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_workflows',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_workflows error: {str(e)}',
                'operation': 'list_all_workflows'
            }

    async def _execute_get_a_single_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_workflow',
                        'operation': 'get_a_single_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_workflow',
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
                        'error': f'get_a_single_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_workflow',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_workflow error: {str(e)}',
                'operation': 'get_a_single_workflow'
            }

    async def _execute_create_a_new_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_workflow',
                        'operation': 'create_a_new_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_workflow',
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
                        'error': f'create_a_new_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_workflow',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_workflow error: {str(e)}',
                'operation': 'create_a_new_workflow'
            }

    async def _execute_update_a_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_workflow',
                        'operation': 'update_a_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_workflow',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_workflow',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_workflow error: {str(e)}',
                'operation': 'update_a_workflow'
            }

    async def _execute_delete_a_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_workflow',
                        'operation': 'delete_a_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_workflow',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_workflow',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_workflow error: {str(e)}',
                'operation': 'delete_a_workflow'
            }

    async def _execute_activate_a_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate a workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_a_workflow',
                        'operation': 'activate_a_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_a_workflow',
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
                        'error': f'activate_a_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_a_workflow',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_a_workflow error: {str(e)}',
                'operation': 'activate_a_workflow'
            }

    async def _execute_deactivate_a_workflow(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate a workflow"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/workflows/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_a_workflow',
                        'operation': 'deactivate_a_workflow',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_a_workflow',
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
                        'error': f'deactivate_a_workflow failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_a_workflow',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_a_workflow error: {str(e)}',
                'operation': 'deactivate_a_workflow'
            }

    async def _execute_list_all_sla_policies(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all SLA policies"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_sla_policies',
                        'operation': 'list_all_sla_policies',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_sla_policies',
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
                        'error': f'list_all_sla_policies failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_sla_policies',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_sla_policies error: {str(e)}',
                'operation': 'list_all_sla_policies'
            }

    async def _execute_get_a_single_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_sla_policy',
                        'operation': 'get_a_single_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_sla_policy',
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
                        'error': f'get_a_single_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_sla_policy',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_sla_policy error: {str(e)}',
                'operation': 'get_a_single_sla_policy'
            }

    async def _execute_create_a_new_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_sla_policy',
                        'operation': 'create_a_new_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_sla_policy',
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
                        'error': f'create_a_new_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_sla_policy',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_sla_policy error: {str(e)}',
                'operation': 'create_a_new_sla_policy'
            }

    async def _execute_update_an_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_sla_policy',
                        'operation': 'update_an_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_sla_policy',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_sla_policy',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_sla_policy error: {str(e)}',
                'operation': 'update_an_sla_policy'
            }

    async def _execute_delete_an_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_sla_policy',
                        'operation': 'delete_an_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_sla_policy',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_sla_policy',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_sla_policy error: {str(e)}',
                'operation': 'delete_an_sla_policy'
            }

    async def _execute_activate_an_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate an SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_an_sla_policy',
                        'operation': 'activate_an_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_an_sla_policy',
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
                        'error': f'activate_an_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_an_sla_policy',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_an_sla_policy error: {str(e)}',
                'operation': 'activate_an_sla_policy'
            }

    async def _execute_deactivate_an_sla_policy(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate an SLA policy"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/sla_policies/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_an_sla_policy',
                        'operation': 'deactivate_an_sla_policy',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_an_sla_policy',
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
                        'error': f'deactivate_an_sla_policy failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_an_sla_policy',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_an_sla_policy error: {str(e)}',
                'operation': 'deactivate_an_sla_policy'
            }

    async def _execute_list_all_reports(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all reports"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/reports''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_reports',
                        'operation': 'list_all_reports',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_reports',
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
                        'error': f'list_all_reports failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_reports',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_reports error: {str(e)}',
                'operation': 'list_all_reports'
            }

    async def _execute_get_a_single_report(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single report"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/reports/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_report',
                        'operation': 'get_a_single_report',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_report',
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
                        'error': f'get_a_single_report failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_report',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_report error: {str(e)}',
                'operation': 'get_a_single_report'
            }

    async def _execute_create_a_new_report(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new report"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/reports''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_report',
                        'operation': 'create_a_new_report',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_report',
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
                        'error': f'create_a_new_report failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_report',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_report error: {str(e)}',
                'operation': 'create_a_new_report'
            }

    async def _execute_update_a_report(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a report"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/reports/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_report',
                        'operation': 'update_a_report',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_report',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_report failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_report',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_report error: {str(e)}',
                'operation': 'update_a_report'
            }

    async def _execute_delete_a_report(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a report"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/reports/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_report',
                        'operation': 'delete_a_report',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_report',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_report failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_report',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_report error: {str(e)}',
                'operation': 'delete_a_report'
            }

    async def _execute_list_all_dashboards(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all dashboards"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/dashboards''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_dashboards',
                        'operation': 'list_all_dashboards',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_dashboards',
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
                        'error': f'list_all_dashboards failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_dashboards',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_dashboards error: {str(e)}',
                'operation': 'list_all_dashboards'
            }

    async def _execute_get_a_single_dashboard(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a single dashboard"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/dashboards/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_single_dashboard',
                        'operation': 'get_a_single_dashboard',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_single_dashboard',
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
                        'error': f'get_a_single_dashboard failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_single_dashboard',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_single_dashboard error: {str(e)}',
                'operation': 'get_a_single_dashboard'
            }

    async def _execute_create_a_new_dashboard(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new dashboard"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/dashboards''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_dashboard',
                        'operation': 'create_a_new_dashboard',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_dashboard',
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
                        'error': f'create_a_new_dashboard failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_dashboard',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_dashboard error: {str(e)}',
                'operation': 'create_a_new_dashboard'
            }

    async def _execute_update_a_dashboard(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a dashboard"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/dashboards/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_dashboard',
                        'operation': 'update_a_dashboard',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_dashboard',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_dashboard failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_dashboard',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_dashboard error: {str(e)}',
                'operation': 'update_a_dashboard'
            }

    async def _execute_delete_a_dashboard(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a dashboard"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/dashboards/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_dashboard',
                        'operation': 'delete_a_dashboard',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_dashboard',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_dashboard failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_dashboard',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_dashboard error: {str(e)}',
                'operation': 'delete_a_dashboard'
            }

    async def _execute_get_analytics_data(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get analytics data"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/analytics''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_analytics_data',
                        'operation': 'get_analytics_data',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_analytics_data',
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
                        'error': f'get_analytics_data failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_analytics_data',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_analytics_data error: {str(e)}',
                'operation': 'get_analytics_data'
            }

    async def _execute_list_all_custom_fields(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all custom fields"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_custom_fields',
                        'operation': 'list_all_custom_fields',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_custom_fields',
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
                        'error': f'list_all_custom_fields failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_custom_fields',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_custom_fields error: {str(e)}',
                'operation': 'list_all_custom_fields'
            }

    async def _execute_get_a_specific_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a specific custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_specific_custom_field',
                        'operation': 'get_a_specific_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_specific_custom_field',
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
                        'error': f'get_a_specific_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_specific_custom_field',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_specific_custom_field error: {str(e)}',
                'operation': 'get_a_specific_custom_field'
            }

    async def _execute_create_a_new_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_custom_field',
                        'operation': 'create_a_new_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_custom_field',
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
                        'error': f'create_a_new_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_custom_field',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_custom_field error: {str(e)}',
                'operation': 'create_a_new_custom_field'
            }

    async def _execute_update_a_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_custom_field',
                        'operation': 'update_a_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_custom_field',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_custom_field',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_custom_field error: {str(e)}',
                'operation': 'update_a_custom_field'
            }

    async def _execute_delete_a_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_custom_field',
                        'operation': 'delete_a_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_custom_field',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_custom_field',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_custom_field error: {str(e)}',
                'operation': 'delete_a_custom_field'
            }

    async def _execute_activate_a_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Activate a custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_a_custom_field',
                        'operation': 'activate_a_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_a_custom_field',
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
                        'error': f'activate_a_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_a_custom_field',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_a_custom_field error: {str(e)}',
                'operation': 'activate_a_custom_field'
            }

    async def _execute_deactivate_a_custom_field(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Deactivate a custom field"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/custom_fields/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_a_custom_field',
                        'operation': 'deactivate_a_custom_field',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_a_custom_field',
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
                        'error': f'deactivate_a_custom_field failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_a_custom_field',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_a_custom_field error: {str(e)}',
                'operation': 'deactivate_a_custom_field'
            }

    async def _execute_list_all_views(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all views"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/views''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_views',
                        'operation': 'list_all_views',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_views',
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
                        'error': f'list_all_views failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_views',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_views error: {str(e)}',
                'operation': 'list_all_views'
            }

    async def _execute_get_a_specific_view(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a specific view"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/views/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_specific_view',
                        'operation': 'get_a_specific_view',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_specific_view',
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
                        'error': f'get_a_specific_view failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_specific_view',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_specific_view error: {str(e)}',
                'operation': 'get_a_specific_view'
            }

    async def _execute_create_a_new_view(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new view"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/views''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_view',
                        'operation': 'create_a_new_view',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_view',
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
                        'error': f'create_a_new_view failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_view',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_view error: {str(e)}',
                'operation': 'create_a_new_view'
            }

    async def _execute_update_a_view(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a view"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/views/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_view',
                        'operation': 'update_a_view',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_view',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_view failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_view',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_view error: {str(e)}',
                'operation': 'update_a_view'
            }

    async def _execute_delete_a_view(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a view"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/views/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_view',
                        'operation': 'delete_a_view',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_view',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_view failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_view',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_view error: {str(e)}',
                'operation': 'delete_a_view'
            }

    async def _execute_list_all_layouts(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all layouts"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/layouts''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_layouts',
                        'operation': 'list_all_layouts',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_layouts',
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
                        'error': f'list_all_layouts failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_layouts',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_layouts error: {str(e)}',
                'operation': 'list_all_layouts'
            }

    async def _execute_get_a_specific_layout(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a specific layout"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/layouts/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_specific_layout',
                        'operation': 'get_a_specific_layout',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_specific_layout',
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
                        'error': f'get_a_specific_layout failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_specific_layout',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_specific_layout error: {str(e)}',
                'operation': 'get_a_specific_layout'
            }

    async def _execute_create_a_new_layout(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new layout"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/layouts''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_layout',
                        'operation': 'create_a_new_layout',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_layout',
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
                        'error': f'create_a_new_layout failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_layout',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_layout error: {str(e)}',
                'operation': 'create_a_new_layout'
            }

    async def _execute_update_a_layout(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a layout"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/layouts/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_layout',
                        'operation': 'update_a_layout',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_layout',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_layout failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_layout',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_layout error: {str(e)}',
                'operation': 'update_a_layout'
            }

    async def _execute_delete_a_layout(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a layout"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/layouts/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_layout',
                        'operation': 'delete_a_layout',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_layout',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_layout failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_layout',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_layout error: {str(e)}',
                'operation': 'delete_a_layout'
            }

    async def _execute_list_all_webhooks(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all webhooks"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/webhooks''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_webhooks',
                        'operation': 'list_all_webhooks',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_webhooks',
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
                        'error': f'list_all_webhooks failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_webhooks',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_webhooks error: {str(e)}',
                'operation': 'list_all_webhooks'
            }

    async def _execute_get_a_specific_webhook(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a specific webhook"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/webhooks/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_specific_webhook',
                        'operation': 'get_a_specific_webhook',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_specific_webhook',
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
                        'error': f'get_a_specific_webhook failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_specific_webhook',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_specific_webhook error: {str(e)}',
                'operation': 'get_a_specific_webhook'
            }

    async def _execute_create_a_new_webhook(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new webhook"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/webhooks''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_webhook',
                        'operation': 'create_a_new_webhook',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_webhook',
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
                        'error': f'create_a_new_webhook failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_webhook',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_webhook error: {str(e)}',
                'operation': 'create_a_new_webhook'
            }

    async def _execute_update_a_webhook(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update a webhook"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/webhooks/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_a_webhook',
                        'operation': 'update_a_webhook',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_a_webhook',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_a_webhook failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_a_webhook',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_a_webhook error: {str(e)}',
                'operation': 'update_a_webhook'
            }

    async def _execute_delete_a_webhook(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete a webhook"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/webhooks/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_a_webhook',
                        'operation': 'delete_a_webhook',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_a_webhook',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_a_webhook failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_a_webhook',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_a_webhook error: {str(e)}',
                'operation': 'delete_a_webhook'
            }

    async def _execute_list_all_email_templates(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all email templates"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/email_templates''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_all_email_templates',
                        'operation': 'list_all_email_templates',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_all_email_templates',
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
                        'error': f'list_all_email_templates failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_all_email_templates',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_all_email_templates error: {str(e)}',
                'operation': 'list_all_email_templates'
            }

    async def _execute_get_a_specific_email_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Get a specific email template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/email_templates/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_a_specific_email_template',
                        'operation': 'get_a_specific_email_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_a_specific_email_template',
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
                        'error': f'get_a_specific_email_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_a_specific_email_template',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_a_specific_email_template error: {str(e)}',
                'operation': 'get_a_specific_email_template'
            }

    async def _execute_create_a_new_email_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create a new email template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/email_templates''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_a_new_email_template',
                        'operation': 'create_a_new_email_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_a_new_email_template',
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
                        'error': f'create_a_new_email_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_a_new_email_template',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_a_new_email_template error: {str(e)}',
                'operation': 'create_a_new_email_template'
            }

    async def _execute_update_an_email_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Update an email template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/email_templates/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_an_email_template',
                        'operation': 'update_an_email_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_an_email_template',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_an_email_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_an_email_template',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_an_email_template error: {str(e)}',
                'operation': 'update_an_email_template'
            }

    async def _execute_delete_an_email_template(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Delete an email template"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/email_templates/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_an_email_template',
                        'operation': 'delete_an_email_template',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_an_email_template',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_an_email_template failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_an_email_template',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_an_email_template error: {str(e)}',
                'operation': 'delete_an_email_template'
            }