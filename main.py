# Import required modules
import os  # Access environment variables

from dotenv import load_dotenv  # Load environment variables from .env file

# Load environment variables from .env file
load_dotenv()


def main():
    """
    Main function to display the OpenAI API key.
    This demonstrates how to use dotenv to load environment variables.
    """
    print("hellow from langchain-course!")
    # Retrieve the API key from environment variables
    api_key = os.environ.get("OPENAI_API_KEY")
    print("OPENAI_API_KEY:", api_key)


# Run main function only when script is executed directly (not imported)
if __name__ == "__main__":
    main()
