import folium
import numpy as np

def map_plot(data, locations):
    # Extract data
    distance_matrix = data["distance_matrix"]
    num_locations = len(distance_matrix)
    ip_locations = locations

    # Example location to center the map (you can choose a different center)
    center_location = [np.mean([coord[0] for coord in ip_locations]), np.mean([coord[1] for coord in ip_locations])]

    # Create Folium map centered at the calculated center location
    m = folium.Map(ip_locations=center_location, zoom_start=14)

    # Plot markers for each location
    for i in range(num_locations):
        folium.Marker(location=ip_locations[i], popup=f'Location {i}').add_to(m)

    # Plot connections between locations based on the distance matrix
    for i in range(num_locations):
        for j in range(num_locations):
            if i != j:
                distance = distance_matrix[i][j]
                folium.PolyLine(
                    locations=[ip_locations[i], ip_locations[j]],
                    color='blue',
                    weight=distance / 100,  # Adjust weight based on your preference
                ).add_to(m)

    return m
