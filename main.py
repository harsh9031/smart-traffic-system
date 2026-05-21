# Used to generate random traffic values
import random

# Used to pause simulation between cycles
import time

# Dictionary containing all roads and their live traffic data
roads = {
    'north': {
        'queue': random.randint(0, 300),
        'waiting': 0,
        'signal': 'red'
    },

    'east': {
        'queue': random.randint(0, 300),
        'waiting': 0,
        'signal': 'red'
    },

    'south': {
        'queue': random.randint(0, 300),
        'waiting': 0,
        'signal': 'red'
    },

    'west': {
        'queue': random.randint(0, 300),
        'waiting': 0,
        'signal': 'red'
    }
}

# Function to calculate traffic priority score
# Score formula:
# 60% importance to vehicle count
# 40% importance to waiting time

def calculate_score(road):
    score = (
        road['queue'] * 0.6 + road['waiting'] * 0.4
    )
    
    return score

# Initially no road is green
last_green = None

# Runs the traffic simulation continuously
while True:

 # Add incoming vehicles to current queue
    for road in roads:
        incoming_traffic = random.randint(0, 20)
        roads[road]['queue'] += incoming_traffic

 # Calculate score for current road
    for road_name in roads:
        score = calculate_score(roads[road_name])

# Create dictionaries for eligible roads and current traffic scores           
    eligible_roads = {}

    for road in roads:

        if road != last_green:
            eligible_roads[road] = roads[road]

# Store current scores and select road with highest priority score        
    current_scores = {}

    for road in roads:

        current_scores[road] = calculate_score(roads[road])
    best_road = max(
        eligible_roads,
        key=lambda road: calculate_score(eligible_roads[road])
    )
# Find roads that have waited too long and need forced green signal
    starving_roads = {}

    for road in roads:

        if roads[road]['waiting'] >= 30:
            starving_roads[road] = roads[road]
            
 # If starving roads exist, choose the one with highest waiting time       
    if starving_roads:

        best_road = max(
            starving_roads,
            key=lambda road: starving_roads[road]['waiting']
        )

# Display selected green road and explain selection reason
    print('Best road', best_road)
    print(f"{best_road.upper()} is GREEN")

    if best_road in starving_roads:
        print("Reason: starvation prevention")

    else:
        print("Reason: highest score")

    last_green = best_road

# Update traffic state and signals after selecting best road
    for road in roads:

        if road == best_road:

            roads[road]['queue'] -= 50

            if roads[road]['queue'] < 0:
                roads[road]['queue'] = 0

            roads[road]['waiting'] = 0

            roads[road]['signal'] = 'green'

        else:

            roads[road]['waiting'] += 5

            roads[road]['signal'] = 'red'


# Display live traffic status and pause before next simulation cycle
    for road in roads:

        score = calculate_score(roads[road])

        print(
            road.upper(),
            "| Vehicles:", roads[road]['queue'],
            "| Waiting:", roads[road]['waiting'],
            "| Signal:", roads[road]['signal'],
            "| Score:", round(current_scores[road], 2),
        )
    print('-------------------')
    time.sleep(2)
   
