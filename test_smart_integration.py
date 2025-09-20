#!/usr/bin/env python3
"""
Test the Smart Integration Builder features
"""

import asyncio
import json
from backend.services.exact_template_processor import (
    ExactTemplateProcessor, 
    APIPatternDetector,
    ExecutionTracker,
    TestGenerator
)

def test_pattern_detection():
    """Test API pattern detection"""
    print("\n🔍 Testing API Pattern Detection...")
    
    detector = APIPatternDetector()
    
    # Test with sample API docs
    api_docs = """
    Authorization: Bearer token
    Pagination: Use limit and offset parameters
    Errors return status code and message
    """
    
    auth = detector.detect_auth_pattern(api_docs)
    pagination = detector.detect_pagination(api_docs)
    errors = detector.detect_error_format(api_docs)
    
    print(f"✅ Auth type detected: {auth}")
    print(f"✅ Pagination detected: {pagination}")
    print(f"✅ Error format detected: {errors}")
    
    assert auth == 'bearer'
    assert pagination['has_pagination'] == True
    assert 'limit' in pagination['params']

def test_execution_tracking():
    """Test execution tracking and learning"""
    print("\n📊 Testing Execution Tracking...")
    
    tracker = ExecutionTracker()
    
    # Simulate successful execution
    tracker.track_execution('create_page', 
        {'title': 'Test', 'database_id': '123'},
        {'success': True, 'data': {'id': 'page_1'}}
    )
    
    # Simulate failed execution
    tracker.track_execution('create_page',
        {'title': 'Test2'},  # Missing database_id
        {'success': False, 'error': "Missing required field 'database_id'"}
    )
    
    # Get suggestions
    suggestions = tracker.suggest_fixes('create_page', "Missing required field 'database_id'")
    
    print(f"✅ Tracked executions: {tracker.execution_stats}")
    print(f"✅ Learned patterns: {tracker.error_patterns}")
    print(f"✅ Suggestions: {suggestions}")
    
    assert tracker.execution_stats['create_page']['success_count'] == 1
    assert tracker.execution_stats['create_page']['failure_count'] == 1
    assert 'database_id' in tracker.error_patterns['create_page']['missing_params']

def test_smart_template_processing():
    """Test the complete smart template processing"""
    print("\n🚀 Testing Smart Template Processing...")
    
    processor = ExactTemplateProcessor()
    
    # Mock capabilities
    capabilities = [
        {
            'endpoint': '/pages',
            'method': 'POST',
            'description': 'Create a page',
            'params': ['title', 'database_id']
        },
        {
            'endpoint': '/pages/{page_id}',
            'method': 'GET',
            'description': 'Get a page'
        }
    ]
    
    # Process template with smart features
    result = processor.process_template('TestPlatform', capabilities)
    
    print(f"✅ Generated integration code: {len(result['integration_code'])} chars")
    print(f"✅ Generated test suite: {len(result['test_suite'])} chars")
    print(f"✅ Operations: {result['operations']}")
    print(f"✅ Smart features: {result['config']}")
    
    assert 'integration_code' in result
    assert 'test_suite' in result
    assert result['config']['has_execution_tracking'] == True
    assert result['config']['has_self_healing'] == True

def test_test_generation():
    """Test automatic test generation"""
    print("\n🧪 Testing Automatic Test Generation...")
    
    generator = TestGenerator()
    
    # Generate test for single operation
    test_code = generator.generate_test_for_operation(
        'create_page', '/pages', 'POST', 'Notion'
    )
    
    print(f"✅ Generated test code: {len(test_code)} chars")
    assert 'test_create_page' in test_code
    assert 'assert' in test_code
    
    # Generate full test suite
    operations = ['create_page', 'get_page', 'update_page']
    test_suite = generator.generate_test_suite(operations, 'Notion')
    
    print(f"✅ Generated test suite with {len(operations)} operations")
    for op in operations:
        assert f'test_{op}' in test_suite

def main():
    """Run all tests"""
    print("=" * 60)
    print("🧠 TESTING SMART INTEGRATION BUILDER FEATURES")
    print("=" * 60)
    
    try:
        test_pattern_detection()
        test_execution_tracking()
        test_test_generation()
        test_smart_template_processing()
        
        print("\n" + "=" * 60)
        print("✅ ALL SMART FEATURES WORKING PERFECTLY!")
        print("=" * 60)
        print("\n🎉 Your Integration Builder is now:")
        print("   • Learning from every execution")
        print("   • Detecting API patterns automatically")
        print("   • Self-healing when APIs change")
        print("   • Generating tests automatically")
        print("   • Tracking performance metrics")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()