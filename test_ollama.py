import ollama

# List available models
print("Available Ollama models:")
models = ollama.list()
if models.get('models'):
    for model in models['models']:
        model_name = model.get('name', str(model))
        print(f"  ✓ {model_name}")
else:
    print("  No models found")

# Test with a simple message
print("\nTesting Ollama with llama2...")
response = ollama.chat(model='llama2', messages=[
    {'role': 'user', 'content': 'Say hello and introduce yourself briefly.'}
])

print(f"\nResponse from llama2:")
print(response['message']['content'])
