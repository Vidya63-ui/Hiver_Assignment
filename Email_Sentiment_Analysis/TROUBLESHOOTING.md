# Troubleshooting Guide

## Issue: JSON Parsing Errors

If you're seeing errors like:
```
Error parsing JSON response: Expecting property name enclosed in double quotes
Raw response: model='llama3.2' created_at='...'
```

This means the Ollama response format is not being parsed correctly.

### Solution 1: Run Debug Script

First, run the debug script to see the actual response format:

```bash
python debug_ollama_response.py
```

This will show you:
- The response type
- Available keys/attributes
- How to access the content

### Solution 2: Check Ollama Version

Different versions of the Ollama Python library may return different response formats:

```bash
pip show ollama
```

### Solution 3: Manual Fix

Based on the debug output, you may need to modify `models/sentiment_model.py` in the `predict()` method around line 72-140 to match your Ollama version's response format.

### Common Response Formats

1. **Standard format (most common):**
   ```python
   response = {'message': {'role': 'assistant', 'content': '...'}}
   content = response['message']['content']
   ```

2. **Alternative format:**
   ```python
   response = {'content': '...'}
   content = response['content']
   ```

3. **Object format (some versions):**
   ```python
   content = response.message.content
   ```

### If Debug Shows Different Format

Share the debug output and we can update the code to handle your specific Ollama version.

