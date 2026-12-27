#!/usr/bin/env python3

import numpy as np
import pandas as pd
import scipy.constants as scc

from pandas.io.formats.format import math
import argparse

from pathlib import PosixPath as path
import csv

parser = argparse.ArgumentParser()

parser.add_argument('color',help='color of car')
parser.add_argument('mass',help='mass of car IN GRAMS(g)', type=float)

parser.add_argument('-f', '--file', nargs=1, help="filename to output CSV results to (ex: results.csv)")

args=parser.parse_args()

seconds_per_frame = 1/120.2
car_mass = args.mass
def kinetic_energy (file: path, mass: float) -> float:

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

def gpe (file: path, mass: float) ->float:
    try:
        max_height  = pd.read_csv(file)
        height = (max_height['Length']/100)[0]

        return (mass/1000)*height*scc.g

    except FileNotFoundError:
        print("file can't be accessed")
        return 0.0;



car_dir = path(f"../{args.color}/")

if args.file is not None:
    results = path(args.file[0])
    with results.open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Trial", "Initial KE [J]","GPE [J]", "KE_max [J]", "% retained"])


i=1
for trial in sorted(car_dir.iterdir()):
    initial = kinetic_energy(path(f"{trial}/initial_velocity.csv"),car_mass)
    # print(f"Initial kinetic energy: {initial} J")

    gravity = gpe(path(f"{trial}/max_height.csv"),car_mass)
    # print(f"GPE: {gravity}")

    max_height_ke = kinetic_energy(path(f"{trial}/max_height_velocity.csv"),car_mass)
    # print(f"KE at max height: {max_height_ke}")

    retained = (gravity + max_height_ke)/initial * 100
    # print(f"{(retained/initial)*100}% energy retained")

    if args.file is not None:
        with results.open('a',newline='') as f:
            writer = csv.writer(f)
            writer.writerow([f"Trial {i}",initial,gravity,max_height_ke,retained])
            i+=1
    else:
        print(f"Resuls for trial {i}")
        print("Initial KE | GPE | KE-max | %retained")
        print(f"{initial} | {gravity} | {max_height_ke} | {retained}")
        i+=1


