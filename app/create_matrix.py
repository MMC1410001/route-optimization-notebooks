import math
import numpy as np
import googlemaps

# Haversine_distance function
def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Radius of the Earth in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) * math.sin(dlat / 2) + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) * math.sin(dlon / 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    distance = R * c
    return distance

# Creating distance matrix function using haversine
def dmatrix_haversine(locations):
    matrix = []
    for i in range(len(locations)):
        row = []
        for j in range(len(locations)):
            if i == j:
                row.append(0)  # Distance from a location to itself is 0
            else:
                lat1, lon1 = locations[i]
                lat2, lon2 = locations[j]
                distance = haversine_distance(lat1, lon1, lat2, lon2)
                row.append(distance)
        matrix.append(row)
    return matrix

# Creating time matrix function using haversine
def tmatrix_haversine(locations):
    num_locations = len(locations)
    matrix = [[0] * num_locations for _ in range(num_locations)]

    for i in range(num_locations):
        for j in range(num_locations):
            if i != j:
                # Assuming an average speed of 50 km/h for conversion to time
                average_speed_kmph = 50
                distance_km = haversine_distance(locations[i][0], locations[i][1], locations[j][0], locations[j][1])
                travel_time_hours = distance_km / average_speed_kmph
                matrix[i][j] = travel_time_hours * 3600  # Convert hours to seconds

    return matrix

# Creating time matrix function using google maps API
gmaps = googlemaps.Client(key='REDACTED')

def get_travel_time(origin, destination):
    # Making a request to the Google Maps Distance Matrix API
    result = gmaps.distance_matrix(
        origins=origin,
        destinations=destination,
        mode="driving",  
    )
    # Extract the travel time (duration in seconds)
    travel_time = result["rows"][0]["elements"][0]["duration"]["value"]
    
    return travel_time

def tmatrix_googlemaps(locations):
    num_locations = len(locations)
    matrix = [[0] * num_locations for _ in range(num_locations)]

    for i in range(num_locations):
        for j in range(num_locations):
            if i != j:
                origin = (locations[i][0], locations[i][1])  # Latitude and Longitude of origin
                destination = (locations[j][0], locations[j][1])  # Latitude and Longitude of destination
                travel_time = get_travel_time(origin, destination)
                matrix[i][j] = travel_time

    return matrix

