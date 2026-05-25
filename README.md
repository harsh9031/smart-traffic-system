# Adaptive Traffic Signal System

## Overview

This project is a Python-based adaptive traffic signal simulation system that dynamically controls traffic flow based on real-time road conditions instead of fixed timers.

The system analyzes:

* Vehicle queue size
* Waiting time of each road
* Starvation prevention rules

Using these factors, the simulator intelligently decides which road should receive the green signal.

---

## Features

* Dynamic traffic generation
* Adaptive signal scheduling
* Queue-based prioritization
* Waiting-time based fairness
* Starvation prevention logic
* Real-time console simulation
* Live traffic monitoring
* Intelligent green signal allocation

---

## Technologies Used

* Python
* Dictionaries
* Loops
* Conditional Logic
* Functions
* Dynamic Scheduling Algorithms
* Queue Management Logic
* Git
* GitHub

---

## How It Works

Each road contains:

* Vehicle queue count
* Waiting time
* Signal status

The system continuously:

1. Generates incoming traffic
2. Calculates traffic priority scores
3. Selects the highest priority road
4. Prevents starvation for long-waiting roads
5. Clears traffic from green roads
6. Updates live traffic status

---

## Traffic Score Formula

Priority score is calculated using:

Queue Weight = 60%
Waiting Time Weight = 40%

Higher score means higher priority for green signal.

---

## Starvation Prevention

If any road waits longer than a threshold time, the system forcefully gives that road a green signal to ensure fairness.

---

## Example Output

```python
Best road south
SOUTH is GREEN
Reason: highest score

NORTH | Vehicles: 120 | Waiting: 10 | Signal: red | Score: 76.0
EAST  | Vehicles: 95  | Waiting: 15 | Signal: red | Score: 63.0
SOUTH | Vehicles: 180 | Waiting: 0  | Signal: green | Score: 108.0
WEST  | Vehicles: 110 | Waiting: 5  | Signal: red | Score: 68.0
```

---

## Future Improvements

* Database integration for traffic analytics
* Web dashboard visualization
* Real-time graph plotting
* AI-based traffic prediction
* Emergency vehicle prioritization
* Camera/sensor integration
* FastAPI backend integration

---

## Author

Harsh Chauhan
Aspiring Backend Developer
