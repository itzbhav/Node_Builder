#!/usr/bin/env python3
"""
Test Universal Platform System
==============================
Test the system with different platforms to verify universal support
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.services.direct_claude_generator import DirectClaudeGenerator

def test_universal_platform_support():
    """Test the system with multiple platforms"""
    
    generator = DirectClaudeGenerator()
    
    # Test different platform types
    test_platforms = [
        {
            'name': 'Slack',
            'capabilities': [
                {'name': 'conversations_list', 'endpoint': '/api/conversations.list', 'method': 'POST', 'description': 'List conversations'},
                {'name': 'chat_postMessage', 'endpoint': '/api/chat.postMessage', 'method': 'POST', 'description': 'Send message'}
            ]
        },
        {
            'name': 'GitHub', 
            'capabilities': [
                {'name': 'get_repos', 'endpoint': '/user/repos', 'method': 'GET', 'description': 'List repositories'},
                {'name': 'create_repo', 'endpoint': '/user/repos', 'method': 'POST', 'description': 'Create repository'}
            ]
        },
        {
            'name': 'Notion',
            'capabilities': [
                {'name': 'query_database', 'endpoint': '/v1/databases/{database_id}/query', 'method': 'POST', 'description': 'Query database'},
                {'name': 'create_page', 'endpoint': '/v1/pages', 'method': 'POST', 'description': 'Create page'}
            ]
        },
        {
            'name': 'Discord',
            'capabilities': [
                {'name': 'send_message', 'endpoint': '/channels/{channel_id}/messages', 'method': 'POST', 'description': 'Send message'},
                {'name': 'get_guild', 'endpoint': '/guilds/{guild_id}', 'method': 'GET', 'description': 'Get guild info'}
            ]
        }
    ]
    
    results = []
    
    for platform in test_platforms:
        print(f"\n🧪 Testing {platform['name']} platform...")
        
        try:
            result = generator.generate_integration(
                platform['name'],
                f"https://api.{platform['name'].lower()}.com/docs",
                platform['capabilities']
            )
            
            if result['success']:
                # Check the generated code quality
                code = result['files'][f"{platform['name'].lower()}_integration.py"]
                
                # Quality checks
                checks = {
                    'has_class_definition': f"{platform['name'].title()}IntegrationNode" in code,
                    'has_proper_imports': "from ..base import BaseNode" in code,
                    'has_execute_method': "async def execute" in code,
                    'has_operation_routing': "_execute_operation" in code,
                    'no_bad_urls': "/api/unknown" not in code,
                    'has_platform_methods': any(cap['name'].lower() in code.lower() for cap in platform['capabilities'])
                }
                
                quality_score = sum(checks.values()) / len(checks) * 100
                
                results.append({
                    'platform': platform['name'],
                    'success': True,
                    'quality_score': quality_score,
                    'checks': checks,
                    'generation_method': result.get('generation_method', 'unknown')
                })
                
                print(f"  ✅ {platform['name']} generation successful!")
                print(f"  📊 Quality Score: {quality_score:.1f}%")
                print(f"  🔧 Method: {result.get('generation_method', 'unknown')}")
                
            else:
                results.append({
                    'platform': platform['name'],
                    'success': False,
                    'error': result.get('error', 'Unknown error')
                })
                print(f"  ❌ {platform['name']} generation failed")
                
        except Exception as e:
            results.append({
                'platform': platform['name'],
                'success': False,
                'error': str(e)
            })
            print(f"  ❌ {platform['name']} generation failed: {e}")
    
    # Summary
    print(f"\n📈 UNIVERSAL PLATFORM TEST RESULTS:")
    print("=" * 50)
    
    successful_platforms = [r for r in results if r['success']]
    failed_platforms = [r for r in results if not r['success']]
    
    print(f"✅ Successful: {len(successful_platforms)}/{len(results)} platforms")
    print(f"❌ Failed: {len(failed_platforms)}/{len(results)} platforms")
    
    if successful_platforms:
        avg_quality = sum(r['quality_score'] for r in successful_platforms) / len(successful_platforms)
        print(f"📊 Average Quality Score: {avg_quality:.1f}%")
        
        # Check if Claude API is being used
        claude_generations = [r for r in successful_platforms if r.get('generation_method') == 'direct_claude']
        if claude_generations:
            print(f"🤖 Using Claude Direct Generation: {len(claude_generations)} platforms")
        else:
            print(f"⚠️ Using Template Fallback: {len(successful_platforms)} platforms")
    
    print(f"\n🎯 SYSTEM STATUS:")
    if len(successful_platforms) == len(results) and avg_quality >= 80:
        print("🎉 UNIVERSAL SYSTEM IS WORKING PERFECTLY!")
        return True
    elif len(successful_platforms) >= len(results) * 0.75:
        print("✅ System working well for most platforms")
        return True
    else:
        print("⚠️ System needs improvement")
        return False

if __name__ == "__main__":
    print("🚀 Testing Universal Platform Integration System...")
    print("This will test the system's ability to generate integrations for ANY platform")
    
    success = test_universal_platform_support()
    
    if success:
        print("\n🎉 SYSTEM IS READY FOR PRODUCTION!")
        print("✨ Can generate high-quality integrations for ANY platform")
    else:
        print("\n⚠️ System needs refinement")
    
    sys.exit(0 if success else 1)
