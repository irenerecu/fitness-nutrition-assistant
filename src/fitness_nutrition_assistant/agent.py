import os

from dotenv import load_dotenv
from openai import OpenAI
from toyaikit.chat.runners import OpenAIChatCompletionsRunner
from toyaikit.llm import OpenAIChatCompletionsClient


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


def create_agent(tools, instructions, chat_interface=None):
    return OpenAIChatCompletionsRunner(
        tools=tools,
        developer_prompt=instructions,
        chat_interface=chat_interface,
        llm_client=create_llm_client(),
    )