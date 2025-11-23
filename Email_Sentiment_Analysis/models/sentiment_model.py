import json
import ollama
import re

class SentimentAnalyzer:
    def __init__(self, model_name="llama3.2"):
        self.model_name = model_name
        self.client = ollama

    def _extract_json_from_response(self, text):
        """Extract JSON from response, handling markdown code blocks if present."""
        # Remove markdown code blocks if present
        text = re.sub(r'```json\s*', '', text)
        text = re.sub(r'```\s*', '', text)
        text = text.strip()
        
        # Try to find JSON object (handle nested braces)
        brace_count = 0
        start_idx = -1
        for i, char in enumerate(text):
            if char == '{':
                if start_idx == -1:
                    start_idx = i
                brace_count += 1
            elif char == '}':
                brace_count -= 1
                if brace_count == 0 and start_idx != -1:
                    return text[start_idx:i+1]
        
        # Fallback: try simple regex
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            return json_match.group(0)
        return text

    def predict(self, text, include_reasoning=False):
        """
        Analyze sentiment of the given text.
        
        Args:
            text: The text to analyze
            include_reasoning: If True, returns reasoning in the result (for debugging)
        
        Returns:
            dict with keys: sentiment, confidence, and optionally reasoning
        """
        prompt = f"""You are an expert sentiment analysis assistant. Analyze the sentiment of the following email text.

Email Text:
{text}

Instructions:
1. Determine the sentiment: "positive", "negative", or "neutral"
2. Assign a confidence score between 0.0 and 1.0 (where 1.0 is completely certain)
3. Provide a brief reasoning explaining your decision (this will be used for debugging but not shown to end-users)

Consider:
- Positive: gratitude, praise, satisfaction, enthusiasm, appreciation
- Negative: complaints, frustration, criticism, disappointment, anger
- Neutral: factual statements, requests, questions without emotional tone, mixed emotions

Return ONLY a valid JSON object with this exact structure (no additional text):
{{
    "sentiment": "positive|negative|neutral",
    "confidence": 0.0-1.0,
    "reasoning": "brief explanation of why this sentiment was chosen"
}}

JSON:"""
        
        try:
            response = self.client.chat(
                model=self.model_name, 
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Extract message content from ollama response
            # Handle different response formats
            raw = ""
            
            # Check if response is a dict (standard format)
            if isinstance(response, dict):
                # Standard format: {'message': {'role': 'assistant', 'content': '...'}, ...}
                if "message" in response:
                    message = response["message"]
                    if isinstance(message, dict):
                        raw = message.get("content", "")
                    elif isinstance(message, str):
                        raw = message
                # Alternative format: direct 'content' key
                elif "content" in response:
                    raw = response["content"]
                else:
                    # Debug: print available keys
                    print(f"Debug: Response keys: {list(response.keys())}")
                    # Try to find any content-like field
                    for key in response.keys():
                        if "content" in key.lower() or "text" in key.lower():
                            val = response[key]
                            if isinstance(val, str):
                                raw = val
                                break
                            elif isinstance(val, dict) and "content" in val:
                                raw = val["content"]
                                break
            
            # If response is not a dict, try to convert or access attributes
            elif hasattr(response, 'message'):
                msg = response.message
                if hasattr(msg, 'content'):
                    raw = msg.content
                elif isinstance(msg, dict):
                    raw = msg.get("content", "")
                elif isinstance(msg, str):
                    raw = msg
            elif hasattr(response, 'content'):
                raw = response.content
            
            # Last resort: convert to string and check if it's an object representation
            if not raw:
                raw_str = str(response)
                # If it looks like object representation (model='...'), try to access as dict
                if raw_str.startswith("model=") or "created_at=" in raw_str:
                    # Debug: print the actual response structure
                    print(f"DEBUG: Response type: {type(response)}")
                    if isinstance(response, dict):
                        print(f"DEBUG: Response is dict with keys: {list(response.keys())}")
                        for k, v in response.items():
                            print(f"DEBUG:   {k}: {type(v)}")
                    elif hasattr(response, '__dict__'):
                        print(f"DEBUG: Response __dict__ keys: {list(response.__dict__.keys())}")
                    
                    # Try to convert response to dict if possible
                    if hasattr(response, '__dict__'):
                        response_dict = response.__dict__
                        if "message" in response_dict:
                            msg = response_dict["message"]
                            if hasattr(msg, 'content'):
                                raw = msg.content
                            elif isinstance(msg, dict):
                                raw = msg.get("content", "")
                        elif "content" in response_dict:
                            raw = response_dict["content"]
                    # Try accessing as dict one more time with direct access
                    elif isinstance(response, dict):
                        # Try direct access without .get() to see if it raises KeyError
                        try:
                            if "message" in response:
                                msg = response["message"]
                                if isinstance(msg, dict) and "content" in msg:
                                    raw = msg["content"]
                        except Exception as e:
                            print(f"DEBUG: Exception accessing message: {e}")
                    
                    # If still no content, this is an error
                    if not raw:
                        raise ValueError(f"Could not extract content from response. Response type: {type(response)}, Response: {raw_str[:200]}")
                else:
                    raw = raw_str
            
            # Validate we have content
            if not raw or (isinstance(raw, str) and raw.strip() == ""):
                raise ValueError("Empty response content from model")
            
            # Extract JSON from response
            json_str = self._extract_json_from_response(raw)
            parsed = json.loads(json_str)
            
            sentiment = parsed.get("sentiment", "neutral").lower()
            # Validate sentiment
            if sentiment not in ["positive", "negative", "neutral"]:
                sentiment = "neutral"
            
            confidence = float(parsed.get("confidence", 0.0))
            # Clamp confidence to [0, 1]
            confidence = max(0.0, min(1.0, confidence))
            
            reasoning = parsed.get("reasoning", "No reasoning provided")
            
            result = {
                "sentiment": sentiment,
                "confidence": confidence
            }
            
            if include_reasoning:
                result["reasoning"] = reasoning
            
            return result
            
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON response: {e}")
            print(f"Raw response: {raw[:200]}...")
            return {
                "sentiment": "neutral",
                "confidence": 0.0,
                "reasoning": f"JSON parsing error: {str(e)}" if include_reasoning else None
            }
        except Exception as e:
            print(f"Error in sentiment prediction: {e}")
            return {
                "sentiment": "neutral",
                "confidence": 0.0,
                "reasoning": f"Error: {str(e)}" if include_reasoning else None
            }
