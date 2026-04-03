# ask_b.py - Simple Gemini AI chat app

# 1. Load environment variables from .env
from dotenv import load_dotenv
import os
load_dotenv()

# 2. Import Gemini API client (new)
import google.genai as genai

# 3. Get the Gemini API key from environment

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Error: GEMINI_API_KEY not found in your .env file.")
    exit(1)




# 4. Create the Gemini client with your API key (new API)
try:
    client = genai.Client(api_key=API_KEY)
    MODEL_NAME = "gemini-2.5-flash-lite"
except Exception as e:
    print("Error initializing Gemini client:", e)
    exit(1)

# 6. Main chat loop
print("\nWelcome to Ask B! Type your question and press Enter. Type 'exit' or 'quit' to leave.\n")
while True:
    # Get user input
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        print("Goodbye!")
        break
    try:
        # Send the question to Gemini and get a response
        response = client.models.generate_content(model=MODEL_NAME, contents=user_input)
        # Print the AI's answer
        print("B:", response.candidates[0].content.parts[0].text.strip())
    except Exception as e:
        # Handle API errors gracefully and show the actual error message
        print("Sorry, there was an error with the AI service. Please try again.\nError details:", e)
# ask_b.py - Simple Gemini AI chat app

# 1. Load environment variables from .env
from dotenv import load_dotenv
import os
load_dotenv()

# 2. Import Gemini API client
import google.generativeai as genai

# 3. Get the Gemini API key from environment
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Error: GEMINI_API_KEY not found in your .env file.")
    exit(1)

# 4. Configure Gemini with your API key
try:
    genai.configure(api_key=API_KEY)
except Exception as e:
    print("Error configuring Gemini API:", e)
    exit(1)

# 5. Set the model name (free tier friendly)
MODEL_NAME = "gemini-2.5-flash-lite"

# 6. Main chat loop
print("\nWelcome to Ask B! Type your question and press Enter. Type 'exit' or 'quit' to leave.\n")
while True:
    # Get user input
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        print("Goodbye!")
        break
    try:
        # Send the question to Gemini and get a response
        response = genai.generate_content(MODEL_NAME, user_input)
        # Print the AI's answer
        print("B:", response.text.strip() if hasattr(response, 'text') else response)
    except Exception as e:
        # Handle API errors gracefully
        print("Sorry, there was an error with the AI service. Please try again.")
