import asyncio
from app.core.logging import setup_logging
from app.rag.llm_client import AzureDeepSeekClient

setup_logging()

async def main():
    client = AzureDeepSeekClient()

    response = await client.chat(
        system_prompt="You are a helpful assistant.",
        user_prompt="Say hello in one sentence.",
    )

    print("\nLLM response:\n")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
