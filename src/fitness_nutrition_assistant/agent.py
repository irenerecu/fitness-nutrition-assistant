import os

from dotenv import load_dotenv
from openai import OpenAI
from toyaikit.chat.runners import OpenAIChatCompletionsRunner
from toyaikit.llm import OpenAIChatCompletionsClient
from toyaikit.tools import Tools

from fitness_nutrition_assistant.exercises import ExerciseSearch
from fitness_nutrition_assistant.foods import FoodSearch
from fitness_nutrition_assistant.prompts import INSTRUCTIONS


def create_llm_client():
    load_dotenv()
    base_url = os.getenv("LLM_BASE_URL")

    client = OpenAI(api_key=os.getenv("LLM_API_KEY"), base_url=base_url)

    extra = {}
    if base_url and "groq.com" in base_url:
        extra = {"extra_body": {"include_reasoning": False}}

    return OpenAIChatCompletionsClient(
        model=os.getenv("LLM_MODEL"),
        client=client,
        extra_kwargs=extra,
    )


def create_agent(chat_interface=None):
    tools = Tools()
    tools.add_tool(ExerciseSearch().search_exercises)
    tools.add_tool(FoodSearch().search_foods)

    return OpenAIChatCompletionsRunner(
        tools=tools,
        developer_prompt=INSTRUCTIONS,
        chat_interface=chat_interface,
        llm_client=create_llm_client(),
    )