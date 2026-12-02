import os
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

# Initialize LLM
llm = ChatOllama(model="llama3.2:3b", temperature=0)

# Calendar Configuration
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
TIMEZONE = ZoneInfo("Asia/Colombo")

# Google Calendar Authentication
def authenticate_calendar():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("calendar", "v3", credentials=creds)


service = authenticate_calendar()

print("Google Calendar connected successfully!")

# Tool 1 - Check Today's Schedule
@tool
def check_today_schedule() -> str:
    """Retrieve today's Google Calendar events."""

    now = datetime.now(TIMEZONE)

    start = now.replace(
        hour=0, minute=0, second=0, microsecond=0
    )

    end = start + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    if not events:
        return "No events scheduled for today."

    results = []

    for event in events:
        title = event.get("summary", "Untitled Event")
        event_start = event["start"].get(
            "dateTime", event["start"].get("date")
        )

        results.append(f"{title} - {event_start}")

    return "\n".join(results)
# Tool 2 - Create Calendar Event
@tool
def create_calendar_event(
    title: str, start_time: str, end_time: str
) -> str:
    """Create a calendar event using ISO datetime format."""

    start = datetime.fromisoformat(start_time)
    end = datetime.fromisoformat(end_time)

    if start.tzinfo is None:
        start = start.replace(tzinfo=TIMEZONE)

    if end.tzinfo is None:
        end = end.replace(tzinfo=TIMEZONE)

    if end <= start:
        return "End time must be after start time."

    print("\nEvent:", title)
    print("Start:", start)
    print("End:", end)

    confirm = input("Create this event? (yes/no): ")

    if confirm.strip().lower() != "yes":
        return "Event creation cancelled."

    event = {
        "summary": title,
        "start": {
            "dateTime": start.isoformat(),
            "timeZone": "Asia/Colombo"
        },
        "end": {
            "dateTime": end.isoformat(),
            "timeZone": "Asia/Colombo"
        }
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    return f"Event created successfully: {created_event['summary']}"
# Register Calendar Tools
tools = [
    check_today_schedule,
    create_calendar_event
]

llm_with_tools = llm.bind_tools(tools)

tool_map = {t.name: t for t in tools}

# Agent Execution Loop
print("GOOGLE CALENDAR AI AGENT")
print("Type exit to stop")

while True:
    query = input("\nYou: ").strip()

    if query.lower() == "exit":
        break

    today = datetime.now(TIMEZONE).strftime("%Y-%m-%d")

    messages = [
        SystemMessage(
            content=f"Today's date is {today}. "
            "You are a Google Calendar assistant. "
            "Use check_today_schedule to check today's events. "
            "Use create_calendar_event to create events. "
            "Use ISO datetime format for start and end times. "
            "The timezone is Asia/Colombo."
        ),
        HumanMessage(content=query)
    ]

    try:
        response = llm_with_tools.invoke(messages)
        calls = response.tool_calls

        if not calls:
            cleaned = response.content.replace(
                '""parameters"', '"parameters"'
            )

            try:
                data = json.loads(cleaned)

                calls = [{
                    "name": data.get("name"),
                    "args": data.get(
                        "parameters",
                        data.get("arguments", {})
                    )
                }]

            except ValueError:
                print("Agent:", response.content)
                continue

        for call in calls:
            name = call["name"]

            if name in tool_map:
                print("[TOOL SELECTED]", name)

                result = tool_map[name].invoke(call["args"])

                print("[TOOL RESULT]", result)
                print("Agent:", result)

            else:
                print("Unknown tool:", name)

    except Exception as e:
        print("Error:", e)
