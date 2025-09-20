# Notion Integration

Complete Notion API integration generated with **0 operations**.

## Overview

This integration provides comprehensive access to the Notion API with full operation support, error handling, retry logic, and proper authentication.

## Features

- ✅ **0 API Operations** - Complete coverage of Notion functionality
- ✅ **Automatic Retry Logic** - Built-in exponential backoff for failed requests  
- ✅ **Comprehensive Error Handling** - Detailed error messages and status codes
- ✅ **Async/Await Support** - High-performance asynchronous operations
- ✅ **Type Safety** - Full type hints and validation
- ✅ **Configurable Timeouts** - Customizable request timeout settings
- ✅ **Authentication Support** - bearer authentication methods

## Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```

### 2. Configuration

Copy the example configuration:
```bash
cp config.example.json config.json
cp .env.example .env
```

Edit your configuration files with your Notion API credentials.

### 3. Usage

```python
import asyncio
from notion_integration import NotionIntegrationNode

async def main():
    # Initialize the integration
    config = {
        'api_token': 'your_api_token_here',
        'operation': 'list_data',  # or any other operation
        'timeout_seconds': 30,
        'retry_attempts': 3
    }
    
    integration = NotionIntegrationNode('integration_node', config)
    
    # Execute an operation
    context = {
        'inputs': {
            'query_data': {
                # Add any operation-specific parameters here
            }
        }
    }
    
    result = await integration.execute(context)
    
    if result.get('status') == 'success':
        print("✅ Operation successful!")
        print("Data:", result['result']['data'])
    else:
        print("❌ Operation failed:", result.get('error', {}))

# Run the example
asyncio.run(main())
```

## Available Operations

This integration supports **0** operations across multiple categories:


## Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `api_token` | string | required | Your Notion API token |
| `operation` | string | first available | The operation to perform |
| `timeout_seconds` | integer | 30 | Request timeout in seconds |
| `retry_attempts` | integer | 3 | Number of retry attempts for failed requests |

## Authentication

This integration uses **bearer** authentication. Set your API credentials in the configuration:

```json
{
  "api_token": "your_notion_api_token_here"
}
```

## API Base URL

```
https://api.notion.com
```

## Error Handling

The integration includes comprehensive error handling:

- **Timeout Errors**: Automatic retry with exponential backoff
- **Rate Limiting**: Proper handling of API rate limits  
- **Authentication Errors**: Clear error messages for auth issues
- **Network Errors**: Robust handling of network connectivity issues
- **API Errors**: Detailed error responses with status codes

## Testing

Run the test suite:

```bash
pytest test_integration.py -v
```

## Development

### Project Structure

```
notion_integration/
├── notion_integration.py  # Main integration class
├── config.example.json              # Example configuration
├── .env.example                     # Example environment variables
├── requirements.txt                 # Python dependencies
├── test_integration.py              # Test suite
└── README.md                       # This file
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test
pytest test_integration.py::test_operation_execution

# Run with coverage
pytest --cov=notion_integration test_integration.py
```

## Generated Integration Details

- **Platform**: Notion
- **Total Operations**: 0
- **Generation Method**: Complete Integration Builder
- **Generated**: 2025-08-13 04:42:17 UTC
- **Template**: Exact User Format

## Support

This integration was automatically generated using the Complete Integration Builder. 

For issues or questions:
1. Check the error messages in the integration responses
2. Verify your API credentials and permissions
3. Review the Notion API documentation
4. Check network connectivity and API status

## License

This generated integration code is provided as-is for your use.
