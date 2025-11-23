import ollama

def ask_llm(prompt, model="llama3.2"):
    """
    Ask the local Ollama model a prompt and return full response text.
    """
    resp = ollama.generate(model=model, prompt=prompt)

    # resp.response is a list of strings (each is a generated response)
    if resp.response:
        # Return the full first response
        return resp.response[0].strip()
    return ""



