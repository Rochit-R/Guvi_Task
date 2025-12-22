def estimate_budget(flight, hotel_price, days):
    food_travel = 1200 * days
    return {
        "flight": flight,
        "hotel": hotel_price * days,
        "food_travel": food_travel,
        "total": flight + (hotel_price * days) + food_travel
    }
