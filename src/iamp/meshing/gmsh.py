"""Gmsh 2.2 ASCII export for tetrahedral meshes."""
from pathlib import Path
from .tetra import TetraMesh


def write_gmsh(mesh: TetraMesh, path, physical_tag=1, elementary_tag=1):
    """Write a Gmsh v2.2 ASCII .msh file containing C3D4 tetrahedra."""
    mesh.validate()
    if physical_tag < 0 or elementary_tag < 0:
        raise ValueError("Gmsh tags must be non-negative")
    path = Path(path)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("$MeshFormat\n2.2 0 8\n$EndMeshFormat\n")
        f.write(f"$Nodes\n{len(mesh.nodes)}\n")
        for i, (x,y,z) in enumerate(mesh.nodes, 1):
            f.write(f"{i} {x:.16g} {y:.16g} {z:.16g}\n")
        f.write(f"$EndNodes\n$Elements\n{len(mesh.elements)}\n")
        for i, e in enumerate(mesh.elements, 1):
            conn = " ".join(str(int(v)+1) for v in e)
            f.write(f"{i} 4 2 {int(physical_tag)} {int(elementary_tag)} {conn}\n")
        f.write("$EndElements\n")
    return path
