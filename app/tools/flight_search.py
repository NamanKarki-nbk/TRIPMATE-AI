
from dotenv import load_dotenv
from langchain_core.tools import tool
import airportsdata
import os 
import requests


load_dotenv()

AIRPORTS = airportsdata.load("IATA")
api_key = os.getenv("SERP_API_KEY")


def _find_airports(location: str, limit: int = 5) -> list[str]:
    """Find matching IATA codes and names for a city name or IATA code."""
    query = location.strip().lower()
    if not query:
        return []

    matches = []
    for code, info in AIRPORTS.items():
        city = info.get("city", "").lower()
        if code.lower() == query or city == query:
            matches.append(f"{code} ({info.get('name', 'Unknown Airport')})")
            if len(matches) >= limit:
                break
    return matches


@tool
def search_location_code(departure: str, arrival: str) -> dict[str, list[str]]:
    """
    Find IATA airport codes for the departure and arrival cities (or IATA codes).
    """
    return {
        "departure": _find_airports(departure),
        "arrival": _find_airports(arrival),
    }


@tool
def search_flights(departure_id: str , arrival_id:str, outbound_date:str, return_date:str) -> list[dict]:
    """Search for flights between two airports using SerpAPI Expedia Flights.

    If you only have city names, call `search_location_code` first to get
    their 3-letter IATA airport codes before calling this tool.

    Args:
        departure_id: 3-letter IATA code of the departure airport (e.g., "KTM").
        arrival_id: 3-letter IATA code of the arrival airport (e.g., "NRT").
        outbound_date: Departure date in "YYYY-MM-DD" format (e.g., "2026-05-10").
        return_date: Return date in "YYYY-MM-DD" format (e.g., "2026-05-15").

    Returns:
        A list of flight dictionaries containing departure_airport,
        arrival_airport, airline, duration, and price. Returns an empty
        list if no flights are found or the request fails.
    """

    flight_info = []
    url = "https://serpapi.com/search?engine=expedia_flights"
    params = {"api_key": api_key, "departure_id": departure_id, "arrival_id": arrival_id, "outbound_date": outbound_date, "return_date": return_date}
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  
        payload = response.json()
        for result in payload.get("organic_results", [])[:2]:
            for flight in result.get("flights", []):
                flight_info.append({
                    "departure_airport": (flight.get("departure_airport") or {}).get("name"),
                    "arrival_airport": (flight.get("arrival_airport") or {}).get("name"),
                    "airline": flight.get("airline"),
                    "duration": flight.get("duration"),
                    "price": result.get("price")

                })

            
        return flight_info

        
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return []
    



if __name__ == "__main__":
    print("Testing......")
    code = search_location_code.invoke({"departure": "Kathmandu", "arrival": "Tokyo"})
    print(code)

    flights = search_flights.invoke({
        "departure_id": code["departure"][0].split()[0],
        "arrival_id": code["arrival"][0].split()[0],
        "outbound_date": "2026-12-26",
        "return_date": "2027-01-15"
    })

    print(flights)  
