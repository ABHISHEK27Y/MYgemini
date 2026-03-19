"""
Gemini Helper - Easy Gemini API access
Usage:
    from gemini_helper import ask_gemini
    response = ask_gemini("Explain machine learning")
"""

import os
import google.generativeai as genai

# Configure API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not found!")

genai.configure(api_key=api_key)

def ask_gemini(prompt: str, model: str = "gemini-2.5-flash") -> str:
    """
    Ask Gemini a question and get a response.
    
    Args:
        prompt: The question or task
        model: Which Gemini model to use (default: gemini-2.5-flash)
    
    Returns:
        The AI-generated response
    """
    try:
        model_obj = genai.GenerativeModel(model)
        response = model_obj.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def analyze_code(code: str, task: str = "review") -> str:
    """
    Analyze Python code with Gemini.
    
    Args:
        code: The code to analyze
        task: What to do (review, debug, optimize, explain)
    
    Returns:
        Analysis result
    """
    prompt = f"""
Please {task} this Python code:

```python
{code}
```

Provide detailed feedback."""
    return ask_gemini(prompt)

def ask_gemini_vision(image_path: str, prompt: str = "What is in this image?") -> str:
    """
    Send an image to Gemini and ask a question about it.
    
    Args:
        image_path: Path to image file
        prompt: Question about the image
    
    Returns:
        Gemini's analysis
    """
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        image = {
            "parts": [
                {
                    "inline_data": {
                        "mime_type": "image/jpeg",
                        "data": open(image_path, "rb").read(),
                    }
                }
            ]
        }
        response = model.generate_content([prompt, image])
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# Convenience function for notebooks
def g(prompt: str) -> str:
    """Quick shorthand for ask_gemini()"""
    return ask_gemini(prompt)

if __name__ == "__main__":
    # Test
    print(ask_gemini("can u tell me what is api keys"))
