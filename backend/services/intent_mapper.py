import json
import re
from typing import Dict, Any, List, Optional
from models.integration_config import IntegrationConfig, ToolConfig

class IntentMapper:
    def __init__(self):
        # Common intent patterns and aliases
        self.action_patterns = {
            'create': ['create', 'add', 'new', 'make', 'build', 'generate'],
            'read': ['get', 'retrieve', 'fetch', 'find', 'search', 'list', 'show'],
            'update': ['update', 'modify', 'change', 'edit', 'set'],
            'delete': ['delete', 'remove', 'clear', 'destroy']
        }
        
        # Object type patterns
        self.object_patterns = {
            'page': ['page', 'document', 'doc', 'note'],
            'database': ['database', 'db', 'table', 'collection'],
            'message': ['message', 'msg', 'text', 'chat'],
            'channel': ['channel', 'room', 'group'],
            'email': ['email', 'mail', 'message'],
            'file': ['file', 'document', 'attachment'],
            'user': ['user', 'person', 'member'],
            'task': ['task', 'todo', 'item'],
            'project': ['project', 'workspace']
        }
    
    async def generate_intent_mappings(self, config: IntegrationConfig) -> Dict[str, Any]:
        """Generate intent mappings for the integration"""
        mappings = {
            "tools": {},
            "aliases": {},
            "patterns": {},
            "examples": []
        }
        
        for tool in config.tools:
            # Generate tool-specific mappings
            tool_mapping = await self._generate_tool_mapping(tool, config)
            mappings["tools"][tool.name] = tool_mapping
            
            # Add aliases
            aliases = self._generate_aliases(tool)
            mappings["aliases"][tool.name] = aliases
            
            # Add pattern matching
            patterns = self._generate_patterns(tool)
            mappings["patterns"][tool.name] = patterns
            
            # Add examples
            examples = self._generate_examples(tool, config)
            mappings["examples"].extend(examples)
        
        return mappings
    
    async def _generate_tool_mapping(self, tool: ToolConfig, config: IntegrationConfig) -> Dict[str, Any]:
        """Generate mapping data for a specific tool"""
        return {
            "name": tool.name,
            "description": tool.description,
            "method": tool.method.value,
            "endpoint": tool.endpoint,
            "parameters": [param.dict() for param in tool.parameters],
            "sample_prompts": tool.sample_prompts,
            "intent_keywords": self._extract_intent_keywords(tool),
            "parameter_mappings": self._generate_parameter_mappings(tool)
        }
    
    def _generate_aliases(self, tool: ToolConfig) -> List[str]:
        """Generate aliases for a tool based on its name and description"""
        aliases = []
        
        # Extract action and object from tool name
        tool_parts = tool.name.split('_')
        
        # Add variations of the tool name
        aliases.append(tool.name)
        aliases.append(tool.name.replace('_', ' '))
        
        # Add action-based aliases
        if len(tool_parts) >= 2:
            action = tool_parts[0]
            obj = '_'.join(tool_parts[1:])
            
            # Find similar actions
            for pattern_action, synonyms in self.action_patterns.items():
                if action in synonyms:
                    for synonym in synonyms:
                        aliases.append(f"{synonym}_{obj}")
                        aliases.append(f"{synonym} {obj}")
        
        return list(set(aliases))
    
    def _generate_patterns(self, tool: ToolConfig) -> List[str]:
        """Generate regex patterns for intent matching"""
        patterns = []
        
        # Extract action and object from tool name
        tool_parts = tool.name.split('_')
        if len(tool_parts) >= 2:
            action = tool_parts[0]
            obj = '_'.join(tool_parts[1:])
            
            # Find action synonyms
            action_synonyms = []
            for pattern_action, synonyms in self.action_patterns.items():
                if action in synonyms:
                    action_synonyms.extend(synonyms)
            
            # Find object synonyms
            object_synonyms = []
            for pattern_obj, synonyms in self.object_patterns.items():
                if obj in synonyms or any(s in obj for s in synonyms):
                    object_synonyms.extend(synonyms)
            
            # Create patterns
            if action_synonyms and object_synonyms:
                action_pattern = '|'.join(action_synonyms)
                object_pattern = '|'.join(object_synonyms)
                patterns.append(f"({action_pattern}).*({object_pattern})")
                patterns.append(f"({object_pattern}).*({action_pattern})")
        
        return patterns
    
    def _generate_examples(self, tool: ToolConfig, config: IntegrationConfig) -> List[Dict[str, Any]]:
        """Generate example mappings for training/testing"""
        examples = []
        
        # Use provided sample prompts
        for prompt in tool.sample_prompts:
            example = {
                "input": prompt,
                "tool": tool.name,
                "parameters": self._extract_parameters_from_prompt(prompt, tool),
                "confidence": 1.0
            }
            examples.append(example)
        
        # Generate additional examples
        auto_examples = self._generate_auto_examples(tool, config)
        examples.extend(auto_examples)
        
        return examples
    
    def _generate_auto_examples(self, tool: ToolConfig, config: IntegrationConfig) -> List[Dict[str, Any]]:
        """Auto-generate examples based on tool configuration"""
        examples = []
        platform = config.platform.title()
        
        # Template patterns for different actions
        templates = {
            'create': [
                f"Create a new {{object}} in {platform}",
                f"Add a {{object}} to the system",
                f"Make a new {{object}}"
            ],
            'get': [
                f"Get the {{object}} from {platform}",
                f"Retrieve the {{object}}",
                f"Show me the {{object}}"
            ],
            'update': [
                f"Update the {{object}} in {platform}",
                f"Modify the {{object}}",
                f"Change the {{object}}"
            ],
            'delete': [
                f"Delete the {{object}} from {platform}",
                f"Remove the {{object}}",
                f"Clear the {{object}}"
            ]
        }
        
        # Extract action from tool name
        tool_parts = tool.name.split('_')
        if len(tool_parts) >= 2:
            action = tool_parts[0]
            obj = ' '.join(tool_parts[1:])
            
            if action in templates:
                for template in templates[action]:
                    prompt = template.format(object=obj)
                    example = {
                        "input": prompt,
                        "tool": tool.name,
                        "parameters": {},
                        "confidence": 0.8
                    }
                    examples.append(example)
        
        return examples
    
    def _extract_intent_keywords(self, tool: ToolConfig) -> List[str]:
        """Extract keywords that indicate this tool should be used"""
        keywords = []
        
        # Extract from tool name
        keywords.extend(tool.name.split('_'))
        
        # Extract from description
        desc_words = re.findall(r'\b\w+\b', tool.description.lower())
        keywords.extend(desc_words)
        
        # Extract from parameter names
        for param in tool.parameters:
            keywords.extend(param.name.split('_'))
        
        # Remove common stop words
        stop_words = {'a', 'an', 'the', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        keywords = [k for k in keywords if k not in stop_words and len(k) > 2]
        
        return list(set(keywords))
    
    def _generate_parameter_mappings(self, tool: ToolConfig) -> Dict[str, List[str]]:
        """Generate parameter name mappings and aliases"""
        mappings = {}
        
        for param in tool.parameters:
            aliases = [param.name]
            
            # Common parameter aliases
            param_aliases = {
                'id': ['id', 'identifier', 'key'],
                'title': ['title', 'name', 'heading'],
                'content': ['content', 'body', 'text', 'message'],
                'description': ['description', 'desc', 'summary'],
                'parent_id': ['parent', 'parent_id', 'database'],
                'channel': ['channel', 'room', 'group'],
                'user': ['user', 'person', 'member'],
                'email': ['email', 'mail', 'address']
            }
            
            for standard_param, alias_list in param_aliases.items():
                if param.name in alias_list:
                    aliases.extend(alias_list)
            
            mappings[param.name] = list(set(aliases))
        
        return mappings
    
    def _extract_parameters_from_prompt(self, prompt: str, tool: ToolConfig) -> Dict[str, Any]:
        """Extract parameter values from a prompt (basic implementation)"""
        parameters = {}
        
        # Simple extraction patterns
        patterns = {
            'title': r'(?:titled?|named?|called)\s+["\']([^"\']+)["\']',
            'content': r'(?:content|body|text):\s*["\']([^"\']+)["\']',
            'id': r'(?:id|identifier):\s*([a-zA-Z0-9\-_]+)',
        }
        
        for param in tool.parameters:
            if param.name in patterns:
                match = re.search(patterns[param.name], prompt, re.IGNORECASE)
                if match:
                    parameters[param.name] = match.group(1)
        
        return parameters
    
    async def resolve_intent(self, prompt: str, intent_mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Resolve a user prompt to a specific tool and parameters"""
        best_match = {
            "tool": None,
            "parameters": {},
            "confidence": 0.0,
            "explanation": "No matching tool found"
        }
        
        prompt_lower = prompt.lower()
        
        # Try pattern matching first
        for tool_name, patterns in intent_mappings.get("patterns", {}).items():
            for pattern in patterns:
                if re.search(pattern, prompt_lower, re.IGNORECASE):
                    confidence = 0.8
                    best_match = {
                        "tool": tool_name,
                        "parameters": self._extract_parameters_from_prompt(
                            prompt, 
                            next(tool for tool in intent_mappings["tools"][tool_name]["parameters"])
                        ),
                        "confidence": confidence,
                        "explanation": f"Matched pattern: {pattern}"
                    }
                    break
        
        # Try alias matching
        if best_match["confidence"] < 0.5:
            for tool_name, aliases in intent_mappings.get("aliases", {}).items():
                for alias in aliases:
                    if alias.lower() in prompt_lower:
                        confidence = 0.6
                        if best_match["confidence"] < confidence:
                            best_match = {
                                "tool": tool_name,
                                "parameters": {},
                                "confidence": confidence,
                                "explanation": f"Matched alias: {alias}"
                            }
        
        # Try keyword matching
        if best_match["confidence"] < 0.3:
            for tool_name, tool_data in intent_mappings.get("tools", {}).items():
                keywords = tool_data.get("intent_keywords", [])
                matches = sum(1 for keyword in keywords if keyword in prompt_lower)
                if matches > 0:
                    confidence = min(0.4, matches * 0.1)
                    if best_match["confidence"] < confidence:
                        best_match = {
                            "tool": tool_name,
                            "parameters": {},
                            "confidence": confidence,
                            "explanation": f"Matched {matches} keywords"
                        }
        
        return best_match 