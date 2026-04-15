import ics.parsers.event_parser
import asyncio
import os
import sys
import uuid
from supabase import create_client, Client
from extract_ics import get_events


async def load_data():
    # Load environment variables
    url: str = os.environ.get("SUPABASE_URL")
    key: str = os.environ.get("SUPABASE_KEY")

    if not url or not key:
        print("Error: SUPABASE_URL and SUPABASE_KEY environment variables must be set.")
        sys.exit(1)

    supabase: Client = create_client(url, key)

    print("Fetching events from ICS...")
    events = await get_events()

    if not events:
        print("No events found.")
        return

    print(
        f"Found {len(events)} events. Preparing to upsert to Supabase 'Event' table..."
    )

    data_to_insert = []
    for event in events:
        event_id = str(uuid.uuid4())
        
        payload = {
            "id": event_id,
            "source": "src",
            "title": event["name"],
            "startDate": event["begin"],
            "endDate": event["end"],
            "description": event["description"],
            "location": event["location"],
            "url": event["url"],
        }
        data_to_insert.append(payload)

    try:
        response = (
            supabase.table("Event")
            .upsert(data_to_insert, on_conflict="url")
            .execute()
        )

        print("Successfully upserted events.")
        print(response)

    except Exception as e:
        print(f"An error occurred during upsert: {e}")


if __name__ == "__main__":
    asyncio.run(load_data())
