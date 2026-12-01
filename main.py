#!/usr/bin/python3

import asyncio
from ollama import generate
from agents.agent import root_agent
from google.adk.runners import InMemoryRunner

async def main():
    runner = InMemoryRunner(agent=root_agent)

    prompt = input("Enter prompt: ")

    await runner.run_debug(
        prompt,
        verbose=True
    )

asyncio.run(main())
