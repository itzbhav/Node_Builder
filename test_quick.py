#!/usr/bin/env python3
import asyncio
import aiohttp

async def test():
    async with aiohttp.ClientSession() as session:
        # Get analysis
        async with session.post('http://localhost:8000/api/process/dual-path', json={'platform_name': 'Notion'}) as response:
            analysis_data = await response.json()
        
        # Test generation
        capabilities = analysis_data.get('capabilities', [])[:2]
        payload = {'platform_name': 'Notion', 'selected_capabilities': capabilities}
        
        async with session.post('http://localhost:8000/api/generate/node-integration', json=payload) as response:
            if response.status == 200:
                print("SUCCESS! No more 500 errors!")
                result = await response.json()
                print(f"Generated {result.get('platform')} integration successfully")
                print(f"Files created: {list(result.get('files', {}).keys())}")
                return True
            else:
                error = await response.text()
                print(f"Still failing: {error}")
                return False

if __name__ == "__main__":
    result = asyncio.run(test())
    exit(0 if result else 1)