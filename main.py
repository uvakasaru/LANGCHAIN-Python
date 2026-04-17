# Import required modules
from dotenv import load_dotenv  # Load environment variables from .env file
# import os  # Access environment variables

from langchain_core.prompts import PromptTemplate # import PromptTemplate from LangChain
from langchain_ollama import OllamaLLM # import Ollama from LangChain 
from langchain_openai import ChatOpenAI # import ChatOpenAI from LangChain 
# Load environment variables from .env file
load_dotenv()

def main():
    """
    Main function to display the OpenAI API key.
    This demonstrates how to use dotenv to load environment variables.
    """
    #print("hellow from langchain-course!")
    #Retrieve the API key from environment variables
    #api_key = os.environ.get("OPENAI_API_KEY") 
    #print("OPENAI_API_KEY:", api_key)
    information = """
    Employment-based visa filing dates:
    1st: Current for all except China (01DEC23), India (01DEC23)
    2nd: Current for all except China (01JAN22), India (15JAN15)
    3rd: Current for all other countries refer USCIS website
    """
    
    summary_template = """
Given the information {information} about employment-based visa filing dates, summarize the key points.
"""

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template)

    #llm = OllamaLLM(model="llama2")
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    #summary_chain = L
    # LMChain(llm=llm1, prompt=summary_prompt_template)

    chain = summary_prompt_template | llm

    print("Starting to generate response with {chain}...")
    response = chain.invoke({"information": information})
    print("Response:", response)
# Run main function only when script is executed directly (not imported)

if __name__ == "__main__":
    main()
    

    