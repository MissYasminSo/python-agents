#!/usr/bin/python3

from ollama import generate
from agents.agent import root_agent

# Regular response
response = generate(root_agent, "Help ME!!!!")
print(response['response'])
