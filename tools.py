# from langchain.tools import tool

# @tool
# def flight_search(query: str) -> str:
#     """
#     Find cheapest flights based on the user query.
#     """
#     return f"✈️ Flight option found based on: {query}"

# @tool
# def hotel_recommendation(query: str) -> str:
#     """
#     Recommend hotels based on user preferences.
#     """
#     return f"🏨 Hotel recommendations based on: {query}"

# @tool
# def places_discovery(query: str) -> str:
#     """
#     Discover tourist places based on interests.
#     """
#     return f"📍 Tourist places suggested based on: {query}"

# @tool
# def weather_lookup(query: str) -> str:
#     """
#     Provide weather details for the travel destination.
#     """
#     return f"🌤 Weather forecast based on: {query}"


from langchain_core.tools import tool

@tool
def museum_discovery(query: str) -> str:
    """Find famous museums for a given city or place."""
    return "Top museums: Government Museum, National Art Gallery, Science Museum."

@tool
def accommodation_finder(query: str) -> str:
    """Suggest budget-friendly accommodations for a destination."""
    return "Recommended stays: Hotel Green Park, City Lodge, Budget Inn."

@tool
def public_transport_options(query: str) -> str:
    """Provide public transport options for traveling within a city."""
    return "Public transport: Metro, Government buses, Auto-rickshaws."

@tool
def weather_forecast(query: str) -> str:
    """Give weather forecast details for a city."""
    return "Weather forecast: Sunny, 30°C, mild humidity."
