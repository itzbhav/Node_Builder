#!/usr/bin/env python3
"""Add retry logic with exponential backoff for Claude API 529 errors"""

import re

def add_retry_wrapper(file_path):
    """Add retry logic to all Claude API calls"""
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Pattern to find Claude API calls
    pattern = r'(\s+)(response = self\.client\.messages\.create\([^)]+\))'
    
    def replace_with_retry(match):
        indent = match.group(1)
        api_call = match.group(2)
        
        # Check if already wrapped with retry logic
        if "max_retries" in content[max(0, match.start()-200):match.start()]:
            return match.group(0)  # Already has retry logic
        
        retry_code = f'''{indent}# Retry logic for overloaded API
{indent}max_retries = 3
{indent}for attempt in range(max_retries):
{indent}    try:
{indent}        {api_call}
{indent}        break  # Success, exit retry loop
{indent}    except Exception as e:
{indent}        if "529" in str(e) or "overloaded" in str(e).lower():
{indent}            if attempt < max_retries - 1:
{indent}                wait_time = 2 ** (attempt + 1)  # Exponential backoff: 2, 4, 8 seconds
{indent}                print(f"⏳ API overloaded, waiting {{wait_time}} seconds before retry...")
{indent}                import time
{indent}                time.sleep(wait_time)
{indent}            else:
{indent}                print(f"❌ API overloaded after {{max_retries}} attempts")
{indent}                raise
{indent}        else:
{indent}            raise'''
        
        return retry_code
    
    # Replace all occurrences
    new_content = re.sub(pattern, replace_with_retry, content)
    
    with open(file_path, 'w') as f:
        f.write(new_content)
    
    print(f"✅ Added retry logic to {file_path}")

# Apply to claude_api_extractor.py
add_retry_wrapper('/home/bhava/QUANTA OPS/RA BUILD/backend/services/claude_api_extractor.py')
print("✅ Retry logic added to handle API overload errors!")