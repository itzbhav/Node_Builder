#!/usr/bin/env python3
"""
COMPONENT 5: ENDPOINT VALIDATION SYSTEM (HIGH IMPORTANCE)
Ensure discovered endpoints are accurate and complete
"""

import asyncio
import aiohttp
import json
import re
from typing import Dict, List, Any, Optional
from urllib.parse import urljoin, urlparse
import requests
from datetime import datetime

class EndpointValidationSystem:
    """COMPONENT 5: ENDPOINT VALIDATION SYSTEM - Ensure discovered endpoints are accurate and complete"""
    
    def __init__(self):
        self.session = None  # Initialize session lazily
        self.github_api_url = "https://api.github.com"
        self.validation_cache = {}
        self.max_concurrent_validations = 10
        self.semaphore = asyncio.Semaphore(self.max_concurrent_validations)
        
    async def _get_session(self):
        """Get or create aiohttp session"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
        
    async def validate_endpoints(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> List[Dict[str, Any]]:
        """Validate discovered endpoints for accuracy and completeness"""
        try:
            print(f"✅ Starting endpoint validation for {len(endpoints)} endpoints...")
            start_time = datetime.now()
            
            # STEP 1: CROSS-REFERENCE VALIDATION
            print(f"🔍 Step 1: Cross-reference validation")
            cross_reference_results = await self._cross_reference_validation(endpoints, platform_name)
            print(f"✅ Cross-reference validation completed")
            
            # STEP 2: PATTERN CONSISTENCY CHECKING
            print(f"🎯 Step 2: Pattern consistency checking")
            pattern_results = self._pattern_consistency_checking(endpoints, platform_name)
            print(f"✅ Pattern consistency checking completed")
            
            # STEP 3: ACCESSIBILITY TESTING
            print(f"🌐 Step 3: Accessibility testing")
            accessibility_results = await self._accessibility_testing(endpoints)
            print(f"✅ Accessibility testing completed")
            
            # STEP 4: COMMUNITY VALIDATION
            print(f"👥 Step 4: Community validation")
            community_results = await self._community_validation(endpoints, platform_name)
            print(f"✅ Community validation completed")
            
            # STEP 5: CONFIDENCE SCORING
            print(f"📊 Step 5: Confidence scoring")
            validated_endpoints = self._apply_confidence_scoring(
                endpoints, 
                cross_reference_results, 
                pattern_results, 
                accessibility_results, 
                community_results
            )
            print(f"✅ Confidence scoring completed")
            
            total_time = (datetime.now() - start_time).total_seconds()
            print(f"🎯 Endpoint validation completed in {total_time:.1f} seconds")
            
            return validated_endpoints
            
        except Exception as e:
            print(f"❌ Endpoint validation error: {str(e)}")
            return endpoints
    
    async def _cross_reference_validation(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> Dict[str, Any]:
        """Cross-reference validation against GitHub repositories and SDKs"""
        results = {
            "github_matches": [],
            "sdk_matches": [],
            "documentation_matches": [],
            "validation_scores": {}
        }
        
        if not platform_name:
            return results
        
        try:
            # Search GitHub for platform-specific repositories
            github_results = await self._search_github_repositories(platform_name)
            results["github_matches"] = github_results
            
            # Check SDK documentation
            sdk_results = await self._check_sdk_documentation(platform_name)
            results["sdk_matches"] = sdk_results
            
            # Validate against known patterns
            for endpoint in endpoints:
                score = self._calculate_cross_reference_score(endpoint, github_results, sdk_results)
                results["validation_scores"][endpoint['path']] = score
            
        except Exception as e:
            print(f"Cross-reference validation failed: {str(e)}")
        
        return results
    
    async def _search_github_repositories(self, platform_name: str) -> List[Dict[str, Any]]:
        """Search GitHub for platform-specific repositories"""
        try:
            search_terms = [
                f"{platform_name} api",
                f"{platform_name} sdk",
                f"{platform_name} client",
                f"{platform_name} integration"
            ]
            
            repositories = []
            session = await self._get_session()
            
            for term in search_terms:
                try:
                    async with session.get(
                        f"{self.github_api_url}/search/repositories",
                        params={"q": term, "sort": "stars", "order": "desc"},
                        headers={"Accept": "application/vnd.github.v3+json"}
                    ) as response:
                        if response.status == 200:
                            data = await response.json()
                            repositories.extend(data.get("items", [])[:5])
                except Exception as e:
                    print(f"GitHub search failed for {term}: {str(e)}")
            
            return repositories[:10]  # Limit to top 10
            
        except Exception as e:
            print(f"GitHub repository search failed: {str(e)}")
            return []
    
    async def _check_sdk_documentation(self, platform_name: str) -> List[Dict[str, Any]]:
        """Check SDK documentation for endpoint validation"""
        sdk_urls = self._get_sdk_urls(platform_name)
        sdk_results = []
        session = await self._get_session()
        
        for url in sdk_urls:
            try:
                async with session.get(url) as response:
                    if response.status == 200:
                        content = await response.text()
                        sdk_results.append({
                            "url": url,
                            "content_length": len(content),
                            "has_api_content": "api" in content.lower()
                        })
            except Exception as e:
                print(f"SDK documentation check failed for {url}: {str(e)}")
        
        return sdk_results
    
    def _get_sdk_urls(self, platform_name: str) -> List[str]:
        """Get SDK documentation URLs for platform"""
        platform_lower = platform_name.lower()
        
        if "slack" in platform_lower:
            return [
                "https://api.slack.com/web",
                "https://slack.dev/python-slack-sdk/",
                "https://github.com/slackapi/python-slack-sdk"
            ]
        elif "github" in platform_lower:
            return [
                "https://docs.github.com/en/rest",
                "https://github.com/octokit/octokit.js",
                "https://github.com/octokit/rest.js"
            ]
        elif "gmail" in platform_lower:
            return [
                "https://developers.google.com/gmail/api",
                "https://github.com/googleapis/google-api-python-client"
            ]
        elif "notion" in platform_lower:
            return [
                "https://developers.notion.com/reference",
                "https://github.com/ramnes/notion-sdk-py"
            ]
        else:
            return []
    
    def _calculate_cross_reference_score(self, endpoint: Dict[str, Any], github_results: List[Dict], sdk_results: List[Dict]) -> float:
        """Calculate cross-reference validation score"""
        score = 0.0
        
        # Check GitHub repositories
        for repo in github_results:
            if endpoint['path'] in repo.get('description', ''):
                score += 0.3
            if endpoint['method'] in repo.get('description', ''):
                score += 0.2
        
        # Check SDK documentation
        for sdk in sdk_results:
            if sdk.get('has_api_content', False):
                score += 0.2
        
        # Check endpoint patterns
        if self._is_valid_endpoint_pattern(endpoint['path']):
            score += 0.3
        
        return min(score, 1.0)
    
    def _pattern_consistency_checking(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> Dict[str, Any]:
        """Verify endpoints follow platform conventions"""
        results = {
            "consistent_patterns": [],
            "inconsistent_patterns": [],
            "platform_conventions": self._get_platform_conventions(platform_name),
            "pattern_scores": {}
        }
        
        for endpoint in endpoints:
            pattern_score = self._check_endpoint_pattern_consistency(endpoint, platform_name)
            results["pattern_scores"][endpoint['path']] = pattern_score
            
            if pattern_score >= 0.7:
                results["consistent_patterns"].append(endpoint['path'])
            else:
                results["inconsistent_patterns"].append(endpoint['path'])
        
        return results
    
    def _get_platform_conventions(self, platform_name: str = None) -> Dict[str, Any]:
        """Get platform-specific conventions"""
        if not platform_name:
            return {}
        
        platform_lower = platform_name.lower()
        
        if "slack" in platform_lower:
            return {
                "base_url": "https://api.slack.com",
                "path_prefix": "/api/",
                "methods": ["GET", "POST"],
                "auth_required": True,
                "rate_limiting": True
            }
        elif "github" in platform_lower:
            return {
                "base_url": "https://api.github.com",
                "path_prefix": "/",
                "methods": ["GET", "POST", "PUT", "DELETE", "PATCH"],
                "auth_required": True,
                "rate_limiting": True
            }
        elif "gmail" in platform_lower:
            return {
                "base_url": "https://gmail.googleapis.com",
                "path_prefix": "/gmail/v1/",
                "methods": ["GET", "POST", "PUT", "DELETE"],
                "auth_required": True,
                "rate_limiting": True
            }
        else:
            return {
                "base_url": f"https://api.{platform_name.lower()}.com",
                "path_prefix": "/api/",
                "methods": ["GET", "POST", "PUT", "DELETE"],
                "auth_required": True,
                "rate_limiting": True
            }
    
    def _check_endpoint_pattern_consistency(self, endpoint: Dict[str, Any], platform_name: str = None) -> float:
        """Check if endpoint follows platform conventions"""
        conventions = self._get_platform_conventions(platform_name)
        score = 0.0
        
        # Check method consistency
        if endpoint['method'] in conventions.get('methods', []):
            score += 0.3
        
        # Check path prefix consistency
        if conventions.get('path_prefix') and endpoint['path'].startswith(conventions['path_prefix']):
            score += 0.3
        
        # Check URL structure
        if self._is_valid_url_structure(endpoint['path']):
            score += 0.2
        
        # Check parameter patterns
        if self._has_valid_parameter_patterns(endpoint['path']):
            score += 0.2
        
        return score
    
    def _is_valid_endpoint_pattern(self, path: str) -> bool:
        """Check if endpoint follows valid patterns"""
        valid_patterns = [
            r'^/api/[a-zA-Z0-9_/-]+$',
            r'^/v\d+/[a-zA-Z0-9_/-]+$',
            r'^/rest/[a-zA-Z0-9_/-]+$',
            r'^/[a-zA-Z0-9_/-]+$'
        ]
        
        for pattern in valid_patterns:
            if re.match(pattern, path):
                return True
        
        return False
    
    def _is_valid_url_structure(self, path: str) -> bool:
        """Check if URL structure is valid"""
        # Must start with /
        if not path.startswith('/'):
            return False
        
        # Must not contain invalid characters
        invalid_chars = ['<', '>', '"', "'", '&', '|', ';']
        if any(char in path for char in invalid_chars):
            return False
        
        # Must not be too long
        if len(path) > 200:
            return False
        
        return True
    
    def _has_valid_parameter_patterns(self, path: str) -> bool:
        """Check if path has valid parameter patterns"""
        # Check for valid path parameters
        param_pattern = r'\{[a-zA-Z0-9_]+\}'
        params = re.findall(param_pattern, path)
        
        for param in params:
            # Parameter must be properly formatted
            if not re.match(r'^\{[a-zA-Z0-9_]+\}$', param):
                return False
        
        return True
    
    async def _accessibility_testing(self, endpoints: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Attempt basic HTTP calls where possible"""
        results = {
            "accessible_endpoints": [],
            "inaccessible_endpoints": [],
            "test_results": {}
        }
        
        # Test first 5 endpoints for speed
        test_endpoints = endpoints[:5]
        session = await self._get_session()
        
        async with self.semaphore:
            tasks = [self._test_endpoint_accessibility(endpoint, session) for endpoint in test_endpoints]
            test_results = await asyncio.gather(*tasks, return_exceptions=True)
            
            for i, result in enumerate(test_results):
                endpoint = test_endpoints[i]
                if isinstance(result, dict) and result.get('accessible', False):
                    results["accessible_endpoints"].append(endpoint['path'])
                    results["test_results"][endpoint['path']] = result
                else:
                    results["inaccessible_endpoints"].append(endpoint['path'])
                    results["test_results"][endpoint['path']] = {
                        "accessible": False,
                        "error": str(result) if isinstance(result, Exception) else "Unknown error"
                    }
        
        return results
    
    async def _test_endpoint_accessibility(self, endpoint: Dict[str, Any], session) -> Dict[str, Any]:
        """Test if endpoint is accessible"""
        try:
            # Construct test URL
            base_url = endpoint.get('url', 'https://api.example.com')
            full_url = f"{base_url}{endpoint['path']}"
            
            # Make HEAD request to test accessibility
            async with session.head(full_url, timeout=5) as response:
                return {
                    "accessible": response.status < 500,
                    "status_code": response.status,
                    "url": full_url,
                    "method": endpoint['method']
                }
                
        except Exception as e:
            return {
                "accessible": False,
                "error": str(e),
                "url": full_url if 'full_url' in locals() else "unknown",
                "method": endpoint['method']
            }
    
    async def _community_validation(self, endpoints: List[Dict[str, Any]], platform_name: str = None) -> Dict[str, Any]:
        """Compare against known integration patterns"""
        results = {
            "community_patterns": [],
            "integration_examples": [],
            "validation_scores": {}
        }
        
        if not platform_name:
            return results
        
        try:
            # Get community patterns for platform
            community_patterns = self._get_community_patterns(platform_name)
            results["community_patterns"] = community_patterns
            
            # Check endpoints against community patterns
            for endpoint in endpoints:
                score = self._calculate_community_score(endpoint, community_patterns)
                results["validation_scores"][endpoint['path']] = score
            
        except Exception as e:
            print(f"Community validation failed: {str(e)}")
        
        return results
    
    def _get_community_patterns(self, platform_name: str) -> List[Dict[str, Any]]:
        """Get known community integration patterns"""
        platform_lower = platform_name.lower()
        
        if "slack" in platform_lower:
            return [
                {"path": "/api/chat.postMessage", "method": "POST", "description": "Send message"},
                {"path": "/api/conversations.list", "method": "GET", "description": "List channels"},
                {"path": "/api/users.list", "method": "GET", "description": "List users"}
            ]
        elif "github" in platform_lower:
            return [
                {"path": "/repos/{owner}/{repo}/issues", "method": "GET", "description": "List issues"},
                {"path": "/repos/{owner}/{repo}/pulls", "method": "GET", "description": "List pull requests"},
                {"path": "/user", "method": "GET", "description": "Get user info"}
            ]
        elif "gmail" in platform_lower:
            return [
                {"path": "/gmail/v1/users/{userId}/messages", "method": "GET", "description": "List messages"},
                {"path": "/gmail/v1/users/{userId}/messages/send", "method": "POST", "description": "Send message"}
            ]
        else:
            return []
    
    def _calculate_community_score(self, endpoint: Dict[str, Any], community_patterns: List[Dict[str, Any]]) -> float:
        """Calculate community validation score"""
        score = 0.0
        
        for pattern in community_patterns:
            # Check path similarity
            if self._paths_are_similar(endpoint['path'], pattern['path']):
                score += 0.4
            
            # Check method match
            if endpoint['method'] == pattern['method']:
                score += 0.3
            
            # Check description similarity
            if self._descriptions_are_similar(endpoint.get('description', ''), pattern['description']):
                score += 0.3
        
        return min(score, 1.0)
    
    def _paths_are_similar(self, path1: str, path2: str) -> bool:
        """Check if two paths are similar"""
        # Normalize paths
        p1 = path1.lower().replace('{', '').replace('}', '')
        p2 = path2.lower().replace('{', '').replace('}', '')
        
        # Check if one contains the other
        return p1 in p2 or p2 in p1
    
    def _descriptions_are_similar(self, desc1: str, desc2: str) -> bool:
        """Check if descriptions are similar"""
        words1 = set(desc1.lower().split())
        words2 = set(desc2.lower().split())
        
        # Calculate similarity
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        if len(union) == 0:
            return False
        
        return len(intersection) / len(union) > 0.3
    
    def _apply_confidence_scoring(self, endpoints: List[Dict[str, Any]], cross_reference_results: Dict, pattern_results: Dict, accessibility_results: Dict, community_results: Dict) -> List[Dict[str, Any]]:
        """Apply confidence scoring to endpoints"""
        validated_endpoints = []
        
        for endpoint in endpoints:
            # Calculate overall confidence score
            cross_ref_score = cross_reference_results.get('validation_scores', {}).get(endpoint['path'], 0.0)
            pattern_score = pattern_results.get('pattern_scores', {}).get(endpoint['path'], 0.0)
            community_score = community_results.get('validation_scores', {}).get(endpoint['path'], 0.0)
            
            # Accessibility score
            accessibility_score = 0.0
            if endpoint['path'] in accessibility_results.get('accessible_endpoints', []):
                accessibility_score = 1.0
            
            # Calculate weighted average
            confidence_score = (
                cross_ref_score * 0.3 +
                pattern_score * 0.3 +
                community_score * 0.2 +
                accessibility_score * 0.2
            )
            
            # Add confidence score to endpoint
            validated_endpoint = endpoint.copy()
            validated_endpoint['confidence_score'] = confidence_score
            validated_endpoint['validation_details'] = {
                'cross_reference_score': cross_ref_score,
                'pattern_score': pattern_score,
                'community_score': community_score,
                'accessibility_score': accessibility_score
            }
            
            # Mark as valid if confidence is high enough
            validated_endpoint['valid'] = confidence_score >= 0.5
            
            validated_endpoints.append(validated_endpoint)
        
        return validated_endpoints
    
    async def close(self):
        """Close the session"""
        if self.session:
            await self.session.close() 