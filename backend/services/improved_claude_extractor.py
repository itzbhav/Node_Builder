"""
Improved Claude API Extractor
==============================
Enhanced extraction that gets ALL endpoints through comprehensive prompting
"""

import os
import json
import time
from typing import Dict, List, Any, Optional
from datetime import datetime
import anthropic

class ImprovedClaudeExtractor:
    """
    Improved Claude extraction that discovers ALL endpoints through:
    1. Category-based comprehensive prompting
    2. Multi-pass extraction for different sections
    3. Explicit prompting for all CRUD operations
    4. Pattern-based completion for missing endpoints
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDE_API_KEY")
        self.client = None
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)
            print("✅ Improved Claude Extractor initialized")
        else:
            print("⚠️ No Claude API key found")
    
    def extract_comprehensive_endpoints(self, platform_name: str) -> Dict[str, Any]:
        """
        Extract ALL endpoints using comprehensive multi-pass strategy
        """
        if not self.client:
            return {
                'success': False,
                'error': 'Claude API not available',
                'endpoints': []
            }
        
        print(f"\n🧠 Comprehensive Claude Extraction for {platform_name}")
        print("=" * 60)
        
        all_endpoints = []
        
        # Step 1: Get platform-specific categories
        categories = self._get_platform_categories(platform_name)
        print(f"📋 Identified {len(categories)} categories for {platform_name}")
        
        # Step 2: Extract endpoints for each category
        for category in categories:
            print(f"   🔍 Extracting {category} endpoints...")
            category_endpoints = self._extract_category_endpoints(platform_name, category)
            all_endpoints.extend(category_endpoints)
            time.sleep(0.5)  # Rate limiting
        
        # Step 3: Get any additional/special endpoints
        print(f"   🔍 Extracting special operations...")
        special_endpoints = self._extract_special_endpoints(platform_name)
        all_endpoints.extend(special_endpoints)
        
        # Step 4: Perform deep discovery for missing endpoints
        print(f"   🔍 Performing deep discovery for comprehensive coverage...")
        deep_endpoints = self._perform_deep_discovery(platform_name, all_endpoints)
        all_endpoints.extend(deep_endpoints)
        
        # Step 5: Deduplicate
        unique_endpoints = self._deduplicate_endpoints(all_endpoints)
        
        print(f"\n✅ Total unique endpoints extracted: {len(unique_endpoints)}")
        
        return {
            'success': True,
            'platform': platform_name,
            'endpoints': unique_endpoints,
            'total_count': len(unique_endpoints),
            'extraction_method': 'improved_claude_comprehensive',
            'categories': categories,
            'extracted_at': datetime.now().isoformat()
        }
    
    def _get_platform_categories(self, platform_name: str) -> List[str]:
        """
        Get all resource categories for the platform
        """
        # Special handling for known platforms
        if 'zoho' in platform_name.lower() and 'books' in platform_name.lower():
            return [
                'invoices', 'estimates', 'contacts', 'items', 'bills', 
                'expenses', 'bankaccounts', 'customerpayments', 'reports',
                'taxes', 'purchaseorders', 'salesorders', 'creditnotes',
                'journals', 'chartofaccounts', 'projects', 'recurringinvoices',
                'vendors', 'timesheets', 'retainerinvoices', 'warehouses'
            ]
        
        # For other platforms, ask Claude
        try:
            prompt = f"""
            List ALL the main resource categories/modules for {platform_name} API.
            
            For example:
            - For accounting software: invoices, bills, expenses, contacts, items, payments, reports, taxes, projects, etc.
            - For CRM: contacts, leads, deals, companies, activities, pipelines, etc.
            - For communication: messages, channels, users, files, reactions, etc.
            
            For {platform_name}, list EVERY category/module that has API endpoints.
            Return as a JSON array of strings (lowercase, no spaces).
            Be COMPREHENSIVE - include all categories, not just the main ones.
            """
            
            response = self._call_claude(prompt, max_tokens=2000)
            categories = self._parse_json_response(response)
            
            if not categories:
                # Fallback to generic categories
                categories = self._get_generic_categories(platform_name)
            
            return categories
            
        except Exception as e:
            print(f"⚠️ Failed to get categories: {e}")
            return self._get_generic_categories(platform_name)
    
    def _extract_category_endpoints(self, platform_name: str, category: str) -> List[Dict]:
        """
        Extract ALL endpoints for a specific category
        """
        try:
            prompt = f"""
            List ALL REAL, DOCUMENTED API endpoints for '{category}' from the official {platform_name} API documentation.
            
            Include ALL documented endpoints:
            - REAL CRUD operations (POST /{category}, GET /{category}/{{id}}, PUT /{category}/{{id}}, DELETE /{category}/{{id}})
            - Workflow actions (send, approve, convert, void, email, mark as paid, etc.)
            - Business operations (export, import, bulk operations, templates)
            - Status changes and state management
            - File operations and attachments
            - Relationship management
            
            ONLY include endpoints that actually exist in the official {platform_name} API documentation.
            DO NOT make up generic patterns - use the real documented paths.
            
            For each documented endpoint provide:
            {{
                "endpoint": "/real/documented/path",
                "method": "GET|POST|PUT|DELETE|PATCH", 
                "operation": "clear_operation_name",
                "description": "what this endpoint does",
                "category": "{category}"
            }}
            
            Return as JSON array with ALL documented endpoints for {category}.
            If you're unsure about specific endpoints, return an empty array [].
            """
            
            response = self._call_claude(prompt, max_tokens=3000)
            endpoints = self._parse_json_response(response)
            
            # Validate and clean endpoints - NO GENERIC FALLBACKS
            if not endpoints or not isinstance(endpoints, list):
                # Return empty if no real endpoints found - don't generate generic ones
                return []
            else:
                # Clean and validate each endpoint
                valid_endpoints = []
                for endpoint in endpoints:
                    if isinstance(endpoint, dict):
                        # Ensure required fields exist
                        if 'category' not in endpoint:
                            endpoint['category'] = category
                        if 'operation' not in endpoint:
                            endpoint['operation'] = self._generate_operation_name(
                                endpoint.get('method', 'GET'),
                                endpoint.get('endpoint', f'/{category}')
                            )
                        valid_endpoints.append(endpoint)
                    # Skip non-dict items (strings, etc.)
                
                endpoints = valid_endpoints  # NO fallback to generic CRUD
            
            return endpoints
            
        except Exception as e:
            print(f"      ⚠️ Failed to extract {category}: {e}")
            return []  # Return empty instead of generic CRUD
    
    def _extract_special_endpoints(self, platform_name: str) -> List[Dict]:
        """
        Extract special/unique endpoints that might not fit in categories
        """
        try:
            prompt = f"""
            List ALL REAL, DOCUMENTED special API endpoints for {platform_name} from official documentation that don't fit in standard resource categories.
            
            Include all documented special endpoints:
            - Authentication and authorization endpoints  
            - Webhook management (create/delete/list webhooks)
            - Bulk operations (bulk import/export, batch processing)
            - Report generation and analytics
            - Email/notification sending
            - Template and automation features
            - Search across multiple resources
            - System information and health checks
            - File upload/download operations
            - Organization/account management
            
            ONLY include endpoints that actually exist in the official {platform_name} API documentation.
            DO NOT make up endpoints - use real documented paths only.
            
            Format as JSON array with endpoint, method, operation, and description.
            If you don't know the real special endpoints for {platform_name}, return empty array [].
            """
            
            response = self._call_claude(prompt, max_tokens=2000)
            endpoints = self._parse_json_response(response)
            
            return endpoints if endpoints else []
            
        except Exception as e:
            print(f"      ⚠️ Failed to extract special endpoints: {e}")
            return []
    
    def _perform_deep_discovery(self, platform_name: str, existing_endpoints: List[Dict]) -> List[Dict]:
        """
        Perform deep discovery to find missing endpoints that category-based extraction missed
        """
        if not self.client:
            return []
        
        try:
            # Analyze what we have so far
            existing_paths = [ep.get('endpoint', '') for ep in existing_endpoints]
            existing_operations = [ep.get('operation', '') for ep in existing_endpoints]
            
            prompt = f"""
            I have extracted {len(existing_endpoints)} endpoints for {platform_name} so far:
            {existing_paths[:10]}...
            
            Based on the official {platform_name} API documentation, what ADDITIONAL endpoints am I missing?
            
            Analyze these common endpoint patterns that APIs often have:
            
            1. **Advanced Query Endpoints**: /search, /advanced-search, /filter, /query
            2. **Bulk Operations**: /bulk, /batch, /import, /export
            3. **Status/State Changes**: /approve, /reject, /archive, /activate, /deactivate
            4. **Workflow Actions**: /send, /submit, /process, /cancel, /complete
            5. **File Operations**: /upload, /download, /attachments, /files
            6. **Reports**: /reports, /analytics, /summary, /statistics
            7. **Templates**: /templates, /presets, /defaults
            8. **Relations**: /relationships, /associations, /links
            9. **Permissions**: /permissions, /access, /sharing
            10. **Webhooks**: /webhooks, /notifications, /events
            
            Find ALL REAL documented endpoints I'm missing. Be comprehensive - aim for 50+ additional endpoints if they exist.
            
            Return JSON array of missing endpoints with: endpoint, method, operation, description, category.
            If no additional endpoints exist, return empty array [].
            """
            
            response = self._call_claude(prompt, max_tokens=4000)
            additional_endpoints = self._parse_json_response(response)
            
            print(f"      🔍 Deep discovery found {len(additional_endpoints)} additional endpoints")
            
            return additional_endpoints if additional_endpoints else []
            
        except Exception as e:
            print(f"      ⚠️ Deep discovery failed: {e}")
            return []
    
    def _ensure_crud_completeness(self, endpoints: List[Dict], categories: List[str]) -> List[Dict]:
        """
        Ensure all categories have complete CRUD operations
        """
        existing_ops = set()
        for ep in endpoints:
            if 'operation' in ep:
                existing_ops.add(ep['operation'])
        
        # Add missing CRUD operations
        for category in categories:
            singular = category[:-1] if category.endswith('s') else category
            
            crud_ops = [
                (f'list_{category}', 'GET', f'/{category}', f'List all {category}'),
                (f'create_{singular}', 'POST', f'/{category}', f'Create a new {singular}'),
                (f'get_{singular}', 'GET', f'/{category}/{{{singular}_id}}', f'Get {singular} details'),
                (f'update_{singular}', 'PUT', f'/{category}/{{{singular}_id}}', f'Update {singular}'),
                (f'delete_{singular}', 'DELETE', f'/{category}/{{{singular}_id}}', f'Delete {singular}'),
            ]
            
            for op_name, method, path, desc in crud_ops:
                if op_name not in existing_ops:
                    endpoints.append({
                        'operation': op_name,
                        'method': method,
                        'endpoint': path,
                        'description': desc,
                        'category': category
                    })
        
        return endpoints
    
    def _generate_crud_endpoints(self, category: str) -> List[Dict]:
        """
        Generate standard CRUD endpoints for a category
        """
        singular = category[:-1] if category.endswith('s') else category
        
        return [
            {
                'endpoint': f'/{category}',
                'method': 'GET',
                'operation': f'list_{category}',
                'description': f'List all {category}',
                'category': category
            },
            {
                'endpoint': f'/{category}',
                'method': 'POST',
                'operation': f'create_{singular}',
                'description': f'Create a new {singular}',
                'category': category
            },
            {
                'endpoint': f'/{category}/{{{singular}_id}}',
                'method': 'GET',
                'operation': f'get_{singular}',
                'description': f'Get {singular} details',
                'category': category
            },
            {
                'endpoint': f'/{category}/{{{singular}_id}}',
                'method': 'PUT',
                'operation': f'update_{singular}',
                'description': f'Update {singular}',
                'category': category
            },
            {
                'endpoint': f'/{category}/{{{singular}_id}}',
                'method': 'DELETE',
                'operation': f'delete_{singular}',
                'description': f'Delete {singular}',
                'category': category
            }
        ]
    
    def _get_generic_categories(self, platform_name: str) -> List[str]:
        """
        Get generic categories based on platform type
        """
        platform_lower = platform_name.lower()
        
        if any(word in platform_lower for word in ['book', 'account', 'invoice', 'billing']):
            return ['invoices', 'contacts', 'items', 'payments', 'expenses', 'reports']
        elif any(word in platform_lower for word in ['crm', 'sales', 'customer']):
            return ['contacts', 'leads', 'deals', 'companies', 'activities', 'pipelines']
        elif any(word in platform_lower for word in ['chat', 'message', 'communication']):
            return ['messages', 'channels', 'users', 'files', 'reactions']
        else:
            return ['users', 'data', 'files', 'settings', 'reports']
    
    def _call_claude(self, prompt: str, max_tokens: int = 2000) -> str:
        """
        Call Claude API with retry logic
        """
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=max_tokens,
                    temperature=0,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text.strip()
                
            except Exception as e:
                if "overloaded" in str(e).lower() and attempt < max_retries - 1:
                    wait_time = 2 ** (attempt + 1)
                    print(f"      ⏳ API overloaded, waiting {wait_time}s...")
                    time.sleep(wait_time)
                elif attempt == max_retries - 1:
                    raise
                else:
                    raise
    
    def _parse_json_response(self, response: str) -> Optional[Any]:
        """
        Parse JSON from Claude's response with robust error handling
        """
        try:
            # Extract JSON from code blocks
            if '```json' in response:
                response = response.split('```json')[1].split('```')[0]
            elif '```' in response:
                response = response.split('```')[1].split('```')[0]
            
            # Clean and parse
            response = response.strip()
            
            # Try to find JSON array or object in the response
            import re
            json_match = re.search(r'(\[.*\]|\{.*\})', response, re.DOTALL)
            if json_match:
                response = json_match.group(1)
            
            parsed = json.loads(response)
            
            # Validate that we got what we expected
            if isinstance(parsed, list):
                return parsed
            elif isinstance(parsed, dict) and 'endpoints' in parsed:
                return parsed['endpoints']
            elif isinstance(parsed, dict):
                return [parsed]  # Single endpoint as array
            else:
                return None
            
        except json.JSONDecodeError as e:
            print(f"      ⚠️ JSON parse error: {e}")
            # Try to extract individual JSON objects from multi-line response
            lines = response.split('\n')
            endpoints = []
            for line in lines:
                line = line.strip()
                if line.startswith('{') and line.endswith('}'):
                    try:
                        endpoint = json.loads(line)
                        endpoints.append(endpoint)
                    except:
                        continue
            return endpoints if endpoints else None
        except Exception as e:
            print(f"      ⚠️ JSON parse error: {e}")
            return None
    
    def _generate_operation_name(self, method: str, path: str) -> str:
        """
        Generate operation name from method and path
        """
        parts = path.strip('/').split('/')
        resource = parts[0] if parts else 'resource'
        
        # Remove special characters
        resource = ''.join(c if c.isalnum() else '_' for c in resource)
        
        # Map method to action
        action_map = {
            'GET': 'get' if '{' in path else 'list',
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'update',
            'DELETE': 'delete'
        }
        
        action = action_map.get(method.upper(), method.lower())
        
        # Singularize for non-list operations
        if action != 'list' and resource.endswith('s'):
            resource = resource[:-1]
        
        return f"{action}_{resource}"
    
    def _deduplicate_endpoints(self, endpoints: List[Dict]) -> List[Dict]:
        """
        Remove duplicate endpoints with improved logic
        """
        seen = set()
        unique = []
        
        for endpoint in endpoints:
            # Normalize the endpoint path for better deduplication
            path = endpoint.get('endpoint', '')
            method = endpoint.get('method', 'GET')
            
            # Normalize path parameters to catch duplicates like {id} vs {invoice_id}
            normalized_path = path
            # Replace specific ID parameters with generic {id} for deduplication
            import re
            normalized_path = re.sub(r'\{[^}]*_id\}', '{id}', normalized_path)
            normalized_path = re.sub(r'\{[^}]*ID\}', '{id}', normalized_path)
            
            # Remove API version prefixes for deduplication
            normalized_path = re.sub(r'^/api/v\d+', '', normalized_path)
            normalized_path = normalized_path.strip('/')
            
            key = f"{method}:{normalized_path}"
            
            if key not in seen:
                seen.add(key)
                unique.append(endpoint)
            else:
                # If duplicate found, keep the one with better description
                for i, existing in enumerate(unique):
                    existing_path = existing.get('endpoint', '')
                    existing_method = existing.get('method', 'GET')
                    existing_normalized = re.sub(r'\{[^}]*_id\}', '{id}', existing_path)
                    existing_normalized = re.sub(r'\{[^}]*ID\}', '{id}', existing_normalized)
                    existing_normalized = re.sub(r'^/api/v\d+', '', existing_normalized)
                    existing_normalized = existing_normalized.strip('/')
                    existing_key = f"{existing_method}:{existing_normalized}"
                    
                    if existing_key == key:
                        # Replace if current has better description
                        if len(endpoint.get('description', '')) > len(existing.get('description', '')):
                            unique[i] = endpoint
                        break
        
        return unique


# Test function
def test_improved_extractor():
    """Test the improved extractor"""
    extractor = ImprovedClaudeExtractor()
    
    # Test with Zoho Books
    result = extractor.extract_comprehensive_endpoints("Zoho Books")
    
    if result['success']:
        print(f"\n📊 Extraction Results:")
        print(f"Total endpoints: {result['total_count']}")
        print(f"Categories: {result.get('categories', [])}")
        
        # Group by category
        by_category = {}
        for ep in result['endpoints']:
            cat = ep.get('category', 'other')
            if cat not in by_category:
                by_category[cat] = []
            by_category[cat].append(ep)
        
        print(f"\nEndpoints by category:")
        for cat, eps in sorted(by_category.items()):
            print(f"  {cat}: {len(eps)} endpoints")
    else:
        print(f"❌ Extraction failed: {result.get('error')}")


if __name__ == "__main__":
    test_improved_extractor()