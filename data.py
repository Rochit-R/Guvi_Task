# data.py
# Knowledge base for Planora – AI Travel Agent
# 25 global cities with detailed budget, accommodation, food, attractions, transport, and weather

CITY_DATA = {
    "New York": {
        "daily_budget": 200,
        "stay": ["Budget Inn Manhattan", "Backpackers Hostel NYC", "Central Park Lodge", "Downtown Hostel", "Chelsea Budget Hotel"],
        "food": ["Street Hot Dogs", "Budget Deli", "Local Cafe", "Pizza Corner", "Fast Food Chains"],
        "places": ["Statue of Liberty", "Central Park", "Times Square", "Metropolitan Museum of Art", "Brooklyn Bridge", "Empire State Building"],
        "transport": ["Subway", "Bus", "Walk", "Taxi"],
        "weather": [5, 7, 12, 18, 24, 28, 30]
    },
    "London": {
        "daily_budget": 180,
        "stay": ["Budget London Hostel", "Backpackers Inn London", "Central Lodge", "King's Cross Hostel", "West End Budget Hotel"],
        "food": ["Fish & Chips Stall", "Street Sandwiches", "Local Cafe", "Budget Pub", "Bakery Snacks"],
        "places": ["British Museum", "Tower of London", "London Eye", "Buckingham Palace", "Camden Market", "Hyde Park"],
        "transport": ["Underground", "Bus", "Walk", "Taxi"],
        "weather": [4, 6, 9, 15, 20, 23, 25]
    },
    "Paris": {
        "daily_budget": 170,
        "stay": ["Budget Hostel Paris", "Backpackers Inn Paris", "Montmartre Lodge", "Central Hostel", "Latin Quarter Hotel"],
        "food": ["Crepe Stand", "Boulangerie", "Street Cafe", "Budget Bistro", "Sandwich Shop"],
        "places": ["Eiffel Tower", "Louvre Museum", "Notre-Dame Cathedral", "Montmartre", "Seine River Walk", "Champs-Élysées"],
        "transport": ["Metro", "Bus", "Walk", "Taxi"],
        "weather": [5, 7, 12, 17, 21, 25, 28]
    },
    "Tokyo": {
        "daily_budget": 190,
        "stay": ["Budget Hostel Tokyo", "Backpackers Inn Shinjuku", "Central Tokyo Lodge", "Asakusa Hostel", "Shibuya Budget Hotel"],
        "food": ["Ramen Shop", "Street Sushi", "Budget Cafe", "Convenience Store Meals", "Local Bento"],
        "places": ["Tokyo Tower", "Meiji Shrine", "Shibuya Crossing", "Akihabara", "Ueno Park", "Senso-ji Temple"],
        "transport": ["Metro", "Train", "Walk", "Bus"],
        "weather": [3, 5, 10, 15, 20, 25, 28]
    },
    "Sydney": {
        "daily_budget": 160,
        "stay": ["Budget Hostel Sydney", "Backpackers Inn Darling Harbour", "Central Lodge", "Bondi Beach Hostel", "Kings Cross Budget Hotel"],
        "food": ["Street Cafe", "Budget Deli", "Local Seafood Spot", "Fast Food Chains", "Bakery Snacks"],
        "places": ["Sydney Opera House", "Harbour Bridge", "Bondi Beach", "Darling Harbour", "Taronga Zoo", "Royal Botanic Gardens"],
        "transport": ["Train", "Bus", "Walk", "Ferry"],
        "weather": [18, 19, 21, 23, 25, 27, 28]
    },
    "Dubai": {
        "daily_budget": 150,
        "stay": ["Budget Dubai Hostel", "Backpackers Inn Dubai", "Deira Lodge", "Al Barsha Budget Hotel", "Central Hostel Dubai"],
        "food": ["Street Shawarma", "Local Cafe", "Budget Deli", "Fast Food Chains", "Bakery Snacks"],
        "places": ["Burj Khalifa", "Dubai Mall", "Palm Jumeirah", "Desert Safari", "Dubai Creek", "Dubai Museum"],
        "transport": ["Metro", "Bus", "Taxi", "Walk"],
        "weather": [18, 20, 23, 28, 33, 38, 40]
    },
    "Singapore": {
        "daily_budget": 140,
        "stay": ["Budget Hostel Singapore", "Backpackers Inn Chinatown", "Little India Lodge", "Central Hostel", "Bugis Budget Hotel"],
        "food": ["Hawker Centre Meals", "Street Satay", "Local Cafe", "Budget Deli", "Fast Food Chains"],
        "places": ["Marina Bay Sands", "Gardens by the Bay", "Sentosa Island", "Merlion Park", "Singapore Zoo", "Chinatown"],
        "transport": ["MRT", "Bus", "Walk", "Taxi"],
        "weather": [25, 26, 27, 28, 29, 30, 31]
    },
    "Bangalore": {
        "daily_budget": 70,
        "stay": ["Budget Hotel Bangalore", "Hostel MG Road", "Backpackers Inn", "Central Lodge", "Brigade Road Hostel"],
        "food": ["Street South Indian Meals", "Local Cafe", "Budget Mess", "Fast Food", "Dosa Corner"],
        "places": ["Lalbagh Botanical Garden", "Bangalore Palace", "Cubbon Park", "ISKCON Temple", "UB City Mall", "Commercial Street"],
        "transport": ["Bus", "Metro", "Auto Rickshaw", "Walk"],
        "weather": [20, 22, 25, 27, 30, 32, 34]
    },
    "Mumbai": {
        "daily_budget": 80,
        "stay": ["Budget Hotel Mumbai", "Hostel Colaba", "Backpackers Inn", "Central Hotel", "Marine Drive Hostel"],
        "food": ["Street Vada Pav", "Budget Deli", "Local Mess", "Seafood Stall", "Cafe Central"],
        "places": ["Gateway of India", "Chhatrapati Shivaji Terminus", "Marine Drive", "Elephanta Caves", "Haji Ali Dargah", "Colaba Causeway"],
        "transport": ["Local Train", "Bus", "Walk", "Taxi"],
        "weather": [25, 27, 30, 32, 34, 36, 37]
    },
    "Chennai": {
        "daily_budget": 75,
        "stay": ["Budget Hotel Chennai", "Hostel T. Nagar", "Backpackers Inn", "Central Lodge", "Egmore Hostel"],
        "food": ["Murugan Idli Shop", "Street Sundal Stalls", "Budget Mess", "Local Cafe", "South Indian Meals"],
        "places": ["Marina Beach", "Kapaleeshwarar Temple", "Government Museum", "Fort St. George", "Santhome Cathedral", "Guindy National Park"],
        "transport": ["Bus", "Train", "Auto Rickshaw", "Walk"],
        "weather": [25, 26, 28, 30, 32, 34, 35]
    },
    "Coimbatore": {
        "daily_budget": 60,
        "stay": ["Budget Hotel Coimbatore", "Hostel Town Center", "Backpackers Inn", "Central Lodge", "RS Puram Hostel"],
        "food": ["Street Idli & Dosa", "Local Cafe", "Budget Mess", "South Indian Meals", "Juice Corner"],
        "places": ["Marudhamalai Temple", "VOC Park", "Gedee Car Museum", "Perur Temple", "Brookefields Mall", "Race Course"],
        "transport": ["Bus", "Walk", "Auto Rickshaw", "Train"],
        "weather": [24, 25, 27, 28, 30, 32, 33]
    },
    "Hyderabad": {
        "daily_budget": 85,
        "stay": ["Budget Hotel Hyderabad", "Hostel Banjara Hills", "Backpackers Inn", "Charminar Lodge", "Central Hostel"],
        "food": ["Hyderabadi Biryani Spot", "Street Food", "Cafe Central", "Budget Mess", "Local Juice Corner"],
        "places": ["Charminar", "Golconda Fort", "Salar Jung Museum", "Hussain Sagar Lake", "Birla Mandir", "Ramoji Film City"],
        "transport": ["Metro", "Bus", "Auto Rickshaw", "Walk"],
        "weather": [20, 22, 25, 28, 30, 32, 34]
    },
    "Pune": {
        "daily_budget": 75,
        "stay": ["Budget Hotel Pune", "Hostel Shivaji Nagar", "Backpackers Inn", "Central Lodge", "FC Road Hostel"],
        "food": ["Street Vada Pav", "Local Cafe", "Budget Mess", "Dosa Corner", "Biryani Spot"],
        "places": ["Shaniwar Wada", "Aga Khan Palace", "Sinhagad Fort", "Osho Ashram", "Pune Okayama Garden", "Dagdusheth Ganpati Temple"],
        "transport": ["Bus", "Metro", "Walk", "Uber"],
        "weather": [20, 22, 25, 27, 30, 32, 33]
    },
    "Jaipur": {
        "daily_budget": 80,
        "stay": ["Budget Hotel Jaipur", "Hostel Bani Park", "Backpackers Inn", "Central Lodge", "Pink City Hostel"],
        "food": ["Street Food Jaipur", "Local Diner", "Budget Mess", "Rajasthani Thali", "Cafe Central"],
        "places": ["Hawa Mahal", "Amber Fort", "City Palace", "Jantar Mantar", "Jaipur Market", "Nahargarh Fort"],
        "transport": ["Bus", "Auto Rickshaw", "Walk", "Taxi"],
        "weather": [20, 25, 28, 30, 32, 35, 36]
    },
    "Kolkata": {
        "daily_budget": 70,
        "stay": ["Budget Hotel Kolkata", "Backpackers Inn Park Street", "Central Lodge", "Salt Lake Hostel", "College Street Inn"],
        "food": ["Street Roll", "Budget Cafe", "Local Mess", "Kathi Roll Shop", "Sweets Corner"],
        "places": ["Victoria Memorial", "Howrah Bridge", "Dakshineswar Kali Temple", "Indian Museum", "Eco Park", "Science City"],
        "transport": ["Metro", "Bus", "Walk", "Taxi"],
        "weather": [20, 22, 25, 27, 30, 32, 33]
    },
    "Delhi": {
        "daily_budget": 80,
        "stay": ["Budget Hotel Delhi", "Backpackers Inn Paharganj", "Central Lodge", "Karol Bagh Hostel", "Connaught Place Hostel"],
        "food": ["Street Chaat", "Local Cafe", "Budget Mess", "Paratha Shop", "Fast Food Stall"],
        "places": ["Red Fort", "India Gate", "Qutub Minar", "Lotus Temple", "Humayun's Tomb", "Akshardham"],
        "transport": ["Metro", "Bus", "Auto Rickshaw", "Walk"],
        "weather": [15, 18, 22, 28, 32, 35, 38]
    }
}
