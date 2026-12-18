from models import *
import pyvista as pv
from pressure import *
import numpy as np
import pandas as pd

mesh = pv.read("files/output_mesh.stl")
taps = pd.read_csv("files/pressure_taps_500.csv")

pressureTaps = []
upload_pressure_taps(taps, pressureTaps)

nearest_neighbor(mesh, pressureTaps)
tps(mesh, pressureTaps)

mesh.plot(scalars='Cp_tps')