#!/usr/bin/env python3


import numpy as np
import pandas as pd
import scipy.constants as scc

from pandas.io.formats.format import math

seconds_per_frame = 1/120
car_mass = 13
def kinetic_energy (file: str, mass: float) -> float:

    try:
        initial_positions = pd.read_csv(file)

        #attempt to calculate  kinetic energy of an object


        x = initial_positions['X']/100
        y = initial_positions['Y']/100

        t_x = np.arange(len(x)) * seconds_per_frame
        t_y = np.arange(len(y)) * seconds_per_frame

        v_x, x_int = np.polyfit(t_x,x,1)
        v_y, y_int = np.polyfit(t_y,y,1)

        # print(v_x,v_y)
        speed = math.sqrt(v_x**2+v_y**2)
        # print(f"{speed} m/s")

        return 0.5 * (mass/1000)* (speed**2)

        # Initial velocities are approximated by a linear regression: x(t) = x_0 + v_x *t, where the velocity is the slope of the regression


        # v_x = x.diff().dropna()/seconds_per_frame
        # v_y = y.diff().dropna()/seconds_per_frame

        # velocities = np.sqrt(v_x**2+v_y**2)

        # print(velocities)




    except FileNotFoundError:
        print("File could not be accessed")
        return 0

def gpe (file: str, mass: float) ->float:
    try:
        max_height  = pd.read_csv(file)
        height = (max_height['Length']/100)[0]

        return (mass/1000)*height*scc.g

    except FileNotFoundError:
        print("file can't be accessed")
        return 0.0;

initial = kinetic_energy("../green/trial1/initial_velocity.csv",car_mass)
print(f"Initial kinetic energy is {initial} J")

gravity = gpe("../green/trial1/max_height.csv",car_mass)
print(f"{gravity} Joules")

max_height_ke = kinetic_energy("../green/trial1/max_height_velocity.csv",car_mass)
print(f"KE at max height: {max_height_ke} J")
print(math.sqrt(max_height_ke*2 / (car_mass/1000)))
