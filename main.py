
#https://github.com/yeyu2/Youtube_demos/blob/main/CrewAI_Panel_Update/main.py

import sys
from pathlib import Path

# Add src directory to Python path
src_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(src_dir))

import os
from dotenv import load_dotenv
import panel as pn
from langchain_openai import ChatOpenAI

from crewai import LLM
from dotenv import load_dotenv
load_dotenv()
os.environ['DEEPSEEK_API_KEY'] = os.getenv("DEEPSEEK_API_KEY")

llm = ChatOpenAI(

    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    model="deepseek-reasoner",
    #model="gpt-4o-mini", # call model by provider/model_name
    temperature=0.3,
    max_tokens=150,
    top_p=0.9,
    frequency_penalty=0.1,
    presence_penalty=0.1,
    stop=["END"],
    seed=42
)

pn.extension(design="material")

#from research_crew.crew import ResearchCrew
from hyd001.crew import Hyd001
#from research_crew.crew import chat_interface
from hyd001.crew import chat_interface
import threading

from crewai.agents.agent_builder.base_agent_executor_mixin import CrewAgentExecutorMixin
import time

def custom_ask_human_input(self, final_answer: dict) -> str:
      
    global user_input

    chat_interface.send(final_answer, user="Assistant", respond=False)

    prompt = "Please provide feedback on the Final Result and the Agent's actions: "
    chat_interface.send(prompt, user="System", respond=False)

    while user_input == None:
        time.sleep(1)  

    human_comments = user_input
    user_input = None

    return human_comments


CrewAgentExecutorMixin._ask_human_input = custom_ask_human_input

user_input = None
crew_started = False

def initiate_chat(message):
    global crew_started
    crew_started = True
    
    try:
        # Initialize crew with inputs
        inputs = {"user_input": message , 'current_year': 2025}
        crew = Hyd001().crew()
        result = crew.kickoff(inputs=inputs)
        
        # Send results back to chat
    except Exception as e:
        chat_interface.send(f"An error occurred: {e}", user="Assistant", respond=False)
    crew_started = False

def callback(contents: str, user: str, instance: pn.chat.ChatInterface):
    global crew_started
    global user_input

    if not crew_started:
        thread = threading.Thread(target=initiate_chat, args=(contents,))
        thread.start()

    else:
        user_input = contents

chat_interface.callback = callback 

# Send welcome message
chat_interface.send(
    "Welcome! I'm your AI Hydraulic Systems Assistant. What u would you build ?",
    user="Assistant",
    respond=False
)

# Make it servable
chat_interface.servable()

