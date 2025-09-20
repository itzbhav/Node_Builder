#!/usr/bin/env python3
"""
Test the new Claude-based API extraction system
"""

import os
import sys
import json
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set the API key
# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

from backend.services.claude_api_extractor import ClaudeAPIExtractor
from backend.services.direct_claude_generator import DirectClaudeGenerator

def test_extraction():
    """Test the extraction of real API endpoints"""
    
    print("🚀 Testing Claude-Based API Extraction System")
    print("=" * 60)
    
    extractor = ClaudeAPIExtractor()
    
    # Test platforms
    platforms = [
        ('Slack', 'https://api.slack.com/methods'),
        ('Notion', 'https://developers.notion.com/reference'),
        ('Discord', None),
        ('GitHub', None)
    ]
    
    for platform, url in platforms:
        print(f"\n📝 Testing {platform} API extraction...")
        
        # Extract endpoints
        result = extractor.extract_api_endpoints(platform, url)
        
        if result.get('success'):
            endpoints = result.get('endpoints', [])
            print(f"✅ Extracted {len(endpoints)} endpoints")
            print(f"   Base URL: {result.get('base_url')}")
            
            # Show first 10 endpoints
            print(f"\n   First 10 endpoints:")
            for i, ep in enumerate(endpoints[:10], 1):
                print(f"   {i:2}. {ep['method']:6} {ep['path']}")
                print(f"       Name: {ep['name']}")
                print(f"       Desc: {ep['description'][:60]}...")
            
            # Check for real endpoints
            if platform == 'Slack':
                real_endpoints = ['chat.postMessage', 'conversations.list', 'users.list']
                found = []
                for real in real_endpoints:
                    for ep in endpoints:
                        if real in ep.get('path', ''):
                            found.append(real)
                            break
                
                if found:
                    print(f"\n   ✓ Found real Slack endpoints: {', '.join(found)}")
                else:
                    print(f"\n   ⚠️ Missing expected Slack endpoints")
            
            elif platform == 'Notion':
                real_endpoints = ['/v1/pages', '/v1/databases', '/v1/blocks']
                found = []
                for real in real_endpoints:
                    for ep in endpoints:
                        if real in ep.get('path', ''):
                            found.append(real)
                            break
                
                if found:
                    print(f"\n   ✓ Found real Notion endpoints: {', '.join(found)}")
                else:
                    print(f"\n   ⚠️ Missing expected Notion endpoints")
        
        else:
            print(f"❌ Extraction failed: {result.get('error')}")
    
    print("\n" + "=" * 60)
    print("✅ Extraction test complete!")
    
    # Now test code generation with real endpoints
    print("\n🔨 Testing Code Generation with Real Endpoints...")
    print("=" * 60)
    
    generator = DirectClaudeGenerator()
    
    # Generate Slack integration
    print("\n📝 Generating Slack integration...")
    result = generator.generate_integration('Slack', 'https://api.slack.com/methods', [])
    
    if result.get('success'):
        print(f"✅ Generated Slack integration")
        print(f"   Method: {result.get('generation_method')}")
        print(f"   Endpoints: {result.get('endpoints_extracted')}")
        
        # Check the generated code
        code = result['files'].get('slack_integration.py', '')
        
        # Look for real endpoints in the code
        if 'chat.postMessage' in code or 'chat_postMessage' in code or 'send_message' in code:
            print("   ✓ Code contains real Slack messaging endpoint")
        if 'conversations.list' in code or 'conversations_list' in code or 'list_conversations' in code:
            print("   ✓ Code contains real Slack conversations endpoint")
        
        # Save a sample
        with open('slack_generated_sample.py', 'w') as f:
            f.write(code)
        print("   💾 Saved sample to slack_generated_sample.py")
    
    print("\n" + "=" * 60)
    print("🎉 All tests complete!")

if __name__ == "__main__":
    test_extraction()