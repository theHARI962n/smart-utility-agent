from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools.calculator import calculator
from tools.currency_tool import convert_currency
from tools.weather import get_weather

load_dotenv()

def create_agent():
    # Debug check
    print("Groq Key loaded:", os.getenv("GROQ_API_KEY") is not None)

    model = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )

    tools = [calculator, get_weather, convert_currency]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", """You are a helpful AI assistant.

              You have access to tools.

                  When you use a tool:
                     - Call it only once if sufficient.
                     - After receiving the tool result, provide a FINAL answer to the user.
                     - Do NOT call the same tool repeatedly.
                     - If the answer is already known, respond directly.

                  Always end with a clear final answer."""),
                    ("human", "{input}"),
                    ("placeholder", "{agent_scratchpad}")
        ]
    )

    agent = create_tool_calling_agent(
        llm=model,
        tools=tools,
        prompt=prompt
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=3
    )

    return agent_executor