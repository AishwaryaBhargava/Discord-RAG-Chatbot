from app.core.logging import setup_logging
from app.services.retrieval_service import retrieve_context
from app.rag.prompt_builder import SYSTEM_PROMPT, build_user_prompt

setup_logging()

if __name__ == "__main__":
    question = "What is the AI Bootcamp schedule?"
    chunks = retrieve_context(question)

    user_prompt = build_user_prompt(question, chunks)

    print("\n--- SYSTEM PROMPT ---\n")
    print(SYSTEM_PROMPT)

    print("\n--- USER PROMPT ---\n")
    print(user_prompt[:2000])  # print first 2000 chars to keep terminal readable
