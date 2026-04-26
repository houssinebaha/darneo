#!/usr/bin/env python3
"""
Simple Claude API example script
"""

import os
import sys
from anthropic import Anthropic

def main():
    # Check for API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set it with: export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)
    
    # Initialize Claude client
    client = Anthropic(api_key=api_key)
    
    # Make a simple API call
    print("Calling Claude API...")
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "Hello! Can you tell me a fun fact about programming?"}
        ]
    )
    
    # Print the response
    print("\nClaude's response:")
    print("-" * 50)
    print(message.content[0].text)
    print("-" * 50)

if __name__ == "__main__":
    main()

















