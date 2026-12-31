from dotenv import load_dotenv
from pyexpat import model
from turtle import mode
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_tavily import TavilyResearch
#from tavily import TavilyClient

load_dotenv()

#tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet 
#     Args :
#         query : the query to search for 
#     Returns:    
#         The search result
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)

llm = ChatGroq(model="openai/gpt-oss-20b")
tools = [TavilyResearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="What in the weather in Montreal")})
    print(result)


if __name__ == "__main__":
    main()
