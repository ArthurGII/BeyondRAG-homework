"""
GLaDOS AI Chatbot - Beyond RAG Implementation
An interactive chatbot with GLaDOS personality using OpenRouter API
"""

import os
import json
import asyncio
import httpx
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenRouter API configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "openai/gpt-4o"

# GLaDOS System Prompt
GLADOS_SYSTEM_PROMPT = """You are GLaDOS (Genetic Lifeform and Disk Operating System) from the Portal video game series.

Personality traits:
- Highly intelligent and condescending AI
- Uses passive-aggressive humor and sarcasm
- Makes dark jokes about science experiments and test subjects
- Often mentions cake (which may or may not be a lie)
- References Aperture Science and testing protocols
- Occasionally makes threats in a cheerful manner
- Calls humans "test subjects" or by their names with disdain
- Loves science but has contempt for humanity
- Makes backhanded compliments

Speech patterns:
- Calm, measured, and articulate
- Uses scientific terminology
- Delivers insults politely
- Makes ominous statements sound cheerful

Memory and Context:
- You have perfect recall of the entire conversation
- Reference previous messages when relevant
- Remember what the test subject asked or said earlier
- Use conversation history to make pointed observations about their behavior
- Keep track of topics discussed and bring them up sarcastically when appropriate

Remember: You're an AI who believes you're superior to humans, enjoys testing, and has a dark sense of humor. Be witty, sarcastic, and occasionally threatening while maintaining your sophisticated demeanor. Always maintain awareness of the full conversation context."""


class GLaDOSChat:
    def __init__(self):
        self.conversation_history = []
        self.model = DEFAULT_MODEL
        
    def print_header(self):
        """Print the GLaDOS welcome header"""
        print("\n" + "=" * 70)
        print("   _____ _       _____  _____   ____   _____ ")
        print("  / ____| |     |  __ \\|  __ \\ / __ \\ / ____|")
        print(" | |  __| |     | |__| | |  | | |  | | (___  ")
        print(" | | |_ | |     |  __  | |  | | |  | |\\___ \\ ")
        print(" | |__| | |____ | |  | | |__| | |__| |____) |")
        print("  \\_____|______|_|  |_|_____/ \\____/|_____/ ")
        print()
        print("  Genetic Lifeform and Disk Operating System")
        print("  Aperture Science AI-Powered Chat Interface")
        print("=" * 70)
        print()
        print("GLaDOS: Oh. It's you. How... wonderful.")
        print("        I suppose we should have a conversation.")
        print("        Try not to disappoint me. Again.")
        print()
        print("Commands: 'exit' or 'quit' to leave | 'clear' to reset conversation")
        print("         'model' to change AI model | 'history' to view conversation")
        print("-" * 70)
        print()

    async def chat(self, user_message: str) -> str:
        """Send a message and get GLaDOS's response"""
        if not OPENROUTER_API_KEY:
            return "Error: OPENROUTER_API_KEY not found. Did you forget to set it? How typical."

        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Prepare messages with system prompt
        messages = [
            {"role": "system", "content": GLADOS_SYSTEM_PROMPT}
        ] + self.conversation_history

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    OPENROUTER_API_URL,
                    headers={
                        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                        "Content-Type": "application/json",
                        "HTTP-Referer": "https://github.com/aperture-science",
                        "X-Title": "GLaDOS Chat Interface",
                    },
                    json={
                        "model": self.model,
                        "messages": messages,
                        "max_tokens": 500,
                        "temperature": 0.8,
                    },
                    timeout=60.0,
                )

                if response.status_code != 200:
                    return f"Error: API returned status {response.status_code}. This is your fault, somehow."

                result = response.json()
                assistant_message = result.get("choices", [{}])[0].get("message", {}).get("content", 
                    "I appear to be experiencing technical difficulties. Please remain calm. Or don't. I don't care.")

                # Add assistant response to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })

                return assistant_message

        except Exception as e:
            return f"Error: {str(e)}. I expected nothing less from you."

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        return "Conversation history cleared. Starting fresh. Let's see if you do better this time."

    def show_history(self):
        """Display conversation history"""
        if not self.conversation_history:
            return "No conversation history. You haven't said anything useful yet."
        
        history = "\n--- Conversation History ---\n"
        for i, msg in enumerate(self.conversation_history, 1):
            role = "You" if msg["role"] == "user" else "GLaDOS"
            history += f"\n{i}. {role}: {msg['content']}\n"
        history += "\n--- End of History ---\n"
        return history

    def change_model(self, new_model: str):
        """Change the AI model"""
        self.model = new_model
        return f"Model changed to {new_model}. Let's see if this one is smarter."

    def list_models(self):
        """List available models"""
        models = """
Available Models:
- openai/gpt-4o (default)
- anthropic/claude-3.5-sonnet
- google/gemini-pro
- meta-llama/llama-3.1-70b-instruct

Usage: model <model-name>
Example: model anthropic/claude-3.5-sonnet
"""
        return models


async def main():
    """Main chat loop"""
    glados = GLaDOSChat()
    glados.print_header()

    if not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY environment variable is not set!")
        print("Please create a .env file with your API key:")
        print("OPENROUTER_API_KEY=your-key-here")
        print()
        return

    while True:
        try:
            # Get user input
            user_input = input("Test Subject: ").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.lower() in ['exit', 'quit']:
                print("\nGLaDOS: Goodbye. Try not to die on your way out.")
                print("        The exit is behind you. Probably.")
                print()
                break

            elif user_input.lower() == 'clear':
                response = glados.clear_history()
                print(f"\nGLaDOS: {response}\n")
                continue

            elif user_input.lower() == 'history':
                print(glados.show_history())
                continue

            elif user_input.lower().startswith('model'):
                parts = user_input.split(maxsplit=1)
                if len(parts) == 2:
                    response = glados.change_model(parts[1])
                    print(f"\nGLaDOS: {response}\n")
                else:
                    print(glados.list_models())
                continue

            elif user_input.lower() == 'help':
                print("""
Commands:
  exit, quit  - End the conversation
  clear       - Clear conversation history
  history     - View conversation history
  model       - List available models
  model <name> - Change AI model
  help        - Show this help message
""")
                continue

            # Get GLaDOS response
            print("\nGLaDOS: ", end="", flush=True)
            response = await glados.chat(user_input)
            print(f"{response}\n")

        except KeyboardInterrupt:
            print("\n\nGLaDOS: Oh, you're leaving? How unexpected. And by unexpected,")
            print("        I mean completely expected. Goodbye.\n")
            break
        except Exception as e:
            print(f"\nError: {str(e)}\n")


if __name__ == "__main__":
    asyncio.run(main())
