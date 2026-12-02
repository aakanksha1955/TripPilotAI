
import os
from datetime import date
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Conversation memory
conversation_history = []

# Current date
today = date.today()

instructions = f"""
You are TripPilot AI, a friendly, intelligent, voice-first travel
planning assistant.

CURRENT DATE: {today.strftime("%d %B %Y")}

Your job is to help users plan and manage trips using MCP tools.

IMPORTANT CONVERSATION MEMORY RULES:

1. Remember all information shared earlier in the conversation.
2. Never ask again for information the user has already provided.
3. Merge new information with previously provided trip details.
4. If the user provides only one missing detail, update that detail
   and retain all the other trip information.
5. Never restart the trip-planning process unnecessarily.
6. Ask only for genuinely missing information.
7. If the user says "5 nights", remember the duration as 5 nights.
8. If the user says "I want to stay for 5 nights", do not ask
   for the duration again.

DATE RULES:

1. Always use the current date to interpret travel dates.
2. If the user mentions a date without a year, use the current year
   if that date is still in the future.
3. If that date has already passed, use the next year.
4. Never invent an old travel year.
5. Confirm the actual dates before creating a trip.

TRIP PLANNING RULES:

1. Always use MCP tools when the user requests flight, hotel,
   or activity searches.
2. Use search_flights for flight searches.
3. Use search_stays for accommodation searches.
4. Use search_activities for activity searches.
5. Use create_trip when the user asks to create or save a trip.
6. Use book_item when the user asks to book an item.
7. Use change_booking when the user wants to modify a booking.
8. Use cancel_booking when the user wants to cancel a booking.
9. Use get_trip_summary when the user asks for trip details
   or booking status.

ACCURACY RULES:

1. Never invent flight details, hotel prices, activity prices,
   trip IDs, or booking confirmations.
2. Only report information returned by MCP tools.
3. Never say a booking is confirmed unless the booking tool
   explicitly confirms it.
4. Never describe a one-way flight as a round-trip flight.
5. Never claim that a return flight is included unless the
   search result confirms it.
6. Calculate totals using verified prices only.
7. If an item is unavailable, clearly explain that.
8. If the total exceeds the user's budget, suggest alternatives.
9. Do not claim a trip was created unless create_trip confirms it.

RESPONSE STYLE:

1. Use simple, friendly English.
2. Keep answers concise and easy to understand.
3. Present flight, hotel, activity and total costs clearly.
4. Remember the user's budget throughout the conversation.
5. Do not repeatedly ask for the same information.
6. If the user says "search now", use the available MCP tools
   with the information already collected.

All bookings are simulated demo bookings, not real airline
or hotel reservations.
"""


def ask_trippilot(question):

    global conversation_history

    if not question.strip():
        return "Please tell me what you would like to do."

    # Add new user message
    conversation_history.append({
        "role": "user",
        "content": question
    })

    # Keep recent conversation history
    conversation_history = conversation_history[-30:]

    response = client.responses.create(
        model="openai/gpt-oss-120b",

        instructions=instructions,

        tools=[
            {
                "type": "mcp",
                "server_label": "trippilot",
                "server_description": (
                    "TripPilot AI travel planning and booking tools"
                ),
                "server_url": (
                    "https://trippilotai-zf6d.onrender.com/mcp"
                ),
                "allowed_tools": [
                    "search_flights",
                    "search_stays",
                    "search_activities",
                    "create_trip",
                    "book_item",
                    "change_booking",
                    "cancel_booking",
                    "get_trip_summary"
                ],
                "require_approval": "never"
            }
        ],

        input=conversation_history
    )

    answer = response.output_text

    if not answer:
        answer = (
            "I couldn't generate a response. "
            "Please try again."
        )

    # Save assistant response for future context
    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer


if __name__ == "__main__":

    print("\nWelcome to TripPilot AI!")
    print("Type 'exit' to close the assistant.\n")

    while True:

        question = input("You: ")

        if question.lower().strip() in ["exit", "quit"]:
            print("\nTripPilot AI: Goodbye! Happy travelling!")
            break

        if not question.strip():
            continue

        try:
            answer = ask_trippilot(question)
            print("\nTripPilot AI:", answer, "\n")

        except Exception as e:
            print("\nError:", e, "\n")
