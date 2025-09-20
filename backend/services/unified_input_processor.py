#!/usr/bin/env python3
"""
COMPONENT 1: UNIFIED INPUT PROCESSOR
Single entry point that routes to appropriate processing pipeline
"""

import re
import asyncio
from typing import Dict, List, Any, Optional, Tuple
from urllib.parse import urlparse
import requests
from datetime import datetime
import hashlib
import aiohttp
from services.capability_transformer import CapabilityTransformer

class UnifiedInputProcessor:
    """COMPONENT 1: UNIFIED INPUT PROCESSOR - Single entry point for all processing"""
    
    def __init__(self):
        self.request_cache = {}
        self.processing_queue = asyncio.Queue()
        self.max_concurrent_requests = 10
        self.semaphore = asyncio.Semaphore(self.max_concurrent_requests)
        
    async def process_request(self, platform_name: str = None, documentation_url: str = None) -> Dict[str, Any]:
        """Main entry point for all processing requests"""
        start_time = datetime.now()
        
        try:
            # STEP 1: INPUT VALIDATION AND SANITIZATION
            print(f"🔍 Step 1: Input validation and sanitization")
            validated_input = await self._validate_and_sanitize_input(platform_name, documentation_url)
            
            if not validated_input['valid']:
                return {
                    "success": False,
                    "error": validated_input['error'],
                    "processing_path": "none"
                }
            
            # STEP 2: PROCESSING PATH DETERMINATION
            print(f"🎯 Step 2: Processing path determination")
            processing_path = self._determine_processing_path(validated_input)
            
            # STEP 3: REQUEST DEDUPLICATION
            print(f"🔄 Step 3: Request deduplication")
            cache_key = self._generate_cache_key(validated_input)
            if cache_key in self.request_cache:
                cached_result = self.request_cache[cache_key]
                if (datetime.now() - cached_result['timestamp']).seconds < 3600:  # 1 hour cache
                    print(f"✅ Returning cached result for {cache_key}")
                    return cached_result['result']
            
            # STEP 4: REQUEST QUEUING AND LOAD BALANCING
            print(f"⚡ Step 4: Request queuing and load balancing")
            async with self.semaphore:
                result = await self._route_to_processing_pipeline(validated_input, processing_path)
            
            # STEP 5: CACHE RESULT
            self.request_cache[cache_key] = {
                'result': result,
                'timestamp': datetime.now()
            }
            
            processing_time = (datetime.now() - start_time).total_seconds()
            result['processing_time'] = processing_time
            result['processing_path'] = processing_path
            
            print(f"✅ Unified processing completed in {processing_time:.1f} seconds")
            return result
            
        except Exception as e:
            print(f"❌ Unified processing error: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "processing_path": "error"
            }
    
    async def _validate_and_sanitize_input(self, platform_name: str = None, documentation_url: str = None) -> Dict[str, Any]:
        """Validate and sanitize input parameters"""
        result = {
            "valid": False,
            "platform_name": None,
            "documentation_url": None,
            "error": None
        }
        
        # Validate platform name
        if platform_name:
            sanitized_name = self._sanitize_platform_name(platform_name)
            if sanitized_name:
                result['platform_name'] = sanitized_name
                result['valid'] = True
            else:
                result['error'] = "Invalid platform name format"
                return result
        
        # Validate documentation URL
        if documentation_url:
            validated_url = await self._validate_documentation_url(documentation_url)
            if validated_url['valid']:
                result['documentation_url'] = validated_url['url']
                result['valid'] = True
            else:
                result['error'] = validated_url['error']
                return result
        
        # Must have at least one valid input
        if not result['platform_name'] and not result['documentation_url']:
            result['error'] = "Must provide either platform name or documentation URL"
            return result
        
        return result
    
    def _sanitize_platform_name(self, platform_name: str) -> Optional[str]:
        """Sanitize platform name"""
        if not platform_name or len(platform_name.strip()) == 0:
            return None
        
        # Remove special characters and normalize
        sanitized = re.sub(r'[^a-zA-Z0-9\s\-_]', '', platform_name.strip())
        sanitized = re.sub(r'\s+', ' ', sanitized).strip()
        
        if len(sanitized) < 2 or len(sanitized) > 50:
            return None
        
        return sanitized.lower()
    
    async def _validate_documentation_url(self, url: str) -> Dict[str, Any]:
        """Validate documentation URL accessibility and content type"""
        result = {
            "valid": False,
            "url": None,
            "error": None
        }
        
        try:
            # Parse URL
            parsed_url = urlparse(url)
            if not parsed_url.scheme or not parsed_url.netloc:
                result['error'] = "Invalid URL format"
                return result
            
            # Test URL accessibility
            async with asyncio.timeout(10):
                async with aiohttp.ClientSession() as session:
                    async with session.head(url) as response:
                        if response.status >= 400:
                            result['error'] = f"URL not accessible: {response.status}"
                            return result
                        
                        # Check content type
                        content_type = response.headers.get('content-type', '').lower()
                        if not any(doc_type in content_type for doc_type in ['text/html', 'application/json', 'text/plain']):
                            result['error'] = f"Unsupported content type: {content_type}"
                            return result
                        
                        result['valid'] = True
                        result['url'] = url
                        return result
                        
        except asyncio.TimeoutError:
            result['error'] = "URL validation timeout"
            return result
        except Exception as e:
            result['error'] = f"URL validation error: {str(e)}"
            return result
    
    def _determine_processing_path(self, validated_input: Dict[str, Any]) -> str:
        """Determine processing path based on available inputs"""
        if validated_input['documentation_url']:
            return "manual_url"
        elif validated_input['platform_name']:
            return "automatic_discovery"
        else:
            return "error"
    
    def _generate_cache_key(self, validated_input: Dict[str, Any]) -> str:
        """Generate cache key for request deduplication"""
        key_parts = []
        
        if validated_input['platform_name']:
            key_parts.append(f"platform:{validated_input['platform_name']}")
        
        if validated_input['documentation_url']:
            key_parts.append(f"url:{validated_input['documentation_url']}")
        
        key_string = "|".join(key_parts)
        return hashlib.md5(key_string.encode()).hexdigest()
    
    async def _route_to_processing_pipeline(self, validated_input: Dict[str, Any], processing_path: str) -> Dict[str, Any]:
        """Route request to appropriate processing pipeline"""
        if processing_path == "automatic_discovery":
            return await self._route_to_automatic_discovery(validated_input)
        elif processing_path == "manual_url":
            return await self._route_to_manual_processing(validated_input)
        else:
            return {
                "success": False,
                "error": "Invalid processing path",
                "processing_path": processing_path
            }
    
    async def _route_to_automatic_discovery(self, validated_input: Dict[str, Any]) -> Dict[str, Any]:
        """Route to automatic discovery pipeline using enhanced discovery"""
        from services.enhanced_endpoint_discovery import EnhancedEndpointDiscovery
        
        try:
            # Initialize enhanced discovery and capability transformer
            enhanced_discovery = EnhancedEndpointDiscovery()
            capability_transformer = CapabilityTransformer()
            
            # Step 1: Use enhanced discovery for comprehensive results
            platform_name = validated_input['platform_name']
            print(f"🚀 Starting enhanced discovery for {platform_name}")
            
            # Use enhanced discovery (works with platform names)
            endpoints = await enhanced_discovery.discover_endpoints(platform_name)
            
            if not endpoints:
                return {
                    "success": False,
                    "error": f"No endpoints discovered for {platform_name}. Please try a different platform or check the platform name.",
                    "processing_path": "automatic_discovery"
                }
            
            print(f"✅ Enhanced discovery found {len(endpoints)} endpoints")
            
            # Step 2: Transform endpoints into user-friendly capability cards
            print(f"🔄 Transforming endpoints into capability cards...")
            capabilities = capability_transformer.transform_endpoints_to_capabilities(endpoints, platform_name)
            
            # Remove duplicates
            unique_capabilities = self._deduplicate_capabilities(capabilities)
            
            # Validate capabilities
            validation = capability_transformer.validate_capabilities(unique_capabilities)
            
            print(f"✅ Transformed into {len(unique_capabilities)} capability cards")
            print(f"📊 Validation: {validation['valid_capabilities']}/{validation['total_capabilities']} valid")
            
            return {
                "success": True,
                "platform": platform_name,
                "capabilities": unique_capabilities,
                "total_capabilities": len(unique_capabilities),
                "discovery_method": "enhanced_discovery",
                "agent_builder_compatible": True,
                "capability_validation": validation
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Enhanced discovery failed: {str(e)}",
                "processing_path": "automatic_discovery"
            }
    
    def _classify_category(self, path: str) -> str:
        """Classify endpoint into category based on path"""
        path_lower = path.lower()
        
        if any(word in path_lower for word in ['user', 'users', 'member', 'members']):
            return 'user_management'
        elif any(word in path_lower for word in ['chat', 'message', 'conversation']):
            return 'communication'
        elif any(word in path_lower for word in ['file', 'upload', 'download']):
            return 'file_management'
        elif any(word in path_lower for word in ['webhook', 'hook']):
            return 'webhooks'
        elif any(word in path_lower for word in ['auth', 'token', 'login']):
            return 'authentication'
        else:
            return 'general'
    
    def _deduplicate_capabilities(self, capabilities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate capabilities"""
        seen = set()
        unique = []
        
        for capability in capabilities:
            key = f"{capability['method']}:{capability['endpoint']}"
            if key not in seen:
                seen.add(key)
                unique.append(capability)
        
        return unique
    
    async def _route_to_manual_processing(self, validated_input: Dict[str, Any]) -> Dict[str, Any]:
        """Route to manual URL processing pipeline"""
        from services.documentation_processor import DocumentationContentProcessor
        from services.strict_api_extractor import StrictAPIExtractor
        
        try:
            # Initialize services
            doc_processor = DocumentationContentProcessor()
            strict_extractor = StrictAPIExtractor()
            
            # Process documentation
            documentation_url = validated_input['documentation_url']
            content = await doc_processor.extract_content(documentation_url)
            
            if not content['success']:
                return {
                    "success": False,
                    "error": f"Documentation processing failed: {content['error']}",
                    "processing_path": "manual_url"
                }
            
            print(f"📄 Content extracted successfully: {len(content.get('processed_content', ''))} characters")
            
            # Extract endpoints using strict extractor
            try:
                endpoints = strict_extractor.extract_endpoints(content['processed_content'])
                print(f"✅ Strict extractor found {len(endpoints)} real API endpoints")
                
                # Convert to capabilities format
                capabilities = []
                for endpoint in endpoints:
                    capability = {
                        "id": f"capability_{endpoint['method']}_{endpoint['path'].replace('/', '_').replace('{', '').replace('}', '')}",
                        "name": f"{endpoint['method']} {endpoint['path']}",
                        "description": endpoint['description'],
                        "category": endpoint['category'],
                        "method": endpoint['method'],
                        "endpoint": endpoint['path'],
                        "parameters": [],
                        "valid": True
                    }
                    capabilities.append(capability)
                
                print(f"🤖 Strict extraction completed: {len(capabilities)} capabilities found")
            except Exception as e:
                print(f"❌ Strict extraction error: {str(e)}")
                return {
                    "success": False,
                    "error": f"Strict extraction failed: {str(e)}",
                    "processing_path": "manual_url"
                }
            
            return {
                "success": True,
                "platform": "unknown",
                "capabilities": capabilities,
                "total_capabilities": len(capabilities),
                "discovery_method": "manual_url",
                "agent_builder_compatible": True
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Manual processing failed: {str(e)}",
                "processing_path": "manual_url"
            }
    
    def get_processing_stats(self) -> Dict[str, Any]:
        """Get processing statistics"""
        return {
            "cache_size": len(self.request_cache),
            "queue_size": self.processing_queue.qsize(),
            "max_concurrent": self.max_concurrent_requests,
            "cache_hits": sum(1 for result in self.request_cache.values() 
                             if (datetime.now() - result['timestamp']).seconds < 3600)
        } 