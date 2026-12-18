import pyvista as pv
import gmsh 

def mesh_stl(file):
    gmsh.initialize()
    gmsh.model.add("step_mesh")

    # Import the STEP file using the OpenCASCADE kernel
    gmsh.model.occ.importShapes(f"files/{file}.stp")

    # Synchronize the CAD representation with the Gmsh model
    gmsh.model.occ.synchronize()

    # Optional: Set global minimum and maximum mesh element sizes
    gmsh.option.setNumber("Mesh.CharacteristicLengthMin", 1.0)
    gmsh.option.setNumber("Mesh.CharacteristicLengthMax", 5.0)

    # Generate the mesh (1 = 1D lines, 2 = 2D surfaces, 3 = 3D volumes)
    gmsh.model.mesh.generate(2)

    # Save the mesh (extension determines format: .msh, .vtk, .inp, .stl, etc.)
    gmsh.write("files/output_mesh.stl")

    # Optional: Launch the GUI to visually inspect the mesh
    # gmsh.fltk.run()

    # Finalize Gmsh
    gmsh.finalize()

if __name__ == "__main__":
    mesh_stl("RB26_HC_2402")

    mesh = pv.read("files/output_mesh.stl")
    mesh.plot(color="lightblue", show_edges=False)