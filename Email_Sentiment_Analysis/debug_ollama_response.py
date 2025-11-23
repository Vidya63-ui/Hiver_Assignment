"""
Debug script to check Ollama response format
"""
import ollama

try:
    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": "Say hello in JSON format: {\"greeting\": \"hello\"}"}]
    )
    
    print("=" * 80)
    print("Ollama Response Debug")
    print("=" * 80)
    print(f"Response type: {type(response)}")
    print(f"Response: {response}")
    print()
    
    if isinstance(response, dict):
        print("Response is a dict")
        print(f"Keys: {list(response.keys())}")
        for key, value in response.items():
            print(f"  {key}: {type(value)} = {str(value)[:100]}")
            if isinstance(value, dict):
                print(f"    Sub-keys: {list(value.keys())}")
    elif hasattr(response, '__dict__'):
        print("Response has __dict__")
        print(f"Attributes: {list(response.__dict__.keys())}")
        for key, value in response.__dict__.items():
            print(f"  {key}: {type(value)} = {str(value)[:100]}")
    else:
        print("Response is neither dict nor has __dict__")
        print(f"Dir: {[x for x in dir(response) if not x.startswith('_')]}")
    
    # Try to extract content
    print("\n" + "=" * 80)
    print("Attempting to extract content:")
    print("=" * 80)
    
    if isinstance(response, dict) and "message" in response:
        message = response["message"]
        if isinstance(message, dict) and "content" in message:
            content = message["content"]
            print(f"Found content via response['message']['content']: {content[:200]}")
        else:
            print(f"Message is: {type(message)} = {message}")
    else:
        print("Could not find message in response")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

