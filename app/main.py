import numpy as np

import map_visualization
from map_visualization import map_plot

import create_matrix
from create_matrix import dmatrix_haversine
from create_matrix import tmatrix_haversine

import capacity_constraint
from capacity_constraint import capsol_main

import time_window
from time_window import timsol_main

import resource_constraint
from resource_constraint import resol_main

import penalty_drop
from penalty_drop import pedr_main

import pickups_deliveries
from pickups_deliveries import pide_main

from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

locations = [[72.8775, 19.0775], [72.8795, 19.0788], [72.8556, 19.0752], [72.8492, 19.0750], [72.8949, 19.0799], 
             [72.8566, 19.0816], [72.8652, 19.0834], [72.8909, 19.0846], [72.8836, 19.0852]]

locations = [[lng, lat] for lat, lng in locations]

dmatrix = dmatrix_haversine(locations)
dmatrix = [[round(num) for num in row] for row in dmatrix]

"""Stores the data for the problem."""
data = {}
data["distance_matrix"] = dmatrix
data["locations"] = locations
data["demands"] = [5, 9, 6, 8, 8, 4, 4, 3, 2]
data["vehicle_capacities"] = [15, 20, 10, 25]
data["num_vehicles"] = 4
data["depot"] = 0

print("\nCapacity Constraint : \n")
capsol_main(data, locations)

data = {}
data["distance_matrix"] = dmatrix
data["locations"] = locations    
data["pickups_deliveries"] = [
        [1, 3],
        [2, 4],
        [5, 6],
        [7, 8],
    ]
data["num_vehicles"] = 2
data["depot"] = 0

print("\nPickups and Deliveries : \n")
pide_main(data)
 
data = {}
data["distance_matrix"] = dmatrix
data["locations"] = locations
data["demands"] = [5, 9, 6, 8, 8, 4, 4, 3, 2]
data["vehicle_capacities"] = [15, 20]
data["num_vehicles"] = 2
data["depot"] = 0

print("\nPenalty and Drop Visits : \n")
pedr_main(data)

'''#data = {"distance_matrix": np.array([[0] * len(locations)] * len(locations)), "num_vehicles": 4, "depot": 0}
folium_map = map_plot(data, locations)

# Display the map
folium_map'''

data = {}
data["time_matrix"] = [
    [0, 18, 167, 215, 133, 162, 104, 116, 77],
    [18, 0, 183, 231, 117, 175, 114, 98, 60],
    [167, 183, 0, 48, 300, 52, 98, 277, 226],
    [215, 231, 48, 0, 348, 77, 138, 325, 273], 
    [133, 117, 300, 348, 0, 290, 226, 48, 95],
    [162, 175, 52, 77, 290, 0, 67, 261, 206],
    [104, 114, 98, 138, 226, 67, 0, 195, 140],
    [116, 98, 277, 325, 48, 261, 195, 0, 55],
    [77, 60, 226, 273, 95, 206, 140, 55, 0],
]
data["time_windows"] = [
    (0, 1440),  # depot
    (80, 900),  # 1
    (0, 720),  # 2
    (20, 1020),  # 3
    (40, 1140),  # 4
    (40, 660),  # 5
    (60, 780),  # 6
    (80, 1080),  # 7
    (60, 720),  # 8
]
data["num_vehicles"] = 4
data["depot"] = 0

print("\nTime Matrix : \n")
timsol_main(data)

data["time_matrix"] = [
    [0, 18, 167, 215, 133, 162, 104, 116, 77],
    [18, 0, 183, 231, 117, 175, 114, 98, 60],
    [167, 183, 0, 48, 300, 52, 98, 277, 226],
    [215, 231, 48, 0, 348, 77, 138, 325, 273], 
    [133, 117, 300, 348, 0, 290, 226, 48, 95],
    [162, 175, 52, 77, 290, 0, 67, 261, 206],
    [104, 114, 98, 138, 226, 67, 0, 195, 140],
    [116, 98, 277, 325, 48, 261, 195, 0, 55],
    [77, 60, 226, 273, 95, 206, 140, 55, 0],
    ]
data["time_windows"] = [
    (0, 1440),  # depot
    (80, 900),  # 1
    (0, 720),  # 2
    (20, 1020),  # 3
    (40, 1140),  # 4
    (40, 660),  # 5
    (60, 780),  # 6
    (80, 1080),  # 7
    (60, 720),  # 8
]
data["num_vehicles"] = 4
data["vehicle_load_time"] = 5
data["vehicle_unload_time"] = 5
data["depot_capacity"] = 1
data["depot"] = 0

print("\nResource Constraint : \n")
resol_main(data)