"""
Documentation Format Detector
=============================
Intelligently detects and classifies API documentation formats for optimal parsing.
"""

import re
import requests
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from bs4 import BeautifulSoup
import json


class DocumentationType(Enum):
    """Types of API documentation formats"""
    OPENAPI_SPEC = "openapi_spec"           # OpenAPI/Swagger JSON/YAML
    SWAGGER_UI = "swagger_ui"               # Swagger UI interface
    INTERACTIVE_DOCS = "interactive_docs"   # Custom interactive documentation (like Slack)
    STATIC_HTML = "static_html"             # Traditional HTML reference docs
    MARKDOWN_DOCS = "markdown_docs"         # Markdown-based docs (like GitHub)
    GITBOOK_STYLE = "gitbook_style"         # GitBook or similar platforms
    POSTMAN_COLLECTION = "postman_collection"  # Postman collection
    GRAPHQL_DOCS = "graphql_docs"           # GraphQL documentation
    CUSTOM_FRAMEWORK = "custom_framework"    # Custom documentation framework
    UNKNOWN = "unknown"                     # Cannot determine format


@dataclass
class DocumentationFormat:
    """Complete documentation format analysis"""
    format_type: DocumentationType
    confidence: float  # 0.0 to 1.0
    characteristics: Dict[str, Any]
    extraction_strategy: str
    additional_sources: List[str]  # URLs to other relevant docs
    metadata: Dict[str, Any]


class DocumentationFormatDetector:
    """
    Analyzes API documentation to determine the best extraction approach
    """
    
    def __init__(self):
        self.format_patterns = {
            DocumentationType.OPENAPI_SPEC: {
                "url_patterns": [r"swagger\.json", r"openapi\.json", r"api-docs", r"swagger\.yaml"],
                "content_indicators": ["openapi", "swagger", "info", "paths", "definitions"],
                "headers": ["application/json", "application/x-yaml"],
                "confidence_boost": 0.9
            },
            
            DocumentationType.SWAGGER_UI: {
                "url_patterns": [r"swagger-ui", r"/docs", r"/documentation"],
                "content_indicators": ["swagger-ui", "api-docs", "swagger-ui-bundle"],
                "html_elements": ["div[id*='swagger']", ".swagger-ui"],
                "confidence_boost": 0.8
            },
            
            DocumentationType.INTERACTIVE_DOCS: {
                "url_patterns": [r"api\.", r"developers\.", r"docs\."],
                "content_indicators": ["api", "endpoints", "methods", "parameters"],
                "html_elements": [".api-method", ".endpoint", ".method-list", "nav"],
                "javascript_indicators": ["react", "vue", "angular"],
                "confidence_boost": 0.7
            },
            
            DocumentationType.STATIC_HTML: {
                "content_indicators": ["api reference", "rest api", "documentation"],
                "html_elements": ["table", "dl", "ul.methods", ".api-doc"],
                "confidence_boost": 0.6
            },
            
            DocumentationType.MARKDOWN_DOCS: {
                "url_patterns": [r"github\.com", r"readme\.md", r"docs/.*\.md"],
                "content_indicators": ["```", "##", "###", "api", "endpoint"],
                "confidence_boost": 0.8
            },
            
            DocumentationType.GITBOOK_STYLE: {
                "content_indicators": ["gitbook", "summary", "article"],
                "html_elements": [".gitbook", ".book-summary", ".navigation"],
                "confidence_boost": 0.7
            },
            
            DocumentationType.POSTMAN_COLLECTION: {
                "url_patterns": [r"postman", r"\.postman_collection"],
                "content_indicators": ["postman", "collection", "request"],
                "headers": ["application/json"],
                "confidence_boost": 0.9
            },
            
            DocumentationType.GRAPHQL_DOCS: {
                "content_indicators": ["graphql", "query", "mutation", "schema"],
                "html_elements": [".graphiql", ".graphql"],
                "confidence_boost": 0.8
            }
        }
    
    def detect_format(self, documentation_url: str) -> DocumentationFormat:
        """
        Analyze a documentation URL to determine its format and extraction strategy
        """
        print(f"🔍 Analyzing documentation format for: {documentation_url}")
        
        try:
            # Fetch the documentation
            response = requests.get(documentation_url, timeout=15, headers={
                'User-Agent': 'Mozilla/5.0 (compatible; API-Discovery-Bot/1.0)'
            })
            response.raise_for_status()
            
            # Initial analysis
            url_analysis = self._analyze_url(documentation_url)
            header_analysis = self._analyze_headers(response.headers)
            content_analysis = self._analyze_content(response.text, response.headers.get('content-type', ''))
            
            # Combine analyses
            format_scores = {}
            for format_type in DocumentationType:
                score = self._calculate_format_score(
                    format_type, 
                    documentation_url, 
                    response.headers, 
                    response.text
                )
                format_scores[format_type] = score
            
            # Find best match
            best_format = max(format_scores.items(), key=lambda x: x[1])
            format_type, confidence = best_format
            
            # Extract characteristics and metadata
            characteristics = self._extract_characteristics(format_type, response.text, documentation_url)
            additional_sources = self._find_additional_sources(response.text, documentation_url)
            extraction_strategy = self._determine_extraction_strategy(format_type, characteristics)
            metadata = self._extract_metadata(response.text, response.headers)
            
            print(f"✅ Detected format: {format_type.value} (confidence: {confidence:.2f})")
            
            return DocumentationFormat(
                format_type=format_type,
                confidence=confidence,
                characteristics=characteristics,
                extraction_strategy=extraction_strategy,
                additional_sources=additional_sources,
                metadata=metadata
            )
            
        except Exception as e:
            print(f"⚠️ Format detection failed: {e}")
            return DocumentationFormat(
                format_type=DocumentationType.UNKNOWN,
                confidence=0.0,
                characteristics={},
                extraction_strategy="fallback",
                additional_sources=[],
                metadata={"error": str(e)}
            )
    
    def _analyze_url(self, url: str) -> Dict[str, Any]:
        """Analyze URL patterns for format clues"""
        analysis = {
            "domain": self._extract_domain(url),
            "path_segments": url.split('/')[3:],  # Skip protocol and domain
            "file_extension": self._get_file_extension(url),
            "subdomain": self._extract_subdomain(url)
        }
        return analysis
    
    def _analyze_headers(self, headers: Dict[str, str]) -> Dict[str, Any]:
        """Analyze response headers for format clues"""
        return {
            "content_type": headers.get('content-type', ''),
            "server": headers.get('server', ''),
            "frameworks": self._detect_frameworks_from_headers(headers)
        }
    
    def _analyze_content(self, content: str, content_type: str) -> Dict[str, Any]:
        """Analyze content structure for format clues"""
        if 'json' in content_type.lower():
            return self._analyze_json_content(content)
        elif 'html' in content_type.lower():
            return self._analyze_html_content(content)
        else:
            return self._analyze_text_content(content)
    
    def _calculate_format_score(self, format_type: DocumentationType, url: str, 
                               headers: Dict[str, str], content: str) -> float:
        """Calculate confidence score for a specific format"""
        if format_type not in self.format_patterns:
            return 0.0
        
        pattern = self.format_patterns[format_type]
        score = 0.0
        max_possible = 0.0
        
        # URL pattern matching
        if 'url_patterns' in pattern:
            max_possible += 0.3
            for url_pattern in pattern['url_patterns']:
                if re.search(url_pattern, url, re.IGNORECASE):
                    score += 0.3
                    break
        
        # Content indicator matching
        if 'content_indicators' in pattern:
            max_possible += 0.4
            content_lower = content.lower()
            indicator_matches = sum(1 for indicator in pattern['content_indicators'] 
                                  if indicator in content_lower)
            score += (indicator_matches / len(pattern['content_indicators'])) * 0.4
        
        # HTML element matching
        if 'html_elements' in pattern and 'html' in headers.get('content-type', '').lower():
            max_possible += 0.2
            try:
                soup = BeautifulSoup(content, 'html.parser')
                element_matches = sum(1 for selector in pattern['html_elements'] 
                                    if soup.select(selector))
                if element_matches > 0:
                    score += 0.2
            except:
                pass
        
        # Header matching
        if 'headers' in pattern:
            max_possible += 0.1
            content_type = headers.get('content-type', '').lower()
            for header_pattern in pattern['headers']:
                if header_pattern in content_type:
                    score += 0.1
                    break
        
        # Apply confidence boost
        if score > 0 and 'confidence_boost' in pattern:
            score *= pattern['confidence_boost']
        
        # Normalize score
        if max_possible > 0:
            score = min(1.0, score / max_possible)
        
        return score
    
    def _extract_characteristics(self, format_type: DocumentationType, 
                                content: str, url: str) -> Dict[str, Any]:
        """Extract format-specific characteristics"""
        characteristics = {
            "has_navigation": False,
            "has_code_examples": False,
            "has_interactive_elements": False,
            "estimated_endpoints": 0,
            "has_authentication_docs": False,
            "has_rate_limiting_info": False
        }
        
        if format_type == DocumentationType.INTERACTIVE_DOCS:
            characteristics.update(self._analyze_interactive_docs(content))
        elif format_type == DocumentationType.STATIC_HTML:
            characteristics.update(self._analyze_static_html(content))
        elif format_type == DocumentationType.OPENAPI_SPEC:
            characteristics.update(self._analyze_openapi_spec(content))
        
        return characteristics
    
    def _find_additional_sources(self, content: str, base_url: str) -> List[str]:
        """Find additional documentation sources - ONLY relevant API documentation"""
        additional_sources = []
        
        # Common API spec locations
        common_specs = [
            "/swagger.json", "/openapi.json", "/api-docs",
            "/swagger.yaml", "/openapi.yaml", "/api.json"
        ]
        
        base_domain = re.match(r'https?://[^/]+', base_url).group()
        for spec_path in common_specs:
            additional_sources.append(base_domain + spec_path)
        
        # Parse HTML for additional API documentation links ONLY
        try:
            soup = BeautifulSoup(content, 'html.parser')
            links = soup.find_all('a', href=True)
            
            for link in links:
                href = link['href']
                # Only include links that are clearly API documentation
                # Must be on same domain and contain specific API doc patterns
                if href.startswith('/'):
                    # Check if it's an API documentation path
                    if any(pattern in href.lower() for pattern in [
                        '/api/', '/docs/api', '/reference', '/methods/', 
                        '/endpoints', '/swagger', '/openapi'
                    ]):
                        full_url = base_domain + href
                        additional_sources.append(full_url)
                elif href.startswith(base_domain):
                    # Only include same-domain API documentation
                    if any(pattern in href.lower() for pattern in [
                        '/api/', '/docs/api', '/reference', '/methods/',
                        '/endpoints', '/swagger', '/openapi'
                    ]):
                        additional_sources.append(href)
                # Skip external domains, social media, community sites etc.
        except:
            pass
        
        # Filter out non-API URLs
        filtered_sources = []
        for source in set(additional_sources):
            # Skip social media and community sites
            if any(domain in source.lower() for domain in [
                'twitter.com', 'facebook.com', 'linkedin.com', 'youtube.com',
                'community.', 'forum.', 'blog.', 'status.'
            ]):
                continue
            filtered_sources.append(source)
        
        return filtered_sources[:3]  # Limit to top 3 most relevant sources
    
    def _determine_extraction_strategy(self, format_type: DocumentationType, 
                                     characteristics: Dict[str, Any]) -> str:
        """Determine the best extraction strategy for this format"""
        strategies = {
            DocumentationType.OPENAPI_SPEC: "openapi_parser",
            DocumentationType.SWAGGER_UI: "swagger_ui_parser",
            DocumentationType.INTERACTIVE_DOCS: "interactive_html_parser",
            DocumentationType.STATIC_HTML: "static_html_parser",
            DocumentationType.MARKDOWN_DOCS: "markdown_parser",
            DocumentationType.GITBOOK_STYLE: "gitbook_parser",
            DocumentationType.POSTMAN_COLLECTION: "postman_parser",
            DocumentationType.GRAPHQL_DOCS: "graphql_parser",
            DocumentationType.CUSTOM_FRAMEWORK: "pattern_matcher",
            DocumentationType.UNKNOWN: "fallback_parser"
        }
        
        return strategies.get(format_type, "fallback_parser")
    
    def _extract_metadata(self, content: str, headers: Dict[str, str]) -> Dict[str, Any]:
        """Extract useful metadata from the documentation"""
        metadata = {
            "content_length": len(content),
            "content_type": headers.get('content-type', ''),
            "server_info": headers.get('server', ''),
            "last_modified": headers.get('last-modified', ''),
            "has_sitemap": False,
            "estimated_api_maturity": "unknown"
        }
        
        # Check for sitemap
        if 'sitemap' in content.lower():
            metadata["has_sitemap"] = True
        
        # Estimate API maturity
        maturity_indicators = {
            "versioning": ["v1", "v2", "version", "api/1.0"],
            "comprehensive": ["authentication", "rate limit", "error codes", "examples"],
            "interactive": ["try it", "test", "playground", "console"]
        }
        
        maturity_score = 0
        content_lower = content.lower()
        
        for category, indicators in maturity_indicators.items():
            if any(indicator in content_lower for indicator in indicators):
                maturity_score += 1
        
        if maturity_score >= 3:
            metadata["estimated_api_maturity"] = "high"
        elif maturity_score >= 2:
            metadata["estimated_api_maturity"] = "medium"
        else:
            metadata["estimated_api_maturity"] = "low"
        
        return metadata
    
    # Helper methods for analysis
    def _analyze_interactive_docs(self, content: str) -> Dict[str, Any]:
        """Analyze interactive documentation characteristics"""
        return {
            "has_navigation": bool(re.search(r'<nav|navigation|menu', content, re.IGNORECASE)),
            "has_code_examples": bool(re.search(r'<code|<pre|```', content, re.IGNORECASE)),
            "has_interactive_elements": bool(re.search(r'onclick|onsubmit|javascript:', content, re.IGNORECASE)),
            "estimated_endpoints": len(re.findall(r'/api/|endpoint|method.*:', content, re.IGNORECASE))
        }
    
    def _analyze_static_html(self, content: str) -> Dict[str, Any]:
        """Analyze static HTML documentation characteristics"""
        return {
            "has_tables": bool(re.search(r'<table', content, re.IGNORECASE)),
            "has_lists": bool(re.search(r'<ul|<ol|<li', content, re.IGNORECASE)),
            "has_code_examples": bool(re.search(r'<code|<pre', content, re.IGNORECASE)),
            "estimated_endpoints": len(re.findall(r'GET|POST|PUT|DELETE|PATCH', content, re.IGNORECASE))
        }
    
    def _analyze_openapi_spec(self, content: str) -> Dict[str, Any]:
        """Analyze OpenAPI specification characteristics"""
        try:
            spec = json.loads(content)
            return {
                "openapi_version": spec.get('openapi', spec.get('swagger', 'unknown')),
                "has_paths": 'paths' in spec,
                "endpoint_count": len(spec.get('paths', {})),
                "has_components": 'components' in spec or 'definitions' in spec,
                "has_security": 'security' in spec or 'securityDefinitions' in spec
            }
        except:
            return {}
    
    def _extract_domain(self, url: str) -> str:
        """Extract domain from URL"""
        match = re.search(r'https?://([^/]+)', url)
        return match.group(1) if match else ''
    
    def _extract_subdomain(self, url: str) -> str:
        """Extract subdomain from URL"""
        domain = self._extract_domain(url)
        parts = domain.split('.')
        return parts[0] if len(parts) > 2 else ''
    
    def _get_file_extension(self, url: str) -> str:
        """Get file extension from URL"""
        match = re.search(r'\.([a-zA-Z0-9]+)(?:\?|$)', url)
        return match.group(1).lower() if match else ''
    
    def _detect_frameworks_from_headers(self, headers: Dict[str, str]) -> List[str]:
        """Detect web frameworks from headers"""
        frameworks = []
        
        framework_indicators = {
            'express': 'Express',
            'nginx': 'Nginx',
            'apache': 'Apache',
            'cloudflare': 'Cloudflare',
            'fastapi': 'FastAPI',
            'flask': 'Flask',
            'django': 'Django'
        }
        
        server_header = headers.get('server', '').lower()
        for indicator, framework in framework_indicators.items():
            if indicator in server_header:
                frameworks.append(framework)
        
        return frameworks
    
    def _analyze_json_content(self, content: str) -> Dict[str, Any]:
        """Analyze JSON content structure"""
        try:
            data = json.loads(content)
            return {
                "is_openapi": any(key in data for key in ['openapi', 'swagger', 'paths']),
                "is_postman": 'collection' in data,
                "has_endpoints": 'paths' in data,
                "structure_depth": self._calculate_json_depth(data)
            }
        except:
            return {"is_valid_json": False}
    
    def _analyze_html_content(self, content: str) -> Dict[str, Any]:
        """Analyze HTML content structure"""
        try:
            soup = BeautifulSoup(content, 'html.parser')
            return {
                "has_navigation": bool(soup.find('nav') or soup.find(class_=re.compile('nav|menu'))),
                "has_code_blocks": bool(soup.find('pre') or soup.find('code')),
                "has_forms": bool(soup.find('form')),
                "script_count": len(soup.find_all('script')),
                "link_count": len(soup.find_all('a')),
                "is_spa": bool(soup.find('script', src=re.compile('react|vue|angular')))
            }
        except:
            return {"is_valid_html": False}
    
    def _analyze_text_content(self, content: str) -> Dict[str, Any]:
        """Analyze plain text content"""
        return {
            "line_count": len(content.split('\n')),
            "has_markdown": bool(re.search(r'#+|```|\*\*|\[.*\]\(.*\)', content)),
            "has_api_keywords": bool(re.search(r'api|endpoint|request|response', content, re.IGNORECASE)),
            "estimated_code_blocks": len(re.findall(r'```', content))
        }
    
    def _calculate_json_depth(self, obj: Any, depth: int = 0) -> int:
        """Calculate maximum depth of JSON structure"""
        if isinstance(obj, dict):
            return max([self._calculate_json_depth(v, depth + 1) for v in obj.values()], default=depth)
        elif isinstance(obj, list):
            return max([self._calculate_json_depth(item, depth + 1) for item in obj], default=depth)
        else:
            return depth


# Test function
def test_format_detector():
    """Test the documentation format detector"""
    detector = DocumentationFormatDetector()
    
    test_urls = [
        "https://api.slack.com/",
        "https://docs.github.com/en/rest",
        "https://developer.notion.com/",
        "https://stripe.com/docs/api"
    ]
    
    print("🧪 Testing Documentation Format Detector")
    print("=" * 50)
    
    for url in test_urls:
        try:
            format_info = detector.detect_format(url)
            print(f"\n📄 URL: {url}")
            print(f"   Format: {format_info.format_type.value}")
            print(f"   Confidence: {format_info.confidence:.2f}")
            print(f"   Strategy: {format_info.extraction_strategy}")
            print(f"   Additional Sources: {len(format_info.additional_sources)}")
            
        except Exception as e:
            print(f"❌ Failed to analyze {url}: {e}")


if __name__ == "__main__":
    test_format_detector()