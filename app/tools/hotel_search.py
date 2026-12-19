import os
from typing import Optional
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


def _search_location(latitude: Optional[float], longitude: Optional[float]) -> str:
    """Reverse-geocode latitude and longitude into a readable address."""
    if latitude is None or longitude is None:
        return ""

    url = "https://nominatim.openstreetmap.org/reverse"
    params = {"lat": latitude, "lon": longitude, "format": "json"}
    headers = {"User-Agent": "TripMate-AI/1.0", "Accept-Language": "en"}

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        payload = response.json()
        return payload.get("display_name", "").strip()
    except requests.RequestException as e:
        print(f"Error reverse-geocoding coordinates: {e}")
        return ""


@tool
def hotel_search(
    query: str,
    check_in_date: str,
    check_out_date: str,
    sort_by: int = 13,
    max_price: Optional[int] = None,
    rating: int = 7,
) -> list[dict]:
    """Search for hotels in a destination using SerpAPI Google Hotels.

    Args:
        query: Destination city or area (e.g., "Pokhara", "Tokyo").
        check_in_date: Check-in date in "YYYY-MM-DD" format.
        check_out_date: Check-out date in "YYYY-MM-DD" format.
        sort_by: SerpAPI sort option (default 13 = highest rating).
        max_price: Optional maximum nightly price in USD (omit if no budget limit).
        rating: Minimum rating filter (7 = 3.5+, 8 = 4.0+, 9 = 4.5+).

    Returns:
        A list of up to 5 hotel dictionaries containing name, location,
        price_per_night, and rating. Returns an empty list on error.
    """
    hotel_details = []
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_hotels",
        "api_key": os.getenv("SERP_API_KEY"),
        "q": query,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "sort_by": sort_by,
        "rating": rating,
    }
    if max_price is not None:
        params["max_price"] = max_price

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        payload = response.json()
        for hotel in payload.get("properties", [])[:5]:
            coords = hotel.get("gps_coordinates") or {}
            hotel_details.append({
                "name": hotel.get("name") or "",
                "location": _search_location(
                    coords.get("latitude"),
                    coords.get("longitude"),
                ),
                "price_per_night": (hotel.get("rate_per_night") or {}).get("display_price", ""),
                "rating": str(hotel.get("overall_rating") or ""),
            })
    except requests.RequestException as e:
        print(f"Error fetching hotel data: {e}")

    return hotel_details


if __name__ == "__main__":
    print("Testing......")
    results = hotel_search.invoke({"query": "pokhara", "check_in_date": "2026-12-25", "check_out_date": "2026-12-26"})
    for hotel in results:
        print(hotel)