from scipy.spatial import KDTree
import numpy as np
import pyvista as pv
from models import *
from scipy.interpolate import RBFInterpolator

def upload_pressure_taps(taps, pressure_taps):
    pressure_taps.extend([
        PressureTap(
            loc = np.array([tap.x, tap.y, tap.z]),
            norm = np.array([tap.nx, tap.ny, tap.nz]),
            Cp = tap.Cp,
            id = tap.tap_id,
        )
        for tap in taps.itertuples(index=False)
    ])

def plot_pressure_tap(mesh, pressure_taps):
    plotter = pv.Plotter()
    plotter.add_mesh(mesh, color="lightgray")

    def on_pick(point):
        plotter.add_mesh(
            pv.Sphere(radius=10, center=point),   # adjust radius to your model scale
            color="red",
        )

        loc = np.array(point)
        norm = np.array([1, 1, 1]) #TODO: make this proper
        pressure = float(input("Cp: "))

        pressure_taps.append(PressureTap(loc,norm, pressure))

    plotter.enable_surface_point_picking(
        callback=on_pick,
        left_clicking=True,      # default is 'P' key; this makes it a left click
        show_point=False,        # we draw our own marker
        show_message="Click on the surface to place a tap",
    )

    plotter.show()

def tps(mesh, pressure_taps):
    locs = [tap.loc for tap in pressure_taps]
    Cps = [tap.Cp for tap in pressure_taps]
    tpsModel = RBFInterpolator(locs, Cps)

    meshPoints = np.array(mesh.points)
    meshCps = tpsModel(meshPoints)

    mesh.point_data["Cp_tps"] = meshCps

def nearest_neighbor(mesh, pressure_taps):
    meshPoints = np.array(mesh.points)
    tapLoc = []
    for tapData in pressure_taps:
        tapLoc.append(tapData.loc)
    tree = KDTree(np.array(tapLoc))

    _position, index = tree.query(meshPoints, k=1)
    mesh.point_data["Cp_nn"] = [pressure_taps[i].Cp for i in index]