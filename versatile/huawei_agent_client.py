"""
Huawei Cloud Versatile Agent Client

This module provides a Python client to interact with the Huawei Cloud versatile agent API
based on the provided documentation.
"""

import requests
import json
from typing import Dict, Any, Optional
import time


class HuaweiAgentClient:
    """
    Client for interacting with Huawei Cloud versatile agent API.

    This client handles authentication, request formatting, and response parsing
    for conversations with the agent.
    """

    def __init__(
        self,
        base_url: str = "https://<SERVER_IP>",
        project_id: str = "159c3edf948e4715995d58fb20b8aa80",
        agent_id: str = "b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e",
        version_id: str = "1759772422119",
        auth_token: Optional[str] = None
    ):
        """
        Initialize the Huawei Agent Client.

        Args:
            base_url: Base URL of the Huawei Cloud API
            project_id: Project ID from the API documentation
            agent_id: Agent ID from the API documentation
            version_id: Version ID from the API documentation
            auth_token: Authentication token (X-Auth-Token)
        """
        self.base_url = base_url.rstrip('/')
        self.project_id = project_id
        self.agent_id = agent_id
        self.version_id = version_id
        self.auth_token = auth_token
        self.session = requests.Session()

        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })

        if self.auth_token:
            self.session.headers['X-Auth-Token'] = self.auth_token

    def set_auth_token(self, auth_token: str) -> None:
        """
        Set or update the authentication token.

        Args:
            auth_token: New authentication token
        """
        self.auth_token = auth_token
        self.session.headers['X-Auth-Token'] = auth_token

    def build_url(self, conversation_id: str) -> str:
        """
        Build the complete URL for the API endpoint.

        Args:
            conversation_id: ID of the conversation

        Returns:
            Complete URL for the API endpoint
        """
        return (
            f"{self.base_url}/v1/{self.project_id}/agents/{self.agent_id}"
            f"/conversations/{conversation_id}?version={self.version_id}"
        )

    def send_message(
        self,
        conversation_id: str,
        query: str,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Send a message to the agent and get the response.

        Args:
            conversation_id: ID of the conversation
            query: The message/query to send to the agent
            timeout: Request timeout in seconds

        Returns:
            Response from the agent as a dictionary

        Raises:
            requests.exceptions.RequestException: If the request fails
            ValueError: If the response is invalid
        """
        if not self.auth_token:
            raise ValueError("Authentication token is required. Use set_auth_token() first.")

        url = self.build_url(conversation_id)
        payload = {
            "inputs": {
                "query": query
            }
        }

        try:
            response = self.session.post(
                url,
                data=json.dumps(payload, ensure_ascii=False),
                timeout=timeout
            )
            response.raise_for_status()

            # Try to parse JSON response
            try:
                return response.json()
            except json.JSONDecodeError:
                # If response is not JSON, return the raw text
                return {"raw_response": response.text}

        except requests.exceptions.Timeout:
            raise requests.exceptions.RequestException(f"Request timed out after {timeout} seconds")
        except requests.exceptions.ConnectionError:
            raise requests.exceptions.RequestException("Failed to connect to the server")
        except requests.exceptions.HTTPError as e:
            raise requests.exceptions.RequestException(f"HTTP error occurred: {e}")
        except requests.exceptions.RequestException as e:
            raise requests.exceptions.RequestException(f"Request failed: {e}")

    def create_conversation_message(
        self,
        query: str,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Send a message and auto-generate a conversation ID using timestamp.

        Args:
            query: The message/query to send to the agent
            timeout: Request timeout in seconds

        Returns:
            Response from the agent as a dictionary
        """
        # Generate a unique conversation ID based on timestamp
        conversation_id = f"conv_{int(time.time() * 1000)}"
        return self.send_message(conversation_id, query, timeout)

    def stream_response(self, conversation_id: str, query: str):
        """
        Stream the response from the agent (if supported by the API).

        Note: This is a placeholder implementation. Actual streaming would depend
        on whether the API supports streaming responses.

        Args:
            conversation_id: ID of the conversation
            query: The message/query to send to the agent

        Yields:
            Chunks of the response
        """
        # This would need to be implemented based on actual streaming API support
        # For now, we'll just send a regular request and yield the response
        response = self.send_message(conversation_id, query)
        yield json.dumps(response, ensure_ascii=False)

    def call_api(
        self,
        conversation_id: str,
        query: str,
        workflow_id: Optional[str] = None,
        custom_headers: Optional[Dict[str, str]] = None,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Call the API with custom headers and workflow support.

        Args:
            conversation_id: ID of the conversation
            query: The message/query to send to the agent
            workflow_id: Optional workflow ID for specific workflow routing
            custom_headers: Additional headers to include in the request
            timeout: Request timeout in seconds

        Returns:
            Response from the agent as a dictionary

        Raises:
            requests.exceptions.RequestException: If the request fails
            ValueError: If the response is invalid
        """
        if not self.auth_token:
            raise ValueError("Authentication token is required. Use set_auth_token() first.")

        url = self.build_url(conversation_id)
        payload = {
            "inputs": {
                "query": query
            }
        }

        # Prepare headers
        headers = {
            'Content-Type': 'application/json',
            'X-Auth-Token': self.auth_token
        }

        # Add workflow_id to headers if provided
        if workflow_id:
            headers['Workflow_id'] = workflow_id

        # Add custom headers
        if custom_headers:
            headers.update(custom_headers)

        try:
            response = requests.post(
                url,
                data=json.dumps(payload, ensure_ascii=False),
                headers=headers,
                timeout=timeout
            )
            response.raise_for_status()

            # Try to parse JSON response
            try:
                return response.json()
            except json.JSONDecodeError:
                # If response is not JSON, return the raw text
                return {"raw_response": response.text}

        except requests.exceptions.Timeout:
            raise requests.exceptions.RequestException(f"Request timed out after {timeout} seconds")
        except requests.exceptions.ConnectionError:
            raise requests.exceptions.RequestException("Failed to connect to the server")
        except requests.exceptions.HTTPError as e:
            raise requests.exceptions.RequestException(f"HTTP error occurred: {e}")
        except requests.exceptions.RequestException as e:
            raise requests.exceptions.RequestException(f"Request failed: {e}")


def main():
    """
    Example usage of the HuaweiAgentClient.
    """
    # Initialize the client
    client = HuaweiAgentClient()

    # Set your authentication token
    # Replace 'your_auth_token_here' with your actual token
    client.set_auth_token('your_auth_token_here')

    try:
        # Example 1: Send a message with auto-generated conversation ID
        print("Example 1: Simple message with auto-generated conversation ID")
        response = client.create_conversation_message("Hello, how are you?")
        print("Response:", json.dumps(response, indent=2, ensure_ascii=False))
        print("-" * 50)

        # Example 2: Send a message with specific conversation ID
        print("Example 2: Message with specific conversation ID")
        conversation_id = "my_conversation_123"
        response = client.send_message(conversation_id, "What can you help me with?")
        print("Response:", json.dumps(response, indent=2, ensure_ascii=False))
        print("-" * 50)

        # Example 3: Multiple messages in the same conversation
        print("Example 3: Multiple messages in the same conversation")
        messages = [
            "Tell me about artificial intelligence",
            "What are the latest developments?",
            "Can you explain machine learning?"
        ]

        for i, message in enumerate(messages):
            print(f"\nMessage {i+1}: {message}")
            response = client.send_message(conversation_id, message)
            print("Response:", json.dumps(response, indent=2, ensure_ascii=False))

    except Exception as e:
        print(f"Error occurred: {e}")


if __name__ == "__main__":
    main()