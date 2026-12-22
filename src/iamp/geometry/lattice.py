"""Voxel representation of an octet-truss lattice."""
import numpy as np


def octet_lattice(shape=(32, 32, 32), cell_size=8, strut_radius=0.8):
    """Rasterise an octet-truss network into a boolean voxel array.

    Each cubic cell contains six face-centre nodes connected to the four
    corners of their respective faces (24 corner-to-face-centre struts per
    cell). Adjacent cells share corner nodes. This is a voxel proxy, not a
    CAD-quality or beam-element representation.
    """
    if len(shape) != 3 or any(int(n) < 2 for n in shape):
        raise ValueError("shape must contain three integers >= 2")
    if int(cell_size) != cell_size or cell_size <= 1 or strut_radius <= 0:
        raise ValueError("cell_size must be an integer > 1 and strut_radius positive")
    nx, ny, nz = map(int, shape)
    gx, gy, gz = np.meshgrid(np.arange(nx), np.arange(ny), np.arange(nz), indexing="ij")
    pts = np.stack((gx, gy, gz), axis=-1).astype(float)
    occupied = np.zeros((nx, ny, nz), dtype=bool)
    s = int(cell_size)
    face_defs = [
        ((0.5,0.5,0.0), ((0,0,0),(1,0,0),(0,1,0),(1,1,0))),
        ((0.5,0.5,1.0), ((0,0,1),(1,0,1),(0,1,1),(1,1,1))),
        ((0.5,0.0,0.5), ((0,0,0),(1,0,0),(0,0,1),(1,0,1))),
        ((0.5,1.0,0.5), ((0,1,0),(1,1,0),(0,1,1),(1,1,1))),
        ((0.0,0.5,0.5), ((0,0,0),(0,1,0),(0,0,1),(0,1,1))),
        ((1.0,0.5,0.5), ((1,0,0),(1,1,0),(1,0,1),(1,1,1))),
    ]
    ncell = tuple((n + s - 1)//s for n in (nx,ny,nz))
    segments = []
    for i in range(ncell[0]):
        for j in range(ncell[1]):
            for k in range(ncell[2]):
                base = np.array((i*s,j*s,k*s), dtype=float)
                for face_center, corners in face_defs:
                    fc = base + s*np.asarray(face_center)
                    for corner in corners:
                        segments.append((base + s*np.asarray(corner), fc))
    for a, b in segments:
        ab = b-a
        denom = float(np.dot(ab, ab))
        t = np.clip(np.sum((pts-a)*ab, axis=-1)/denom, 0, 1)
        d2 = np.sum((pts-(a+t[..., None]*ab))**2, axis=-1)
        occupied |= d2 <= float(strut_radius)**2
    return occupied
