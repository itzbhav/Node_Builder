# TestPlatform Integration Node

Comprehensive TestPlatform API integration for workflow automation.

## Features

- **1 API Operations** - Full coverage of TestPlatform API
- **Automatic Retries** - Built-in retry logic with exponential backoff
- **Type Safety** - Full type hints and validation
- **Error Handling** - Comprehensive error handling and logging
- **Examples** - Ready-to-use configuration examples

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your API token:
```python
config = {
    "api_token": "your_testplatform_token",
    "operation": "your_operation",
    "timeout_seconds": 30
}
```

3. Use in your workflow:
```python
from testplatform_integration import TestplatformIntegrationNode

node = TestplatformIntegrationNode(config)
result = await node.execute(context)
```

## API Coverage

This integration supports 1 TestPlatform API operations:

- **test_operation** - `GET /api/test`

## Configuration

See `config.example.json` for a complete configuration example.

## Testing

Run the test suite:
```bash
python test_integration.py
```

Generated on 2025-08-07 07:16:40
