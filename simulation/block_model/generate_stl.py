import numpy as np
from stl import mesh

def create_box_stl(filename, dimensions):
    """
    Create a rectangular box STL.
    dimensions: (length_x, width_y, height_z) in meters
    The box is centered at the origin.
    """
    lx, ly, lz = dimensions
    # Define the 8 vertices of the box
    vertices = np.array([
        [-lx/2, -ly/2, -lz/2],
        [ lx/2, -ly/2, -lz/2],
        [ lx/2,  ly/2, -lz/2],
        [-lx/2,  ly/2, -lz/2],
        [-lx/2, -ly/2,  lz/2],
        [ lx/2, -ly/2,  lz/2],
        [ lx/2,  ly/2,  lz/2],
        [-lx/2,  ly/2,  lz/2],
    ])
    # Define the 12 triangles (faces) that make up the box
    faces = np.array([
        [0,3,1], [1,3,2],  # bottom
        [4,5,7], [5,6,7],  # top
        [0,1,4], [1,5,4],  # front
        [1,2,5], [2,6,5],  # right
        [2,3,6], [3,7,6],  # back
        [3,0,7], [0,4,7],  # left
    ])
    # Create the mesh
    box = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))
    for i, f in enumerate(faces):
        for j in range(3):
            box.vectors[i][j] = vertices[f[j], :]
    box.save(filename)
    print(f"Saved {filename} with dimensions {dimensions} m")

# Jenga block dimensions from the project instructions (in meters)
BLOCK_LENGTH = 0.0511
BLOCK_WIDTH  = 0.0170
BLOCK_HEIGHT = 0.0099

# Table dimensions (example: 0.6 m x 0.4 m top, 0.02 m thick)
# Note: The origin is at the center of the table.
TABLE_DIMENSIONS = (0.6, 0.4, 0.02)

create_box_stl("jenga_block.stl", (BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT))
create_box_stl("table.stl", TABLE_DIMENSIONS)