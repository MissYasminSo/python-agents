from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

root_agent = Agent(
    model=LiteLlm(model='ollama_chat/llama3.2:1b'),
    name='explainer_agent',
    description='A helpful assistant for user questions.',
    instruction='''Explain programming topics clearly for beginner students.
        Provide responses in the following format:
        - Provide a short explaination of the topic
        - A list of key concepts
        - One simple example''',
)
