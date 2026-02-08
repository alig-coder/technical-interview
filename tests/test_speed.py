def calculate_average_speed(locations):
    if len(locations) < 2:
        return 0
    distance = 0
    for i in range(1, len(locations)):
    # We are assuming the earth is flat here
        dx = locations[i]["lon"] - locations[i-1]["lon"]
        dy = locations[i]["lat"] - locations[i-1]["lat"]
        distance += (dx**2 + dy**2) ** 0.5
    time_elapsed = locations[-1]["timestamp"] - locations[0]["timestamp"]
    if time_elapsed == 0:
        return 0
    return distance / time_elapsed

def test_calculate_average_speed():
    # Dummy data
    locations = [
        {"lat": 0, "lon": 0, "timestamp": 0},
        {"lat": 3, "lon": 4, "timestamp": 2},
    ]
    speed = calculate_average_speed(locations)
    assert speed == 2.5