#!/usr/bin/env python3
"""
COMPONENT 3: DOCUMENTATION CONTENT PROCESSOR
Extract and prepare documentation content for LLM analysis
"""

import asyncio
import aiohttp
import json
import yaml
import re
from typing import Dict, List, Any, Optional
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import logging

class DocumentationContentProcessor:
    """COMPONENT 3: DOCUMENTATION CONTENT PROCESSOR - Extract and prepare documentation content"""
    
    def __init__(self):
        self.session = None  # Initialize session lazily
        self.logger = logging.getLogger(__name__)
        self.max_content_size = 1024 * 1024  # 1MB limit
        self.supported_formats = ['html', 'json', 'yaml', 'openapi', 'swagger']
        
    async def _get_session(self):
        """Get or create aiohttp session"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
        
    async def extract_content(self, url: str) -> Dict[str, Any]:
        """Extract content from documentation URL"""
        try:
            print(f"🔍 Extracting content from: {url}")
            
            # STEP 1: CONTENT TYPE DETECTION
            content_type = await self._detect_content_type(url)
            print(f"✅ Detected content type: {content_type}")
            
            # STEP 2: CONTENT EXTRACTION
            raw_content = await self._extract_raw_content(url, content_type)
            if not raw_content['success']:
                return raw_content
            
            # STEP 3: CONTENT STRUCTURE ANALYSIS
            structure_analysis = self._analyze_content_structure(raw_content['content'], content_type)
            print(f"✅ Structure analysis: {structure_analysis['sections']} sections found")
            
            # STEP 4: CONTENT PREPROCESSING
            processed_content = self._preprocess_content(raw_content['content'], content_type)
            print(f"✅ Preprocessed content: {len(processed_content)} characters")
            
            # STEP 5: LARGE DOCUMENT CHUNKING
            chunks = self._chunk_large_document(processed_content)
            print(f"✅ Document chunked into {len(chunks)} chunks")
            
            return {
                "success": True,
                "url": url,
                "content_type": content_type,
                "raw_content": raw_content['content'],
                "processed_content": processed_content,
                "chunks": chunks,
                "structure": structure_analysis,
                "metadata": {
                    "size": len(processed_content),
                    "chunks": len(chunks),
                    "sections": structure_analysis['sections']
                }
            }
            
        except Exception as e:
            print(f"❌ Content extraction error: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "url": url
            }
    
    async def _detect_content_type(self, url: str) -> str:
        """Detect content type from URL and response with OpenAPI priority"""
        try:
            session = await self._get_session()
            async with session.head(url) as response:
                content_type = response.headers.get('content-type', '').lower()
                
                # PRIORITY 1: Check URL patterns for OpenAPI
                url_lower = url.lower()
                if any(pattern in url_lower for pattern in ['openapi', 'swagger', 'api-docs']):
                    return 'openapi'
                elif url.endswith('.json'):
                    return 'json'
                elif url.endswith('.yaml') or url.endswith('.yml'):
                    return 'yaml'
                elif 'application/json' in content_type:
                    return 'json'
                elif 'text/html' in content_type:
                    return 'html'
                else:
                    return 'html'  # Default to HTML
                    
        except Exception as e:
            print(f"Content type detection failed: {str(e)}")
            return 'html'

    async def _extract_raw_content(self, url: str, content_type: str) -> Dict[str, Any]:
        """Extract raw content from URL with OpenAPI priority"""
        try:
            session = await self._get_session()
            async with session.get(url) as response:
                if response.status >= 400:
                    return {
                        "success": False,
                        "error": f"HTTP {response.status}: {response.reason}"
                    }
                
                # Check content size
                content_length = response.headers.get('content-length')
                if content_length and int(content_length) > self.max_content_size:
                    return {
                        "success": False,
                        "error": f"Content too large: {content_length} bytes"
                    }
                
                content = await response.text()
                
                # Validate content
                if not content or len(content.strip()) == 0:
                    return {
                        "success": False,
                        "error": "Empty content"
                    }
                
                # PRIORITY: Check if it's actually an OpenAPI spec
                if content_type in ['json', 'yaml', 'openapi']:
                    # Try to parse as OpenAPI
                    try:
                        if content_type == 'json':
                            data = json.loads(content)
                        else:
                            data = yaml.safe_load(content)
                        
                        # Check if it's actually an OpenAPI spec
                        if isinstance(data, dict) and ('openapi' in data or 'swagger' in data):
                            print(f"✅ Found valid OpenAPI spec at {url}")
                            return {
                                "success": True,
                                "content": content,
                                "content_type": "openapi",
                                "is_openapi": True,
                                "openapi_version": data.get('openapi') or data.get('swagger'),
                                "endpoints_count": len(data.get('paths', {}))
                            }
                    except (json.JSONDecodeError, yaml.YAMLError):
                        pass
                
                return {
                    "success": True,
                    "content": content,
                    "content_type": content_type,
                    "is_openapi": False
                }
                
        except Exception as e:
            print(f"❌ Content extraction failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "url": url
            }
    
    def _analyze_content_structure(self, content: str, content_type: str) -> Dict[str, Any]:
        """Analyze content structure and organization"""
        structure = {
            "sections": 0,
            "endpoints": 0,
            "schemas": 0,
            "has_api_content": False,
            "sections_found": []
        }
        
        try:
            if content_type == 'html':
                structure = self._analyze_html_structure(content)
            elif content_type == 'json':
                structure = self._analyze_json_structure(content)
            elif content_type == 'yaml':
                structure = self._analyze_yaml_structure(content)
            elif content_type == 'openapi':
                structure = self._analyze_openapi_structure(content)
            
        except Exception as e:
            print(f"Structure analysis failed: {str(e)}")
        
        return structure
    
    def _analyze_html_structure(self, content: str) -> Dict[str, Any]:
        """Analyze HTML documentation structure"""
        soup = BeautifulSoup(content, 'html.parser')
        
        structure = {
            "sections": 0,
            "endpoints": 0,
            "schemas": 0,
            "has_api_content": False,
            "sections_found": []
        }
        
        # Look for API-related content
        api_keywords = ['api', 'endpoint', 'method', 'path', 'parameter', 'response']
        text_content = soup.get_text().lower()
        
        for keyword in api_keywords:
            if keyword in text_content:
                structure['has_api_content'] = True
                break
        
        # Find sections
        sections = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        structure['sections'] = len(sections)
        
        for section in sections:
            section_text = section.get_text().strip()
            if section_text:
                structure['sections_found'].append(section_text)
        
        # Look for endpoint patterns
        endpoint_patterns = [
            r'["\'](/api/[^"\s]+)["\']',
            r'["\'](/v\d+/[^"\s]+)["\']',
            r'["\'](/rest/[^"\s]+)["\']',
            r'["\'](/graphql[^"\s]*)["\']'
        ]
        
        for pattern in endpoint_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            structure['endpoints'] += len(matches)
        
        return structure
    
    def _analyze_json_structure(self, content: str) -> Dict[str, Any]:
        """Analyze JSON documentation structure"""
        try:
            data = json.loads(content)
            structure = {
                "sections": 0,
                "endpoints": 0,
                "schemas": 0,
                "has_api_content": False,
                "sections_found": []
            }
            
            # Check if it's OpenAPI/Swagger
            if 'openapi' in data or 'swagger' in data:
                structure['has_api_content'] = True
                structure['sections_found'].append('OpenAPI/Swagger')
                
                # Count paths (endpoints)
                if 'paths' in data:
                    structure['endpoints'] = len(data['paths'])
                
                # Count schemas
                if 'components' in data and 'schemas' in data['components']:
                    structure['schemas'] = len(data['components']['schemas'])
                
                # Count sections
                structure['sections'] = len(data.keys())
                structure['sections_found'].extend(list(data.keys()))
            
            return structure
            
        except json.JSONDecodeError:
            return {
                "sections": 0,
                "endpoints": 0,
                "schemas": 0,
                "has_api_content": False,
                "sections_found": ["Invalid JSON"]
            }
    
    def _analyze_yaml_structure(self, content: str) -> Dict[str, Any]:
        """Analyze YAML documentation structure"""
        try:
            data = yaml.safe_load(content)
            structure = {
                "sections": 0,
                "endpoints": 0,
                "schemas": 0,
                "has_api_content": False,
                "sections_found": []
            }
            
            # Check if it's OpenAPI/Swagger
            if data and ('openapi' in data or 'swagger' in data):
                structure['has_api_content'] = True
                structure['sections_found'].append('OpenAPI/Swagger')
                
                # Count paths (endpoints)
                if 'paths' in data:
                    structure['endpoints'] = len(data['paths'])
                
                # Count schemas
                if 'components' in data and 'schemas' in data['components']:
                    structure['schemas'] = len(data['components']['schemas'])
                
                # Count sections
                structure['sections'] = len(data.keys())
                structure['sections_found'].extend(list(data.keys()))
            
            return structure
            
        except yaml.YAMLError:
            return {
                "sections": 0,
                "endpoints": 0,
                "schemas": 0,
                "has_api_content": False,
                "sections_found": ["Invalid YAML"]
            }
    
    def _analyze_openapi_structure(self, content: str) -> Dict[str, Any]:
        """Analyze OpenAPI documentation structure with enhanced parsing"""
        try:
            # Try JSON first
            try:
                data = json.loads(content)
                return self._analyze_json_structure(content)
            except json.JSONDecodeError:
                # Try YAML
                try:
                    data = yaml.safe_load(content)
                    return self._analyze_yaml_structure(content)
                except yaml.YAMLError:
                    return {
                        "sections": 0,
                        "endpoints": 0,
                        "schemas": 0,
                        "has_api_content": False,
                        "sections_found": ["Invalid OpenAPI format"]
                    }
        except Exception as e:
            return {
                "sections": 0,
                "endpoints": 0,
                "schemas": 0,
                "has_api_content": False,
                "sections_found": [f"Error parsing OpenAPI: {str(e)}"]
            }
    
    def _preprocess_content(self, content: str, content_type: str) -> str:
        """Preprocess content for LLM analysis"""
        if content_type == 'html':
            return self._preprocess_html_content(content)
        elif content_type in ['json', 'yaml', 'openapi']:
            return self._preprocess_structured_content(content)
        else:
            return content
    
    def _preprocess_html_content(self, content: str) -> str:
        """Preprocess HTML content while preserving API endpoints"""
        soup = BeautifulSoup(content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # PRESERVE API ENDPOINTS - Extract code blocks and API examples
        api_content = []
        
        # Extract code blocks (they often contain API endpoints)
        for code_block in soup.find_all(['code', 'pre']):
            api_content.append(code_block.get_text())
        
        # Extract links that might be API endpoints
        for link in soup.find_all('a', href=True):
            href = link.get('href')
            if href and any(pattern in href.lower() for pattern in ['/api/', '/rest/', '/v', '/graphql']):
                api_content.append(f"API endpoint: {href}")
        
        # Extract table content (API documentation often uses tables)
        for table in soup.find_all('table'):
            table_text = table.get_text()
            if any(pattern in table_text.lower() for pattern in ['/api/', '/rest/', '/v', '/graphql']):
                api_content.append(table_text)
        
        # Extract specific API endpoint patterns from text
        import re
        endpoint_patterns = [
            r'["\'](/api/[^"\s]+)["\']',
            r'["\'](/v\d+/[^"\s]+)["\']',
            r'["\'](/rest/[^"\s]+)["\']',
            r'["\'](/graphql[^"\s]*)["\']',
            r'(GET|POST|PUT|DELETE|PATCH)\s+([^\s]+)',
            r'Endpoint:\s*([^\n]+)',
            r'URL:\s*([^\n]+)',
            r'Path:\s*([^\n]+)'
        ]
        
        text_content = soup.get_text()
        for pattern in endpoint_patterns:
            matches = re.findall(pattern, text_content, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2 and match[0] in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                        api_content.append(f"{match[0]} {match[1]}")
                    else:
                        api_content.append(f"API endpoint: {match[1] if len(match) > 1 else match[0]}")
                else:
                    api_content.append(f"API endpoint: {match}")
        
        # Extract text content
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # ADD API CONTENT BACK TO THE TEXT
        if api_content:
            text += "\n\nAPI ENDPOINTS FOUND:\n" + "\n".join(api_content)
        
        return text
    
    def _preprocess_structured_content(self, content: str) -> str:
        """Preprocess structured content (JSON/YAML)"""
        try:
            # Try to parse as JSON
            data = json.loads(content)
            return json.dumps(data, indent=2)
        except json.JSONDecodeError:
            try:
                # Try to parse as YAML
                data = yaml.safe_load(content)
                return yaml.dump(data, default_flow_style=False)
            except yaml.YAMLError:
                # Return as-is if parsing fails
                return content
    
    def _chunk_large_document(self, content: str, max_chunk_size: int = 8000) -> List[str]:
        """Chunk large documents for LLM processing"""
        if len(content) <= max_chunk_size:
            return [content]
        
        chunks = []
        current_chunk = ""
        
        # Split by lines to preserve structure
        lines = content.split('\n')
        
        for line in lines:
            if len(current_chunk) + len(line) > max_chunk_size:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = line + '\n'
                else:
                    # Single line is too long, split it
                    chunks.append(line[:max_chunk_size])
                    current_chunk = line[max_chunk_size:] + '\n'
            else:
                current_chunk += line + '\n'
        
        # Add remaining content
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        return chunks
    
    async def close(self):
        """Close the session"""
        if self.session:
            await self.session.close() 