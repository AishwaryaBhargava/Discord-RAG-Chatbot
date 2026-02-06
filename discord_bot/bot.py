import os
import logging
from dotenv import load_dotenv

import discord
import httpx

# -------------------------------------------------
# Environment
# -------------------------------------------------
load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_BOT_TOKEN not set")

API_BASE_URL = "http://127.0.0.1:8000"
RAG_ENDPOINT = f"{API_BASE_URL}/api/rag-query"
FEEDBACK_ENDPOINT = f"{API_BASE_URL}/api/feedback"

# -------------------------------------------------
# Logging
# -------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("discord-bot")

# -------------------------------------------------
# Discord Intents
# -------------------------------------------------
intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True

# -------------------------------------------------
# In-memory message context (thin state)
# message_id -> {question, answer}
# -------------------------------------------------
MESSAGE_CONTEXT = {}

# -------------------------------------------------
# Helpers
# -------------------------------------------------
def format_discord_reply(answer: str, citations: list[dict]) -> str:
    parts = []
    parts.append(f"**Answer:**\n{answer}")

    if citations:
        parts.append("\n**Sources:**")
        for c in citations:
            parts.append(f"- {c['source_file']} (page {c['page_number']})")
    else:
        parts.append("\n_No sources available._")

    return "\n".join(parts)

# -------------------------------------------------
# Discord Client
# -------------------------------------------------
class RAGBot(discord.Client):
    async def on_ready(self):
        logger.info(f"Logged in as {self.user} (id={self.user.id})")

    async def on_message(self, message):
        # Ignore bots
        if message.author.bot:
            return

        logger.info(
            f"Message from {message.author} in #{message.channel}: {message.content}"
        )

        thinking_msg = await message.channel.send("thinking...")

        payload = {"question": message.content}

        try:
            async with httpx.AsyncClient(timeout=30.0) as client_http:
                response = await client_http.post(RAG_ENDPOINT, json=payload)
                response.raise_for_status()

                data = response.json()
                answer = data.get("answer", "No answer returned.")
                citations = data.get("citations", [])

                reply_text = format_discord_reply(answer, citations)

        except Exception:
            logger.exception("Error calling RAG API")
            reply_text = "Something went wrong while processing your question."
            answer = reply_text

        await thinking_msg.edit(content=reply_text)

        # Add reactions
        await thinking_msg.add_reaction("👍")
        await thinking_msg.add_reaction("👎")

        # Save minimal context for feedback
        MESSAGE_CONTEXT[thinking_msg.id] = {
            "question": message.content,
            "answer": answer,
        }

    async def on_reaction_add(self, reaction, user):
        # Ignore bot reactions
        if user.bot:
            return

        message = reaction.message

        # Only handle reactions on messages we track
        if message.id not in MESSAGE_CONTEXT:
            return

        if str(reaction.emoji) not in {"👍", "👎"}:
            return

        rating = 5 if str(reaction.emoji) == "👍" else 1
        context = MESSAGE_CONTEXT[message.id]

        feedback_payload = {
            "question": context["question"],
            "answer": context["answer"],
            "rating": rating,
            "comment": None,
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client_http:
                await client_http.post(FEEDBACK_ENDPOINT, json=feedback_payload)
            logger.info(f"Feedback sent (rating={rating}) for message {message.id}")
        except Exception:
            logger.exception("Failed to send feedback")

# -------------------------------------------------
# Run
# -------------------------------------------------
client = RAGBot(intents=intents)
client.run(TOKEN)
