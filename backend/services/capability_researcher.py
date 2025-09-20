import os
import json
import openai
from typing import Dict, List, Any, Optional
from pydantic import BaseModel

class Capability(BaseModel):
    name: str
    title: str
    description: str
    method: str
    endpoint: str
    category: str
    scope_type: str  # 'user', 'bot', 'both', 'service'
    required_scope: str
    parameters: List[Dict[str, Any]]
    sample_prompts: List[str]

class CapabilityResearcher:
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
        else:
            print("Warning: OPENAI_API_KEY not found. Capability research will be limited.")

    async def research_capabilities(
        self,
        platform_name: str,
        platform_info: Dict[str, Any],
        integration_type: Optional[str] = None
    ) -> List[Capability]:
        """
        Researches available capabilities for a given platform and integration type.
        """
        try:
            # Get raw capabilities from OpenAI
            capabilities = await self._get_capabilities_from_ai(
                platform_name,
                platform_info,
                integration_type
            )
            
            # Process and validate capabilities
            validated_capabilities = []
            for cap in capabilities:
                try:
                    # Add default category if missing
                    if 'category' not in cap:
                        cap['category'] = self._infer_category(cap['endpoint'])
                    
                    # Validate capability
                    validated_cap = Capability(**cap)
                    validated_capabilities.append(validated_cap)
                except Exception as e:
                    print(f"Error validating capability: {str(e)}")
                    continue
            
            return validated_capabilities
            
        except Exception as e:
            print(f"Error researching capabilities: {str(e)}")
            return []

    async def _get_capabilities_from_ai(
        self,
        platform_name: str,
        platform_info: Dict[str, Any],
        integration_type: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Uses OpenAI to generate comprehensive capability suggestions.
        """
        prompt = f"""
Analyze the API platform and generate a comprehensive list of capabilities:

Platform: {platform_name}
Integration Type: {integration_type or 'standard'}
Base URL: {platform_info.get('base_url', 'https://api.example.com')}
Platform Type: {platform_info.get('platform_type', 'standard')}

For each capability, provide:
1. name: snake_case function name
2. title: Human readable name
3. description: Clear description
4. method: HTTP method (GET/POST/PUT/DELETE)
5. endpoint: API endpoint path
6. category: Logical grouping (e.g., messages, channels, files)
7. scope_type: Required access type (user/bot/both/service)
8. required_scope: OAuth scope or permission name
9. parameters: Array of parameter objects
10. sample_prompts: Natural language examples

Return as JSON array. Example:
[
    {{
        "name": "send_message",
        "title": "Send Message",
        "description": "Send a message to a channel or user",
        "method": "POST",
        "endpoint": "/api/messages",
        "category": "messages",
        "scope_type": "bot",
        "required_scope": "chat:write",
        "parameters": [
            {{
                "name": "channel",
                "type": "string",
                "required": true,
                "description": "Channel ID"
            }},
            {{
                "name": "text",
                "type": "string",
                "required": true,
                "description": "Message text"
            }}
        ],
        "sample_prompts": [
            "Send message 'Hello' to #general",
            "Post update in marketing channel"
        ]
    }}
]

Focus on practical, commonly-used features. Generate 10-15 comprehensive capabilities."""

        try:
            if not self.openai_api_key:
                raise Exception("OpenAI API key not configured")

            response = await openai.ChatCompletion.acreate(
                model=self.openai_model,
                messages=[
                    {
                        "role": "system",
                        "content": f"You are an API expert for {platform_name}. Provide detailed, accurate capability information."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            content = response.choices[0].message.content.strip()
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            
            capabilities = json.loads(content)
            if not isinstance(capabilities, list):
                raise ValueError("Invalid capabilities format")
            
            return capabilities
            
        except Exception as e:
            print(f"Error getting capabilities from AI: {str(e)}")
            return []

    def _infer_category(self, endpoint: str) -> str:
        """
        Infers a logical category from the endpoint path.
        """
        # Remove leading/trailing slashes and split
        parts = endpoint.strip('/').split('/')
        
        # Use the first meaningful part after 'api' or 'v1/v2' as category
        for part in parts:
            if part.lower() not in ['api', 'v1', 'v2', 'v3']:
                # Convert to singular form
                category = part.rstrip('s')
                return category
        
        return 'general'

    async def enhance_capability(self, capability: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhances a user-defined capability with AI-generated details.
        """
        prompt = f"""
Enhance this API capability with more details:

{json.dumps(capability, indent=2)}

Add or improve:
1. Better description
2. More sample prompts
3. Parameter details
4. Required scopes
5. Use cases

Return the enhanced capability in the same JSON format.
"""
        try:
            if not self.openai_api_key:
                return capability

            response = await openai.ChatCompletion.acreate(
                model=self.openai_model,
                messages=[
                    {"role": "system", "content": "You are an API capability expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content.strip()
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            
            enhanced = json.loads(content)
            return enhanced
            
        except Exception as e:
            print(f"Error enhancing capability: {str(e)}")
            return capability 