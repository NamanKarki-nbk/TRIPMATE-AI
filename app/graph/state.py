from typing import Annotated, Optional
from pydantic import BaseModel, Field
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class FlightResult(BaseModel):
    airport: str = ""
    airline: str = ""
    departure: str = ""
    arrival: str = ""
    price: str = ""
    duration: str = ""


class HotelResult(BaseModel):
    name: str = ""
    location: str = ""
    price_per_night: str = ""
    rating: str = ""


class ItineraryResult(BaseModel):
    day: int = 0
    title: str = ""
    activities: list[str] = Field(default_factory=list)


class TripState(BaseModel):
    """Shared state that flows through every node in the graph."""

    messages: Annotated[list[AnyMessage], add_messages] = Field(default_factory=list)

    # User input
    user_query: str = ""

    # Extracted trip details
    origin: str = ""
    destination: str = ""
    start_date: str = ""
    end_date: str = ""
    budget: Optional[str] = None
    travelers: int = 1

    # Agent outputs
    airplane: list[FlightResult] = Field(default_factory=list)
    hotel: list[HotelResult] = Field(default_factory=list)
    itinerary: list[ItineraryResult] = Field(default_factory=list)

    # Final
    final_answer: str = ""