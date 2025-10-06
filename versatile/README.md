# Huawei Cloud Versatile Agent Client

A Python client for interacting with the Huawei Cloud versatile agent API.

## Features

- Simple and clean API for sending messages to the agent
- Automatic URL construction and header management
- Comprehensive error handling
- Support for conversation management
- Type hints for better development experience

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from huawei_agent_client import HuaweiAgentClient

# Initialize the client
client = HuaweiAgentClient()

# Set your authentication token
client.set_auth_token('your_auth_token_here')

# Send a message with auto-generated conversation ID
response = client.create_conversation_message("Hello, how are you?")
print(response)
```

### Conversation Management

```python
# Use a specific conversation ID to maintain context
conversation_id = "my_conversation_123"

# Send multiple messages in the same conversation
response1 = client.send_message(conversation_id, "Tell me about AI")
response2 = client.send_message(conversation_id, "What are the latest developments?")
```

## API Documentation

### HuaweiAgentClient

The main client class for interacting with the Huawei Cloud agent API.

#### Methods

- `__init__(base_url, project_id, agent_id, version_id, auth_token=None)`: Initialize the client
- `set_auth_token(auth_token)`: Set or update the authentication token
- `send_message(conversation_id, query, timeout=30)`: Send a message to the agent
- `create_conversation_message(query, timeout=30)`: Send a message with auto-generated conversation ID

## Configuration

The client is pre-configured with the values from the API documentation:

- `base_url`: `https://<SERVER_IP>`
- `project_id`: `159c3edf948e4715995d58fb20b8aa80`
- `agent_id`: `b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e`
- `version_id`: `1759772422119`

You can override these values when initializing the client:

```python
client = HuaweiAgentClient(
    base_url="https://your-custom-url.com",
    project_id="your_project_id",
    agent_id="your_agent_id",
    version_id="your_version_id"
)
```

## Authentication

The API requires an authentication token passed in the `X-Auth-Token` header. You can set it in two ways:

1. During initialization:
```python
client = HuaweiAgentClient(auth_token="your_token_here")
```

2. After initialization:
```python
client = HuaweiAgentClient()
client.set_auth_token("your_token_here")
```

## Examples

See the `example_usage.py` file for comprehensive examples of how to use the client.

### Running Examples

1. Set your authentication token as an environment variable:
```bash
export HUAWEI_AUTH_TOKEN='your_actual_token_here'
```

2. Run the examples:
```bash
python example_usage.py
```

## Error Handling

The client provides comprehensive error handling for common issues:

- Missing authentication token
- Network connectivity problems
- HTTP errors
- Timeouts
- Invalid JSON responses

Always wrap your API calls in try-catch blocks:

```python
try:
    response = client.send_message(conversation_id, "Hello")
    print(response)
except Exception as e:
    print(f"Error: {e}")
```

## API Response Format

The API returns responses in a streaming format. The client handles this and returns a parsed dictionary structure. The actual response structure will depend on the agent's implementation.

## Requirements

- Python 3.7+
- requests library (>= 2.28.0)

## License

This project is provided as-is for educational and development purposes.