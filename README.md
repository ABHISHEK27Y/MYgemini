# Gemini API Helper

A simple Python helper library to interact with Google's Gemini AI API. This project provides easy-to-use functions for asking questions, analyzing code, and processing images with Gemini.

## Features

- 🤖 **Easy API Access** - Simple functions to interact with Gemini
- 💬 **Text Generation** - Ask Gemini questions and get responses
- 🔍 **Code Analysis** - Review, debug, optimize, and explain Python code
- 🖼️ **Image Analysis** - Send images to Gemini and ask questions about them
- ⚡ **Quick Shorthand** - Use `g()` function for quick queries

## Prerequisites

- Python 3.8+
- Google Gemini API key (get it from [Google AI Studio](https://aistudio.google.com/app/apikey))

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ABHISHEK27Y/MYgemini.git
cd MYgemini
```

### 2. Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install google-generativeai python-dotenv
```

### 4. Setup API Key

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` and add your Gemini API key:

```
GEMINI_API_KEY=your_actual_api_key_here
```

**Note:** Never commit `.env` file to GitHub. It's protected by `.gitignore`.

## Usage Examples

### Basic Query

```python
from gemini_helper import ask_gemini

response = ask_gemini("What is machine learning?")
print(response)
```

### Quick Shorthand

```python
from gemini_helper import g

result = g("Explain quantum computing")
print(result)
```

### Code Analysis

```python
from gemini_helper import analyze_code

code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
"""

# Review code
review = analyze_code(code, task="review")
print(review)

# Optimize code
optimization = analyze_code(code, task="optimize")
print(optimization)

# Explain code
explanation = analyze_code(code, task="explain")
print(explanation)
```

### Image Analysis

```python
from gemini_helper import ask_gemini_vision

result = ask_gemini_vision("path/to/image.jpg", "What is in this image?")
print(result)
```

## API Functions

### `ask_gemini(prompt, model="gemini-2.5-flash")`

Ask Gemini a question.

**Parameters:**
- `prompt` (str): The question or task
- `model` (str): Which Gemini model to use (default: gemini-2.5-flash)

**Returns:** AI-generated response (str)

### `analyze_code(code, task="review")`

Analyze Python code.

**Parameters:**
- `code` (str): The code to analyze
- `task` (str): What to do - "review", "debug", "optimize", "explain"

**Returns:** Analysis result (str)

### `ask_gemini_vision(image_path, prompt="What is in this image?")`

Send an image to Gemini and ask about it.

**Parameters:**
- `image_path` (str): Path to image file
- `prompt` (str): Question about the image

**Returns:** Gemini's analysis (str)

### `g(prompt)`

Quick shorthand for `ask_gemini()`.

**Returns:** AI-generated response (str)

## File Structure

```
MYgemini/
├── gemini_helper.py      # Main helper functions
├── GEMINI_SETUP.md       # Additional setup info
├── .env.example          # Template for environment variables
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Troubleshooting

### "GEMINI_API_KEY environment variable not found!"

- Make sure `.env` file exists in the project directory
- Verify you've added your API key to `.env`
- Ensure `.env` is loaded before importing `gemini_helper`

### API Key not working

- Double-check your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
- Ensure the API key has the correct permissions
- Check if your quota is exhausted on the Gemini API

## API Documentation

For more details on the Gemini API, visit: [Google Generative AI Documentation](https://ai.google.dev/docs)

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork, modify, and use this project for your own purposes!

## Support

If you encounter any issues, please check:
1. Your API key is correctly set in `.env`
2. You have an active internet connection
3. The Gemini API service is available
4. Your Python version is 3.8 or higher

---

## Available Models

- `gemini-2.5-flash` (latest, fast)
- `gemini-2.5-pro` (more capable)
- `gemini-2.0-flash`

Specify with: `ask_gemini(prompt, model="gemini-2.5-pro")`

---

## Common Tasks

**Generate code:**
```python
code = ask_gemini("Write a function to sort a list using bubble sort")
```

**Debug:**
```python
error_msg = "TypeError: unsupported operand type(s) for +: 'int' and 'str'"
debug_help = ask_gemini(f"I got this error: {error_msg}. How do I fix it?")
```

**Get explanations:**
```python
ask_gemini("Explain the concept of decorators in Python")
```

---

## Notes

- API key is required (already set)
- Free tier includes  2 million tokens/month
- Responses use Google's Gemini 2.5 Flash model by default
- No internet upload of code — API calls are secure
