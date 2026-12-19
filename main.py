from models import *
from pressure import *

from pathlib import Path

import pyvista as pv
import pandas as pd
import numpy as np

Path("files").mkdir(parents=True, exist_ok=True)

mesh = pv.read("files/output_mesh.stl")
taps = pd.read_csv("files/pressure_taps_500.csv")

pressureTaps = []
upload_pressure_taps(taps, pressureTaps)

nearest_neighbor(mesh, pressureTaps)
tps(mesh, pressureTaps)

mesh.plot(scalars='Cp_tps')