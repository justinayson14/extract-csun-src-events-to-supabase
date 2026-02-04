import aiohttp
import asyncio
import json
import unicodedata
from ics import Calendar


def clean_text(text: str) -> str:
    """Normalize and clean unicode characters from text."""
    if not text:
        return ""
    # NFKC normalization handles most compatibility characters (e.g., \u00a0 -> space)
    text = unicodedata.normalize("NFKC", text)
    # Collapse multiple spaces and newlines into a single space
    return " ".join(text.split())


async def fetch_ics(url: str) -> str:
    headers = {"User-Agent": "curl/7.81.0"}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url) as resp:
            return await resp.text()


async def main():
    url = "https://news.csun.edu/events/category/usu/month/?ical=1"
    ics_content = await fetch_ics(url)

    # Parse the ICS content
    c = Calendar(ics_content)

    events = []
    for event in c.events:
        events.append(
            {
                "name": event.name,
                "begin": event.begin.isoformat(),
                "end": event.end.isoformat(),
                "description": clean_text(event.description),
                "location": event.location,
                "url": event.url,
            }
        )

    print(json.dumps(events, indent=2, ensure_ascii=False))
    return events


if __name__ == "__main__":
    asyncio.run(main())
