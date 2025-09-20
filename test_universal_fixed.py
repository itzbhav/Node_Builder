#!/usr/bin/env python3
"""
Test Universal Platform System - Fixed Version
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_universal_support():
    """Test the system with multiple platforms"""
    
    try:
        from backend.services.direct_claude_generator import DirectClaudeGenerator
        generator = DirectClaudeGenerator()
        
        # Test platforms
        platforms = [
            ('Slack', [{'name': 'chat_postMessage', 'endpoint': '/api/chat.postMessage', 'method': 'POST'}]),
            ('GitHub', [{'name': 'get_repos', 'endpoint': '/user/repos', 'method': 'GET'}]),
            ('Notion', [{'name': 'query_database', 'endpoint': '/v1/databases/query', 'method': 'POST'}])
        ]
        
        results = []
        
        for platform_name, capabilities in platforms:
            print(f"🧪 Testing {platform_name}...")
            
            try:
                result = generator.generate_integration(
                    platform_name,
                    f"https://api.{platform_name.lower()}.com/docs",
                    capabilities
                )
                
                if result['success']:
                    code = result['files'][f"{platform_name.lower()}_integration.py"]
                    quality_checks = {
                        'has_class': f"{platform_name}IntegrationNode" in code,
                        'has_imports': "from ..base import BaseNode" in code,
                        'has_execute': "async def execute" in code,
                        'no_bad_urls': "/api/unknown" not in code
                    }
                    
                    quality = sum(quality_checks.values()) / len(quality_checks) * 100
                    method = result.get('generation_method', 'unknown')
                    
                    results.append({
                        'platform': platform_name,
                        'success': True,
                        'quality': quality,
                        'method': method
                    })
                    
                    print(f"  ✅ Success! Quality: {quality:.1f}% Method: {method}")
                    
                else:
                    results.append({'platform': platform_name, 'success': False})
                    print(f"  ❌ Failed")
                    
            except Exception as e:
                results.append({'platform': platform_name, 'success': False})
                print(f"  ❌ Error: {e}")
        
        # Results
        successful = [r for r in results if r['success']]
        print(f"\n📊 RESULTS: {len(successful)}/{len(results)} platforms successful")
        
        if successful:
            avg_quality = sum(r['quality'] for r in successful) / len(successful)
            print(f"📈 Average Quality: {avg_quality:.1f}%")
            
            claude_count = sum(1 for r in successful if r.get('method') == 'direct_claude')
            template_count = len(successful) - claude_count
            
            if claude_count > 0:
                print(f"🤖 Claude Direct: {claude_count} platforms")
            if template_count > 0:
                print(f"📝 Template Fallback: {template_count} platforms")
        
        return len(successful) == len(results)
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Universal Platform System...")
    
    success = test_universal_support()
    
    if success:
        print("\n🎉 UNIVERSAL SYSTEM WORKING!")
        print("✨ Ready to generate integrations for ANY platform")
    else:
        print("\n⚠️ System needs work")
    
    sys.exit(0 if success else 1)