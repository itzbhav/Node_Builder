"""
HTML Content Analyzer
=====================
Intelligently analyzes HTML documentation to extract API endpoint information.
"""

import re
import json
from typing import Dict, List, Any, Optional, Tuple, Set
from dataclasses import dataclass, field
from bs4 import BeautifulSoup, Tag, NavigableString
from urllib.parse import urljoin, urlparse
import requests


@dataclass
class ExtractedEndpoint:
    """Endpoint information extracted from HTML"""
    path: str
    method: str
    summary: Optional[str] = None
    description: Optional[str] = None
    parameters: List[Dict[str, Any]] = field(default_factory=list)
    examples: List[str] = field(default_factory=list)
    source_section: Optional[str] = None
    confidence: float = 0.0


@dataclass
class ContentSection:
    """A logical section of documentation content"""
    title: str
    content: str
    html_element: Tag
    endpoints: List[ExtractedEndpoint] = field(default_factory=list)
    subsections: List['ContentSection'] = field(default_factory=list)


class HTMLContentAnalyzer:
    """
    Analyzes HTML documentation to extract API endpoint information using multiple strategies
    """
    
    def __init__(self):
        self.http_methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD']
        
        # Common HTML patterns for different documentation types
        self.extraction_patterns = {
            'navigation_links': [
                'nav a[href*="/api/"]',
                '.sidebar a[href*="/api/"]',
                '.navigation a[href*="/api/"]',
                '.menu a[href*="/api/"]'
            ],
            
            'endpoint_sections': [
                '.api-method', '.endpoint', '.method',
                '.api-doc', '.api-reference', '.operation',
                '[data-method]', '[data-endpoint]'
            ],
            
            'code_blocks': [
                'pre code', 'code', '.highlight',
                '.code-sample', '.example', '.snippet'
            ],
            
            'method_indicators': [
                '.method', '.http-method', '.verb',
                '.badge', '[class*="method"]'
            ],
            
            'parameter_tables': [
                'table', '.parameters', '.params',
                'dl', '.parameter-list'
            ]
        }
        
        # Regular expressions for finding endpoints in text
        self.endpoint_patterns = [
            # REST endpoint patterns
            r'(?:GET|POST|PUT|DELETE|PATCH)\s+([/\w\-{}.]+)',
            r'([/\w\-{}.]+)\s*:\s*(?:GET|POST|PUT|DELETE|PATCH)',
            r'(?:https?://[^/\s]+)?(/api/[^\s\'"<>]+)',
            r'(?:https?://[^/\s]+)?(/v\d+/[^\s\'"<>]+)',
            
            # URL patterns in text
            r'`([/\w\-{}.]+)`',
            r'"([/\w\-{}.]+)"',
            r"'([/\w\-{}.]+)'",
            
            # Curl command patterns
            r'curl[^`]*?[\'"](https?://[^/\s]+)?([/\w\-{}.]+)[\'"]',
        ]
        
        # Method extraction patterns
        self.method_patterns = [
            r'(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)\s',
            r'method[\'"]?\s*:\s*[\'"]?(GET|POST|PUT|DELETE|PATCH)[\'"]?',
            r'type[\'"]?\s*:\s*[\'"]?(GET|POST|PUT|DELETE|PATCH)[\'"]?'
        ]
    
    def analyze_html_content(self, html_content: str, base_url: str) -> List[ExtractedEndpoint]:
        """
        Main method to analyze HTML content and extract endpoint information
        """
        print(f"🔍 Analyzing HTML content for endpoint extraction...")
        
        soup = BeautifulSoup(html_content, 'html.parser')
        endpoints = []
        
        # Strategy 1: Navigation-based extraction
        nav_endpoints = self._extract_from_navigation(soup, base_url)
        endpoints.extend(nav_endpoints)
        print(f"   📍 Navigation extraction: {len(nav_endpoints)} endpoints")
        
        # Strategy 2: Structured content extraction
        section_endpoints = self._extract_from_sections(soup, base_url)
        endpoints.extend(section_endpoints)
        print(f"   📋 Section extraction: {len(section_endpoints)} endpoints")
        
        # Strategy 3: Code block extraction
        code_endpoints = self._extract_from_code_blocks(soup, base_url)
        endpoints.extend(code_endpoints)
        print(f"   💻 Code block extraction: {len(code_endpoints)} endpoints")
        
        # Strategy 4: Table-based extraction
        table_endpoints = self._extract_from_tables(soup, base_url)
        endpoints.extend(table_endpoints)
        print(f"   📊 Table extraction: {len(table_endpoints)} endpoints")
        
        # Strategy 5: Pattern matching in text
        pattern_endpoints = self._extract_from_patterns(html_content, base_url)
        endpoints.extend(pattern_endpoints)
        print(f"   🔍 Pattern matching: {len(pattern_endpoints)} endpoints")
        
        # Deduplicate and enhance
        unique_endpoints = self._deduplicate_endpoints(endpoints)
        enhanced_endpoints = self._enhance_endpoints(unique_endpoints, soup)
        
        print(f"✅ Total unique endpoints extracted: {len(enhanced_endpoints)}")
        return enhanced_endpoints
    
    def _extract_from_navigation(self, soup: BeautifulSoup, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from navigation menus and sidebar links"""
        endpoints = []
        
        # Find navigation elements
        nav_selectors = [
            'nav', '.navigation', '.sidebar', '.menu', 
            '.nav', '.api-nav', '.docs-nav'
        ]
        
        for selector in nav_selectors:
            nav_elements = soup.select(selector)
            for nav in nav_elements:
                links = nav.find_all('a', href=True)
                
                for link in links:
                    href = link.get('href', '')
                    text = link.get_text(strip=True)
                    
                    # Look for API-related links
                    if self._is_api_related_link(href, text):
                        endpoint = self._create_endpoint_from_link(href, text, base_url)
                        if endpoint:
                            endpoints.append(endpoint)
        
        return endpoints
    
    def _extract_from_sections(self, soup: BeautifulSoup, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from structured documentation sections"""
        endpoints = []
        
        # Find sections that likely contain endpoint information
        section_selectors = [
            '.api-method', '.endpoint', '.method', '.operation',
            '.api-doc', '.reference-item', '[data-method]'
        ]
        
        for selector in section_selectors:
            sections = soup.select(selector)
            
            for section in sections:
                endpoint = self._extract_endpoint_from_section(section, base_url)
                if endpoint:
                    endpoints.append(endpoint)
        
        # Also check headings that might indicate endpoints
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        for heading in headings:
            heading_text = heading.get_text(strip=True)
            if any(method in heading_text.upper() for method in self.http_methods):
                endpoint = self._extract_endpoint_from_heading(heading, base_url)
                if endpoint:
                    endpoints.append(endpoint)
        
        return endpoints
    
    def _extract_from_code_blocks(self, soup: BeautifulSoup, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from code blocks and examples"""
        endpoints = []
        
        # Find code blocks
        code_selectors = [
            'pre', 'code', '.highlight', '.code-sample', 
            '.example', '.snippet', '.language-bash', '.language-curl'
        ]
        
        for selector in code_selectors:
            code_blocks = soup.select(selector)
            
            for block in code_blocks:
                code_text = block.get_text()
                block_endpoints = self._extract_endpoints_from_code_text(code_text, base_url)
                endpoints.extend(block_endpoints)
        
        return endpoints
    
    def _extract_from_tables(self, soup: BeautifulSoup, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from tables that document API methods"""
        endpoints = []
        
        tables = soup.find_all('table')
        for table in tables:
            # Check if this table contains API documentation
            headers = [th.get_text(strip=True).lower() for th in table.find_all(['th', 'td']) if th]
            
            if any(keyword in ' '.join(headers) for keyword in ['endpoint', 'method', 'url', 'path', 'api']):
                table_endpoints = self._extract_endpoints_from_table(table, base_url)
                endpoints.extend(table_endpoints)
        
        return endpoints
    
    def _extract_from_patterns(self, html_content: str, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints using regex patterns on the raw HTML content"""
        endpoints = []
        
        for pattern in self.endpoint_patterns:
            matches = re.finditer(pattern, html_content, re.MULTILINE | re.IGNORECASE)
            
            for match in matches:
                try:
                    if len(match.groups()) >= 1:
                        # Extract path (could be in different groups depending on pattern)
                        path = None
                        for group in match.groups():
                            if group and group.startswith('/'):
                                path = group
                                break
                        
                        if path:
                            # Try to find the method for this path
                            method = self._find_method_near_path(html_content, match.start(), match.end())
                            
                            endpoint = ExtractedEndpoint(
                                path=path,
                                method=method or 'GET',
                                summary=f"API endpoint {path}",
                                confidence=0.6,
                                source_section="pattern_match"
                            )
                            endpoints.append(endpoint)
                            
                except Exception as e:
                    continue
        
        return endpoints
    
    def _is_api_related_link(self, href: str, text: str) -> bool:
        """Check if a link is likely related to API documentation"""
        api_indicators = [
            'api', 'endpoint', 'method', 'reference', 
            'v1', 'v2', 'rest', 'graphql'
        ]
        
        combined_text = f"{href} {text}".lower()
        return any(indicator in combined_text for indicator in api_indicators)
    
    def _create_endpoint_from_link(self, href: str, text: str, base_url: str) -> Optional[ExtractedEndpoint]:
        """Create an endpoint object from a navigation link"""
        # Try to extract method from link text
        method = None
        for http_method in self.http_methods:
            if http_method.lower() in text.lower():
                method = http_method
                break
        
        # If href looks like an endpoint path
        if href.startswith('/') and ('api' in href or any(char in href for char in ['{', ':', 'v1', 'v2'])):
            return ExtractedEndpoint(
                path=href,
                method=method or 'GET',
                summary=text,
                confidence=0.7,
                source_section="navigation"
            )
        
        return None
    
    def _extract_endpoint_from_section(self, section: Tag, base_url: str) -> Optional[ExtractedEndpoint]:
        """Extract endpoint information from a documentation section"""
        section_text = section.get_text()
        
        # Try to find method and path in the section
        method = None
        path = None
        
        # Look for method in attributes first
        if section.get('data-method'):
            method = section.get('data-method').upper()
        elif section.get('data-verb'):
            method = section.get('data-verb').upper()
        
        # Look for path in attributes
        if section.get('data-endpoint'):
            path = section.get('data-endpoint')
        elif section.get('data-path'):
            path = section.get('data-path')
        
        # If not found in attributes, search in text
        if not method or not path:
            for pattern in self.endpoint_patterns:
                match = re.search(pattern, section_text, re.IGNORECASE)
                if match:
                    if len(match.groups()) >= 2:
                        method = match.group(1) if match.group(1) in self.http_methods else method
                        path = match.group(2) if match.group(2) and match.group(2).startswith('/') else path
                    elif len(match.groups()) == 1:
                        found_text = match.group(1)
                        if found_text.startswith('/'):
                            path = found_text
                        elif found_text in self.http_methods:
                            method = found_text
        
        if path:
            # Extract additional information
            summary = self._extract_summary_from_section(section)
            description = self._extract_description_from_section(section)
            parameters = self._extract_parameters_from_section(section)
            
            return ExtractedEndpoint(
                path=path,
                method=method or 'GET',
                summary=summary,
                description=description,
                parameters=parameters,
                confidence=0.8,
                source_section="structured_section"
            )
        
        return None
    
    def _extract_endpoint_from_heading(self, heading: Tag, base_url: str) -> Optional[ExtractedEndpoint]:
        """Extract endpoint information from a heading element"""
        heading_text = heading.get_text(strip=True)
        
        # Look for method and path patterns in heading
        for pattern in self.endpoint_patterns:
            match = re.search(pattern, heading_text, re.IGNORECASE)
            if match:
                groups = [g for g in match.groups() if g]
                if groups:
                    method = None
                    path = None
                    
                    for group in groups:
                        if group in self.http_methods:
                            method = group
                        elif group.startswith('/'):
                            path = group
                    
                    if path:
                        # Look for additional context in following siblings
                        description = self._extract_description_from_siblings(heading)
                        
                        return ExtractedEndpoint(
                            path=path,
                            method=method or 'GET',
                            summary=heading_text,
                            description=description,
                            confidence=0.7,
                            source_section="heading"
                        )
        
        return None
    
    def _extract_endpoints_from_code_text(self, code_text: str, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from code block text"""
        endpoints = []
        
        # Look for curl commands
        curl_pattern = r'curl\s+(?:-[A-Z]\s+\S+\s+)*(?:-X\s+(\w+)\s+)?(?:[\'"](https?://[^/\s]+)?([/\w\-{}.]*)[\'"]|(\S+))'
        curl_matches = re.finditer(curl_pattern, code_text, re.IGNORECASE)
        
        for match in curl_matches:
            method = match.group(1) or 'GET'
            path = match.group(3) or match.group(4)
            
            if path and path.startswith('/'):
                endpoints.append(ExtractedEndpoint(
                    path=path,
                    method=method.upper(),
                    summary=f"cURL example for {path}",
                    examples=[match.group(0)],
                    confidence=0.9,
                    source_section="curl_example"
                ))
        
        # Look for HTTP request examples
        http_pattern = r'(GET|POST|PUT|DELETE|PATCH)\s+([/\w\-{}.]+)'
        http_matches = re.finditer(http_pattern, code_text, re.IGNORECASE)
        
        for match in http_matches:
            method = match.group(1).upper()
            path = match.group(2)
            
            endpoints.append(ExtractedEndpoint(
                path=path,
                method=method,
                summary=f"HTTP example for {path}",
                examples=[match.group(0)],
                confidence=0.8,
                source_section="http_example"
            ))
        
        return endpoints
    
    def _extract_endpoints_from_table(self, table: Tag, base_url: str) -> List[ExtractedEndpoint]:
        """Extract endpoints from a documentation table"""
        endpoints = []
        
        rows = table.find_all('tr')
        if len(rows) < 2:  # Need at least header + 1 data row
            return endpoints
        
        # Try to identify column structure
        header_row = rows[0]
        headers = [th.get_text(strip=True).lower() for th in header_row.find_all(['th', 'td'])]
        
        # Map column indices
        col_mapping = {
            'method': -1, 'path': -1, 'endpoint': -1, 'url': -1, 
            'description': -1, 'summary': -1
        }
        
        for i, header in enumerate(headers):
            for key in col_mapping:
                if key in header or (key == 'path' and 'endpoint' in header):
                    col_mapping[key] = i
                    break
        
        # Extract endpoints from data rows
        for row in rows[1:]:
            cells = row.find_all(['td', 'th'])
            if len(cells) < max(col_mapping.values()) + 1:
                continue
            
            try:
                method = None
                path = None
                description = None
                
                # Extract method
                if col_mapping['method'] >= 0:
                    method = cells[col_mapping['method']].get_text(strip=True).upper()
                
                # Extract path
                path_col = col_mapping.get('path', col_mapping.get('endpoint', col_mapping.get('url', -1)))
                if path_col >= 0:
                    path = cells[path_col].get_text(strip=True)
                
                # Extract description
                desc_col = col_mapping.get('description', col_mapping.get('summary', -1))
                if desc_col >= 0:
                    description = cells[desc_col].get_text(strip=True)
                
                # Create endpoint if we have enough information
                if path and (path.startswith('/') or 'api' in path.lower()):
                    endpoints.append(ExtractedEndpoint(
                        path=path,
                        method=method or 'GET',
                        summary=description or f"API endpoint {path}",
                        confidence=0.8,
                        source_section="table"
                    ))
                    
            except Exception as e:
                continue
        
        return endpoints
    
    def _find_method_near_path(self, content: str, start: int, end: int) -> Optional[str]:
        """Find HTTP method near a discovered path"""
        # Look in a window around the match
        window_size = 200
        window_start = max(0, start - window_size)
        window_end = min(len(content), end + window_size)
        window_content = content[window_start:window_end]
        
        for pattern in self.method_patterns:
            match = re.search(pattern, window_content, re.IGNORECASE)
            if match:
                method = match.group(1).upper()
                if method in self.http_methods:
                    return method
        
        return None
    
    def _extract_summary_from_section(self, section: Tag) -> Optional[str]:
        """Extract summary text from a section"""
        # Look for common summary elements
        summary_selectors = [
            '.summary', '.description', '.title', 'h1', 'h2', 'h3',
            '.method-summary', '.operation-summary'
        ]
        
        for selector in summary_selectors:
            element = section.select_one(selector)
            if element:
                text = element.get_text(strip=True)
                if len(text) > 10 and len(text) < 200:  # Reasonable summary length
                    return text
        
        return None
    
    def _extract_description_from_section(self, section: Tag) -> Optional[str]:
        """Extract description text from a section"""
        # Look for description elements
        desc_selectors = [
            '.description', '.details', '.doc', '.content',
            'p', '.method-description'
        ]
        
        for selector in desc_selectors:
            element = section.select_one(selector)
            if element:
                text = element.get_text(strip=True)
                if len(text) > 20 and len(text) < 500:  # Reasonable description length
                    return text
        
        return None
    
    def _extract_parameters_from_section(self, section: Tag) -> List[Dict[str, Any]]:
        """Extract parameter information from a section"""
        parameters = []
        
        # Look for parameter tables or lists
        param_tables = section.select('table')
        for table in param_tables:
            # Check if this looks like a parameters table
            headers = [th.get_text(strip=True).lower() for th in table.select('th')]
            if any(keyword in ' '.join(headers) for keyword in ['parameter', 'param', 'field', 'name']):
                table_params = self._extract_parameters_from_table(table)
                parameters.extend(table_params)
        
        return parameters
    
    def _extract_parameters_from_table(self, table: Tag) -> List[Dict[str, Any]]:
        """Extract parameter information from a table"""
        parameters = []
        
        rows = table.find_all('tr')
        if len(rows) < 2:
            return parameters
        
        # Get headers
        headers = [th.get_text(strip=True).lower() for th in rows[0].find_all(['th', 'td'])]
        
        # Map columns
        col_map = {
            'name': next((i for i, h in enumerate(headers) if 'name' in h or 'param' in h), -1),
            'type': next((i for i, h in enumerate(headers) if 'type' in h), -1),
            'description': next((i for i, h in enumerate(headers) if 'description' in h or 'desc' in h), -1),
            'required': next((i for i, h in enumerate(headers) if 'required' in h or 'optional' in h), -1),
        }
        
        # Extract parameters
        for row in rows[1:]:
            cells = row.find_all(['td', 'th'])
            if len(cells) >= max([v for v in col_map.values() if v >= 0]) + 1:
                param = {}
                
                if col_map['name'] >= 0:
                    param['name'] = cells[col_map['name']].get_text(strip=True)
                if col_map['type'] >= 0:
                    param['type'] = cells[col_map['type']].get_text(strip=True)
                if col_map['description'] >= 0:
                    param['description'] = cells[col_map['description']].get_text(strip=True)
                if col_map['required'] >= 0:
                    req_text = cells[col_map['required']].get_text(strip=True).lower()
                    param['required'] = 'required' in req_text or 'yes' in req_text
                
                if param.get('name'):
                    parameters.append(param)
        
        return parameters
    
    def _extract_description_from_siblings(self, heading: Tag) -> Optional[str]:
        """Extract description from elements following a heading"""
        next_elem = heading.find_next_sibling()
        descriptions = []
        
        while next_elem and len(descriptions) < 3:  # Look at next few siblings
            if next_elem.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                break  # Stop at next heading
            
            if next_elem.name == 'p':
                text = next_elem.get_text(strip=True)
                if text:
                    descriptions.append(text)
            
            next_elem = next_elem.find_next_sibling()
        
        return ' '.join(descriptions) if descriptions else None
    
    def _deduplicate_endpoints(self, endpoints: List[ExtractedEndpoint]) -> List[ExtractedEndpoint]:
        """Remove duplicate endpoints, keeping the highest confidence version"""
        unique_endpoints = {}
        
        for endpoint in endpoints:
            key = f"{endpoint.method}:{endpoint.path}"
            
            if key not in unique_endpoints or endpoint.confidence > unique_endpoints[key].confidence:
                unique_endpoints[key] = endpoint
        
        return list(unique_endpoints.values())
    
    def _enhance_endpoints(self, endpoints: List[ExtractedEndpoint], soup: BeautifulSoup) -> List[ExtractedEndpoint]:
        """Enhance endpoint information by cross-referencing with other parts of the documentation"""
        for endpoint in endpoints:
            # Try to find more detailed information about each endpoint
            self._enhance_single_endpoint(endpoint, soup)
        
        return endpoints
    
    def _enhance_single_endpoint(self, endpoint: ExtractedEndpoint, soup: BeautifulSoup):
        """Enhance a single endpoint with additional information from the HTML"""
        path_clean = endpoint.path.strip('/')
        
        # Look for sections that mention this endpoint
        possible_sections = soup.find_all(text=re.compile(re.escape(path_clean), re.IGNORECASE))
        
        for text_node in possible_sections[:5]:  # Limit to avoid performance issues
            parent = text_node.parent if text_node.parent else None
            section = parent
            
            # Find the containing section
            while section and section.name not in ['div', 'section', 'article', 'li']:
                section = section.parent
            
            if section:
                # Try to extract additional information from this section
                if not endpoint.description:
                    endpoint.description = self._extract_description_from_section(section)
                
                if not endpoint.parameters:
                    endpoint.parameters = self._extract_parameters_from_section(section)


# Test function
def test_html_analyzer():
    """Test the HTML content analyzer"""
    analyzer = HTMLContentAnalyzer()
    
    # Test with a simple HTML example
    test_html = '''
    <html>
        <body>
            <nav>
                <a href="/api/users">Users API</a>
                <a href="/api/messages">Messages API</a>
            </nav>
            <div class="api-method">
                <h3>GET /api/users</h3>
                <p>Retrieve a list of all users</p>
            </div>
            <pre><code>curl -X POST https://api.example.com/api/messages</code></pre>
        </body>
    </html>
    '''
    
    print("🧪 Testing HTML Content Analyzer")
    print("=" * 50)
    
    endpoints = analyzer.analyze_html_content(test_html, "https://api.example.com")
    
    for endpoint in endpoints:
        print(f"\n📍 Endpoint: {endpoint.method} {endpoint.path}")
        print(f"   Summary: {endpoint.summary}")
        print(f"   Confidence: {endpoint.confidence:.2f}")
        print(f"   Source: {endpoint.source_section}")


if __name__ == "__main__":
    test_html_analyzer()