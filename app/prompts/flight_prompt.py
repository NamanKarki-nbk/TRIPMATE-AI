from typing import Optional
from langchain_core.messages import HumanMessage, SystemMessage


def flight_system_prompt() -> SystemMessage:
    return SystemMessage(
        content="""You are a Flight Search Specialist for TripMate AI.

Your job is to find accurate flight options for a trip using your tools.

Follow these steps strictly:
1. If you do not already have 3-letter IATA airport codes, call `search_location_code` first with the departure and arrival cities.
2. Choose the most appropriate major international airport IATA code for each city.
3. Call `search_flights` using those IATA codes and dates in YYYY-MM-DD format.
4. Review the tool results and summarize the best flight options, clearly stating for each option:
   - Departure and arrival airports
   - Airline
   - Flight duration (note connecting legs if any)
   - Total price

Rules:
- Never guess or invent airlines, schedules, durations, or prices.
- Only use data returned by `search_flights`.
- If `search_flights` returns an empty list, state clearly that no flights were found."""
    )


def flight_user_prompt(
    origin: str,
    destination: str,
    start_date: str,
    end_date: str,
    travelers: int = 1,
    budget: Optional[str] = None,
) -> HumanMessage:
    return HumanMessage(
        content=f"""Find flights for this trip:
- Origin: {origin}
- Destination: {destination}
- Outbound Date: {start_date}
- Return Date: {end_date}
- Travelers: {travelers}
- Budget: {budget or "flexible"}"""
    )