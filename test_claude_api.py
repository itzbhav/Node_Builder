#!/usr/bin/env python3
"""
Test Claude API Connectivity
=============================
Simple test to verify Claude API is working
"""

import os
import sys

def test_claude_api():
    """Test basic Claude API connectivity"""
    
    # Check for API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not api_key:
        print("❌ No ANTHROPIC_API_KEY environment variable found")
        print("💡 To enable Claude API:")
        print("   export ANTHROPIC_API_KEY=your_key_here")
        print("   # Or add it to your .env file")
        return False
    
    print(f"✅ Found ANTHROPIC_API_KEY (length: {len(api_key)})")
    
    # Test Claude API
    try:
        import anthropic
        print("✅ Anthropic library installed")
        
        client = anthropic.Anthropic(api_key=api_key)
        print("✅ Claude client created")
        
        # Simple test message
        print("🧪 Testing Claude API call...")
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=100,
            messages=[
                {"role": "user", "content": "Say 'API test successful' if you can read this."}
            ]
        )
        
        result = response.content[0].text
        print(f"🤖 Claude response: {result}")
        
        if "API test successful" in result:
            print("🎉 CLAUDE API IS WORKING PERFECTLY!")
            return True
        else:
            print("⚠️ Claude API responded but with unexpected content")
            return False
            
    except ImportError:
        print("❌ Anthropic library not installed")
        print("💡 Install it with: pip install anthropic")
        return False
        
    except Exception as e:
        print(f"❌ Claude API test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Claude API Integration...")
    
    success = test_claude_api()
    
    if success:
        print("\n🎉 Claude API is ready!")
        print("✨ Can now generate high-quality integrations like Claude web")
    else:
        print("\n⚠️ Claude API needs setup")
        print("🔧 Please configure ANTHROPIC_API_KEY to enable intelligent generation")
    
    sys.exit(0 if success else 1)