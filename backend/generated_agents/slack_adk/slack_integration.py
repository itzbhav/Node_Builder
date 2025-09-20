
from typing import Dict, Any, List, Optional, TYPE_CHECKING
from enum import Enum
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp

class SlackOperations(str, Enum):
    LIST_CONVERSATIONS = "list_conversations"
    CREATE_CONVERSATION = "create_conversation"
    GET_CONVERSATION_INFO = "get_conversation_info"
    GET_CONVERSATION_MEMBERS = "get_conversation_members"
    JOIN_CONVERSATION = "join_conversation"
    LEAVE_CONVERSATION = "leave_conversation"
    ARCHIVE_CONVERSATION = "archive_conversation"
    UNARCHIVE_CONVERSATION = "unarchive_conversation"
    CLOSE_CONVERSATION = "close_conversation"
    GET_CONVERSATION_HISTORY = "get_conversation_history"
    GET_CONVERSATION_REPLIES = "get_conversation_replies"
    SET_CONVERSATION_PURPOSE = "set_conversation_purpose"
    SET_CONVERSATION_TOPIC = "set_conversation_topic"
    RENAME_CONVERSATION = "rename_conversation"
    INVITE_TO_CONVERSATION = "invite_to_conversation"
    KICK_FROM_CONVERSATION = "kick_from_conversation"
    MARK_CONVERSATION = "mark_conversation"
    SEND_MESSAGE = "send_message"
    SEND_EPHEMERAL_MESSAGE = "send_ephemeral_message"
    UPDATE_MESSAGE = "update_message"
    DELETE_MESSAGE = "delete_message"
    SEND_ME_MESSAGE = "send_me_message"
    GET_MESSAGE_PERMALINK = "get_message_permalink"
    SCHEDULE_MESSAGE = "schedule_message"
    DELETE_SCHEDULED_MESSAGE = "delete_scheduled_message"
    LIST_SCHEDULED_MESSAGES = "list_scheduled_messages"
    LIST_USERS = "list_users"
    GET_USER_INFO = "get_user_info"
    GET_USER_IDENTITY = "get_user_identity"
    SET_USER_PRESENCE = "set_user_presence"

class SlackIntegrationNode(BaseNode):
    """Comprehensive Slack API integration node"""
    
    BASE_URL = "https://slack.com/api"
    
    OPERATIONS = {
        SlackOperations.LIST_CONVERSATIONS: "/conversations.list",
        SlackOperations.CREATE_CONVERSATION: "/conversations.create",
        SlackOperations.GET_CONVERSATION_INFO: "/conversations.info",
        SlackOperations.GET_CONVERSATION_MEMBERS: "/conversations.members",
        SlackOperations.JOIN_CONVERSATION: "/conversations.join",
        SlackOperations.LEAVE_CONVERSATION: "/conversations.leave",
        SlackOperations.ARCHIVE_CONVERSATION: "/conversations.archive",
        SlackOperations.UNARCHIVE_CONVERSATION: "/conversations.unarchive",
        SlackOperations.CLOSE_CONVERSATION: "/conversations.close",
        SlackOperations.GET_CONVERSATION_HISTORY: "/conversations.history",
        SlackOperations.GET_CONVERSATION_REPLIES: "/conversations.replies",
        SlackOperations.SET_CONVERSATION_PURPOSE: "/conversations.setPurpose",
        SlackOperations.SET_CONVERSATION_TOPIC: "/conversations.setTopic",
        SlackOperations.RENAME_CONVERSATION: "/conversations.rename",
        SlackOperations.INVITE_TO_CONVERSATION: "/conversations.invite",
        SlackOperations.KICK_FROM_CONVERSATION: "/conversations.kick",
        SlackOperations.MARK_CONVERSATION: "/conversations.mark",
        SlackOperations.SEND_MESSAGE: "/chat.postMessage",
        SlackOperations.SEND_EPHEMERAL_MESSAGE: "/chat.postEphemeral",
        SlackOperations.UPDATE_MESSAGE: "/chat.update",
        SlackOperations.DELETE_MESSAGE: "/chat.delete",
        SlackOperations.SEND_ME_MESSAGE: "/chat.meMessage",
        SlackOperations.GET_MESSAGE_PERMALINK: "/chat.getPermalink",
        SlackOperations.SCHEDULE_MESSAGE: "/chat.scheduleMessage",
        SlackOperations.DELETE_SCHEDULED_MESSAGE: "/chat.deleteScheduledMessage",
        SlackOperations.LIST_SCHEDULED_MESSAGES: "/chat.scheduledMessages.list",
        SlackOperations.LIST_USERS: "/users.list",
        SlackOperations.GET_USER_INFO: "/users.info",
        SlackOperations.GET_USER_IDENTITY: "/users.identity",
        SlackOperations.SET_USER_PRESENCE: "/users.setPresence",
    }

    @classmethod
    def get_definition(cls) -> NodeDefinition:
        return NodeDefinition(
            node_type="slack_integration",
            display_name="Slack Integration",
            description="Interact with Slack API",
            category=NodeCategory.INTEGRATION,
            version="1.0.0",
            config_schema={
                "type": "object",
                "properties": {
                    "api_token": {
                        "type": "string",
                        "description": "Slack Bot User OAuth Token",
                        "format": "password"
                    },
                    "operation": {
                        "type": "string",
                        "enum": [op.value for op in SlackOperations],
                        "description": "The operation to perform"
                    }
                },
                "required": ["api_token", "operation"]
            },
            inputs=[
                NodePort(
                    name="params",
                    display_name="Parameters",
                    description="Operation-specific parameters",
                    port_type="dict"
                )
            ],
            outputs=[
                NodePort(
                    name="result",
                    display_name="Result",
                    description="Operation result",
                    port_type="any"
                ),
                NodePort(
                    name="error",
                    display_name="Error",
                    description="Error message if operation failed",
                    port_type="string"
                )
            ]
        )

    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        try:
            config = self.config
            operation = SlackOperations(config["operation"])
            params = context.get("params", {})
            
            headers = {
                "Authorization": f"Bearer {config['api_token']}",
                "Content-Type": "application/json; charset=utf-8"
            }

            endpoint = self.OPERATIONS[operation]
            url = f"{self.BASE_URL}{endpoint}"

            async with self.http_client.post(url, headers=headers, json=params) as response:
                response_data = await response.json()

                if not response_data.get("ok", False):
                    error_message = response_data.get("error", "Unknown error occurred")
                    return {
                        "result": None,
                        "error": f"Slack API error: {error_message}"
                    }

                return {
                    "result": response_data,
                    "error": None
                }

        except Exception as e:
            return {
                "result": None,
                "error": f"Error executing Slack operation: {str(e)}"
            }

    @property
    def http_client(self) -> "aiohttp.ClientSession":
        if not hasattr(self, '_http_client'):
            import aiohttp
            self._http_client = aiohttp.ClientSession(
                timeout=aiohttp.ClientTimeout(total=30)
            )
        return self._http_client

    async def cleanup(self):
        """Cleanup resources when node is destroyed"""
        if hasattr(self, '_http_client'):
            await self._http_client.close()
