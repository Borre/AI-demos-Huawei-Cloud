"""
Example usage of the call_api method with custom headers and workflow support.
"""

from huawei_agent_client import HuaweiAgentClient
import json
import os


def example_call_api_with_workflow():
    """
    Example using call_api with workflow_id and custom headers.
    """
    print("=== call_api Example with Workflow and Custom Headers ===")

    # Get auth token from environment variable
    auth_token = os.getenv('HUAWEI_AUTH_TOKEN', 'your_auth_token_here')

    if auth_token == 'your_auth_token_here':
        print("Please set your authentication token in the HUAWEI_AUTH_TOKEN environment variable")
        return

    # Initialize client
    client = HuaweiAgentClient()
    client.set_auth_token(auth_token)

    # Custom headers as specified in your requirements
    custom_headers = {
        'Content-Type': 'application/json'
    }

    # Workflow ID from your specification
    workflow_id = "b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e"

    try:
        # Example 1: Basic call with workflow
        print("\n1. Basic call with workflow_id:")
        response = client.call_api(
            conversation_id="test_conversation_001",
            query="Hello, can you help me?",
            workflow_id=workflow_id,
            custom_headers=custom_headers
        )
        print("Response:", json.dumps(response, indent=2, ensure_ascii=False))

        # Example 2: Call with additional custom headers
        print("\n2. Call with additional custom headers:")
        additional_headers = {
            'Content-Type': 'application/json',
            'X-Custom-Header': 'custom-value',
            'X-Request-ID': 'req-123456'
        }

        response = client.call_api(
            conversation_id="test_conversation_002",
            query="What are the latest AI developments?",
            workflow_id=workflow_id,
            custom_headers=additional_headers
        )
        print("Response:", json.dumps(response, indent=2, ensure_ascii=False))

        # Example 3: Call without workflow_id (optional)
        print("\n3. Call without workflow_id:")
        response = client.call_api(
            conversation_id="test_conversation_003",
            query="Explain machine learning basics",
            custom_headers={'Content-Type': 'application/json'}
        )
        print("Response:", json.dumps(response, indent=2, ensure_ascii=False))

    except Exception as e:
        print(f"Error: {e}")


def example_direct_call_api_function():
    """
    Standalone function demonstrating the call_api functionality.
    """
    print("\n=== Direct call_api Function Example ===")

    def call_api(
        conversation_id: str,
        query: str,
        workflow_id: str = "b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e",
        auth_token: str = None,
        base_url: str = "https://<SERVER_IP>",
        project_id: str = "159c3edf948e4715995d58fb20b8aa80",
        agent_id: str = "b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e",
        version_id: str = "1759772422119"
    ):
        """
        Direct call_api function as specified in your requirements.

        Args:
            conversation_id: ID of the conversation
            query: The message/query to send to the agent
            workflow_id: Workflow ID for routing
            auth_token: Authentication token
            base_url: Base URL for the API
            project_id: Project ID
            agent_id: Agent ID
            version_id: Version ID

        Returns:
            Response from the agent
        """
        if not auth_token:
            raise ValueError("Authentication token is required")

        # Build URL
        url = f"{base_url}/v1/{project_id}/agents/{agent_id}/conversations/{conversation_id}?version={version_id}"

        # Prepare headers
        headers = {
            'Content-Type': 'application/json',
            'Workflow_id': workflow_id
        }

        # Prepare payload
        payload = {
            "inputs": {
                "query": query
            }
        }

        # Make request
        response = requests.post(
            url,
            data=json.dumps(payload, ensure_ascii=False),
            headers=headers
        )

        return response.json()

    # Get auth token
    auth_token = os.getenv('HUAWEI_AUTH_TOKEN')
    if not auth_token:
        print("Please set HUAWEI_AUTH_TOKEN environment variable")
        return

    try:
        # Use the direct function
        response = call_api(
            conversation_id="direct_call_001",
            query="Hello from direct function call!",
            auth_token=auth_token
        )
        print("Direct function response:", json.dumps(response, indent=2, ensure_ascii=False))

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("Huawei Cloud Agent - call_api Examples")
    print("=" * 50)

    example_call_api_with_workflow()
    example_direct_call_api_function()

    print("\n" + "=" * 50)
    print("call_api examples completed!")
    print("\nTo use these examples:")
    print("1. Set your authentication token: export HUAWEI_AUTH_TOKEN='your_token_here'")
    print("2. Run: python call_api_example.py")