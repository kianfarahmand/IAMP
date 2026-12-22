"""CalculiX Abaqus-style input writer for linear tetrahedral C3D4 meshes."""
from pathlib import Path
from .tetra import TetraMesh


def write_calculix(mesh: TetraMesh, path, material_name="IAMP_MATERIAL",
                   young_modulus=200000.0, poisson_ratio=0.3,
                   set_name="SOLID"):
    """Write nodes, C3D4 elements, material and solid section to .inp file.

    Units are user-defined and must be consistent. A basic elastic material
    card is included; loads, boundary conditions and periodic equations are
    intentionally left to the analysis model.
    """
    mesh.validate()
    if young_modulus <= 0 or not (-1.0 < poisson_ratio < 0.5):
        raise ValueError("invalid isotropic elastic constants")
    path = Path(path)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("*HEADING\nIAMP v0.10.0 tetrahedral mesh\n")
        f.write("*NODE\n")
        for i, (x,y,z) in enumerate(mesh.nodes, 1):
            f.write(f"{i}, {x:.12g}, {y:.12g}, {z:.12g}\n")
        f.write(f"*ELEMENT, TYPE=C3D4, ELSET={set_name}\n")
        for i, e in enumerate(mesh.elements, 1):
            f.write(f"{i}, " + ", ".join(str(int(v)+1) for v in e) + "\n")
        f.write(f"*MATERIAL, NAME={material_name}\n*ELASTIC\n")
        f.write(f"{young_modulus:.12g}, {poisson_ratio:.12g}\n")
        f.write(f"*SOLID SECTION, ELSET={set_name}, MATERIAL={material_name}\n\n")
    return path
