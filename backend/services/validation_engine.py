"""
Validation Engine
=================
Validates generated code and tests API endpoints.
"""

import ast
import re
import json
import asyncio
import aiohttp
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class ValidationLevel(Enum):
    """Validation severity levels"""
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"
    SUCCESS = "success"


@dataclass
class ValidationResult:
    """Single validation result"""
    level: ValidationLevel
    category: str
    message: str
    line_number: Optional[int] = None
    suggestion: Optional[str] = None


@dataclass
class ValidationReport:
    """Complete validation report"""
    is_valid: bool
    score: float  # 0-100
    results: List[ValidationResult]
    summary: Dict[str, int]
    recommendations: List[str]


class ValidationEngine:
    """
    Validates generated integration code and API functionality
    """
    
    def __init__(self):
        self.required_methods = [
            'get_definition',
            'execute',
            '__init__'
        ]
        
        self.required_imports = [
            'BaseNode',
            'NodeDefinition',
            'Dict',
            'Any'
        ]
        
        self.code_patterns = {
            'error_handling': r'try:.*except.*:',
            'async_await': r'async\s+def.*await\s+',
            'type_hints': r'def\s+\w+\([^)]*:\s*\w+',
            'docstrings': r'""".*?"""',
            'logging': r'(print|logger|log)\(',
        }
    
    def validate_integration(self, 
                            generated_code: str,
                            platform_info: Dict[str, Any],
                            test_endpoint: bool = False) -> ValidationReport:
        """
        Perform complete validation of generated integration
        """
        results = []
        
        # 1. Syntax validation
        syntax_results = self._validate_syntax(generated_code)
        results.extend(syntax_results)
        
        # 2. Structure validation
        structure_results = self._validate_structure(generated_code)
        results.extend(structure_results)
        
        # 3. Import validation
        import_results = self._validate_imports(generated_code)
        results.extend(import_results)
        
        # 4. Method validation
        method_results = self._validate_methods(generated_code)
        results.extend(method_results)
        
        # 5. Best practices validation
        practice_results = self._validate_best_practices(generated_code)
        results.extend(practice_results)
        
        # 6. API endpoint validation (optional)
        if test_endpoint and platform_info:
            api_results = asyncio.run(self._validate_api_endpoints(platform_info))
            results.extend(api_results)
        
        # Calculate score and generate report
        report = self._generate_report(results)
        
        return report
    
    def _validate_syntax(self, code: str) -> List[ValidationResult]:
        """
        Validate Python syntax
        """
        results = []
        
        try:
            ast.parse(code)
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Syntax",
                message="Python syntax is valid"
            ))
        except SyntaxError as e:
            results.append(ValidationResult(
                level=ValidationLevel.ERROR,
                category="Syntax",
                message=f"Syntax error: {str(e)}",
                line_number=e.lineno,
                suggestion="Check for missing colons, parentheses, or indentation"
            ))
        
        return results
    
    def _validate_structure(self, code: str) -> List[ValidationResult]:
        """
        Validate code structure
        """
        results = []
        
        try:
            tree = ast.parse(code)
            
            # Check for class definition
            classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
            
            if not classes:
                results.append(ValidationResult(
                    level=ValidationLevel.ERROR,
                    category="Structure",
                    message="No class definition found",
                    suggestion="Ensure the integration contains a class inheriting from BaseNode"
                ))
            else:
                class_node = classes[0]
                
                # Check inheritance
                if class_node.bases:
                    base_names = [base.id if isinstance(base, ast.Name) else str(base) 
                                 for base in class_node.bases]
                    
                    if 'BaseNode' in base_names:
                        results.append(ValidationResult(
                            level=ValidationLevel.SUCCESS,
                            category="Structure",
                            message=f"Class {class_node.name} properly inherits from BaseNode"
                        ))
                    else:
                        results.append(ValidationResult(
                            level=ValidationLevel.WARNING,
                            category="Structure",
                            message=f"Class {class_node.name} does not inherit from BaseNode",
                            suggestion="Add BaseNode as base class"
                        ))
                
                # Check for methods
                methods = [node.name for node in class_node.body 
                          if isinstance(node, ast.FunctionDef)]
                
                results.append(ValidationResult(
                    level=ValidationLevel.INFO,
                    category="Structure",
                    message=f"Found {len(methods)} methods in class"
                ))
            
        except Exception as e:
            results.append(ValidationResult(
                level=ValidationLevel.ERROR,
                category="Structure",
                message=f"Failed to parse code structure: {str(e)}"
            ))
        
        return results
    
    def _validate_imports(self, code: str) -> List[ValidationResult]:
        """
        Validate required imports
        """
        results = []
        missing_imports = []
        
        for required_import in self.required_imports:
            if required_import not in code:
                missing_imports.append(required_import)
        
        if missing_imports:
            results.append(ValidationResult(
                level=ValidationLevel.WARNING,
                category="Imports",
                message=f"Missing imports: {', '.join(missing_imports)}",
                suggestion="Add missing import statements"
            ))
        else:
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Imports",
                message="All required imports present"
            ))
        
        # Check for aiohttp import
        if 'aiohttp' in code:
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Imports",
                message="Async HTTP client (aiohttp) imported"
            ))
        
        return results
    
    def _validate_methods(self, code: str) -> List[ValidationResult]:
        """
        Validate required methods exist
        """
        results = []
        
        try:
            tree = ast.parse(code)
            classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
            
            if classes:
                class_node = classes[0]
                methods = {node.name: node for node in class_node.body 
                          if isinstance(node, ast.FunctionDef)}
                
                # Check required methods
                for required_method in self.required_methods:
                    if required_method in methods:
                        method_node = methods[required_method]
                        
                        # Check if async
                        is_async = isinstance(method_node, ast.AsyncFunctionDef)
                        
                        if required_method == 'execute' and not is_async:
                            results.append(ValidationResult(
                                level=ValidationLevel.WARNING,
                                category="Methods",
                                message=f"Method '{required_method}' should be async",
                                suggestion="Add 'async' keyword to execute method"
                            ))
                        else:
                            results.append(ValidationResult(
                                level=ValidationLevel.SUCCESS,
                                category="Methods",
                                message=f"Method '{required_method}' found and valid"
                            ))
                        
                        # Check for docstring
                        if ast.get_docstring(method_node):
                            results.append(ValidationResult(
                                level=ValidationLevel.SUCCESS,
                                category="Documentation",
                                message=f"Method '{required_method}' has docstring"
                            ))
                    else:
                        results.append(ValidationResult(
                            level=ValidationLevel.ERROR,
                            category="Methods",
                            message=f"Required method '{required_method}' not found",
                            suggestion=f"Implement the '{required_method}' method"
                        ))
                
        except Exception as e:
            results.append(ValidationResult(
                level=ValidationLevel.ERROR,
                category="Methods",
                message=f"Failed to validate methods: {str(e)}"
            ))
        
        return results
    
    def _validate_best_practices(self, code: str) -> List[ValidationResult]:
        """
        Validate coding best practices
        """
        results = []
        
        # Check for error handling
        if re.search(self.code_patterns['error_handling'], code, re.DOTALL):
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Best Practices",
                message="Error handling implemented"
            ))
        else:
            results.append(ValidationResult(
                level=ValidationLevel.WARNING,
                category="Best Practices",
                message="No error handling found",
                suggestion="Add try-except blocks for error handling"
            ))
        
        # Check for async/await usage
        if re.search(self.code_patterns['async_await'], code, re.DOTALL):
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Best Practices",
                message="Async/await pattern used"
            ))
        
        # Check for type hints
        type_hint_count = len(re.findall(self.code_patterns['type_hints'], code))
        if type_hint_count > 0:
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Best Practices",
                message=f"Type hints used ({type_hint_count} found)"
            ))
        else:
            results.append(ValidationResult(
                level=ValidationLevel.INFO,
                category="Best Practices",
                message="Consider adding type hints",
                suggestion="Add type hints to improve code readability"
            ))
        
        # Check for docstrings
        docstring_count = len(re.findall(self.code_patterns['docstrings'], code, re.DOTALL))
        if docstring_count > 0:
            results.append(ValidationResult(
                level=ValidationLevel.SUCCESS,
                category="Documentation",
                message=f"Docstrings present ({docstring_count} found)"
            ))
        
        # Check for hardcoded values
        hardcoded_patterns = [
            r'["\']https?://[^"\']+["\']',  # URLs
            r'["\'][a-zA-Z0-9]{20,}["\']',   # API keys
        ]
        
        hardcoded_found = False
        for pattern in hardcoded_patterns:
            if re.search(pattern, code):
                hardcoded_found = True
                break
        
        if hardcoded_found:
            results.append(ValidationResult(
                level=ValidationLevel.WARNING,
                category="Security",
                message="Possible hardcoded values detected",
                suggestion="Move hardcoded values to configuration"
            ))
        
        # Check code length
        lines = code.split('\n')
        if len(lines) > 1000:
            results.append(ValidationResult(
                level=ValidationLevel.INFO,
                category="Best Practices",
                message=f"Code is quite long ({len(lines)} lines)",
                suggestion="Consider splitting into multiple modules"
            ))
        
        return results
    
    async def _validate_api_endpoints(self, platform_info: Dict[str, Any]) -> List[ValidationResult]:
        """
        Validate API endpoints are reachable
        """
        results = []
        base_url = platform_info.get('base_url', '')
        
        if not base_url:
            results.append(ValidationResult(
                level=ValidationLevel.WARNING,
                category="API",
                message="No base URL found for API validation"
            ))
            return results
        
        try:
            async with aiohttp.ClientSession() as session:
                # Test base URL
                async with session.get(base_url, timeout=5) as response:
                    if response.status < 500:
                        results.append(ValidationResult(
                            level=ValidationLevel.SUCCESS,
                            category="API",
                            message=f"Base URL {base_url} is reachable"
                        ))
                    else:
                        results.append(ValidationResult(
                            level=ValidationLevel.WARNING,
                            category="API",
                            message=f"Base URL returned status {response.status}"
                        ))
                
                # Test a sample endpoint if available
                endpoints = platform_info.get('endpoints', [])
                if endpoints and len(endpoints) > 0:
                    test_endpoint = endpoints[0]
                    test_url = f"{base_url}{test_endpoint.get('path', '')}"
                    
                    try:
                        async with session.get(test_url, timeout=5) as response:
                            if response.status == 401:
                                results.append(ValidationResult(
                                    level=ValidationLevel.SUCCESS,
                                    category="API",
                                    message="API endpoint requires authentication (expected)"
                                ))
                            elif response.status < 500:
                                results.append(ValidationResult(
                                    level=ValidationLevel.SUCCESS,
                                    category="API",
                                    message=f"Test endpoint {test_endpoint.get('path')} responded"
                                ))
                    except:
                        pass
                        
        except Exception as e:
            results.append(ValidationResult(
                level=ValidationLevel.WARNING,
                category="API",
                message=f"Could not validate API: {str(e)}"
            ))
        
        return results
    
    def _generate_report(self, results: List[ValidationResult]) -> ValidationReport:
        """
        Generate validation report from results
        """
        # Count by level
        summary = {
            'errors': 0,
            'warnings': 0,
            'info': 0,
            'success': 0
        }
        
        for result in results:
            if result.level == ValidationLevel.ERROR:
                summary['errors'] += 1
            elif result.level == ValidationLevel.WARNING:
                summary['warnings'] += 1
            elif result.level == ValidationLevel.INFO:
                summary['info'] += 1
            elif result.level == ValidationLevel.SUCCESS:
                summary['success'] += 1
        
        # Calculate score
        total_checks = len(results)
        if total_checks == 0:
            score = 0
        else:
            # Weighted scoring
            score = (
                (summary['success'] * 100) +
                (summary['info'] * 80) +
                (summary['warnings'] * 40) -
                (summary['errors'] * 100)
            ) / total_checks
            
            # Clamp between 0 and 100
            score = max(0, min(100, score))
        
        # Generate recommendations
        recommendations = []
        
        if summary['errors'] > 0:
            recommendations.append("Fix all errors before deploying")
        
        if summary['warnings'] > 3:
            recommendations.append("Address warnings to improve code quality")
        
        if score < 70:
            recommendations.append("Consider reviewing the generated code manually")
        
        if score >= 90:
            recommendations.append("Code is ready for testing")
        
        # Determine if valid
        is_valid = summary['errors'] == 0 and score >= 60
        
        return ValidationReport(
            is_valid=is_valid,
            score=score,
            results=results,
            summary=summary,
            recommendations=recommendations
        )
    
    def format_report(self, report: ValidationReport) -> str:
        """
        Format validation report as readable text
        """
        output = []
        output.append("=" * 60)
        output.append("VALIDATION REPORT")
        output.append("=" * 60)
        output.append(f"\n✓ Valid: {report.is_valid}")
        output.append(f"Score: {report.score:.1f}/100")
        output.append("")
        
        output.append("Summary:")
        output.append(f"  ✅ Success: {report.summary['success']}")
        output.append(f"  ℹ️  Info: {report.summary['info']}")
        output.append(f"  ⚠️  Warnings: {report.summary['warnings']}")
        output.append(f"  ❌ Errors: {report.summary['errors']}")
        output.append("")
        
        if report.results:
            output.append("Details:")
            for result in report.results:
                icon = {
                    ValidationLevel.SUCCESS: "✅",
                    ValidationLevel.INFO: "ℹ️",
                    ValidationLevel.WARNING: "⚠️",
                    ValidationLevel.ERROR: "❌"
                }.get(result.level, "")
                
                output.append(f"  {icon} [{result.category}] {result.message}")
                
                if result.suggestion:
                    output.append(f"     → {result.suggestion}")
        
        if report.recommendations:
            output.append("")
            output.append("Recommendations:")
            for rec in report.recommendations:
                output.append(f"  • {rec}")
        
        output.append("")
        output.append("=" * 60)
        
        return "\n".join(output)


# Test function
def test_validation():
    """Test the validation engine"""
    validator = ValidationEngine()
    
    # Sample generated code
    sample_code = '''"""
Test Integration Node
"""

from typing import Dict, Any
from ..base import BaseNode, NodeDefinition

class TestIntegrationNode(BaseNode):
    """Test integration node"""
    
    def get_definition(self) -> NodeDefinition:
        """Get node definition"""
        return NodeDefinition(
            id="test_integration",
            name="Test Integration"
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute operation"""
        try:
            # Implementation here
            return {'success': True}
        except Exception as e:
            return {'error': str(e)}
'''
    
    # Validate
    report = validator.validate_integration(
        sample_code,
        {'base_url': 'https://api.example.com'},
        test_endpoint=False
    )
    
    # Print report
    print(validator.format_report(report))
    
    return report


if __name__ == "__main__":
    test_validation()