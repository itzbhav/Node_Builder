"""
Platform Intelligence System
============================
Classifies platform types and determines intelligent naming conventions.
"""

import re
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class PlatformType(Enum):
    """Platform categories"""
    MESSAGING = "messaging"
    PROJECT_MANAGEMENT = "project_management"
    DATABASE = "database"
    PAYMENT = "payment"
    STORAGE = "storage"
    EMAIL = "email"
    CALENDAR = "calendar"
    CRM = "crm"
    SOCIAL_MEDIA = "social_media"
    ANALYTICS = "analytics"
    AUTHENTICATION = "authentication"
    MONITORING = "monitoring"
    GENERIC = "generic"


@dataclass
class PlatformClassification:
    """Platform classification result"""
    platform_type: PlatformType
    confidence: float
    input_port_name: str
    input_display_name: str
    primary_operations: List[str]
    operation_naming_map: Dict[str, str]
    config_requirements: Dict[str, Any]


class PlatformIntelligence:
    """
    Understands platform type and behavior patterns
    """
    
    def __init__(self):
        # Platform patterns with keywords and characteristics
        self.platform_patterns = {
            PlatformType.MESSAGING: {
                "keywords": ["message", "chat", "channel", "thread", "conversation", "send", "reply", "dm", "broadcast"],
                "endpoints": ["messages", "channels", "conversations", "threads"],
                "input_name": "message_data",
                "display_name": "Message Data",
                "common_operations": {
                    "send": "send_message",
                    "create": "create_channel",
                    "list": "list_messages",
                    "update": "update_message",
                    "delete": "delete_message",
                    "reply": "reply_to_thread"
                },
                "config_fields": ["bot_token", "webhook_url", "channel_id"]
            },
            
            PlatformType.PROJECT_MANAGEMENT: {
                "keywords": ["issue", "ticket", "sprint", "project", "task", "epic", "story", "board", "workflow"],
                "endpoints": ["issues", "projects", "sprints", "boards", "tickets"],
                "input_name": "issue_data",
                "display_name": "Issue Data",
                "common_operations": {
                    "create": "create_issue",
                    "update": "update_issue",
                    "list": "search_issues",
                    "transition": "change_status",
                    "assign": "assign_issue",
                    "comment": "add_comment"
                },
                "config_fields": ["api_token", "instance_url", "project_key"]
            },
            
            PlatformType.DATABASE: {
                "keywords": ["database", "table", "record", "query", "field", "row", "column", "filter", "sort"],
                "endpoints": ["databases", "tables", "records", "queries", "views"],
                "input_name": "query_data",
                "display_name": "Query Data",
                "common_operations": {
                    "query": "query_database",
                    "create": "create_record",
                    "update": "update_record",
                    "delete": "delete_record",
                    "list": "list_records",
                    "filter": "filter_records"
                },
                "config_fields": ["api_key", "database_id", "workspace_id"]
            },
            
            PlatformType.PAYMENT: {
                "keywords": ["payment", "charge", "invoice", "subscription", "customer", "refund", "transaction", "billing"],
                "endpoints": ["charges", "payments", "invoices", "customers", "subscriptions"],
                "input_name": "payment_data",
                "display_name": "Payment Data",
                "common_operations": {
                    "charge": "create_charge",
                    "refund": "process_refund",
                    "invoice": "create_invoice",
                    "subscribe": "create_subscription",
                    "list": "list_transactions",
                    "capture": "capture_payment"
                },
                "config_fields": ["secret_key", "publishable_key", "webhook_secret"]
            },
            
            PlatformType.STORAGE: {
                "keywords": ["file", "folder", "upload", "download", "storage", "document", "attachment", "bucket"],
                "endpoints": ["files", "folders", "uploads", "downloads", "buckets"],
                "input_name": "file_data",
                "display_name": "File Data",
                "common_operations": {
                    "upload": "upload_file",
                    "download": "download_file",
                    "list": "list_files",
                    "delete": "delete_file",
                    "create": "create_folder",
                    "share": "share_file"
                },
                "config_fields": ["access_token", "bucket_name", "storage_path"]
            },
            
            PlatformType.EMAIL: {
                "keywords": ["email", "mail", "send", "inbox", "draft", "recipient", "subject", "attachment"],
                "endpoints": ["messages", "emails", "drafts", "inbox", "sent"],
                "input_name": "email_data",
                "display_name": "Email Data",
                "common_operations": {
                    "send": "send_email",
                    "draft": "create_draft",
                    "reply": "reply_to_email",
                    "list": "list_emails",
                    "search": "search_inbox",
                    "attach": "add_attachment"
                },
                "config_fields": ["api_key", "smtp_server", "from_address"]
            },
            
            PlatformType.CALENDAR: {
                "keywords": ["event", "meeting", "appointment", "schedule", "calendar", "invite", "attendee"],
                "endpoints": ["events", "calendars", "meetings", "appointments"],
                "input_name": "event_data",
                "display_name": "Event Data",
                "common_operations": {
                    "create": "create_event",
                    "update": "update_event",
                    "cancel": "cancel_event",
                    "list": "list_events",
                    "invite": "send_invite",
                    "schedule": "schedule_meeting"
                },
                "config_fields": ["calendar_id", "access_token", "timezone"]
            },
            
            PlatformType.CRM: {
                "keywords": ["contact", "lead", "deal", "opportunity", "account", "pipeline", "customer"],
                "endpoints": ["contacts", "leads", "deals", "accounts", "opportunities"],
                "input_name": "crm_data",
                "display_name": "CRM Data",
                "common_operations": {
                    "create": "create_contact",
                    "update": "update_lead",
                    "convert": "convert_lead",
                    "list": "list_contacts",
                    "search": "search_deals",
                    "assign": "assign_contact"
                },
                "config_fields": ["api_token", "instance_url", "pipeline_id"]
            },
            
            PlatformType.SOCIAL_MEDIA: {
                "keywords": ["post", "tweet", "share", "like", "follow", "comment", "timeline", "feed"],
                "endpoints": ["posts", "tweets", "feeds", "followers", "likes"],
                "input_name": "social_data",
                "display_name": "Social Data",
                "common_operations": {
                    "post": "create_post",
                    "share": "share_content",
                    "like": "like_post",
                    "comment": "add_comment",
                    "follow": "follow_user",
                    "list": "get_timeline"
                },
                "config_fields": ["access_token", "api_secret", "user_id"]
            },
            
            PlatformType.GENERIC: {
                "keywords": ["api", "service", "data", "endpoint", "request", "response"],
                "endpoints": ["api", "data", "service"],
                "input_name": "data",
                "display_name": "Data",
                "common_operations": {
                    "get": "get_data",
                    "post": "post_data",
                    "put": "update_data",
                    "delete": "delete_data",
                    "list": "list_items",
                    "create": "create_item"
                },
                "config_fields": ["api_key", "base_url", "auth_token"]
            }
        }
        
        # Known platform mappings
        self.known_platforms = {
            "slack": PlatformType.MESSAGING,
            "discord": PlatformType.MESSAGING,
            "teams": PlatformType.MESSAGING,
            "telegram": PlatformType.MESSAGING,
            "whatsapp": PlatformType.MESSAGING,
            
            "jira": PlatformType.PROJECT_MANAGEMENT,
            "asana": PlatformType.PROJECT_MANAGEMENT,
            "trello": PlatformType.PROJECT_MANAGEMENT,
            "monday": PlatformType.PROJECT_MANAGEMENT,
            "clickup": PlatformType.PROJECT_MANAGEMENT,
            
            "notion": PlatformType.DATABASE,
            "airtable": PlatformType.DATABASE,
            "firebase": PlatformType.DATABASE,
            "supabase": PlatformType.DATABASE,
            
            "stripe": PlatformType.PAYMENT,
            "paypal": PlatformType.PAYMENT,
            "square": PlatformType.PAYMENT,
            "razorpay": PlatformType.PAYMENT,
            
            "dropbox": PlatformType.STORAGE,
            "drive": PlatformType.STORAGE,
            "box": PlatformType.STORAGE,
            "s3": PlatformType.STORAGE,
            
            "gmail": PlatformType.EMAIL,
            "sendgrid": PlatformType.EMAIL,
            "mailchimp": PlatformType.EMAIL,
            "outlook": PlatformType.EMAIL,
            
            "calendly": PlatformType.CALENDAR,
            "google-calendar": PlatformType.CALENDAR,
            
            "salesforce": PlatformType.CRM,
            "hubspot": PlatformType.CRM,
            "pipedrive": PlatformType.CRM,
            "zoho": PlatformType.CRM,
            
            "twitter": PlatformType.SOCIAL_MEDIA,
            "facebook": PlatformType.SOCIAL_MEDIA,
            "instagram": PlatformType.SOCIAL_MEDIA,
            "linkedin": PlatformType.SOCIAL_MEDIA
        }
    
    def classify_platform(self, platform_info: Dict[str, Any]) -> PlatformClassification:
        """
        Classify a platform based on its information
        """
        platform_name = platform_info.get('name', '').lower()
        endpoints = platform_info.get('endpoints', [])
        
        # Check if it's a known platform
        if platform_name in self.known_platforms:
            platform_type = self.known_platforms[platform_name]
            confidence = 0.95
        else:
            # Analyze endpoints and keywords
            platform_type, confidence = self._analyze_platform_type(endpoints)
        
        # Get pattern info
        pattern = self.platform_patterns.get(platform_type, self.platform_patterns[PlatformType.GENERIC])
        
        # Determine operations
        primary_operations = self._determine_operations(endpoints, platform_type)
        
        # Create operation naming map
        operation_map = self._create_operation_map(endpoints, pattern.get('common_operations', {}))
        
        return PlatformClassification(
            platform_type=platform_type,
            confidence=confidence,
            input_port_name=pattern.get('input_name', 'data'),
            input_display_name=pattern.get('display_name', 'Data'),
            primary_operations=primary_operations,
            operation_naming_map=operation_map,
            config_requirements=self._determine_config_requirements(platform_type, platform_info)
        )
    
    def _analyze_platform_type(self, endpoints: List[Dict[str, Any]]) -> Tuple[PlatformType, float]:
        """
        Analyze endpoints to determine platform type
        """
        # Extract all endpoint paths and descriptions
        endpoint_text = []
        for endpoint in endpoints:
            endpoint_text.append(endpoint.get('path', ''))
            endpoint_text.append(endpoint.get('summary', ''))
            endpoint_text.append(endpoint.get('description', ''))
        
        combined_text = ' '.join(endpoint_text).lower()
        
        # Score each platform type
        scores = {}
        for platform_type, pattern in self.platform_patterns.items():
            score = 0
            
            # Check keywords
            for keyword in pattern['keywords']:
                if keyword in combined_text:
                    score += 1
            
            # Check endpoint patterns
            for endpoint_pattern in pattern['endpoints']:
                if endpoint_pattern in combined_text:
                    score += 2
            
            scores[platform_type] = score
        
        # Get the highest scoring type
        if scores:
            best_type = max(scores, key=scores.get)
            max_score = scores[best_type]
            
            # Calculate confidence
            if max_score > 5:
                confidence = 0.8
            elif max_score > 3:
                confidence = 0.6
            else:
                confidence = 0.4
            
            return best_type, confidence
        
        return PlatformType.GENERIC, 0.3
    
    def _determine_operations(self, endpoints: List[Dict[str, Any]], 
                            platform_type: PlatformType) -> List[str]:
        """
        Determine primary operations from endpoints
        """
        operations = []
        
        # Extract operation IDs and summaries
        for endpoint in endpoints[:20]:  # Limit to first 20
            operation_id = endpoint.get('operation_id', '')
            summary = endpoint.get('summary', '')
            path = endpoint.get('path', '')
            method = endpoint.get('method', '')
            
            # Create operation name
            if operation_id:
                operations.append(operation_id)
            elif summary:
                # Convert summary to operation name
                operation = self._summary_to_operation(summary)
                operations.append(operation)
            else:
                # Generate from method and path
                operation = self._generate_operation_name(method, path)
                operations.append(operation)
        
        return operations[:15]  # Return top 15 operations
    
    def _summary_to_operation(self, summary: str) -> str:
        """
        Convert a summary to an operation name
        """
        # Remove common words
        stop_words = ['the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by']
        
        words = summary.lower().split()
        words = [w for w in words if w not in stop_words]
        
        # Join first 3 words with underscore
        operation = '_'.join(words[:3])
        
        # Clean up
        operation = re.sub(r'[^a-z0-9_]', '', operation)
        
        return operation
    
    def _generate_operation_name(self, method: str, path: str) -> str:
        """
        Generate operation name from method and path
        """
        # Extract resource from path
        parts = path.strip('/').split('/')
        resource = parts[-1] if parts else 'resource'
        
        # Remove parameters
        resource = re.sub(r'\{[^}]+\}', '', resource)
        resource = re.sub(r'[^a-z0-9]', '_', resource.lower())
        
        # Map method to action
        method_map = {
            'GET': 'get',
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'update',
            'DELETE': 'delete'
        }
        
        action = method_map.get(method.upper(), 'process')
        
        return f"{action}_{resource}"
    
    def _create_operation_map(self, endpoints: List[Dict[str, Any]], 
                             common_operations: Dict[str, str]) -> Dict[str, str]:
        """
        Create mapping of generic operations to platform-specific names
        """
        operation_map = {}
        
        # Start with common operations
        operation_map.update(common_operations)
        
        # Add discovered operations
        for endpoint in endpoints:
            operation_id = endpoint.get('operation_id', '')
            if operation_id:
                # Try to map to a generic name
                for generic, specific in common_operations.items():
                    if generic in operation_id.lower():
                        operation_map[operation_id] = operation_id
                        break
        
        return operation_map
    
    def _determine_config_requirements(self, platform_type: PlatformType, 
                                      platform_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Determine configuration requirements for the platform
        """
        pattern = self.platform_patterns.get(platform_type, {})
        base_config = pattern.get('config_fields', [])
        
        config = {}
        
        # Add authentication config
        auth_method = platform_info.get('auth_method', {})
        auth_type = auth_method.get('type', 'unknown')
        
        if auth_type == 'bearer':
            config['token'] = {
                'type': 'string',
                'format': 'password',
                'title': 'API Token',
                'description': 'Bearer token for authentication'
            }
        elif auth_type == 'api_key':
            config['api_key'] = {
                'type': 'string',
                'format': 'password',
                'title': 'API Key',
                'description': 'API key for authentication'
            }
        elif auth_type == 'basic':
            config['username'] = {
                'type': 'string',
                'title': 'Username'
            }
            config['password'] = {
                'type': 'string',
                'format': 'password',
                'title': 'Password'
            }
        elif auth_type == 'oauth2':
            config['client_id'] = {
                'type': 'string',
                'title': 'Client ID'
            }
            config['client_secret'] = {
                'type': 'string',
                'format': 'password',
                'title': 'Client Secret'
            }
        
        # Add platform-specific config
        if platform_type == PlatformType.MESSAGING:
            config['default_channel'] = {
                'type': 'string',
                'title': 'Default Channel',
                'description': 'Default channel for messages'
            }
        elif platform_type == PlatformType.PROJECT_MANAGEMENT:
            config['project_key'] = {
                'type': 'string',
                'title': 'Project Key',
                'description': 'Default project key'
            }
        elif platform_type == PlatformType.DATABASE:
            config['database_id'] = {
                'type': 'string',
                'title': 'Database ID',
                'description': 'Default database ID'
            }
        elif platform_type == PlatformType.PAYMENT:
            config['currency'] = {
                'type': 'string',
                'title': 'Default Currency',
                'default': 'USD'
            }
        
        # Add base URL if not standard
        base_url = platform_info.get('base_url', '')
        if not base_url.startswith('https://api.'):
            config['base_url'] = {
                'type': 'string',
                'title': 'API Base URL',
                'default': base_url
            }
        
        return config
    
    def suggest_operation_names(self, platform_type: PlatformType, 
                               endpoints: List[str]) -> Dict[str, str]:
        """
        Suggest operation names based on platform type
        """
        pattern = self.platform_patterns.get(platform_type, {})
        common_ops = pattern.get('common_operations', {})
        
        suggestions = {}
        
        for endpoint in endpoints:
            endpoint_lower = endpoint.lower()
            
            # Try to match with common operations
            for generic, specific in common_ops.items():
                if generic in endpoint_lower:
                    suggestions[endpoint] = specific
                    break
            else:
                # Generate a name if no match
                suggestions[endpoint] = self._generate_operation_name('POST', endpoint)
        
        return suggestions


# Test function
def test_intelligence():
    """Test the platform intelligence system"""
    intelligence = PlatformIntelligence()
    
    # Test with Slack-like platform
    slack_info = {
        'name': 'slack',
        'endpoints': [
            {'path': '/chat.postMessage', 'method': 'POST', 'summary': 'Send a message'},
            {'path': '/channels.create', 'method': 'POST', 'summary': 'Create a channel'},
            {'path': '/users.info', 'method': 'GET', 'summary': 'Get user info'},
        ],
        'auth_method': {'type': 'bearer'}
    }
    
    classification = intelligence.classify_platform(slack_info)
    
    print(f"\n🧠 Platform Intelligence Results:")
    print(f"  Platform Type: {classification.platform_type.value}")
    print(f"  Confidence: {classification.confidence:.2%}")
    print(f"  Input Port Name: {classification.input_port_name}")
    print(f"  Display Name: {classification.input_display_name}")
    print(f"  Primary Operations: {classification.primary_operations[:5]}")
    print(f"  Config Requirements: {list(classification.config_requirements.keys())}")
    
    # Test with unknown platform
    unknown_info = {
        'name': 'customapi',
        'endpoints': [
            {'path': '/invoices', 'method': 'POST', 'summary': 'Create invoice'},
            {'path': '/payments', 'method': 'POST', 'summary': 'Process payment'},
            {'path': '/refunds', 'method': 'POST', 'summary': 'Issue refund'},
        ],
        'auth_method': {'type': 'api_key'}
    }
    
    classification2 = intelligence.classify_platform(unknown_info)
    
    print(f"\n🧠 Unknown Platform Results:")
    print(f"  Detected Type: {classification2.platform_type.value}")
    print(f"  Confidence: {classification2.confidence:.2%}")
    print(f"  Input Port Name: {classification2.input_port_name}")
    
    return classification


if __name__ == "__main__":
    test_intelligence()