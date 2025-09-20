#!/usr/bin/env python3
"""
Multi-Source Research Engine
===========================
Replicates Claude web's comprehensive research process:
1. Multiple search queries for comprehensive information gathering  
2. Cross-referencing different documentation sources
3. Synthesizing capabilities from multiple sources
4. Deep analysis with priority-based operation selection
"""

import os
import json
import requests
import anthropic
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import time
import re


class MultiSourceResearchEngine:
    """
    Advanced research engine that performs Claude web-style multi-step analysis:
    1. Information Gathering & Analysis (multiple searches)
    2. Cross-source verification
    3. Capability synthesis
    4. Priority-based selection
    5. Architecture decision process
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)
        
        # HTTP session for web requests
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Research cache
        self.research_cache = {}
    
    def _robust_json_parse(self, response_text: str) -> Optional[Any]:
        """Robust JSON parsing that handles various response formats"""
        import re
        
        try:
            response_text = response_text.strip()
            
            # Handle code blocks
            if '```json' in response_text:
                response_text = response_text.split('```json')[1].split('```')[0]
            elif '```' in response_text:
                response_text = response_text.split('```')[1].split('```')[0]
            
            response_text = response_text.strip()
            
            # If it doesn't start with JSON, try to extract it
            if not response_text.startswith('[') and not response_text.startswith('{'):
                json_match = re.search(r'(\[.*\]|\{.*\})', response_text, re.DOTALL)
                if json_match:
                    response_text = json_match.group(1)
                else:
                    return None
            
            return json.loads(response_text)
            
        except Exception as e:
            print(f"⚠️ JSON parsing failed: {e}")
            return None
    
    def is_available(self) -> bool:
        """Check if Claude API is available"""
        return self.client is not None
    
    def comprehensive_platform_research(self, platform_name: str, doc_url: Optional[str] = None) -> Dict[str, Any]:
        """
        Perform comprehensive multi-source research following Claude web methodology
        
        Step 1: Information Gathering & Analysis
        Step 2: Multi-source documentation discovery  
        Step 3: Cross-reference and validate
        Step 4: Synthesize comprehensive capability map
        Step 5: Priority-based operation selection
        """
        if not self.is_available():
            return {
                'success': False,
                'error': 'Claude API not available',
                'research_results': {}
            }
        
        try:
            print(f"🔬 Starting comprehensive research for {platform_name}")
            print(f"📊 Phase 1: Information Gathering & Analysis")
            
            # Step 1: Multi-query information gathering (like Claude web)
            research_queries = self._generate_research_queries(platform_name)
            primary_research = self._conduct_primary_research(platform_name, research_queries)
            
            print(f"📚 Phase 2: Multi-source Documentation Discovery")
            
            # Step 2: Documentation source discovery
            doc_sources = self._discover_documentation_sources(platform_name, doc_url, primary_research)
            
            print(f"🔗 Phase 3: Cross-reference and Validation")
            
            # Step 3: Cross-reference multiple sources
            validated_info = self._cross_reference_sources(doc_sources, primary_research)
            
            print(f"🧠 Phase 4: Comprehensive Capability Synthesis")
            
            # Step 4: Synthesize comprehensive capability map
            capability_map = self._synthesize_capabilities(validated_info, platform_name)
            
            print(f"🎯 Phase 5: Priority-based Operation Selection")
            
            # Step 5: Priority-based selection (HIGH/MEDIUM/LOW)
            prioritized_operations = self._prioritize_operations(capability_map, platform_name)
            
            return {
                'success': True,
                'platform': platform_name,
                'research_method': 'multi_source_comprehensive',
                'research_phases': [
                    'information_gathering',
                    'documentation_discovery', 
                    'cross_reference_validation',
                    'capability_synthesis',
                    'priority_selection'
                ],
                'primary_research': primary_research,
                'documentation_sources': doc_sources,
                'validated_information': validated_info,
                'capability_map': capability_map,
                'prioritized_operations': prioritized_operations,
                'research_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ Comprehensive research failed: {e}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e),
                'research_results': {}
            }
    
    def _generate_research_queries(self, platform_name: str) -> List[str]:
        """
        Generate multiple research queries like Claude web does
        """
        try:
            prompt = f"""
            Generate a comprehensive list of research queries to understand {platform_name} thoroughly.
            
            I need queries that will help me discover:
            1. Core platform capabilities and features
            2. API endpoints and methods  
            3. Authentication and integration approaches
            4. Common use cases and workflows
            5. Technical documentation sources
            6. Developer tools and SDKs
            7. Community resources and examples
            
            Generate 8-12 specific, targeted research queries that would give comprehensive coverage.
            
            Example for Slack:
            - "Slack API capabilities and features overview"
            - "Slack Web API methods and endpoints list" 
            - "Slack authentication OAuth integration guide"
            - "Slack bot development tutorials and examples"
            
            Return as JSON array of strings.
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            response_text = response.content[0].text.strip()
            queries = self._robust_json_parse(response_text)
            
            if not queries:
                raise ValueError("Failed to parse JSON response")
            print(f"📝 Generated {len(queries)} research queries")
            return queries
            
        except Exception as e:
            print(f"⚠️ Failed to generate research queries: {e}")
            # Fallback to basic queries
            return [
                f"{platform_name} API documentation and endpoints",
                f"{platform_name} developer guide and tutorials",
                f"{platform_name} integration examples and use cases",
                f"{platform_name} authentication and security",
                f"{platform_name} SDK and developer tools"
            ]
    
    def _conduct_primary_research(self, platform_name: str, queries: List[str]) -> Dict[str, Any]:
        """
        Conduct primary research using Claude's knowledge base
        (Simulates web search results synthesis)
        """
        try:
            research_prompt = f"""
            Based on your knowledge, provide comprehensive research results for {platform_name}.
            
            Research focus areas:
            {chr(10).join(f"- {query}" for query in queries)}
            
            Provide detailed information about:
            1. **Platform Overview**: Core purpose, target users, key features
            2. **API Capabilities**: Main API categories, endpoint types, key methods
            3. **Integration Patterns**: Common integration approaches, authentication methods
            4. **Developer Resources**: Documentation URLs, SDK availability, community tools
            5. **Use Cases**: Primary use cases, workflow examples, integration scenarios
            6. **Technical Details**: Rate limits, data formats, supported protocols
            
            Return comprehensive information as JSON with these sections:
            {{
                "platform_overview": {{}},
                "api_capabilities": {{}},
                "integration_patterns": {{}}, 
                "developer_resources": {{}},
                "use_cases": {{}},
                "technical_details": {{}}
            }}
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=8000,
                messages=[{"role": "user", "content": research_prompt}]
            )
            
            response_text = response.content[0].text.strip()
            research_data = self._robust_json_parse(response_text)
            
            if not research_data:
                raise ValueError("Failed to parse JSON response")
            print(f"📊 Primary research completed: {len(research_data)} sections")
            return research_data
            
        except Exception as e:
            print(f"⚠️ Primary research failed: {e}")
            return {
                "platform_overview": {"error": "Research failed"},
                "api_capabilities": {"error": "Research failed"},
                "integration_patterns": {"error": "Research failed"},
                "developer_resources": {"error": "Research failed"},
                "use_cases": {"error": "Research failed"},
                "technical_details": {"error": "Research failed"}
            }
    
    def _discover_documentation_sources(self, platform_name: str, provided_url: Optional[str], research_data: Dict) -> List[Dict]:
        """
        Discover multiple documentation sources for comprehensive coverage
        """
        try:
            sources_prompt = f"""
            Based on this research data for {platform_name}:
            {json.dumps(research_data, indent=2)[:2000]}...
            
            And provided URL: {provided_url or "None"}
            
            Identify the key documentation sources for {platform_name} development:
            
            1. **Official API Reference** - The main API documentation
            2. **Developer Guides** - Tutorials and getting started guides  
            3. **SDK Documentation** - Language-specific SDKs and libraries
            4. **Community Resources** - Unofficial but valuable resources
            5. **Example Repositories** - Code examples and samples
            
            Return as JSON array with this structure:
            [
                {{
                    "type": "official_api_reference",
                    "name": "Official API Docs",
                    "url": "https://...",
                    "priority": "high",
                    "content_type": "api_endpoints"
                }}
            ]
            
            Include 5-8 diverse sources covering different aspects.
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{"role": "user", "content": sources_prompt}]
            )
            
            response_text = response.content[0].text.strip()
            sources = self._robust_json_parse(response_text)
            
            if not sources:
                raise ValueError("Failed to parse JSON response")
            
            # Add provided URL if not already included
            if provided_url:
                url_found = any(source.get('url') == provided_url for source in sources)
                if not url_found:
                    sources.insert(0, {
                        "type": "provided_documentation",
                        "name": "Provided Documentation URL",
                        "url": provided_url,
                        "priority": "high",
                        "content_type": "mixed"
                    })
            
            print(f"📚 Discovered {len(sources)} documentation sources")
            return sources
            
        except Exception as e:
            print(f"⚠️ Documentation source discovery failed: {e}")
            # Fallback to basic sources
            fallback_sources = []
            if provided_url:
                fallback_sources.append({
                    "type": "provided_documentation",
                    "name": "Provided Documentation",
                    "url": provided_url,
                    "priority": "high",
                    "content_type": "mixed"
                })
            return fallback_sources
    
    def _cross_reference_sources(self, doc_sources: List[Dict], research_data: Dict) -> Dict[str, Any]:
        """
        Cross-reference information from multiple sources for validation
        """
        try:
            validation_prompt = f"""
            Cross-reference and validate information about this platform using multiple sources:
            
            Primary Research Data:
            {json.dumps(research_data, indent=2)[:1500]}...
            
            Documentation Sources:
            {json.dumps(doc_sources, indent=2)[:1000]}...
            
            Perform validation analysis:
            1. **Consistency Check**: Are API capabilities consistent across sources?
            2. **Completeness Assessment**: What information gaps exist?
            3. **Reliability Scoring**: Rate the reliability of different sources
            4. **Conflict Resolution**: Identify and resolve any conflicting information
            5. **Synthesis Priority**: Which sources should be prioritized for final synthesis?
            
            Return validation results as JSON:
            {{
                "consistency_analysis": {{}},
                "completeness_score": 0.0,
                "source_reliability": {{}},
                "identified_conflicts": [],
                "synthesis_recommendations": {{}}
            }}
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=3000,
                messages=[{"role": "user", "content": validation_prompt}]
            )
            
            response_text = response.content[0].text.strip()
            validation_results = self._robust_json_parse(response_text)
            
            if not validation_results:
                raise ValueError("Failed to parse JSON response")
            print(f"🔗 Cross-reference validation completed")
            return validation_results
            
        except Exception as e:
            print(f"⚠️ Cross-reference validation failed: {e}")
            return {
                "consistency_analysis": {"status": "failed"},
                "completeness_score": 0.5,
                "source_reliability": {},
                "identified_conflicts": [],
                "synthesis_recommendations": {}
            }
    
    def _synthesize_capabilities(self, validated_info: Dict, platform_name: str) -> Dict[str, Any]:
        """
        Synthesize comprehensive capability map from validated information
        """
        try:
            synthesis_prompt = f"""
            Synthesize a comprehensive capability map for {platform_name} based on validated research:
            
            Validated Information:
            {json.dumps(validated_info, indent=2)[:2000]}...
            
            Create a comprehensive capability map with:
            
            1. **Core Operations**: Essential API operations (messaging, data retrieval, etc.)
            2. **Advanced Features**: Complex workflows, integrations, automations
            3. **Administrative Functions**: User management, settings, permissions
            4. **Developer Tools**: Webhooks, real-time APIs, debugging tools
            5. **Integration Patterns**: OAuth, webhooks, bulk operations
            
            For each capability category, include:
            - Specific API endpoints/methods
            - Required parameters and authentication
            - Use case scenarios
            - Implementation complexity (simple/medium/complex)
            - Business value (high/medium/low)
            
            Return as structured JSON capability map.
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=6000,
                messages=[{"role": "user", "content": synthesis_prompt}]
            )
            
            response_text = response.content[0].text.strip()
            capability_map = self._robust_json_parse(response_text)
            
            if not capability_map:
                raise ValueError("Failed to parse JSON response")
            print(f"🧠 Capability synthesis completed")
            return capability_map
            
        except Exception as e:
            print(f"⚠️ Capability synthesis failed: {e}")
            return {
                "core_operations": {},
                "advanced_features": {},
                "administrative_functions": {},
                "developer_tools": {},
                "integration_patterns": {}
            }
    
    def _prioritize_operations(self, capability_map: Dict, platform_name: str) -> Dict[str, Any]:
        """
        Apply priority-based operation selection (HIGH/MEDIUM/LOW like Claude web)
        """
        try:
            priority_prompt = f"""
            Analyze the capability map for {platform_name} and apply intelligent prioritization:
            
            Capability Map:
            {json.dumps(capability_map, indent=2)[:3000]}...
            
            Apply priority matrix based on:
            
            **HIGH Priority (Essential - Must Include):**
            - Core functionality users expect immediately
            - Most common use cases (80% of users need this)
            - Foundation for other operations
            - Simple to implement and understand
            
            **MEDIUM Priority (Important - Should Include):**
            - Common workflows and integrations
            - Enhances user experience significantly  
            - Moderate implementation complexity
            - Valuable for power users
            
            **LOW Priority (Nice-to-Have - Could Include):**
            - Advanced or specialized features
            - Complex implementation requirements
            - Edge cases or administrative functions
            - Can be added later for extensibility
            
            Return prioritized operations with reasoning:
            {{
                "high_priority": [
                    {{
                        "operation": "send_message",
                        "endpoint": "/api/chat.postMessage",
                        "reason": "Core functionality - essential for basic platform use",
                        "implementation_complexity": "simple",
                        "business_value": "high"
                    }}
                ],
                "medium_priority": [...],
                "low_priority": [...],
                "selection_reasoning": {{
                    "methodology": "...",
                    "selection_criteria": [...],
                    "extensibility_plan": "..."
                }}
            }}
            """
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=8000,
                messages=[{"role": "user", "content": priority_prompt}]
            )
            
            response_text = response.content[0].text.strip()
            prioritized_ops = self._robust_json_parse(response_text)
            
            if not prioritized_ops:
                raise ValueError("Failed to parse JSON response")
            
            # Count operations by priority
            high_count = len(prioritized_ops.get('high_priority', []))
            medium_count = len(prioritized_ops.get('medium_priority', []))
            low_count = len(prioritized_ops.get('low_priority', []))
            
            print(f"🎯 Operation prioritization completed:")
            print(f"   HIGH: {high_count} operations")
            print(f"   MEDIUM: {medium_count} operations") 
            print(f"   LOW: {low_count} operations")
            
            return prioritized_ops
            
        except Exception as e:
            print(f"⚠️ Operation prioritization failed: {e}")
            return {
                "high_priority": [],
                "medium_priority": [],
                "low_priority": [],
                "selection_reasoning": {
                    "methodology": "fallback - prioritization failed",
                    "selection_criteria": [],
                    "extensibility_plan": "manual selection required"
                }
            }


# Test function
def test_research_engine():
    """Test the multi-source research engine"""
    engine = MultiSourceResearchEngine()
    
    if not engine.is_available():
        print("❌ Claude API not available")
        return
    
    print("🔬 Testing Multi-Source Research Engine")
    
    # Test comprehensive research
    research_result = engine.comprehensive_platform_research('Slack')
    
    if research_result['success']:
        print(f"✅ Research completed successfully")
        print(f"📊 Research phases: {research_result['research_phases']}")
        print(f"📚 Documentation sources: {len(research_result['documentation_sources'])}")
        
        prioritized = research_result['prioritized_operations']
        if 'high_priority' in prioritized:
            print(f"🎯 High priority operations: {len(prioritized['high_priority'])}")
            for op in prioritized['high_priority'][:3]:
                print(f"   - {op.get('operation', 'unknown')}: {op.get('reason', 'no reason')}")
    else:
        print(f"❌ Research failed: {research_result['error']}")


if __name__ == "__main__":
    test_research_engine()