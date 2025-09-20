"""
Endpoint Pattern Matcher
========================
Advanced pattern recognition system for finding API endpoints in various content formats.
"""

import re
from typing import Dict, List, Any, Optional, Tuple, Set, Pattern
from dataclasses import dataclass, field
from enum import Enum
import json


class PatternType(Enum):
    """Types of endpoint patterns"""
    REST_ENDPOINT = "rest_endpoint"
    CURL_COMMAND = "curl_command"
    HTTP_REQUEST = "http_request"
    URL_REFERENCE = "url_reference"
    CODE_COMMENT = "code_comment"
    DOCUMENTATION_LINK = "documentation_link"
    GRAPHQL_QUERY = "graphql_query"
    WEBSOCKET_ENDPOINT = "websocket_endpoint"


@dataclass
class PatternMatch:
    """A pattern match result"""
    pattern_type: PatternType
    method: str
    path: str
    full_match: str
    confidence: float
    context: str = ""
    parameters: List[str] = field(default_factory=list)
    headers: Dict[str, str] = field(default_factory=dict)
    body_example: Optional[str] = None
    start_pos: int = 0
    end_pos: int = 0


@dataclass 
class PatternRule:
    """A pattern matching rule"""
    name: str
    pattern: Pattern[str]
    pattern_type: PatternType
    method_extractor: Optional[Pattern[str]]
    path_extractor: Optional[Pattern[str]]
    base_confidence: float
    confidence_modifiers: Dict[str, float] = field(default_factory=dict)


class EndpointPatternMatcher:
    """
    Advanced pattern matching system for discovering API endpoints in various content formats
    """
    
    def __init__(self):
        self.http_methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD', 'CONNECT', 'TRACE']
        self.pattern_rules = self._initialize_pattern_rules()
        
        # Common API path indicators
        self.api_indicators = [
            'api', 'v1', 'v2', 'v3', 'rest', 'graphql', 'rpc',
            'service', 'resource', 'endpoint', 'method'
        ]
        
        # Parameter pattern indicators
        self.param_indicators = [
            r'\{[^}]+\}',  # {param}
            r':[a-zA-Z_][a-zA-Z0-9_]*',  # :param
            r'<[^>]+>',  # <param>
            r'\$[a-zA-Z_][a-zA-Z0-9_]*',  # $param
        ]
    
    def find_endpoints(self, content: str, content_type: str = "text") -> List[PatternMatch]:
        """
        Find all endpoint patterns in the given content
        """
        print(f"🔍 Searching for endpoint patterns in {content_type} content...")
        
        matches = []
        
        # Apply all pattern rules
        for rule in self.pattern_rules:
            rule_matches = self._apply_pattern_rule(rule, content)
            matches.extend(rule_matches)
            
        # Post-process matches
        enhanced_matches = self._enhance_matches(matches, content)
        deduplicated_matches = self._deduplicate_matches(enhanced_matches)
        scored_matches = self._score_matches(deduplicated_matches, content)
        
        # Sort by confidence
        scored_matches.sort(key=lambda x: x.confidence, reverse=True)
        
        print(f"✅ Found {len(scored_matches)} unique endpoint patterns")
        return scored_matches
    
    def _initialize_pattern_rules(self) -> List[PatternRule]:
        """Initialize all pattern matching rules"""
        rules = []
        
        # Rule 1: Basic REST endpoint patterns
        rules.append(PatternRule(
            name="rest_method_path",
            pattern=re.compile(
                r'\b(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)\s+([/\w\-{}\.:]+[/\w\-{}]*)',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.REST_ENDPOINT,
            method_extractor=re.compile(r'\b(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)', re.IGNORECASE),
            path_extractor=re.compile(r'([/\w\-{}\.:]+[/\w\-{}]*)'),
            base_confidence=0.9
        ))
        
        # Rule 2: cURL commands
        rules.append(PatternRule(
            name="curl_command",
            pattern=re.compile(
                r'curl\s+(?:(?:-[a-zA-Z]\s+[^\s]+)\s+)*(?:-X\s+(\w+)\s+)?(?:[\'"](https?://[^/\s\'\"]+)?([/\w\-{}\.:?&=]+)[\'"]\s*|(\S+))',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.CURL_COMMAND,
            method_extractor=re.compile(r'-X\s+(\w+)', re.IGNORECASE),
            path_extractor=re.compile(r'(?:https?://[^/\s\'\"]+)?([/\w\-{}\.:?&=]+)'),
            base_confidence=0.95
        ))
        
        # Rule 3: HTTP request format
        rules.append(PatternRule(
            name="http_request",
            pattern=re.compile(
                r'^(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)\s+([/\w\-{}\.:?&=]+)\s+HTTP/[\d.]+',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.HTTP_REQUEST,
            method_extractor=re.compile(r'^(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)', re.IGNORECASE),
            path_extractor=re.compile(r'([/\w\-{}\.:?&=]+)'),
            base_confidence=0.85
        ))
        
        # Rule 4: URL in quotes or code blocks
        rules.append(PatternRule(
            name="quoted_url",
            pattern=re.compile(
                r'[\'\"]((?:https?://[^/\s\'\"]+)?/(?:api|v\d+|rest|service)[/\w\-{}\.:?&=]*)[\'\"]\s*',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.URL_REFERENCE,
            method_extractor=None,
            path_extractor=re.compile(r'(?:https?://[^/\s\'\"]+)?(/[/\w\-{}\.:?&=]*)'),
            base_confidence=0.7
        ))
        
        # Rule 5: API endpoint in documentation
        rules.append(PatternRule(
            name="api_endpoint_doc",
            pattern=re.compile(
                r'(?:endpoint|url|path)[:\s]*[\'\"]*([/\w\-{}\.:]+[/\w\-{}]*)[\'\"]*',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.DOCUMENTATION_LINK,
            method_extractor=None,
            path_extractor=re.compile(r'([/\w\-{}\.:]+[/\w\-{}]*)'),
            base_confidence=0.6
        ))
        
        # Rule 6: Path parameters in text
        rules.append(PatternRule(
            name="path_with_params",
            pattern=re.compile(
                r'([/\w\-]+(?:\{[^}]+\}|:[a-zA-Z_]\w*|<[^>]+>)[/\w\-{}<>:]*)',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.REST_ENDPOINT,
            method_extractor=None,
            path_extractor=re.compile(r'([/\w\-{}<>:]+)'),
            base_confidence=0.8
        ))
        
        # Rule 7: WebSocket endpoints
        rules.append(PatternRule(
            name="websocket_endpoint",
            pattern=re.compile(
                r'(?:ws|wss)://[^/\s]+([/\w\-{}\.:?&=]+)',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.WEBSOCKET_ENDPOINT,
            method_extractor=None,
            path_extractor=re.compile(r'([/\w\-{}\.:?&=]+)'),
            base_confidence=0.75
        ))
        
        # Rule 8: GraphQL queries/mutations
        rules.append(PatternRule(
            name="graphql_operation",
            pattern=re.compile(
                r'(?:query|mutation|subscription)\s+([a-zA-Z_]\w*)',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.GRAPHQL_QUERY,
            method_extractor=re.compile(r'(query|mutation|subscription)', re.IGNORECASE),
            path_extractor=re.compile(r'([a-zA-Z_]\w*)'),
            base_confidence=0.8
        ))
        
        # Rule 9: Code comments with endpoints
        rules.append(PatternRule(
            name="comment_endpoint",
            pattern=re.compile(
                r'(?://|#|\*)\s*(?:GET|POST|PUT|DELETE|PATCH)\s+([/\w\-{}\.:]+)',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.CODE_COMMENT,
            method_extractor=re.compile(r'(GET|POST|PUT|DELETE|PATCH)', re.IGNORECASE),
            path_extractor=re.compile(r'([/\w\-{}\.:]+)'),
            base_confidence=0.65
        ))
        
        # Rule 10: JSON API specification patterns
        rules.append(PatternRule(
            name="json_api_spec",
            pattern=re.compile(
                r'"(?:path|url|endpoint|route)"\s*:\s*"([/\w\-{}\.:?&=]+)"',
                re.IGNORECASE | re.MULTILINE
            ),
            pattern_type=PatternType.URL_REFERENCE,
            method_extractor=None,
            path_extractor=re.compile(r'"([/\w\-{}\.:?&=]+)"'),
            base_confidence=0.8
        ))
        
        return rules
    
    def _apply_pattern_rule(self, rule: PatternRule, content: str) -> List[PatternMatch]:
        """Apply a single pattern rule to content"""
        matches = []
        
        for match in rule.pattern.finditer(content):
            try:
                # Extract method
                method = "GET"  # default
                if rule.method_extractor:
                    method_match = rule.method_extractor.search(match.group(0))
                    if method_match:
                        method = method_match.group(1).upper()
                elif rule.pattern_type == PatternType.GRAPHQL_QUERY:
                    method = match.group(1).upper() if len(match.groups()) > 0 else "QUERY"
                
                # Extract path
                path = ""
                if rule.path_extractor:
                    path_match = rule.path_extractor.search(match.group(0))
                    if path_match:
                        path = path_match.group(1)
                elif len(match.groups()) > 0:
                    # Use the last group as path if no specific extractor
                    path = match.groups()[-1]
                
                # Clean up path
                path = self._clean_path(path)
                
                if path and self._is_valid_path(path):
                    # Extract context around the match
                    context = self._extract_context(content, match.start(), match.end())
                    
                    # Create pattern match
                    pattern_match = PatternMatch(
                        pattern_type=rule.pattern_type,
                        method=method,
                        path=path,
                        full_match=match.group(0),
                        confidence=rule.base_confidence,
                        context=context,
                        start_pos=match.start(),
                        end_pos=match.end()
                    )
                    
                    # Extract additional information
                    self._extract_additional_info(pattern_match, content, match)
                    
                    matches.append(pattern_match)
                    
            except Exception as e:
                continue
        
        return matches
    
    def _clean_path(self, path: str) -> str:
        """Clean and normalize a path"""
        if not path:
            return ""
        
        # Remove quotes and extra spaces
        path = path.strip('\'"` \t\n\r')
        
        # Ensure path starts with /
        if not path.startswith('/') and not path.startswith('http'):
            path = '/' + path
        
        # Remove fragment and some query params for cleaner paths
        if '#' in path:
            path = path.split('#')[0]
        
        # Remove trailing slash unless it's root
        if len(path) > 1 and path.endswith('/'):
            path = path.rstrip('/')
        
        return path
    
    def _is_valid_path(self, path: str) -> bool:
        """Check if a path looks like a valid API endpoint"""
        if not path or len(path) < 2:
            return False
        
        # Must start with / or be a full URL
        if not path.startswith('/') and not path.startswith('http'):
            return False
        
        # Reject paths with HTML tags or fragments
        if any(char in path for char in ['<', '>', '{', '}', '[', ']', '\\', '"', "'"]):
            return False
        
        # Reject paths that are clearly HTML fragments
        if any(fragment in path.lower() for fragment in ['</a>', '</div>', '</span>', '<div', '<a', 'class=', 'href=']):
            return False
        
        # Reject non-API file extensions
        invalid_extensions = ['.html', '.css', '.js', '.png', '.jpg', '.gif', '.svg', '.ico', '.pdf', '.zip']
        if any(path.endswith(ext) for ext in invalid_extensions):
            return False
        
        # Should contain API-like segments
        path_lower = path.lower()
        
        # For Slack specifically, look for proper API patterns
        if 'slack' in path_lower or '/api' in path_lower:
            # Slack APIs should follow patterns like /api/METHOD.name
            # or /services/XXXXX or /oauth/v2/authorize
            slack_patterns = [
                r'^/api/[\w.]+$',  # /api/chat.postMessage
                r'^/services/[\w/]+$',  # /services/XXXXX
                r'^/oauth/[\w/]+$',  # /oauth/v2/authorize
                r'^/scim/[\w/]+$',  # /scim/v2/Users
            ]
            if any(re.match(pattern, path) for pattern in slack_patterns):
                return True
        
        # Check for API indicators
        has_api_indicator = any(indicator in path_lower for indicator in self.api_indicators)
        
        # Check for reasonable path structure
        has_reasonable_structure = (
            '/' in path and
            len(path.split('/')) >= 2 and
            len(path.split('/')) <= 8 and  # Reject overly deep paths
            all(len(segment) < 50 for segment in path.split('/'))  # Reject overly long segments
        )
        
        # Special case for parameterized paths (but not HTML)
        has_parameters = any(re.search(pattern, path) for pattern in self.param_indicators)
        
        return has_api_indicator or (has_reasonable_structure and not '<' in path) or has_parameters
    
    def _extract_context(self, content: str, start: int, end: int, window_size: int = 150) -> str:
        """Extract context around a match"""
        context_start = max(0, start - window_size)
        context_end = min(len(content), end + window_size)
        
        context = content[context_start:context_end]
        
        # Clean up context
        context = ' '.join(context.split())  # Normalize whitespace
        return context
    
    def _extract_additional_info(self, pattern_match: PatternMatch, content: str, match):
        """Extract additional information like parameters, headers, etc."""
        context_window = content[max(0, match.start() - 300):min(len(content), match.end() + 300)]
        
        # Extract parameters from path
        pattern_match.parameters = self._extract_path_parameters(pattern_match.path)
        
        # Look for headers in curl commands
        if pattern_match.pattern_type == PatternType.CURL_COMMAND:
            pattern_match.headers = self._extract_curl_headers(pattern_match.full_match)
        
        # Look for JSON body examples
        json_match = re.search(r'\{[^{}]*\}', context_window)
        if json_match:
            try:
                json.loads(json_match.group(0))  # Validate JSON
                pattern_match.body_example = json_match.group(0)
            except:
                pass
    
    def _extract_path_parameters(self, path: str) -> List[str]:
        """Extract parameter names from a path"""
        parameters = []
        
        for pattern in self.param_indicators:
            matches = re.findall(pattern, path)
            for match in matches:
                # Clean parameter name
                param_name = match.strip('{}:<>$')
                if param_name:
                    parameters.append(param_name)
        
        return parameters
    
    def _extract_curl_headers(self, curl_command: str) -> Dict[str, str]:
        """Extract headers from a curl command"""
        headers = {}
        
        # Find -H or --header options
        header_pattern = r'(?:-H|--header)\s+[\'"]([^:]+):\s*([^\'\"]+)[\'"]'
        header_matches = re.findall(header_pattern, curl_command, re.IGNORECASE)
        
        for header_name, header_value in header_matches:
            headers[header_name.strip()] = header_value.strip()
        
        # Check for common content-type patterns
        if '-d' in curl_command or '--data' in curl_command:
            if 'Content-Type' not in headers:
                headers['Content-Type'] = 'application/json'
        
        return headers
    
    def _enhance_matches(self, matches: List[PatternMatch], content: str) -> List[PatternMatch]:
        """Enhance matches with additional context and information"""
        for match in matches:
            # Boost confidence for matches with parameters
            if match.parameters:
                match.confidence += 0.1
            
            # Boost confidence for matches with examples
            if match.body_example:
                match.confidence += 0.05
            
            # Boost confidence for complete curl commands
            if match.pattern_type == PatternType.CURL_COMMAND and len(match.headers) > 0:
                match.confidence += 0.05
            
            # Reduce confidence for very short paths
            if len(match.path) < 5:
                match.confidence -= 0.2
            
            # Reduce confidence for paths without clear API structure
            if not any(indicator in match.path.lower() for indicator in self.api_indicators):
                if not match.parameters and len(match.path.split('/')) < 3:
                    match.confidence -= 0.1
        
        return matches
    
    def _deduplicate_matches(self, matches: List[PatternMatch]) -> List[PatternMatch]:
        """Remove duplicate matches, keeping the highest confidence version"""
        unique_matches = {}
        
        for match in matches:
            key = f"{match.method}:{match.path}"
            
            if key not in unique_matches or match.confidence > unique_matches[key].confidence:
                unique_matches[key] = match
            elif match.confidence == unique_matches[key].confidence:
                # If confidence is equal, prefer more complete information
                existing = unique_matches[key]
                if (len(match.parameters) > len(existing.parameters) or 
                    len(match.headers) > len(existing.headers) or
                    (match.body_example and not existing.body_example)):
                    unique_matches[key] = match
        
        return list(unique_matches.values())
    
    def _score_matches(self, matches: List[PatternMatch], content: str) -> List[PatternMatch]:
        """Apply final scoring to matches based on context"""
        for match in matches:
            # Analyze surrounding context
            context_lower = match.context.lower()
            
            # Boost for documentation indicators
            doc_indicators = ['example', 'api', 'endpoint', 'method', 'request', 'response']
            doc_boost = sum(0.02 for indicator in doc_indicators if indicator in context_lower)
            match.confidence += min(doc_boost, 0.1)
            
            # Boost for authentication context
            auth_indicators = ['auth', 'token', 'key', 'bearer', 'basic']
            if any(indicator in context_lower for indicator in auth_indicators):
                match.confidence += 0.05
            
            # Boost for versioning
            if re.search(r'/v\d+/', match.path):
                match.confidence += 0.05
            
            # Penalize if looks like a file path rather than API endpoint
            if re.search(r'\.(html|css|js|png|jpg|gif|pdf)$', match.path):
                match.confidence -= 0.3
            
            # Ensure confidence stays in valid range
            match.confidence = max(0.0, min(1.0, match.confidence))
        
        return matches
    
    def get_high_confidence_matches(self, matches: List[PatternMatch], threshold: float = 0.7) -> List[PatternMatch]:
        """Filter matches to only high-confidence results"""
        return [match for match in matches if match.confidence >= threshold]
    
    def group_matches_by_type(self, matches: List[PatternMatch]) -> Dict[PatternType, List[PatternMatch]]:
        """Group matches by pattern type"""
        grouped = {}
        for match in matches:
            if match.pattern_type not in grouped:
                grouped[match.pattern_type] = []
            grouped[match.pattern_type].append(match)
        
        return grouped


# Test function
def test_pattern_matcher():
    """Test the endpoint pattern matcher"""
    matcher = EndpointPatternMatcher()
    
    # Test content with various endpoint patterns
    test_content = '''
    # API Documentation
    
    ## Users API
    GET /api/v1/users - Get all users
    POST /api/v1/users - Create a user
    
    ## Example cURL commands:
    ```bash
    curl -X GET "https://api.example.com/api/v1/users/{id}" -H "Authorization: Bearer token"
    curl -X POST "https://api.example.com/api/v1/messages" -d '{"text": "hello"}'
    ```
    
    The endpoint URL is "/api/v1/posts/:postId/comments"
    
    GraphQL operations:
    query GetUser { user(id: "123") { name } }
    mutation CreatePost { createPost(input: {...}) { id } }
    
    WebSocket connection: ws://api.example.com/ws/notifications
    '''
    
    print("🧪 Testing Endpoint Pattern Matcher")
    print("=" * 50)
    
    matches = matcher.find_endpoints(test_content)
    
    print(f"\n📊 Found {len(matches)} endpoint patterns:")
    
    for i, match in enumerate(matches[:10], 1):  # Show first 10
        print(f"\n{i}. {match.method} {match.path}")
        print(f"   Type: {match.pattern_type.value}")
        print(f"   Confidence: {match.confidence:.2f}")
        print(f"   Parameters: {match.parameters}")
        if match.headers:
            print(f"   Headers: {list(match.headers.keys())}")
        print(f"   Context: {match.context[:100]}...")
    
    # Test high confidence filtering
    high_confidence = matcher.get_high_confidence_matches(matches)
    print(f"\n🎯 High confidence matches ({len(high_confidence)}):")
    for match in high_confidence:
        print(f"   {match.method} {match.path} ({match.confidence:.2f})")


if __name__ == "__main__":
    test_pattern_matcher()