"""
Example usage of the Huawei Cloud Agent Client

This file demonstrates how to use the client in different scenarios.
"""

from huawei_agent_client import HuaweiAgentClient
import json
import os


def example_simple_usage():
    """
    Simple example demonstrating basic usage.
    """
    print("=== Simple Usage Example ===")

    # Get auth token from environment variable or replace with your token
    auth_token = os.getenv('HUAWEI_AUTH_TOKEN', 'your_auth_token_here')

    if auth_token == 'your_auth_token_here':
        print("Please set your authentication token in the HUAWEI_AUTH_TOKEN environment variable")
        print("or replace 'your_auth_token_here' with your actual token.")
        return

    # Initialize client
    client = HuaweiAgentClient()
    client.set_auth_token(auth_token)

    try:
        # Send a simple message
        response = client.create_conversation_message("Hello! Can you introduce yourself?")
        print("Agent Response:")
        print(json.dumps(response, indent=2, ensure_ascii=False))

    except Exception as e:
        print(f"Error: {e}")


def example_conversation_flow():
    """
    Example showing how to maintain a conversation flow.
    """
    print("\n=== Conversation Flow Example ===")

    auth_token = os.getenv('HUAWEI_AUTH_TOKEN', 'your_auth_token_here')

    if auth_token == 'your_auth_token_here':
        print("Please set your authentication token in the HUAWEI_AUTH_TOKEN environment variable")
        return

    client = HuaweiAgentClient()
    client.set_auth_token(auth_token)

    # Create a conversation ID to maintain context
    conversation_id = "example_conversation_001"

    # Conversation topics
    messages = [
        "I'm interested in learning about cloud computing.",
        "What are the main benefits of using cloud services?",
        "Can you explain the differences between IaaS, PaaS, and SaaS?",
        "Thank you for the explanation!"
    ]

    try:
        for i, message in enumerate(messages, 1):
            print(f"\n--- Message {i} ---")
            print(f"You: {message}")

            response = client.send_message(conversation_id, message)
            print(f"Agent: {json.dumps(response, indent=2, ensure_ascii=False)}")

    except Exception as e:
        print(f"Error: {e}")


def example_custom_configuration():
    """
    Example showing how to use custom configuration.
    """
    print("\n=== Custom Configuration Example ===")

    # Custom client configuration
    client = HuaweiAgentClient(
        base_url="https://<SERVER_IP>",  # Default URL from docs
        project_id="159c3edf948e4715995d58fb20b8aa80",  # From docs
        agent_id="b12b0f21-cdfb-4ace-ad5f-1d6de04b5d9e",  # From docs
        version_id="1759772422119",  # From docs
        auth_token="your_auth_token_here"  # Replace with actual token
    )

    # Set auth token
    auth_token = os.getenv('HUAWEI_AUTH_TOKEN')
    if auth_token:
        client.set_auth_token(auth_token)
    else:
        print("Please set HUAWEI_AUTH_TOKEN environment variable")
        return

    try:
        # Test with a technical question
        response = client.create_conversation_message(
            "Explain the concept of microservices architecture"
        )
        print("Technical Question Response:")
        print(json.dumps(response, indent=2, ensure_ascii=False))

    except Exception as e:
        print(f"Error: {e}")


def example_error_handling():
    """
    Example showing proper error handling.
    """
    print("\n=== Error Handling Example ===")

    client = HuaweiAgentClient()

    # Try to send message without setting auth token
    try:
        response = client.create_conversation_message("Test message")
    except ValueError as e:
        print(f"Expected error (no auth token): {e}")

    # Set invalid auth token
    client.set_auth_token("invalid_token")

    try:
        response = client.create_conversation_message("Test message")
        print("Unexpected success with invalid token")
    except Exception as e:
        print(f"Expected error (invalid token): {type(e).__name__}: {e}")


if __name__ == "__main__":
    print("Huawei Cloud Agent Client - Examples")
    print("=" * 50)

    # Run all examples
    example_simple_usage()
    example_conversation_flow()
    example_custom_configuration()
    example_error_handling()

    print("\n" + "=" * 50)
    print("Examples completed!")
    print("\nTo use these examples:")
    print("1. Set your authentication token: export HUAWEI_AUTH_TOKEN='your_token_here'")
    print("2. Run: python example_usage.py")