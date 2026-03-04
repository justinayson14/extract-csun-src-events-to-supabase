import aiohttp
import asyncio
import json
import unicodedata
from ics import Calendar


def clean_text(text: str) -> str:
    """Normalize and clean unicode characters from text."""
    if not text:
        return ""
    text = unicodedata.normalize("NFKC", text)
    return " ".join(text.split())


async def fetch_ics(url: str) -> str:
    headers = {"User-Agent": "curl/7.81.0"}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url) as resp:
            return await resp.text()


async def get_events():
    url = "https://news.csun.edu/events/category/usu/month/?ical=1"
    ics_content = await fetch_ics(url)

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

    return events


async def main():
    events = await get_events()
    print(json.dumps(events, indent=2, ensure_ascii=False))
    return events


if __name__ == "__main__":
    asyncio.run(main())
