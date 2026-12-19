from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

web_search = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="advanced",
)


@tool
def search_places(destination: str, interests: str = "") -> list[dict]:
    """Search for top attractions, activities, and restaurants in a destination.

    Args:
        destination: Target city or region (e.g., "Pokhara", "Tokyo").
        interests: Optional travel focus (e.g., "adventure, local food, temples").

    Returns:
        A list of place dictionaries containing title, content, and url.
        Returns an empty list on error.
    """
    query = f"top tourist attractions things to do restaurants in {destination.strip()}"
    if interests.strip():
        query += f" {interests.strip()}"

    places = []
    try:
        payload = web_search.invoke({"query": query})
        if isinstance(payload, dict):
            for item in payload.get("results", []):
                places.append({
                    "title": item.get("title", ""),
                    "content": item.get("content", ""),
                    "url": item.get("url", ""),
                })
    except Exception as e:
        print(f"Error searching places: {e}")
        return []

    return places


if __name__ == "__main__":
    print("Testing......")
    results = search_places.invoke({
        "destination": "Pokhara",
        "interests": "lakes, mountains, local food",
    })
    for place in results:
        print(place)