"""
Endpoint Summarizer
==================
Intelligent summarization and deduplication of discovered API endpoints
to create clean, organized operations for template generation.
"""

import re
from typing import Dict, List, Any, Set, Tuple
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class ConsolidatedOperation:
    """Represents a consolidated API operation"""
    operation_id: str
    name: str
    description: str
    method: str
    path: str
    category: str
    parameters: List[Dict[str, Any]]
    examples: List[Dict[str, Any]]
    is_primary: bool = True  # Primary operations vs variations


class EndpointSummarizer:
    """Smart endpoint summarization and deduplication"""
    
    def __init__(self):
        self.operation_patterns = {
            'list': ['list', 'get_all', 'fetch_all', 'retrieve_all'],
            'get': ['get', 'fetch', 'retrieve', 'find_by_id'],
            'create': ['create', 'add', 'new', 'post'],
            'update': ['update', 'edit', 'modify', 'patch', 'put'],
            'delete': ['delete', 'remove', 'destroy'],
            'search': ['search', 'query', 'find'],
            'action': ['send', 'approve', 'cancel', 'void', 'convert', 'email', 'export', 'import']
        }
        
    def summarize_endpoints(self, endpoints: List[Dict[str, Any]], platform_name: str) -> Dict[str, Any]:
        """Main summarization method"""
        print(f"🔄 Summarizing {len(endpoints)} endpoints for {platform_name}...")
        
        # Step 1: Clean and normalize endpoints
        cleaned_endpoints = self._clean_endpoints(endpoints)
        print(f"   ✅ Cleaned to {len(cleaned_endpoints)} valid endpoints")
        
        # Step 2: Group by resource and operation type
        grouped = self._group_endpoints(cleaned_endpoints)
        print(f"   ✅ Grouped into {len(grouped)} resource categories")
        
        # Step 3: Deduplicate within groups
        deduplicated = self._deduplicate_operations(grouped)
        print(f"   ✅ Deduplicated to core operations")
        
        # Step 4: Create consolidated operations
        operations = self._create_consolidated_operations(deduplicated)
        print(f"   ✅ Created {len(operations)} consolidated operations")
        
        # Step 5: Generate summary stats
        summary = self._generate_summary_stats(operations, platform_name)
        
        return {
            'operations': operations,
            'summary': summary,
            'total_operations': len(operations),
            'categories': list(set(op.category for op in operations))
        }
    
    def _clean_endpoints(self, endpoints: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Clean and validate endpoints"""
        cleaned = []
        seen_paths = set()
        
        for endpoint in endpoints:
            if not isinstance(endpoint, dict):
                continue
                
            # Require basic fields
            if not all(key in endpoint for key in ['method', 'endpoint']):
                continue
                
            # Normalize path
            path = endpoint.get('endpoint', '').strip()
            if not path or path == '/':
                continue
                
            # Create unique key for deduplication
            method = endpoint.get('method', 'GET').upper()
            unique_key = f"{method}:{self._normalize_path(path)}"
            
            if unique_key in seen_paths:
                continue
                
            seen_paths.add(unique_key)
            
            # Clean the endpoint data
            clean_endpoint = {
                'method': method,
                'endpoint': path,
                'operation': endpoint.get('operation', endpoint.get('name', '')),
                'description': endpoint.get('description', ''),
                'category': endpoint.get('category', 'General'),
                'parameters': endpoint.get('parameters', [])
            }
            
            cleaned.append(clean_endpoint)
        
        return cleaned
    
    def _normalize_path(self, path: str) -> str:
        """Normalize path for comparison"""
        # Remove API version prefixes
        path = re.sub(r'^/api/v\d+', '', path)
        path = re.sub(r'^/v\d+', '', path)
        
        # Normalize parameter placeholders
        path = re.sub(r'\{[^}]*_?id\}', '{id}', path)
        path = re.sub(r'\{[^}]*_?uuid\}', '{uuid}', path)
        
        return path.strip('/')
    
    def _group_endpoints(self, endpoints: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """Group endpoints by resource"""
        groups = defaultdict(list)
        
        for endpoint in endpoints:
            resource = self._extract_resource_name(endpoint['endpoint'])
            groups[resource].append(endpoint)
        
        return dict(groups)
    
    def _extract_resource_name(self, path: str) -> str:
        """Extract resource name from path"""
        path = self._normalize_path(path)
        parts = [p for p in path.split('/') if p and not p.startswith('{')]
        
        if not parts:
            return 'general'
            
        # Take the first meaningful part as resource
        resource = parts[0]
        
        # Handle nested resources like /contacts/groups -> contacts
        if len(parts) > 1:
            # Check if it's a sub-resource pattern
            if parts[1] in ['groups', 'categories', 'settings', 'history']:
                resource = f"{parts[0]}_{parts[1]}"
        
        return resource.lower()
    
    def _deduplicate_operations(self, grouped: Dict[str, List[Dict[str, Any]]]) -> Dict[str, List[Dict[str, Any]]]:
        """Remove duplicate operations within each resource group"""
        deduplicated = {}
        
        for resource, endpoints in grouped.items():
            unique_ops = {}
            
            for endpoint in endpoints:
                # Create operation signature
                method = endpoint['method']
                normalized_path = self._normalize_path(endpoint['endpoint'])
                
                # Determine operation type
                op_type = self._classify_operation_type(method, normalized_path, endpoint.get('operation', ''))
                
                # Create unique key
                unique_key = f"{op_type}_{resource}"
                
                # Keep the most descriptive one if duplicate
                if unique_key not in unique_ops:
                    unique_ops[unique_key] = endpoint
                else:
                    # Compare descriptions and keep better one
                    current_desc = unique_ops[unique_key].get('description', '')
                    new_desc = endpoint.get('description', '')
                    if len(new_desc) > len(current_desc):
                        unique_ops[unique_key] = endpoint
            
            deduplicated[resource] = list(unique_ops.values())
        
        return deduplicated
    
    def _classify_operation_type(self, method: str, path: str, operation_name: str) -> str:
        """Classify operation type (CRUD + actions)"""
        method = method.upper()
        path_lower = path.lower()
        op_lower = operation_name.lower()
        
        # Check for specific actions first
        action_keywords = {
            'send': ['send', 'email', 'notify'],
            'approve': ['approve', 'accept'],
            'cancel': ['cancel', 'void', 'abort'],
            'convert': ['convert', 'transform'],
            'export': ['export', 'download'],
            'import': ['import', 'upload'],
            'search': ['search', 'query', 'find'],
            'archive': ['archive'],
            'restore': ['restore', 'unarchive']
        }
        
        for action, keywords in action_keywords.items():
            if any(keyword in op_lower or keyword in path_lower for keyword in keywords):
                return action
        
        # Standard CRUD operations
        if method == 'POST':
            return 'create'
        elif method == 'GET':
            if '{id}' in path or '{uuid}' in path:
                return 'get'
            else:
                return 'list'
        elif method in ['PUT', 'PATCH']:
            return 'update'
        elif method == 'DELETE':
            return 'delete'
        
        return 'action'  # Default for unknown operations
    
    def _create_consolidated_operations(self, deduplicated: Dict[str, List[Dict[str, Any]]]) -> List[ConsolidatedOperation]:
        """Create final consolidated operations"""
        operations = []
        
        for resource, endpoints in deduplicated.items():
            for endpoint in endpoints:
                method = endpoint['method']
                path = endpoint['endpoint']
                operation_name = endpoint.get('operation', '')
                
                # Create clean operation ID
                op_type = self._classify_operation_type(method, path, operation_name)
                operation_id = f"{op_type}_{resource}"
                
                # Create human-readable name
                display_name = self._create_display_name(op_type, resource, endpoint.get('description', ''))
                
                # Create description
                description = self._create_operation_description(endpoint, op_type, resource)
                
                # Determine category
                category = self._determine_category(resource, endpoint.get('category', 'General'))
                
                operation = ConsolidatedOperation(
                    operation_id=operation_id,
                    name=display_name,
                    description=description,
                    method=method,
                    path=path,
                    category=category,
                    parameters=endpoint.get('parameters', []),
                    examples=[]
                )
                
                operations.append(operation)
        
        # Sort operations logically
        return self._sort_operations(operations)
    
    def _create_display_name(self, op_type: str, resource: str, description: str) -> str:
        """Create human-readable display name"""
        resource_name = resource.replace('_', ' ').title()
        
        type_map = {
            'list': f'List {resource_name}',
            'get': f'Get {resource_name.rstrip("s")}',
            'create': f'Create {resource_name.rstrip("s")}',
            'update': f'Update {resource_name.rstrip("s")}',
            'delete': f'Delete {resource_name.rstrip("s")}',
            'search': f'Search {resource_name}',
            'send': f'Send {resource_name.rstrip("s")}',
            'approve': f'Approve {resource_name.rstrip("s")}',
            'cancel': f'Cancel {resource_name.rstrip("s")}',
            'export': f'Export {resource_name}',
            'import': f'Import {resource_name}'
        }
        
        return type_map.get(op_type, f'{op_type.title()} {resource_name}')
    
    def _create_operation_description(self, endpoint: Dict[str, Any], op_type: str, resource: str) -> str:
        """Create operation description"""
        existing_desc = endpoint.get('description', '').strip()
        if existing_desc and len(existing_desc) > 10:
            return existing_desc
        
        # Generate description based on operation type
        resource_name = resource.replace('_', ' ')
        
        desc_map = {
            'list': f'Retrieve all {resource_name} with optional filtering',
            'get': f'Get details of a specific {resource_name.rstrip("s")}',
            'create': f'Create a new {resource_name.rstrip("s")}',
            'update': f'Update an existing {resource_name.rstrip("s")}',
            'delete': f'Delete a {resource_name.rstrip("s")}',
            'search': f'Search for {resource_name} using various criteria',
            'send': f'Send {resource_name.rstrip("s")} to recipients',
            'approve': f'Approve {resource_name.rstrip("s")}',
            'cancel': f'Cancel {resource_name.rstrip("s")}',
            'export': f'Export {resource_name} data',
            'import': f'Import {resource_name} data'
        }
        
        return desc_map.get(op_type, f'{op_type.title()} operation for {resource_name}')
    
    def _determine_category(self, resource: str, existing_category: str) -> str:
        """Determine operation category"""
        if existing_category and existing_category != 'General':
            return existing_category
        
        # Category mapping based on resource name
        category_map = {
            'contacts': 'Contact Management',
            'customers': 'Customer Management',
            'invoices': 'Billing & Invoicing',
            'orders': 'Order Management',
            'payments': 'Payment Processing',
            'subscriptions': 'Subscription Management',
            'tickets': 'Support & Helpdesk',
            'users': 'User Management',
            'organizations': 'Organization Management',
            'reports': 'Analytics & Reports',
            'webhooks': 'Integration & Webhooks',
            'settings': 'Configuration',
            'files': 'File Management',
            'projects': 'Project Management',
            'tasks': 'Task Management'
        }
        
        for key, category in category_map.items():
            if key in resource:
                return category
        
        return 'General Operations'
    
    def _sort_operations(self, operations: List[ConsolidatedOperation]) -> List[ConsolidatedOperation]:
        """Sort operations logically"""
        # Define operation priority
        priority = {
            'list': 1, 'get': 2, 'create': 3, 'update': 4, 'delete': 5,
            'search': 6, 'send': 7, 'approve': 8, 'cancel': 9,
            'export': 10, 'import': 11, 'action': 12
        }
        
        def sort_key(op):
            op_type = op.operation_id.split('_')[0]
            return (op.category, priority.get(op_type, 99), op.operation_id)
        
        return sorted(operations, key=sort_key)
    
    def _generate_summary_stats(self, operations: List[ConsolidatedOperation], platform_name: str) -> Dict[str, Any]:
        """Generate summary statistics"""
        categories = defaultdict(int)
        methods = defaultdict(int)
        operation_types = defaultdict(int)
        
        for op in operations:
            categories[op.category] += 1
            methods[op.method] += 1
            op_type = op.operation_id.split('_')[0]
            operation_types[op_type] += 1
        
        return {
            'platform': platform_name,
            'total_operations': len(operations),
            'categories': dict(categories),
            'methods': dict(methods),
            'operation_types': dict(operation_types),
            'has_crud': all(op_type in operation_types for op_type in ['list', 'get', 'create', 'update', 'delete']),
            'coverage_score': self._calculate_coverage_score(operation_types)
        }
    
    def _calculate_coverage_score(self, operation_types: Dict[str, int]) -> float:
        """Calculate API coverage score (0-100)"""
        base_score = 20  # Base score for having any operations
        
        # CRUD completeness (40 points max)
        crud_ops = ['list', 'get', 'create', 'update', 'delete']
        crud_score = sum(8 for op in crud_ops if op in operation_types)
        
        # Additional operations (30 points max)
        additional_ops = ['search', 'send', 'approve', 'cancel', 'export', 'import']
        additional_score = min(30, sum(5 for op in additional_ops if op in operation_types))
        
        # Operation variety (10 points max)
        variety_score = min(10, len(operation_types))
        
        return min(100, base_score + crud_score + additional_score + variety_score)


def test_endpoint_summarizer():
    """Test the endpoint summarizer with sample data"""
    sample_endpoints = [
        {'method': 'GET', 'endpoint': '/api/v1/contacts', 'operation': 'list_contacts', 'description': 'List all contacts', 'category': 'Contact Management'},
        {'method': 'GET', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'get_contact', 'description': 'Get contact details', 'category': 'Contact Management'},
        {'method': 'POST', 'endpoint': '/api/v1/contacts', 'operation': 'create_contact', 'description': 'Create new contact', 'category': 'Contact Management'},
        {'method': 'PUT', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'update_contact', 'description': 'Update contact', 'category': 'Contact Management'},
        {'method': 'DELETE', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'delete_contact', 'description': 'Delete contact', 'category': 'Contact Management'},
        {'method': 'GET', 'endpoint': '/api/v1/invoices', 'operation': 'list_invoices', 'description': 'List invoices', 'category': 'Billing'},
        {'method': 'POST', 'endpoint': '/api/v1/invoices/{invoice_id}/send', 'operation': 'send_invoice', 'description': 'Send invoice via email', 'category': 'Billing'},
        # Duplicates that should be removed
        {'method': 'GET', 'endpoint': '/v1/contacts', 'operation': 'get_contacts', 'description': 'Retrieve contacts', 'category': 'Contact Management'},
        {'method': 'GET', 'endpoint': '/api/v1/contacts/{id}', 'operation': 'fetch_contact', 'description': 'Fetch contact by ID', 'category': 'Contact Management'},
    ]
    
    summarizer = EndpointSummarizer()
    result = summarizer.summarize_endpoints(sample_endpoints, 'Test Platform')
    
    print("=== Test Results ===")
    print(f"Total operations: {result['total_operations']}")
    print(f"Categories: {result['categories']}")
    print(f"Coverage score: {result['summary']['coverage_score']}")
    
    print("\nOperations:")
    for op in result['operations']:
        print(f"  - {op.operation_id}: {op.name} ({op.method} {op.path})")


if __name__ == "__main__":
    test_endpoint_summarizer()