# agent.py
# Cognitive agent for Planora – AI Travel Agent
# Mimics LLM reasoning: trip planning, budget calculation, day-wise schedule, weather, transport

import random
from data import CITY_DATA

# Function to calculate realistic daily budget
def calculate_budget(total_budget, duration):
    per_day = max(int(total_budget / duration), 50)  # minimum ₹50 per day for realism
    return per_day

# Function to generate day-wise itinerary
def generate_itinerary(city, duration):
    places = CITY_DATA[city]["places"]
    daily_plan = []
    for day in range(duration):
        selected_place = places[day % len(places)]
        morning = f"🌅 Morning: Visit {selected_place} & explore nearby areas"
        afternoon = "🍽 Afternoon: Local lunch & short rest"
        evening = "🌆 Evening: Free sightseeing & cultural walk"
        daily_plan.append({"morning": morning, "afternoon": afternoon, "evening": evening})
    return daily_plan

# Function to allocate budget across categories
def allocate_budget(total_budget):
    categories = ["Food", "Sightseeing", "Stay", "Transport"]
    remaining = total_budget
    allocation = {}
    for cat in categories[:-1]:
        val = random.randint(int(total_budget*0.15), int(total_budget*0.35))
        allocation[cat] = val
        remaining -= val
    allocation[categories[-1]] = remaining
    return allocation

# Function to select accommodation options
def select_stays(city):
    return CITY_DATA[city]["stay"][:4]

# Function to select food options
def select_food(city):
    return CITY_DATA[city]["food"][:4]

# Function to select transport strategy
def select_transport(city):
    options = CITY_DATA[city]["transport"]
    strategy = random.sample(options, min(2, len(options)))
    return " + ".join(strategy)

# Function to provide weather forecast
def get_weather(city, duration):
    return CITY_DATA[city]["weather"][:duration]

# Main function to generate complete trip plan
def run_agent(source, destination, budget, duration):
    if destination not in CITY_DATA:
        return {"error": f"Destination '{destination}' not found in database."}

    per_day_budget = calculate_budget(budget, duration)
    itinerary = generate_itinerary(destination, duration)
    budget_allocation = allocate_budget(budget)
    stays = select_stays(destination)
    food = select_food(destination)
    transport = select_transport(destination)
    weather = get_weather(destination, duration)

    result = {
        "source": source,
        "destination": destination,
        "total_budget": budget,
        "per_day_budget": per_day_budget,
        "duration": duration,
        "itinerary": itinerary,
        "budget_allocation": budget_allocation,
        "stay": stays,
        "food": food,
        "transport": transport,
        "weather": weather
    }

    return result
