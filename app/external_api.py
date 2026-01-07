# Responsible ONLY for calling external API

import httpx
import os

API_URL = os.getenv("EXTERNAL_API_URL")
API_KEY = os.getenv("EXTERNAL_API_KEY")

async def fetch_summary(text: str) -> str:
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.post(
                API_URL,
                json={"text": text},
                headers={"Authorization": f"Bearer {API_KEY}"}
            )
            response.raise_for_status()
            return response.json()["summary"]
    except Exception:
        # Fail gracefully
        return "Summary service unavailable"
